"""Check exact output membership, local links and reader-visible provenance."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlsplit

from catalog import ROOT, load


class Page(HTMLParser):
    def __init__(self):
        super().__init__()
        self.links = set()
        self.words = []
        self.anchors = set()
        self.in_main = False

    def handle_starttag(self, tag, attrs):
        if tag == "main":
            self.in_main = True
        for key, value in attrs:
            if key == "id":
                if value in self.anchors:
                    raise ValueError(f"Duplicate HTML id {value}")
                self.anchors.add(value)
            if key in ("href", "src"):
                self.links.add(value)

    def handle_endtag(self, tag):
        if tag == "main":
            self.in_main = False

    def handle_data(self, data):
        if self.in_main:
            self.words.append(data)


def check():
    site = ROOT / "build/site"
    cards, problems, _ = load()
    details = {f"design/{c['id']}.html": c for c in cards}
    details.update({f"problem/{p['slug']}.html": p for p in problems})
    expected = set(details) | {"index.html", "about.html", "references.html", "style.css", "filter.js", "jump.svg"}
    actual = set()
    for path in site.rglob("*"):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink {path}")
        if path.is_file():
            actual.add(path.relative_to(site).as_posix())
    if expected != actual:
        raise ValueError(f"Unexpected or missing artifact files: {expected ^ actual}")
    anchors = {}
    destinations = []
    for name in sorted(expected):
        if not name.endswith(".html"):
            continue
        path = site / name
        page = Page()
        page.feed(path.read_text(encoding="utf-8"))
        anchors[path] = page.anchors
        if name == "index.html" and not details.keys() <= page.links:
            raise ValueError("Index does not link every entry")
        for link in page.links:
            url = urlsplit(link)
            target = (path.parent / url.path).resolve() if url.path else path
            if url.fragment:
                destinations.append((name, target, url.fragment))
            if url.scheme or url.netloc or Path(url.path).is_absolute() or not target.is_relative_to(site) or not target.is_file():
                raise ValueError(f"Invalid link in {name}: {link}")
        if name in details:
            record = details[name]
            body = " ".join(page.words)
            for field in ("title", "audit_status", "prototype", "observe", "checked_against", "danger", "verify"):
                if field in record and record[field] not in body:
                    raise ValueError(f"Missing {field} in {name}")
    for source, target, fragment in destinations:
        if fragment not in anchors.get(target, set()):
            raise ValueError(f"Missing destination from {source}: {target.name}#{fragment}")
    print(f"Checked {len(details)} entries, all local links and {len(expected)} artifact files.")


if __name__ == "__main__":
    check()
