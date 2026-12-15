"""Build data/brainmap_summary.json from the archived BrainMap paradigm class list.

BrainMap (brainmap.org) codes every neuroimaging experiment in its database with one or
more paradigm classes. Its taxonomy page lists the classes, each with a definition and
the papers that first and most used it. CogPO's paradigm list is a 2010 snapshot of this
list, which has since grown. The taxonomy is free to use ("available for use without
restriction"); the database is not, and nothing from it is read here.

Input is `.cog_data/brainmap/paradigms.html`, a byte-exact copy of
https://www.brainmap.org/taxonomy/paradigms/ (see `.cog_data/brainmap/README.md`). The
builder refuses a file whose SHA-256 differs from the pinned one, so a refresh is a
deliberate change to this script.

The class list gives each class as a paragraph, "Name: definition", followed by "First:"
and "Most:" citations; 73 of the 115 names link to the class's own page. Every class has
a page, and the page's search menu links all of them, so the page name is read from the
menu rather than from the list.

Output, one record per class in page order: `name`, `definition`, `page` (the file name
under https://www.brainmap.org/taxonomy/paradigms/), and `first` and `most`, each a
citation with its `text` and `url` (usually a DOI link). Definitions are
kept exactly as published, typos and non-ASCII punctuation included.

    python src/build_brainmap_data.py
"""

from __future__ import annotations

import argparse
import hashlib
import html
import json
import re
from pathlib import Path

ROOT = Path(__file__).parent.parent
ARCHIVE = ROOT / ".cog_data" / "brainmap" / "paradigms.html"
OUTPUT = ROOT / "data" / "brainmap_summary.json"
SOURCE_URL = "https://www.brainmap.org/taxonomy/paradigms/"
PAGE_BASE = "https://www.brainmap.org/taxonomy/paradigms/"
RETRIEVED_ON = "2026-12-14"
EXPECTED_SHA256 = "4d671e8be042107ad205d1e9bbb76853b6172b88b6ec24302a78bc25ca57d172"
LICENCE = "The BrainMap coding scheme and its taxonomy of experimental design are available for use without restriction."

_MENU_LINK = re.compile(r'<a href="http://brainmap\.org/taxonomy/paradigms/([^"]+\.html)">Paradigm Class - ([^<]+)</a>')
_PARAGRAPH = re.compile(r"<p>(.*?)</p>", re.S)
_ENTRY = re.compile(r"\s*(?:<a href=\"?[^\" >]+\"?>(.*?)</a>|([^:<]+?)):\s*(.*)", re.S)


def _citation(rest: str, label: str) -> dict:
    """Return the "First:" or "Most:" citation of a class paragraph as text and link.

    The link is an unquoted href whose DOI may itself contain angle brackets
    (10.1002/(SICI)...<13::AID-HBM2>3.0.CO;2-F), so the citation text is taken as what
    follows the last ">" before "</a>".

    Parameters:
        rest: The paragraph after the class name.
        label: "First" or "Most".
    """
    m = re.search(rf"^{label}:[ \t]*(.*)$", rest, re.M)
    if not m:
        return {"text": "", "url": ""}
    line = m.group(1).replace("</p>", "").strip()
    a = re.match(r'<a href="?(.*)>([^<>]*)</a>', line)
    if a:
        return {"text": html.unescape(a.group(2)).strip(), "url": a.group(1).strip('"')}
    return {"text": html.unescape(re.sub(r"<[^>]+>", "", line)).strip(), "url": ""}


def parse(text: str) -> list[dict]:
    """Return the paradigm classes of the taxonomy page, in page order.

    Parameters:
        text: The page's HTML.
    """
    pages = {html.unescape(name).strip(): page for page, name in _MENU_LINK.findall(text)}
    classes = []
    for para in _PARAGRAPH.findall(text):
        m = _ENTRY.match(para)
        if not m:
            continue
        linked, plain, rest = m.groups()
        name = html.unescape((linked or plain or "").strip())
        if name not in pages:
            continue
        first = _citation(rest, "First")
        most = _citation(rest, "Most")
        definition = re.split(r"\n\s*First:|\n\s*Most:", rest)[0]
        definition = re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", definition))).strip()
        classes.append(
            {
                "name": name,
                "definition": definition,
                "page": pages[name],
                "first": first,
                "most": most,
            }
        )
    missing = sorted(set(pages) - {c["name"] for c in classes})
    if missing:
        raise SystemExit(f"Classes in the page menu with no definition paragraph: {missing}")
    return classes


def main() -> None:
    parser = argparse.ArgumentParser(description="Build data/brainmap_summary.json from the archived taxonomy page.")
    parser.add_argument("--archive", type=Path, default=ARCHIVE)
    parser.add_argument("--output", type=Path, default=OUTPUT)
    args = parser.parse_args()

    raw = args.archive.read_bytes()
    digest = hashlib.sha256(raw).hexdigest()
    if digest != EXPECTED_SHA256:
        raise SystemExit(f"{args.archive} has SHA-256 {digest}, not the pinned {EXPECTED_SHA256}; refusing.")
    classes = parse(raw.decode("utf-8"))
    summary = {
        "source": {
            "url": SOURCE_URL,
            "page_base": PAGE_BASE,
            "retrieved_on": RETRIEVED_ON,
            "sha256": digest,
            "licence": LICENCE,
        },
        "paradigm_classes": classes,
    }
    args.output.write_text(json.dumps(summary, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Wrote {args.output} with {len(classes)} paradigm classes.")


if __name__ == "__main__":
    main()
