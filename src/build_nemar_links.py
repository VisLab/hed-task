"""RETIRED (2026-12-20): the old table of NEMAR task labels, kept until it is removed.

The tasks of the datasets now live in ``data/datasets.json``, read by ``src/dataset_records.py``,
and the checks of this script run in ``python src/paper_models.py check``. This script still
rewrites the old table of NEMAR task labels, which nothing reads any more, and is removed
with it.

Link the task labels of the NEMAR datasets to the task entries of the paper models.

Usage: python src/build_nemar_links.py [--check]

Reads every file in ``data/paper_models/`` and rewrites
``data/mappings/nemar_task_to_hed.tsv``. The table has one row per NEMAR dataset and
BIDS task label. For a dataset that a paper model names under ``paper.datasets``, each
row is one of:

- ``own_paper``: a task entry of the model lists the dataset and the label under
  ``dataset_tasks``. The row carries that entry, its game type and its catalog task.
- ``not_modeled``: the model lists the label under ``tasks_not_modeled`` of the dataset.
- ``unmatched``: the model says nothing about the label yet.

Other rows are left alone, except that a row which carries one of these three bases and
is no longer claimed is reset to ``none``. A table still in
the columns written by ``match_nemar_tasks.py`` is first reshaped.

With ``--check`` nothing is written; the differences are printed and the exit status is
1 when there are any. Run from the repository root.
"""

from __future__ import annotations

import argparse
import copy
import csv
import sys
from pathlib import Path

from dataset_records import SEVERAL, all_claims, model_claims, nemar_ids  # noqa: F401  (moved there)

DATA_DIR = Path(__file__).parent.parent / "data"
TABLE = DATA_DIR / "mappings" / "nemar_task_to_hed.tsv"
MODELS = DATA_DIR / "paper_models"
COLUMNS = [
    "dataset_id", "openneuro_id", "task_label", "game_type", "paper_model", "paper_task",
    "hedtsk_id", "hed_variant_id", "basis", "checked", "notes",
]  # fmt: skip
GENERATED = ("own_paper", "not_modeled", "unmatched")  # written by this script, never by hand
BASES = (*GENERATED, "same_kind", "first_pass", "name_match", "none")


def openneuro_id(dataset_id: str) -> str:
    """Return the OpenNeuro number of a NEMAR dataset, or an empty string.

    Parameters:
        dataset_id: A NEMAR number; ``on004118`` is OpenNeuro ``ds004118``.
    """
    return "ds" + dataset_id[2:] if dataset_id.startswith("on") and dataset_id[2:].isdigit() else ""


def reshape(row: dict) -> dict:
    """Turn a row written by ``match_nemar_tasks.py`` into a row of ``COLUMNS``.

    Parameters:
        row: A row with the columns ``match_type``, ``hed_task_name`` and so on.

    Returns:
        The row in the present columns: a name match keeps its catalog task with the
        basis ``name_match``; everything else has the basis ``none``.
    """
    out = dict.fromkeys(COLUMNS, "")
    matched = row["match_type"] in ("task", "variant")
    note = row["notes"].removeprefix("auto: ").removeprefix("no match").removeprefix("; ")
    out.update(
        dataset_id=row["dataset_id"],
        openneuro_id=openneuro_id(row["dataset_id"]),
        task_label=row["task_label"],
        hedtsk_id=row["hedtsk_id"],
        hed_variant_id=row["hed_variant_id"],
        basis="name_match" if matched else "none",
        checked="no",
        notes=note,
    )
    return out


def read_table(path: Path) -> list[dict]:
    """Read the table, reshaping it when it is still in the old columns.

    Parameters:
        path: The tab-separated table.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle, delimiter="\t"))
    if rows and "match_type" in rows[0]:
        rows = [reshape(row) for row in rows]
    return rows


def write_table(path: Path, rows: list[dict]) -> None:
    """Write the table sorted by dataset and task label.

    Parameters:
        path: The tab-separated table.
        rows: Rows with the keys of ``COLUMNS``.
    """
    rows = sorted(rows, key=lambda r: (r["dataset_id"], r["task_label"]))
    with path.open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, COLUMNS, delimiter="\t", lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def current_claims() -> tuple[dict[str, dict[str, dict]], list[str]]:
    """Return the claims of the paper models and an empty list (the same-battery lines are gone)."""
    return all_claims(MODELS), []


def apply_links(rows: list[dict], claims: dict[str, dict[str, dict]]) -> list[str]:
    """Make the rows agree with the paper models, in place.

    Parameters:
        rows: The rows of the table.
        claims: The result of ``all_claims``.

    Returns:
        One line per dataset whose rows changed, one per dataset that a model names and
        the table does not have, and one per label a model names that its dataset does
        not have.
    """
    changed: dict[str, None] = {}
    seen: set[tuple[str, str]] = set()
    for row in rows:
        labels = claims.get(row["dataset_id"])
        before = dict(row)
        cells = None if labels is None else labels.get(row["task_label"], labels.get(None))
        if cells is not None:
            seen.add((row["dataset_id"], row["task_label"]))
            if row["basis"] == "name_match" and row["hedtsk_id"]:
                row["notes"] = ""
            row.update(cells)
        elif row["basis"] in GENERATED:
            row.update(paper_model="", paper_task="", game_type="", hedtsk_id="", hed_variant_id="", basis="none", notes="")
        if row != before:
            row["checked"] = "no"
            changed[row["dataset_id"]] = None
    present = {row["dataset_id"] for row in rows}
    lines = [f"{d}: rows rewritten" for d in sorted(changed)]
    lines += [f"{d}: named by a paper model but not in the table" for d in sorted(claims) if d not in present]
    lines += [
        f"{d}: a paper model names the label {label!r}, which the dataset does not have"
        for d in sorted(claims)
        if d in present
        for label in claims[d]
        if label is not None and (d, label) not in seen
    ]
    return lines


def link_problems(rows: list[dict], claims: dict[str, dict[str, dict]]) -> dict[str, list[str]]:
    """Say where the table and the paper models disagree, without changing either.

    Parameters:
        rows: The rows of the table.
        claims: The result of ``all_claims``.

    Returns:
        ``stale``: datasets whose rows are not what ``apply_links`` would write;
        ``absent``: datasets a model names that the table lacks; ``no_such_label``:
        ``dataset label`` pairs a model names that the table lacks.
    """
    fresh = copy.deepcopy(rows)
    lines = apply_links(fresh, claims)
    stale = sorted({new["dataset_id"] for old, new in zip(rows, fresh, strict=True) if old != new})
    return {
        "stale": stale,
        "absent": sorted(line.split(":")[0] for line in lines if line.endswith("not in the table")),
        "no_such_label": sorted(line for line in lines if line.endswith("does not have")),
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="write nothing; exit 1 when the table is out of date")
    args = parser.parse_args()
    rows = read_table(TABLE)
    claims, unlinked = current_claims()
    for line in unlinked:
        print(line)
    if args.check:
        found = link_problems(rows, claims)
        found["no_such_label"] += unlinked
        for key, items in found.items():
            for item in items:
                print(f"{key}: {item}")
        print(", ".join(f"{len(items)} {key}" for key, items in found.items()))
        sys.exit(1 if found["stale"] or found["no_such_label"] else 0)
    for line in apply_links(rows, claims):
        print(line)
    write_table(TABLE, rows)
    for basis in GENERATED:
        sel = [r for r in rows if r["basis"] == basis]
        print(f"{basis}: {len(sel)} rows in {len({r['dataset_id'] for r in sel})} datasets")


if __name__ == "__main__":
    main()
