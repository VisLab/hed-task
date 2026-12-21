"""Refresh from a NEMAR mirror the keys of data/datasets.json that a program owns.

Usage: python src/build_nemar_datasets.py --mirror <path to nemar-metadata/datasets/dataset_repos> [--check]

Reads ``dataset_description.json`` of each dataset that ``data/datasets.json`` has under a
NEMAR id, from a local mirror of the NEMAR dataset repositories, and the index
``dataset_summaries/repo_contents.json`` beside ``dataset_repos`` for the file names. It
writes only these keys, and leaves every other key of the file as it was (the tasks, the
notes, the ids of other repositories):

- the ``name`` and ``doi`` of the NEMAR id: ``Name`` and ``DatasetDOI`` of the dataset. A DOI is
  kept as the dataset states it, without a leading ``doi:``. A title keeps its letters as written
  (an accented name stays, composed into single letters) but its symbols are made ASCII, as for
  the published titles of the references. Only the first NEMAR id of an entry is refreshed; any
  other is reported.
- the ``doi`` of the OpenNeuro id of an ``on`` dataset, when ``SourceDatasets`` gives the DOI of
  that OpenNeuro dataset. The OpenNeuro ``name`` is not written: it stays null until OpenNeuro is
  read (Kay, once, 2026-12-20).
- the names of ``author_task_names`` whose ``found_in`` is ``file_names``: a task name found in
  the file names of the mirror (``task-<label>_``, the pattern of ``build_nemar_inventory.py``)
  that the entry lacks is added at the end of the list. A task of the entry that lists no names
  is under every name, so it now covers the added name as well; the task is not changed, and
  the report says how many such tasks to check. A name the entry has that the mirror no
  longer shows is reported, not removed. The index lists only top-level and event files, so a
  name that the dataset's README gives as ``task-<name>_`` (a file under ``beh/``, for one) is
  not reported.

A dataset of the mirror that the file does not have is counted, not added. With ``--check``
nothing is written; the exit status is 1 when the file is out of date. Run from the repository
root.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
import unicodedata
from pathlib import Path

from build_nemar_inventory import find_labels
from dataset_records import DATASETS_FILE

# Symbols found in the dataset titles, and their ASCII forms.
_ASCII = {
    "\u2014": "-",
    "\u2013": "-",
    "\u2018": "'",
    "\u2019": "'",
    "\u201c": '"',
    "\u201d": '"',
    "\uff1a": ":",
    "\u2192": "->",
    "\u2026": "...",
}


def ascii_symbols(text: str) -> str:
    """Return `text` with its symbols made ASCII; letters outside ASCII are kept.

    Parameters:
        text: A dataset title.

    Raises:
        SystemExit: When a symbol outside ASCII has no ASCII form in ``_ASCII``.
    """
    text = "".join(_ASCII.get(c, c) for c in text)
    bad = sorted({c for c in text if ord(c) > 127 and not c.isalpha()})
    if bad:
        raise SystemExit(f"no ASCII form for {', '.join(f'U+{ord(c):04X}' for c in bad)} in {text!r}")
    return text


def title_and_doi(description: dict) -> tuple[str | None, str | None]:
    """Return the title and the DOI a dataset states for itself; None for one it does not state.

    Parameters:
        description: The dataset's dataset_description.json.
    """
    name = unicodedata.normalize("NFC", str(description.get("Name") or ""))  # an accent as one letter, not a mark
    title = ascii_symbols(" ".join(name.split()))
    doi = str(description.get("DatasetDOI") or "").strip()
    doi = doi[len("doi:") :].strip() if doi.lower().startswith("doi:") else doi
    return title or None, doi or None


def openneuro_doi(description: dict, openneuro_id: str) -> str | None:
    """Return the OpenNeuro DOI a NEMAR dataset gives for its source, or None.

    The DOI is read from ``SourceDatasets`` of dataset_description.json and must name the
    OpenNeuro dataset of the same number; it names one snapshot (``.v<version>``).

    Parameters:
        description: The dataset's dataset_description.json.
        openneuro_id: The OpenNeuro id, such as ds004194.
    """
    text = json.dumps(description.get("SourceDatasets", ""))
    found = re.search(r"10\.18112/openneuro\." + re.escape(openneuro_id) + r"\.v[0-9][0-9A-Za-z.\-]*[0-9A-Za-z]", text)
    return found.group(0) if found else None


def _readme(folder: Path) -> str:
    """Return the text of a dataset's README in the mirror, or "" when there is none.

    Parameters:
        folder: The dataset's folder in ``dataset_repos``.
    """
    for name in ("README.md", "README", "README.txt", "README.rst"):
        path = folder / name
        if path.exists():
            return path.read_text(encoding="utf-8", errors="replace")
    return ""


def refresh(data: dict, mirror: Path, contents: dict | None) -> tuple[list[str], list[str]]:
    """Refresh the program-owned keys of the entries, in place.

    Parameters:
        data: The contents of the datasets file; changed in place.
        mirror: The ``dataset_repos`` directory of the mirror.
        contents: The mirror's ``repo_contents.json`` (dataset id -> its files), or None when
            the file names are not to be read.

    Returns:
        The lines for each key that changed, and the lines for what could not be done or needs
        a look (a dataset not in the mirror, a name that is no longer found).
    """
    changed, report = [], []
    have = set()
    for entry in data["datasets"]:
        nemar = next((i for i in entry["ids"] if i["repository"] == "NEMAR"), None)
        if nemar is None:
            continue
        have.add(nemar["id"])
        others = [i["id"] for i in entry["ids"] if i["repository"] == "NEMAR" and i is not nemar]
        if others:
            report.append(f"{nemar['id']}: the entry also has the NEMAR ids {others}, which are not refreshed")
        description_path = mirror / nemar["id"] / "dataset_description.json"
        if not description_path.exists():
            report.append(f"{nemar['id']}: is not in the mirror")
            continue
        description = json.loads(description_path.read_text(encoding="utf-8-sig"))
        title, doi = title_and_doi(description)
        for key, value in (("name", title), ("doi", doi)):
            if nemar[key] != value:
                changed.append(f"{nemar['id']}: {key} {nemar[key]!r} -> {value!r}")
                nemar[key] = value
        for item in entry["ids"]:
            if item["repository"] == "OpenNeuro":
                value = openneuro_doi(description, item["id"])
                if value and item["doi"] != value:
                    changed.append(f"{nemar['id']}: OpenNeuro doi {item['doi']!r} -> {value!r}")
                    item["doi"] = value
        if contents is None or nemar["id"] not in contents:
            continue
        found = find_labels(contents[nemar["id"]])
        known = {n["name"] for n in entry["author_task_names"]}
        for label in found:
            if label not in known:
                entry["author_task_names"].append({"name": label, "found_in": "file_names"})
                changed.append(f"{nemar['id']}: task name {label!r} added")
                # A task that lists no names is under every name, so it now covers this one too
                # (provisional, Kay "A provisional", 2026-12-21: report it, do not change the task).
                unnamed = sum("author_task_names" not in task for task in entry["tasks"])
                if unnamed:
                    report.append(
                        f"{nemar['id']}: task name {label!r} added; {unnamed} "
                        + (
                            "task lists no names and now covers it - check it"
                            if unnamed == 1
                            else "tasks list no names and now cover it - check them"
                        )
                    )
        readme = _readme(mirror / nemar["id"])
        for name in entry["author_task_names"]:
            if name["found_in"] != "file_names" or name["name"] in found:
                continue
            if f"task-{name['name']}_" in readme:
                continue  # a file the index does not list (sub-*/beh, for one), named in the README
            report.append(
                f"{nemar['id']}: the name {name['name']!r} is not in the indexed file names of the mirror "
                "(the index lists top-level and event files only) nor in the README"
            )
    outside = sorted(p.name for p in mirror.iterdir() if p.is_dir() and p.name not in have)
    report.append(f"{len(outside)} datasets of the mirror are not in {DATASETS_FILE.name}, e.g. {outside[:3]}")
    return changed, report


def serialize(data: dict) -> str:
    """Return the text of the datasets file for `data`, in the layout the file already has.

    Parameters:
        data: The contents of the datasets file.
    """
    return json.dumps(data, indent=2, ensure_ascii=False) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--mirror", required=True, type=Path, help="the dataset_repos directory of the NEMAR mirror")
    parser.add_argument("--file", type=Path, default=DATASETS_FILE, help="the datasets file (default: data/datasets.json)")
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when the file is out of date")
    args = parser.parse_args()
    # A title may hold letters the console's code page lacks (U+0144 under cp1252 when piped).
    sys.stdout.reconfigure(errors="backslashreplace")
    index = args.mirror.parent / "dataset_summaries" / "repo_contents.json"
    contents = json.loads(index.read_text(encoding="utf-8")) if index.exists() else None
    if contents is None:
        print(f"{index} is absent: the task names are not read")
    text = args.file.read_text(encoding="utf-8")
    data = json.loads(text)
    changed, report = refresh(data, args.mirror, contents)
    for line in changed + report:
        print(line)
    new = serialize(data)
    if args.check:
        print("up to date" if new == text else f"{args.file} is out of date ({len(changed)} changes)")
        return 0 if new == text else 1
    if new != text:
        with args.file.open("w", encoding="utf-8", newline="\n") as handle:
            handle.write(new)
    print(f"wrote {args.file}: {len(changed)} changes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
