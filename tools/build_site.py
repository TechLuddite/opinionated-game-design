"""Build a static, project-relative GitHub Pages artifact from public fields only."""
import csv
from html import escape as h
from pathlib import Path
import shutil
import re
from tempfile import TemporaryDirectory

from catalog import ROOT, load

WEB = ROOT / "web"
BUILD = ROOT / "build"


def page(title, body, prefix="", script=""):
    return f"""<!doctype html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{h(title)} · Opinionated Game Design</title>
<link rel="stylesheet" href="{prefix}style.css">{script}</head>
<body><header><a class="brand" href="{prefix}index.html"><span aria-hidden="true">✚</span> Opinionated Game Design</a>
<nav><a href="{prefix}references.html">Sources</a> · <a href="{prefix}about.html">About</a></nav></header>
<main>{body}</main>
<footer>Research drafts · Check the evidence and playtest before adopting a rule.</footer></body></html>
"""


def references(site, atlas, cards):
    """Expose the catalog locators without bundling research files or footage."""
    def read(name):
        with (atlas / name).open(encoding="utf-8", newline="") as stream:
            return list(csv.DictReader(stream))

    def entry(code, title, body):
        return f'<section id="{h(code)}"><h3>{h(code)} · {h(title)}</h3>{body}</section>'

    names = {e["id"]: e["game"] for c in cards for e in c["examples"]}
    parts = ['<article><a href="index.html">← Browse the guide</a><h1>Source notes</h1>',
             '<p><a href="#games">Games</a> · <a href="#studies">Comparisons</a> · '
             '<a href="#interviews">Interviews</a> · <a href="#mentions">Mentions</a></p>',
             '<h2 id="games">Credited games</h2>',
             '<p>Game Maker’s Toolkit, <i>The History of Every Video Game Genre</i>. '
             'Dates and platforms follow the credits. A frame time marks one inspected example. '
             'The study prompt is our interpretation.</p>']
    for r in read("games.csv"):
        i = r["id"]
        lines = [f"Credit · {r['credited_title']} ({r['credited_year']}, {r['credited_platform']})"]
        if r["note"] and r["note"] != names[i]:
            lines.append(r["note"])
        if r["sample_frame"]:
            lines.append("Sample frame · " + r["sample_frame"])
        lines.append("Study · " + r["mechanic_to_study"])
        links = [f'<a href="design/{c["id"]}.html">{h(c["id"])} · {h(c["title"])}</a>'
                 for c in cards if any(e["id"] == i for e in c["examples"])]
        parts.append(entry(i, names[i], "<p>" + "<br>".join(map(h, lines)) +
                           "</p><p>" + "<br>".join(links) + "</p>"))
    parts.append('<h2 id="studies">Design comparisons</h2><p>Times refer to chapters in the genre video. '
                 'Percentages are whole-game English Steam recommendation rates sampled on 2026-12-17. '
                 'They cannot measure the effect of an individual rule.</p>')
    studies = (atlas / "mechanics.md").read_text(encoding="utf-8")
    for code, title, cue, comparison in re.findall(
            r"^### (D\d+)\. (.+)\n\n(.+)\n\n(.+)", studies, re.M):
        parts.append(entry(code, title, f"<p>{h(cue)}</p><p>{h(comparison)}</p>"))
    parts.append('<h2 id="interviews">Ars Technica · War Stories</h2>'
                 '<p>Use the subject, archive date and scene cue to locate each account. '
                 'The summaries paraphrase what the interviewees reported.</p>')
    for r in read("war-stories.csv"):
        if r["related_studies"]:
            parts.append(entry(r["id"], r["subject"], f'<p>{h(r["archive_date"])} · '
                               f'{h(r["interview_cue"])}</p><p>{h(r["reported_observation"])}</p>'))
    parts.append('<h2 id="mentions">Named references in the narration</h2>')
    for r in read("mentions.csv"):
        parts.append(entry(r["id"], r["name"], f'<p>{h(r["chapter"])} · {h(r["caption_cue"])}</p>'))
    parts.append("</article>")
    (site / "references.html").write_text(page("Source notes", "".join(parts)), encoding="utf-8")


def build(site):
    cards, problems, categories = load()
    atlas = ROOT / "research/genre-atlas"
    with (atlas / "genres.csv").open(encoding="utf-8", newline="") as f:
        genres = {r["tag"]: r["label"] for r in csv.DictReader(f)}
    with (atlas / "games.csv").open(encoding="utf-8", newline="") as f:
        tags = {r["id"]: [genres[t] for t in r["tags"].split("|") if t] for r in csv.DictReader(f)}
    for name in ("style.css", "filter.js", "jump.svg"):
        shutil.copyfile(WEB / name, site / name)
    references(site, atlas, cards)
    tiles = []
    for kind, items in (("Design", cards), ("Troubleshooting", problems)):
        folder = "design" if kind == "Design" else "problem"
        (site / folder).mkdir()
        for c in items:
            if kind == "Design":
                key, topic, intro = c["id"], c["topic"], c["player_decision"]
                fields = [("Compare the mechanics", c["comparison"]), ("Build", c["prototype"]),
                          ("Observe", c["observe"])]
                examples = "".join(f'<li><b>{h(e["game"])}</b> · {h(e["focus"])} '
                                   f'<a href="../references.html#{h(e["id"])}">{h(e["id"])}</a></li>' for e in c["examples"])
                extra = f"<h2>Games to study</h2><ul>{examples}</ul>"
                terms = " ".join(" ".join([e["game"], e["id"], e["focus"], *tags[e["id"]]])
                                 for e in c["examples"])
            else:
                key, topic, intro = c["slug"], categories[c["category"]], c["symptom"]
                fields = [("Possible cause", c["cause"]), ("Try this", c["fix"]),
                          ("Playtest", c["verify"]), ("Where it can break", c["danger"]),
                          ("Reference", c["checked_against"])]
                if c.get("audit_note"):
                    fields.append(("Evidence note", c["audit_note"]))
                refs = dict.fromkeys(re.findall(r"\b(?:[DW]\d{2}|[GN]\d{3})\b", c["checked_against"]))
                extra = " · ".join(f'<a href="../references.html#{i}">Source {i}</a>' for i in refs)
                terms = " ".join(c.get("applies_to", []))
            title = h(c["title"])
            label = h(c["audit_status"])
            url = f"{folder}/{key}.html"
            article = "".join(f"<h2>{heading}</h2><p>{h(value)}</p>" for heading, value in fields)
            content = f"""<article><a href="../index.html?kind={kind}">← Browse {kind.lower()}</a>
<div class="meta">{h(topic)} · {h(key)} · {label}</div><h1>{title}</h1>
<p class="intro">{h(intro)}</p>{article}{extra}</article>"""
            (site / url).write_text(page(c["title"], content, "../"), encoding="utf-8")
            search = h(" ".join([terms, key, *(v for _, v in fields)]))
            tiles.append(f"""<a class="tile" data-kind="{kind}" data-topic="{h(topic)}" data-text="{search}" href="{url}">
<div class="meta">{h(topic)} <span aria-hidden="true">↗</span></div>
<h2>{title}</h2><p>{h(intro)}</p><small>{h(key)} · {label}</small></a>""")
    hero = f"""<section class="hero"><div><div class="meta">Field guide / {len(tags)} game credits</div>
<h1>What should the<br>player <em>decide?</em></h1>
<p>Compare mechanics across games, build a small prototype and see what players do.</p></div>
<img src="jump.svg" width="440" height="228" alt="Two jump arcs lead to different landing platforms"></section>
<form hidden role="search"><div class="choices">
<button type="button" data-kind="Design">Designs <span>{len(cards)}</span></button>
<button type="button" data-kind="Troubleshooting">Troubleshooting <span>{len(problems)}</span></button></div>
<div class="filters"><input type="search" aria-label="Search the guide" placeholder="Search games, genres or mechanics">
<select aria-label="Filter by topic"></select></div></form>
<p id="count" role="status"></p><div class="grid">{''.join(tiles)}</div>
<button hidden id="reset">Clear filters</button>"""
    (site / "index.html").write_text(page("Field guide", hero, script='<script defer src="filter.js"></script>'), encoding="utf-8")
    about = f"""<article><a href="index.html">← Browse the guide</a><h1>About the guide</h1>
<p class="intro">Start with the decision a player gets to make. Change one rule and see whether that decision changes.</p>
<p><a href="references.html">Browse the game credits, comparisons and interviews</a></p>
<h2>Designs</h2><p>The {len(cards)} design entries compare examples from the credited releases in
Game Maker’s Toolkit’s <i>The History of Every Video Game Genre</i>. A G number identifies a catalog credit.
Each prototype is an original proposal. It can differ from the games that inspired it.</p>
<h2>Troubleshooting</h2><p>The {len(problems)} records draw on game manuals, open source revisions,
genre comparisons and Ars Technica’s <i>War Stories</i> interviews. D numbers identify comparisons and W numbers identify interviews.</p>
<h2>How to read the evidence</h2><p>Unaudited entries await review. A reference shows where the idea came from.
The proposed tests do not establish results or explain a game’s popularity.</p></article>"""
    (site / "about.html").write_text(page("About", about), encoding="utf-8")
    print(f"Built {len(cards)} designs and {len(problems)} troubleshooting pages.")


if __name__ == "__main__":
    BUILD.mkdir(exist_ok=True)
    with TemporaryDirectory(dir=BUILD) as stage:
        out = Path(stage) / "site"
        out.mkdir()
        build(out)
        target = BUILD / "site"
        if target.exists():
            target.rename(Path(stage) / "previous")
        out.rename(target)
