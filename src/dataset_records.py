"""Read data/datasets.json and give the generators the rows they use.

``data/datasets.json`` (schema ``data/schemas/datasets.schema.json``) holds one entry per
dataset: its ids in every repository, the task names its authors used and the tasks the
participants do. The generators were written for one row per dataset and task name, the
shape of the old table of NEMAR task labels; :func:`rows` yields rows in
that shape so they need not change.

Two kinds of row:

- A dataset that a paper model names under ``paper.datasets`` (by its NEMAR id) has no tasks
  of its own in the file. Its rows are derived from the model: ``own_paper`` for a name that
  a task entry lists under ``dataset_tasks``, ``not_modeled`` for a name the model lists under
  ``tasks_not_modeled``, ``unmatched`` for any other name. They are never stored in the file.
- Any other dataset gives one row per task and name, with the basis ``first_pass``,
  ``same_kind`` or ``none``. A task that lists no names is under every name of the dataset.
  A combined game is written after the main game, joined with "; ".

Only datasets with a NEMAR id give rows: the generators key their rows by it.
"""

from __future__ import annotations

import json
from pathlib import Path

DATA_DIR = Path(__file__).parent.parent / "data"
DATASETS_FILE = DATA_DIR / "datasets.json"
MODELS = DATA_DIR / "paper_models"
COLUMNS = (
    "dataset_id",
    "openneuro_id",
    "task_label",
    "game_type",
    "paper_model",
    "paper_task",
    "hedtsk_id",
    "hed_variant_id",
    "basis",
    "checked",
    "notes",
)
SEVERAL = "; "  # joins the values when two entries or two models cover one row
_PAPER_BASES = ("own_paper", "not_modeled", "unmatched")


# ---------------------------------------------------------------- the file


def load(path: Path = DATASETS_FILE) -> dict:
    """Return the contents of the datasets file, or an empty file when it is absent.

    Parameters:
        path: The datasets file.
    """
    if not path.exists():
        return {"description": "", "sources": {}, "datasets": []}
    return json.loads(path.read_text(encoding="utf-8"))


def id_index(data: dict) -> dict[tuple[str, str], dict]:
    """Return every (repository, id) of the file with the entry it belongs to.

    Parameters:
        data: The contents of the datasets file.
    """
    return {(item["repository"], item["id"]): entry for entry in data["datasets"] for item in entry["ids"]}


def find_entry(data: dict, dataset_id: str, repository: str | None = None) -> dict | None:
    """Return the entry that has `dataset_id` among its ids (or is named by it), or None.

    Any id of an entry finds it, whatever the repository, unless `repository` narrows the
    search; the entry's own ``dataset_id`` (``hedds_...``) finds it too.

    Parameters:
        data: The contents of the datasets file.
        dataset_id: An id of the dataset in any repository, or its ``hedds_`` id.
        repository: Look only among the ids of this repository.
    """
    for entry in data["datasets"]:
        if repository is None and entry["dataset_id"] == dataset_id:
            return entry
        for item in entry["ids"]:
            if item["id"] == dataset_id and repository in (None, item["repository"]):
                return entry
    return None


def repository_id(entry: dict, repository: str) -> str:
    """Return the id an entry has in a repository, or "" when it has none.

    Parameters:
        entry: An entry of the datasets file.
        repository: The repository, such as ``NEMAR``.
    """
    return next((item["id"] for item in entry["ids"] if item["repository"] == repository), "")


def label_names(entry: dict) -> list[str]:
    """Return the task names of an entry; ``[""]`` when the dataset has none.

    Parameters:
        entry: An entry of the datasets file.
    """
    return [n["name"] for n in entry["author_task_names"]] or [""]


def titles(data: dict) -> dict[str, dict[str, str]]:
    """Return the title and DOI of each NEMAR copy: ``nemar id -> {"title", "dataset_doi"}``.

    Parameters:
        data: The contents of the datasets file.
    """
    out = {}
    for entry in data["datasets"]:
        for item in entry["ids"]:
            if item["repository"] == "NEMAR":
                out[item["id"]] = {"title": item["name"] or "", "dataset_doi": item["doi"] or ""}
    return out


# ---------------------------------------------------------------- the paper models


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
    """Return what one paper model says about the task names of its NEMAR datasets.

    Parameters:
        stem: The file stem of the model.
        model: The content of the model file.

    Returns:
        dataset_id -> task name -> the cells of the row (``basis``, ``paper_model``,
        ``paper_task``, ``game_type``, ``hedtsk_id``, ``hed_variant_id``, ``notes``). The key
        ``None`` under a dataset holds the cells of a name the model does not mention
        (``unmatched``).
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


def all_claims(models_dir: Path = MODELS) -> dict[str, dict[str, dict]]:
    """Return ``model_claims`` of every paper model, merged by dataset.

    Parameters:
        models_dir: The folder of paper model files.

    Returns:
        dataset_id -> task name -> cells. When two models name one dataset, their
        cells for a name are joined, and a model that covers the name wins over one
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


# ---------------------------------------------------------------- rows


def history_sentence(item: dict) -> str:
    """Return the note sentence for one history item of a task.

    Parameters:
        item: A history item: ``date``, ``was`` (the old cell) and ``why``.
    """
    prefix = "swept for the game types added on "
    if item["why"].startswith(prefix) and "; the note then read: " in item["why"]:
        added, then = item["why"][len(prefix) :].split("; the note then read: ", 1)
        return f"Swept {item['date']} for the game types added on {added}: was {item['was']}; {then}"
    return f"Recoded {item['date']}: was {item['was']}; {item['why']}"


def task_note(task: dict) -> str:
    """Return the note of a task as the old table wrote it.

    The pieces are put back in order: the confidence prefix and the sentence of ``does``, the
    remarks, then one sentence for each history item. A task with no ``does`` gives its
    ``notes`` as they are.

    Parameters:
        task: A task of an entry of the datasets file.
    """
    if not task["does"]:
        return task["notes"]
    pieces = [f"First pass, {task['confidence']} confidence: {task['does']}"]
    if task["notes"]:
        pieces.append(task["notes"])
    pieces.extend(history_sentence(h) for h in task["history"])
    return " ".join(pieces)


def task_game_cell(task: dict) -> str:
    """Return the ``game_type`` cell of a task: the main game, then the combined games after "; ".

    Parameters:
        task: A task of an entry of the datasets file.
    """
    games = [task["game_type"]] if task["game_type"] else []
    games += [c["game_type"] for c in task.get("combined_with", [])]
    return SEVERAL.join(games)


def entry_rows(entry: dict, claims: dict[str, dict[str, dict]]) -> list[dict]:
    """Return the rows of one entry, or [] when it has no NEMAR id.

    Parameters:
        entry: An entry of the datasets file.
        claims: The result of :func:`all_claims`.
    """
    nemar = repository_id(entry, "NEMAR")
    if not nemar:
        return []
    base = dict.fromkeys(COLUMNS, "")
    base.update(dataset_id=nemar, openneuro_id=repository_id(entry, "OpenNeuro"), checked="no")
    names = label_names(entry)
    out = []
    if nemar in claims:
        labels = claims[nemar]
        for name in names:
            out.append({**base, "task_label": name, **labels.get(name, labels[None])})
        return out
    for task in entry["tasks"]:
        same = task.get("same_kind_as") or {}
        row = {
            **base,
            "game_type": task_game_cell(task),
            "paper_model": same.get("paper_model") or "",
            "hedtsk_id": same.get("hedtsk_id") or "",
            "basis": task["basis"],
            "checked": "yes" if task["checked"] else "no",
            "notes": task_note(task),
        }
        out.extend({**row, "task_label": name} for name in task.get("author_task_names", names))
    return out


def rows(data: dict, claims: dict[str, dict[str, dict]]) -> list[dict]:
    """Return one row per dataset, task and task name, sorted by NEMAR id and name.

    The rows have the columns of the old table of NEMAR task labels (``COLUMNS``).
    Rows with the same id and name keep the order of the entry's tasks.

    Parameters:
        data: The contents of the datasets file.
        claims: The result of :func:`all_claims`.
    """
    out = [row for entry in data["datasets"] for row in entry_rows(entry, claims)]
    return sorted(out, key=lambda r: (r["dataset_id"], r["task_label"]))


# ---------------------------------------------------------------- checks


def covered_with_hand_tasks(data: dict, claims: dict[str, dict[str, dict]]) -> list[str]:
    """Return one line for each dataset a paper model names that also has tasks in the file.

    The rows of such a dataset come from the model; its hand tasks are never read. Kay's
    answer that they leave the file (and are kept in the model as ``first_pass``) is
    provisional, so callers report these lines as notes, not as errors.

    Parameters:
        data: The contents of the datasets file.
        claims: The result of :func:`all_claims`.
    """
    return [
        f"{entry['dataset_id']}: {repository_id(entry, 'NEMAR')} is named by a paper model "
        f"({claims[repository_id(entry, 'NEMAR')][None]['paper_model']}) and also has {len(entry['tasks'])} tasks here"
        for entry in data["datasets"]
        if entry["tasks"] and repository_id(entry, "NEMAR") in claims
    ]


def problems(
    data: dict,
    game_defs: dict,
    *,
    catalog_ids: set[str] | None = None,
    model_stems: set[str] | None = None,
    claims: dict[str, dict[str, dict]] | None = None,
) -> list[str]:
    """Check what the schema cannot: vocabulary, names, pointers and unique ids.

    Parameters:
        data: The contents of a datasets file.
        game_defs: The contents of data/task_game_defs.json.
        catalog_ids: The ``hedtsk_id`` of every catalog task; ``same_kind_as`` ids are checked
            against it when given.
        model_stems: The file stems of the paper models; ``same_kind_as`` models are checked
            against it when given.
        claims: The result of :func:`all_claims`; when given, a dataset a model names that is
            not in the file is reported, and so is a task name a model links or lists as not
            modeled that the entry's ``author_task_names`` lacks (it would give no row).

    Returns:
        One message per problem; empty when there is none.
    """
    game_types = {g["game_type"] for g in game_defs["game_types"]}
    hows = {c["how"] for c in game_defs["combinations"]}
    found = []
    seen_ids: set[str] = set()
    seen_repository_ids: dict[tuple[str, str], str] = {}
    for entry in data["datasets"]:
        did = entry["dataset_id"]
        if did in seen_ids:
            found.append(f"{did}: dataset_id is used by more than one entry")
        seen_ids.add(did)
        for item in entry["ids"]:
            key = (item["repository"], item["id"])
            if key in seen_repository_ids and seen_repository_ids[key] != did:
                found.append(f"{did}: id {key[0]} {key[1]} also belongs to {seen_repository_ids[key]}")
            elif key in seen_repository_ids:
                found.append(f"{did}: id {key[0]} {key[1]} is listed twice")
            seen_repository_ids[key] = did
        names = {n["name"] for n in entry["author_task_names"]}
        for i, task in enumerate(entry["tasks"]):
            where = f"{did} task {i + 1}"
            if task["game_type"] is not None and task["game_type"] not in game_types:
                found.append(f"{where}: game type {task['game_type']} is not in the vocabulary")
            for combined in task.get("combined_with", []):
                if combined["game_type"] not in game_types:
                    found.append(f"{where}: combined game type {combined['game_type']} is not in the vocabulary")
                if combined["how"] not in hows:
                    found.append(f"{where}: how {combined['how']} is not a combination of the vocabulary")
            for name in task.get("author_task_names", []):
                if name not in names:
                    found.append(f"{where}: task name {name} is not in the entry's author_task_names")
            if task["read_from"] not in data["sources"]:
                found.append(f"{where}: read_from {task['read_from']} is not in sources")
            same = task.get("same_kind_as") or {}
            if catalog_ids is not None and same.get("hedtsk_id") and same["hedtsk_id"] not in catalog_ids:
                found.append(f"{where}: same_kind_as names the catalog task {same['hedtsk_id']}, which does not exist")
            if model_stems is not None and same.get("paper_model") and same["paper_model"] not in model_stems:
                found.append(f"{where}: same_kind_as names the paper model {same['paper_model']}, which does not exist")
    if claims is not None:
        for entry in data["datasets"]:
            labels = claims.get(repository_id(entry, "NEMAR"))
            if labels is None:
                continue
            names = set(label_names(entry))  # [""] when the dataset has no names, as in its row
            found += [
                f"{entry['dataset_id']}: the paper model {labels[label]['paper_model']} names the task name {label}, "
                "which is not in the entry's author_task_names, so its row would be left off the pages"
                for label in sorted(k for k in labels if k is not None and k not in names)
            ]
        have = {repository_id(entry, "NEMAR") for entry in data["datasets"]}
        found += [
            f"{nemar}: a paper model names the dataset ({labels[None]['paper_model']}) but {DATASETS_FILE.name} does not have it"
            for nemar, labels in sorted(claims.items())
            if nemar not in have
        ]
    return found


def ascii_problems(data: dict) -> list[str]:
    """Return a line for each non-ASCII character outside the ``name`` of an id.

    A dataset's name (its title in a repository) may hold letters outside ASCII, as published
    titles of references do; any other non-ASCII character, and any symbol in a name, is a
    problem.

    Parameters:
        data: The contents of the datasets file.
    """
    out = []
    for entry in data["datasets"]:
        copy = json.loads(json.dumps(entry))
        for item in copy["ids"]:
            bad = sorted({c for c in item["name"] or "" if ord(c) > 127 and not c.isalpha()})
            if bad:
                out.append(
                    f"{DATASETS_FILE.name}: {entry['dataset_id']}: the name of {item['id']} has non-ASCII symbols {bad}"
                )
            item["name"] = None
        bad = sorted({c for c in json.dumps(copy, ensure_ascii=False) if ord(c) > 127})
        if bad:
            out.append(f"{DATASETS_FILE.name}: {entry['dataset_id']}: non-ASCII {', '.join(f'U+{ord(c):04X}' for c in bad)}")
    return out
