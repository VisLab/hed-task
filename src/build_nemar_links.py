"""Link the task labels of the NEMAR datasets to the task entries of the paper models.

Usage: python src/build_nemar_links.py [--check]

Reads every file in ``data/paper_models/`` and rewrites
``data/mappings/nemar_task_to_hed.tsv``. The table has one row per NEMAR dataset and
BIDS task label. For a dataset that a paper model names under ``paper.datasets``, each
row is one of:

- ``own_paper``: a task entry of the model lists the dataset and the label under
  ``dataset_tasks``. The row carries that entry, its game type and its catalog task.
- ``not_modeled``: the model lists the label under ``tasks_not_modeled`` of the dataset.
- ``unmatched``: the model says nothing about the label yet.

A fourth basis is generated from ``data/mappings/nemar_same_battery.tsv``, a hand-kept list
of labels of datasets that ran the tasks of a modeled dataset:

- ``same_battery``: the row carries the task entry of the label it is listed as the same
  as, which must be an ``own_paper`` label.

Other rows are left alone, except that a row which carries one of these four bases and
is no longer claimed is reset to ``none``. A table still in
the columns written by ``match_nemar_tasks.py`` is first reshaped.

With ``--check`` nothing is written; the differences are printed and the exit status is
1 when there are any. Run from the repository root.
"""

from __future__ import annotations

import argparse
import copy
import csv
import json
import sys
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
TABLE = DATA_DIR / "mappings" / "nemar_task_to_hed.tsv"
BATTERIES = DATA_DIR / "mappings" / "nemar_same_battery.tsv"
MODELS = DATA_DIR / "paper_models"
COLUMNS = [
    "dataset_id", "openneuro_id", "task_label", "game_type", "paper_model", "paper_task",
    "hedtsk_id", "hed_variant_id", "basis", "checked", "notes",
]  # fmt: skip
GENERATED = ("own_paper", "not_modeled", "unmatched", "same_battery")  # written by this script, never by hand
BASES = (*GENERATED, "same_kind", "first_pass", "name_match", "none")
SEVERAL = "; "  # joins the values when two entries or two models cover one row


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


def nemar_ids(model: dict) -> list[str]:
    """Return the NEMAR dataset numbers a paper model names.

    Parameters:
        model: The content of a paper model file.
    """
    return [d["id"] for d in model["paper"]["datasets"] if d["repository"] == "NEMAR" and d["id"]]


def _joined(values) -> str:
    return SEVERAL.join(dict.fromkeys(v for v in values if v))


def _aligned(values) -> str:
    """Join one value per task entry in the order of the entries, with ``-`` for an empty one; one value when all agree."""
    values = list(values)
    return values[0] if len(set(values)) == 1 else SEVERAL.join(v or "-" for v in values)


def model_claims(stem: str, model: dict) -> dict[str, dict[str, dict]]:
    """Return what one paper model says about the task labels of its NEMAR datasets.

    Parameters:
        stem: The file stem of the model.
        model: The content of the model file.

    Returns:
        dataset_id -> task_label -> the generated cells of the row (``basis``,
        ``paper_model``, ``paper_task``, ``game_type``, ``hedtsk_id``,
        ``hed_variant_id``, ``notes``). The key ``None`` under a dataset holds the cells
        of a label the model does not mention (``unmatched``).
    """
    out: dict[str, dict] = {}
    blank = {"paper_model": stem, "paper_task": "", "game_type": "", "hedtsk_id": "", "hed_variant_id": "", "notes": ""}
    for dataset in model["paper"]["datasets"]:
        if dataset["repository"] != "NEMAR" or not dataset["id"]:
            continue
        labels = out.setdefault(dataset["id"], {None: {**blank, "basis": "unmatched"}})
        for item in dataset.get("tasks_not_modeled", []):
            labels[item["task_label"]] = {**blank, "basis": "not_modeled", "notes": item["why"]}
    covered: dict[tuple[str, str], list[tuple[dict, str]]] = {}
    for entry in model["tasks"]:
        for link in entry.get("dataset_tasks", []):
            covered.setdefault((link["dataset_id"], link["author_task_name"]), []).append((entry, link["note"]))
    for (dataset_id, label), found in covered.items():
        if dataset_id not in out:
            continue
        out[dataset_id][label] = {
            "basis": "own_paper",
            "paper_model": stem,
            "paper_task": _joined(entry["task_label"] for entry, _ in found),
            "game_type": _aligned(entry["game_type"]["value"] for entry, _ in found),
            "hedtsk_id": _aligned(entry["catalog_match"]["hedtsk_id"] for entry, _ in found),
            "hed_variant_id": _aligned(entry["catalog_match"]["hedvar_id"] for entry, _ in found),
            "notes": _joined(note for _, note in found),
        }
    return out


def all_claims(models_dir: Path) -> dict[str, dict[str, dict]]:
    """Return ``model_claims`` of every paper model, merged by dataset.

    Parameters:
        models_dir: The folder of paper model files.

    Returns:
        dataset_id -> task_label -> cells. When two models name one dataset, their
        cells for a label are joined, and a model that covers the label wins over one
        that does not.
    """
    rank = {"own_paper": 0, "not_modeled": 1, "unmatched": 2}
    merged: dict[str, dict[str, dict]] = {}
    for path in sorted(models_dir.glob("*.json")):
        if path.name == "template.json":
            continue
        for dataset_id, labels in model_claims(path.stem, json.loads(path.read_text(encoding="utf-8"))).items():
            have = merged.setdefault(dataset_id, {})
            for label, cells in labels.items():
                old = have.get(label)
                if old is None or rank[cells["basis"]] < rank[old["basis"]]:
                    have[label] = dict(cells)
                elif rank[cells["basis"]] == rank[old["basis"]]:
                    for key in cells:
                        if key != "basis":
                            old[key] = _joined([*old[key].split(SEVERAL), *cells[key].split(SEVERAL)])
    return merged


def read_batteries(path: Path) -> list[dict]:
    """Read the list of same-battery labels; an absent file is an empty list.

    Parameters:
        path: A tab-separated file with the columns ``dataset_id``, ``task_label``,
            ``like_dataset_id``, ``like_task_label`` and ``note``.
    """
    if not path.exists():
        return []
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t"))


def add_batteries(claims: dict[str, dict[str, dict]], batteries: list[dict]) -> list[str]:
    """Add the same-battery labels to the claims, in place.

    Parameters:
        claims: The result of ``all_claims``.
        batteries: The result of ``read_batteries``.

    Returns:
        One line per listed label that cannot be linked: its dataset is named by a
        paper model itself, or the label it is the same as is not an ``own_paper`` label.
    """
    own = {d: dict(labels) for d, labels in claims.items()}
    lines = []
    for item in batteries:
        where = f"{BATTERIES.name}: {item['dataset_id']} {item['task_label']}"
        source = own.get(item["like_dataset_id"], {}).get(item["like_task_label"])
        if item["dataset_id"] in own:
            lines.append(f"{where}: the dataset is named by a paper model")
        elif source is None or source["basis"] != "own_paper":
            lines.append(f"{where}: {item['like_dataset_id']} {item['like_task_label']} is not a modeled label")
        else:
            claims.setdefault(item["dataset_id"], {})[item["task_label"]] = {
                **source,
                "basis": "same_battery",
                "notes": item["note"],
            }
    return lines


def current_claims() -> tuple[dict[str, dict[str, dict]], list[str]]:
    """Return the claims of the paper models with the same-battery labels added, and the lines of ``add_batteries``."""
    claims = all_claims(MODELS)
    return claims, add_batteries(claims, read_batteries(BATTERIES))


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
