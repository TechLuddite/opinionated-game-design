"""Read and cross-check the two source collections before rendering."""
import csv
import json
from pathlib import Path
import re

ROOT = Path(__file__).resolve().parents[1]


def records(name, key, pattern, fields):
    result = []
    seen = set()
    for number, line in enumerate((ROOT / name).read_text(encoding="utf-8").splitlines(), 1):
        row = json.loads(line)
        uid = row[key]
        if not re.fullmatch(pattern, uid) or uid in seen or not all(row.get(k) for k in fields):
            raise ValueError(f"Invalid or duplicate {key} at {name} line {number}")
        seen.add(uid)
        result.append(row)
    if not result:
        raise ValueError(f"Empty collection {name}")
    return result


def load():
    cards = records("designs.jsonl", "id", r"B[0-9]{3,}",
                    ("topic", "title", "player_decision", "comparison", "prototype", "observe",
                     "examples", "audit_status"))
    problems = records("problems.jsonl", "slug", r"[a-z0-9]+(?:-[a-z0-9]+)*",
                       ("category", "title", "symptom", "cause", "fix", "verify", "danger",
                        "audit_status", "checked_against"))
    categories = json.loads((ROOT / "categories.json").read_text(encoding="utf-8"))
    for row in problems:
        if row["category"] not in categories:
            raise ValueError("Unknown category for " + row["slug"])
    with (ROOT / "research/genre-atlas/games.csv").open(encoding="utf-8", newline="") as f:
        games = {g["id"]: g for g in csv.DictReader(f)}
    used = set()
    for card in cards:
        for e in card["examples"]:
            game = games[e["id"]]
            if e["focus"] != game["mechanic_to_study"] or e["game"] not in (
                    game["credited_title"], game["credited_title"] + " (" + game["credited_platform"] + ")",
                    game["note"]):
                raise ValueError(f"Check {card['id']} against {e['id']}")
            used.add(e["id"])
    if used != games.keys():
        raise ValueError(f"Missing game references: {games.keys() - used}")
    return cards, problems, categories
