"""Refresh the data sections of the three Markdown guides from the catalog."""
from collections import defaultdict
import csv
import re
import sys

from catalog import ROOT, load


def render(cards):
    topics = defaultdict(list)
    by_game = defaultdict(list)
    examples = {}
    for c in cards:
        topics[c["topic"]].append(c)
        for e in c["examples"]:
            by_game[e["id"]].append(c)
            examples[e["id"]] = e

    def intro(name, stop):
        start, found, _ = (ROOT / name).read_text(encoding="utf-8").partition(stop)
        if not found:
            raise ValueError(f"Missing boundary in {name}")
        return start + stop

    def table(name):
        with (ROOT / "research/genre-atlas" / name).open(encoding="utf-8", newline="") as f:
            return list(csv.DictReader(f))

    guide = [intro("designs.md", "## Browse by design goal\n")]
    order = re.findall(r"^## (.+)$", (ROOT / "designs.md").read_text(encoding="utf-8"), re.M)
    topics = {k: topics[k] for k in dict.fromkeys([*order, *topics]) if k in topics}
    for topic in topics:
        anchor = re.sub(r"[^a-z0-9 ]", "", topic.lower()).replace(" ", "-")
        guide.append(f"- [{topic}](#{anchor})")
    for topic, group in topics.items():
        guide.extend(["", "## " + topic, ""])
        for c in group:
            guide.append(f"- [{c['id']} · {c['title']}](#{c['id'].lower()})")
        for c in group:
            guide.extend(["", f"""<a id="{c['id'].lower()}"></a>""", "",
                          f"### {c['id']}. {c['title']}", "", f"**{c['player_decision']}**",
                          "", c["comparison"], "", "**Build**", "", c["prototype"], "",
                          "**Observe**", "", c["observe"], "", "**Compare**", ""])
            guide.extend(f"- {e['id']} · *{e['game']}* · {e['focus']}" for e in c["examples"])

    games = [intro("by-game.md", "| --- | --- | --- | --- |")]
    for i in sorted(examples, key=lambda i: (examples[i]["game"].casefold(), i)):
        e = examples[i]
        links = "<br>".join(f"[{c['id']} · {c['title']}](designs.md#{c['id'].lower()})" for c in by_game[i])
        games.append(f"| {i} | {e['game']} | {e['focus']} | {links} |")

    def refs(ids):
        cells = []
        for i in ids.split("|"):
            links = ", ".join(f"[{c['id']}](designs.md#{c['id'].lower()})" for c in by_game[i])
            cells.append(examples[i]["game"] + " " + links)
        return " · ".join(cells)

    labels = [intro("by-genre.md", "## Individual labels"), "",
              "| Label | Games and designs |", "| --- | --- |"]
    for r in sorted(table("genres.csv"), key=lambda r: r["label"].casefold()):
        if r["direct_game_ids"]:
            labels.append(f"| {r['label']} | {refs(r['direct_game_ids'])} |")
    pairs = table("intersections.csv")
    nested = sum(r["relationship"] == "nested" for r in pairs)
    labels.extend(["", "## Intersections", "",
                   f"The [atlas](research/genre-atlas/intersections.csv) distinguishes {len(pairs)-nested} "
                   f"cross-tag combinations from {nested} nested pairs. A nested pair combines a narrower "
                   "label with its ancestor. Counts refer to credits with both explicit tags.", "",
                   "| Pair | Relationship | Games and designs |", "| --- | --- | --- |"])
    for r in pairs:
        labels.append(f"| {r['label_a']} + {r['label_b']} | {r['relationship']} | {refs(r['game_ids'])} |")
    return {name: "\n".join(lines) + "\n" for name, lines in
            (("designs.md", guide), ("by-game.md", games), ("by-genre.md", labels))}


if __name__ == "__main__":
    for name, text in render(load()[0]).items():
        path = ROOT / name
        if sys.argv[1:] == ["--check"]:
            if path.read_text(encoding="utf-8") != text:
                raise SystemExit(f"Stale {name}. Run python3 -B tools/guides.py")
        elif not sys.argv[1:]:
            path.write_text(text, encoding="utf-8")
        else:
            raise SystemExit("Usage: python3 -B tools/guides.py [--check]")
