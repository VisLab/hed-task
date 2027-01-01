"""The task game model as one file, and the check that keeps the file true.

data/task_model.json says what the model of a task consists of: the levels (task, form, phase),
the parts of each level, the keys of a task file that are not parts, and the basic words. It is
provisional (2026-12-31). The file holds no task and no vocabulary value.

The check compares the file with the task files that src/phase_form.py computes, which are what
the task pages show: every key of a task file is named in the model file as a part or as not a
part, and every key the model file names is in a task file. A part that a task file gains, loses
or renames therefore fails the check until the model file says so.

Usage:
    python src/task_model.py     # check, and print where the parts are written
"""

import json
import sys
from pathlib import Path

import phase_form

# The places of a task file a key can be in, and the level of the model each place belongs to.
# A part of the task may be written inside the base form, and a part of a phase may be written
# once on the form, which is why a form is listed under three levels. The first two places of a
# form and of a phase are the pair that is to have the same parts.
PLACES_OF_LEVEL = {
    "task": ("task", "base_form"),
    "form": ("base_form", "variation"),
    "phase": ("base_form_phase", "variation_phase", "base_form", "variation"),
}


def load(data_dir: Path) -> dict:
    """Read data/task_model.json.

    Parameters:
        data_dir: The data/ directory.

    Returns:
        The model file as a dict.
    """
    return json.loads((data_dir / "task_model.json").read_text(encoding="utf-8"))


def written(task_files: list[dict]) -> dict[tuple[str, str], int]:
    """Count the keys of the task files by the place they are in.

    Parameters:
        task_files: The task files of src/phase_form.py.

    Returns:
        A dict from (place, key) to the number of tasks, forms or phases that have the key.
    """
    counts: dict[tuple[str, str], int] = {}

    def note(place: str, record: dict) -> None:
        for key in record:
            counts[(place, key)] = counts.get((place, key), 0) + 1

    for task_file in task_files:
        note("task", task_file)
        note("base_form", task_file["base_form"])
        for phase in task_file["base_form"]["phases"]:
            note("base_form_phase", phase)
        for variation in task_file["variations"]:
            note("variation", variation)
            for phase in variation["phases"]:
                note("variation_phase", phase)
    return counts


def _keys_inside(task_files: list[dict], place: str, key: str) -> set[str]:
    """The keys inside one part, over every task file; the part is a dict or a list of dicts."""
    found: set[str] = set()
    for task_file in task_files:
        forms = [task_file["base_form"]] if place.startswith("base_form") else task_file["variations"]
        for form in forms:
            for record in form["phases"] if place.endswith("_phase") else [form]:
                value = record.get(key)
                for item in value if isinstance(value, list) else [value]:
                    if isinstance(item, dict):
                        found.update(item)
    return found


def _stored(tasks: list[dict], path: str) -> bool:
    """Whether a key of the stored record, written `task.KEY` or `variation.KEY`, is in any record."""
    where, *keys = path.split(".")
    records = tasks if where == "task" else [variation for task in tasks for variation in task["variants"]]
    for record in records:
        value = record
        for key in keys:
            value = value.get(key) if isinstance(value, dict) else None
        if value is not None:
            return True
    return False


def problems(model: dict, task_files: list[dict], tasks: list[dict]) -> list[str]:
    """Compare the model file with the task files and the stored records.

    Parameters:
        model: The loaded data/task_model.json.
        task_files: The task files of src/phase_form.py.
        tasks: The records of data/task_details.json.

    Returns:
        One message for each disagreement; an empty list when the file is true.
    """
    found: list[str] = []
    named: dict[tuple[str, str], str] = {}
    seen: set[tuple[str, str]] = set()
    for part in model["parts"]:
        label = f"the part {part['part']} of the {part['level']}"
        if (part["level"], part["part"]) in seen:
            found.append(f"{label} is stated twice")
        seen.add((part["level"], part["part"]))
        for place, key in part["written_today"].items():
            if place not in PLACES_OF_LEVEL[part["level"]]:
                found.append(f"{label} cannot be written in {place}")
            if (place, key) in named:
                found.append(f"the key {key} in {place} is named by {named[(place, key)]} and by {label}")
            named[(place, key)] = label
            if part.get("has"):
                inside = _keys_inside(task_files, place, key)
                if inside - set(part["has"]):
                    found.append(
                        f"{label} has {sorted(inside - set(part['has']))} in {place}, which the model file does not name"
                    )
        for path in part.get("stored_as", []):
            if not _stored(tasks, path):
                found.append(f"{label} names the stored key {path}, which no stored record has")
    for entry in model["not_parts"]:
        place, key = entry["place"], entry["key"]
        if (place, key) in named:
            found.append(f"the key {key} in {place} is named as a part and as not a part")
        named[(place, key)] = f"the key {key}, which is not a part"

    counts = written(task_files)
    for place, key in sorted(set(counts) - set(named)):
        found.append(
            f"the task files have the key {key} in {place} ({counts[(place, key)]}), which the model file does not name"
        )
    for place, key in sorted(set(named) - set(counts)):
        found.append(f"the model file names {named[(place, key)]} in {place} as {key}, which no task file has")
    return found


def not_yet_the_same(model: dict) -> list[str]:
    """The parts of a form or a phase that the base form and a variation do not both write today.

    The base form and a variation have the same parts (provisional, 2026-12-31); this lists where
    the task files are not there yet, or where the two write a part under different keys.

    Parameters:
        model: The loaded data/task_model.json.

    Returns:
        One line for each such part.
    """
    lines = []
    for part in model["parts"]:
        if part["level"] == "task":
            continue
        places = PLACES_OF_LEVEL[part["level"]][:2]
        keys = [part["written_today"].get(place) for place in places]
        if keys == [None, None]:
            lines.append(f"{part['level']}: {part['part']} is written in no phase, once in {', '.join(part['written_today'])}")
        elif None in keys:
            lines.append(f"{part['level']}: {part['part']} is written only in {places[keys.index(None) ^ 1]}")
        elif keys[0] != keys[1]:
            lines.append(f"{part['level']}: {part['part']} is `{keys[0]}` in {places[0]} and `{keys[1]}` in {places[1]}")
    return lines


def main() -> None:
    """Check the model file and print where the parts are written."""
    data_dir = Path(__file__).resolve().parent.parent / "data"
    model = load(data_dir)
    tasks = json.loads((data_dir / "task_details.json").read_text(encoding="utf-8"))
    task_files = phase_form.task_files(phase_form.load(data_dir), tasks)
    found = problems(model, task_files, tasks)
    counts = written(task_files)
    for level in PLACES_OF_LEVEL:
        print(f"Parts of the {level}:")
        for part in model["parts"]:
            if part["level"] == level:
                where = ", ".join(f"{place} {counts.get((place, key), 0)}" for place, key in part["written_today"].items())
                print(f"  {part['part']:<26}{part['source']:<12}{where}")
    print("Not parts:", ", ".join(f"{e['key']} {counts.get((e['place'], e['key']), 0)}" for e in model["not_parts"]))
    unlike = not_yet_the_same(model)
    print(f"Parts the base form and a variation do not both write, or write under two keys: {len(unlike)}")
    for line in unlike:
        print(f"  {line}")
    print(f"{len(model['parts'])} parts, {len(model['not_parts'])} keys that are not parts, {len(found)} problems")
    if found:
        sys.exit("data/task_model.json does not agree with the task files:\n  " + "\n  ".join(found))


if __name__ == "__main__":
    main()
