"""Render a local Opinionated AI pack. Publish only the validated database."""
import argparse
import json
from pathlib import Path
import shutil
import sqlite3
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
BUILD = ROOT / "build"


def render(cards):
    lines = ["---", "name: designs",
             "description: Compare game mechanics and design a small playtest.",
             "---", "", "# Game design prototypes", "",
             "Look up a B number or search for a game or mechanic. "
             "These proposals are not playtest results."]
    for c in cards:
        lines.extend(["", f"## {c['id']}. {c['title']}", "",
                      c["topic"] + " · " + c["audit_status"], "",
                      c["player_decision"], "", c["comparison"], "",
                      "**Build**", "", c["prototype"], "",
                      "**Observe**", "", c["observe"], "", "**Compare**", ""])
        lines.extend(f"- {e['id']} · {e['game']} · {e['focus']}" for e in c["examples"])
    return "\n".join(lines) + "\n"


def verify(db, cards, problems, commit):
    with sqlite3.connect(db.as_uri() + "?mode=ro&immutable=1", uri=True) as con:
        if con.execute("PRAGMA integrity_check").fetchall() != [("ok",)] or list(con.execute("PRAGMA foreign_key_check")):
            raise ValueError("Database integrity check failed")
        meta = dict(con.execute("SELECT key, value FROM meta"))
        if meta["pack_id"] != "opinionated-game-design" or meta["git_commit"] != commit:
            raise ValueError("Wrong pack identity or revision")
        if set(con.execute("SELECT slug, audit_status FROM problems")) != {
                (p["slug"], p["audit_status"]) for p in problems}:
            raise ValueError("Troubleshooting record mismatch")
        for c in cards:
            found = con.execute("SELECT heading,body FROM skill_sections_fts WHERE skill_sections_fts MATCH ?",
                                ("heading:" + c["id"],)).fetchall()
            if len(found) != 1 or c["prototype"] not in found[0][1]:
                raise ValueError("Missing or duplicate design " + c["id"])
        for heading in ("Visual Art Direction", "Game Feel and Juice", "Audio and Music",
                        "HTML5 and Gamepad Safety", "Genre Craft Checklist"):
            found = con.execute("SELECT heading,body FROM skill_sections_fts WHERE skill_sections_fts MATCH ?",
                                ('heading:"' + heading + '"',)).fetchall()
            if len(found) != 1:
                raise ValueError("Missing or duplicate craft section " + heading)
        for p in problems:
            query = 'title:"' + p["title"].replace('"', '""') + '"'
            hits = con.execute("SELECT slug FROM problems_fts JOIN problems ON problem_id=problems.id "
                               "WHERE problems_fts MATCH ?", (query,))
            if (p["slug"],) not in hits:
                raise ValueError("Missing search result " + p["slug"])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--engine", type=Path, default=ROOT.parent / "opinionated-ai")
    engine = parser.parse_args().engine.resolve()
    from catalog import load
    cards, problems, _ = load()
    skill = BUILD / "skills" / "designs"
    skill.mkdir(parents=True, exist_ok=True)
    (skill / "SKILL.md").write_text(render(cards), encoding="utf-8")
    craft_src = ROOT / "skills" / "craft" / "SKILL.md"
    if craft_src.exists():
        craft_dst = BUILD / "skills" / "craft"
        craft_dst.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(craft_src, craft_dst / "SKILL.md")
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=ROOT, text=True).strip()
    subprocess.run([sys.executable, "-B", engine / "skillpack/render_pack.py",
                    "--pack", ROOT / "pack.json", "--out", BUILD / "pack",
                    "--corpus", ROOT / "problems.jsonl", "--categories", ROOT / "categories.json",
                    "--skills-dir", skill.parent, "--git-commit", commit, "--build-db"],
                   cwd=ROOT, check=True)
    db = BUILD / "pack/opinionated-game-design/data/upstream.db"
    verify(db, cards, problems, commit)
    staged = BUILD / "upstream.db"
    shutil.copyfile(db, staged)
    staged.replace(ROOT / "upstream.db")
    print(f"Verified {len(cards)} designs and {len(problems)} troubleshooting records.")


if __name__ == "__main__":
    main()
