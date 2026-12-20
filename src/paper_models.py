"""Start and check the task models of papers kept in data/paper_models/.

A paper is modeled by filling in one JSON file: the paper, who coded it, the sessions a
participant goes through (the tasks in order, with what comes between them), and one
entry for each task the paper runs. An entry describes the task as a game in the terms of
data/task_game_defs.json and data/task_facet_defs.json, with every answer written out,
its basis (`stated` by a source, `inferred` from the sources, or `assumed`), how well the
vocabulary fits it (`exact`, `nearest`, `none`) and the passages it rests on, each naming
one of the file's `sources`. It also says how the game relates to a task of the catalog. docs/source/modeling_process.md describes the
steps; data/paper_models/README.md says how to fill the file in.

Three commands:

    python src/paper_models.py new [GAME_TYPE] [--from HEDTSK_ID] [--out FILE]
    python src/paper_models.py check PATH [PATH ...] [--texts FOLDER]
    python src/paper_models.py games [PATH ...] [--out FILE]

`new` prints a blank file with one task entry. With GAME_TYPE the entry lists every rule
question of that game type, answered with its default. With `--from` the answers are
those of the base form of that catalog task (GAME_TYPE may then be left out). Every
answer written by `new` has the basis `assumed`: nobody has checked it against the paper
yet. A list of objects starts with one blank row that shows its keys; `check` skips a row
left blank. Without either argument the result is data/paper_models/template.json.

`check` validates each file (a directory means its *.json files, template.json
excepted) against data/schemas/paper_task_model.schema.json and against the vocabulary,
and reports how each task differs from the form of the catalog task or variant it
names. With `--texts FOLDER` it also looks up every quotation whose source is the paper
or its supplement in FOLDER/<file stem>.md or FOLDER/<file stem>_supplement.md, the text
extracted from the PDF, and notes the ones it does not find. Exit status is 1 if any
file has a problem, otherwise 0.

`games` prints, as TSV, the game of every catalog base form, variant and version and of
every paper task entry (PATH defaults to data/paper_models/): its game key - the game
type, its non-default rule answers, its phases and its combined games, the id a game is
known by at every level - and how it compares with its catalog task and which other
catalog tasks play the same game.

Usage is from the repository root, with the venv active.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path

_HERE = Path(__file__).parent
if str(_HERE) not in sys.path:
    sys.path.insert(0, str(_HERE))

import dataset_records  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = _HERE.parent / "data"
TEMPLATE_VERSION = "0.7"
BASES = ("stated", "inferred", "assumed")
FITS = ("exact", "nearest", "none")
# Source kinds whose quotations `check --texts` looks up, with the suffix of the text file.
TEXT_SUFFIX = {"paper": "", "supplement": "_supplement"}
STATEMENT_LISTS = ("procedure", "manipulations", "measurements")
RELATIONS = ("base_form", "variant", "new_variant", "new_task", "unclear")
# Relations that name a catalog task and are compared with it.
COMPARED_RELATIONS = ("base_form", "variant", "new_variant")
# The parts of a difference line (from `_differences`) that are the participant's job.
# Motivator and facet differences are listed but are not part of the job.
JOB_PARTS = ("game_type", "rule ", "phases", "combined_with")
# The parts that decide the relation: the job and - provisional since 2026-12-16 - the group
# a form is designed for, since the catalog keeps such a form as a variation of its own.
RELATION_PARTS = (*JOB_PARTS, "facet designed_for")
# Facets compared also when the catalog form states no value: none means an ordinary form.
ALWAYS_COMPARED_FACETS = frozenset({"designed_for"})
PROCESS_SOURCES = ("authors", "catalog", "coder")
# Motivator questions whose answer is a single value; the others take a list.
SINGLE_MOTIVATORS = ("sign", "earned_by")
# `population` says who was tested: a fact about a study, carried by the task models of
# papers and by no catalog record. (`designed_for`, the group a form of a task is designed
# for, is a facet of catalog records and of the task models of papers alike.)
PAPER_ONLY_FACETS = frozenset({"population"})
# Facets left out of the comparison with the catalog.
NOT_COMPARED_FACETS = PAPER_ONLY_FACETS
# A rule answer left empty (no vocabulary value fits) in a game; it matches any value.
UNKNOWN = "?"


class Vocabulary:
    """The game vocabulary and the catalog, loaded once.

    Parameters:
        data_dir: The data/ directory.
    """

    def __init__(self, data_dir: Path) -> None:
        games = load_json(data_dir / "task_game_defs.json")
        self.game_types = {g["game_type"]: g for g in games["game_types"]}
        self.rules = {
            g["game_type"]: {r["rule"]: (r["default"], {v["value"] for v in r["values"]}) for r in g["rules"]}
            for g in games["game_types"]
        }
        self.motivators = {m["key"]: {v["value"] for v in m["values"]} for m in games["motivators"]}
        self.phases = {p["phase"] for p in games["phases"]}
        self.settings = {s["setting"] for s in games["settings"]}
        self.how = {c["how"] for c in games["combinations"]}
        facets = load_json(data_dir / "task_facet_defs.json")["facets"]
        self.facets = {f["facet"]: {v["value"] for v in f["values"]} for f in facets}
        self.tasks = {t["hedtsk_id"]: t for t in load_json(data_dir / "task_details.json")}
        self.processes = {p["process_id"] for p in load_json(data_dir / "process_details.json")["processes"]}
        self.games: dict[str, dict] | None = None  # filled by `catalog_games` on first use

    def catalog_form(self, hedtsk_id: str, hedvar_id: str = "") -> dict:
        """Return the full game model of a catalog task, or of one of its variants.

        A variant stores every answer of its own, and they are returned as stored; nothing
        is taken from the base form or from a default. A rule a variant leaves unanswered
        is returned empty, which `game_of` reads as UNKNOWN. A base form stores only the
        answers that define the task; the rules it does not state are filled with their
        defaults, so that the result can be compared with a paper's model answer by answer.

        Parameters:
            hedtsk_id: The catalog task.
            hedvar_id: One of its records, or "" for the base form. The task record holds
                only what defines the task, so the base form's game is the game of its
                original-form record (`hedvar_<task>__original_form`) when it has one.
        """
        task = self.tasks[hedtsk_id]
        if not hedvar_id:
            hedvar_id = "hedvar_" + hedtsk_id.removeprefix("hedtsk_") + "__original_form"
        variant = next((v for v in task.get("variants", []) if v["variant_id"] == hedvar_id), None)
        game_type = task["game_type"]
        if variant is None:
            record = task
            rules = {rule: default for rule, (default, _) in self.rules[game_type].items()}
            rules.update(task.get("rules") or {})
        else:
            record = variant
            stated = variant.get("rules") or {}
            rules = {rule: stated.get(rule, "") for rule in self.rules[game_type]}
            rules.update({rule: value for rule, value in stated.items() if rule not in rules})
        return {
            "game_type": game_type,
            "rules": rules,
            "motivators": dict(record.get("motivators") or {}),
            "phases": record.get("phases") or [],
            "task_facets": {f: v for f, v in (record.get("task_facets") or {}).items() if v},
            "settings": task.get("settings") or [],
            "material": task.get("material") or "",
            "combined_with": record.get("combined_with") or [],
        }


def _answer(value, basis: str = "") -> dict:
    """Return one answer of a paper model: a value, its basis, its fit and its evidence.

    An answer that `new` fills in is given the fit `exact`, to confirm or change.
    """
    return {"value": value, "basis": basis, "fit": "exact" if basis else "", "evidence": [], "reasoning": ""}


def _statement() -> dict:
    """Return a blank item of procedure, manipulations or measurements."""
    return {"text": "", "basis": "", "evidence": [], "reasoning": ""}


def new_model(vocab: Vocabulary, game_type: str = "", hedtsk_id: str = "") -> dict:
    """Return a blank paper model with one task entry.

    Parameters:
        vocab: The vocabulary and catalog.
        game_type: The game type of the entry, or "" for the generic template.
        hedtsk_id: A catalog task whose base form fills in the answers, or "".
    """
    form = vocab.catalog_form(hedtsk_id) if hedtsk_id else None
    if form:
        game_type = form["game_type"]
    basis = "assumed" if game_type else ""
    rules = form["rules"] if form else {r: d for r, (d, _) in vocab.rules.get(game_type, {}).items()}
    motivators = form["motivators"] if form else {}
    facets = form["task_facets"] if form else {}
    entry = {
        "task_label": "",
        "experiment": "",
        "dataset_tasks": [{"dataset_id": "", "author_task_name": "", "note": ""}],
        "summary": "",
        "game_type": _answer(game_type, basis),
        "rules": {rule: _answer(value, "assumed") for rule, value in rules.items()},
        "motivators": {
            key: _answer(
                motivators.get(key, "" if key in SINGLE_MOTIVATORS else []),
                "assumed" if key in motivators else "",
            )
            for key in vocab.motivators
        },
        "phases": _answer(list(form["phases"]) if form else [], "assumed" if form else ""),
        "task_facets": {f: _answer(list(facets.get(f, [])), "assumed" if f in facets else "") for f in vocab.facets},
        "settings": [
            {"setting": s, "value": "", "unit": "", "basis": "", "evidence": [], "reasoning": ""}
            for s in ((form["settings"] if form else []) or [""])
        ],
        "material": "",
        "combined_with": [dict(c) for c in (form["combined_with"] if form else [])]
        or [{"game_type": "", "task": "", "how": "", "note": ""}],
        "procedure": [_statement()],
        "manipulations": [_statement()],
        "measurements": [_statement()],
        "catalog_match": {"relation": "", "hedtsk_id": hedtsk_id, "hedvar_id": "", "note": ""},
        "processes": [{"process_id": "", "source": "", "evidence": [], "reasoning": ""}],
        "participants": {"n": None, "description": ""},
        "recording": [],
        "not_in_vocabulary": [{"part": "", "proposed": "", "description": "", "evidence": [], "reasoning": ""}],
        "game_model_limits": "",
        "notes": "",
    }
    return {
        "template_version": TEMPLATE_VERSION,
        "paper": {
            "citation": "",
            "doi": "",
            "pmid": "",
            "url": "",
            "datasets": [{"repository": "", "id": "", "url": "", "tasks_not_modeled": []}],
        },
        "coding": {"coded_by": "", "coded_on": "", "status": "draft"},
        "sources": [{"id": "paper", "kind": "paper", "description": "", "read": "", "read_on": ""}],
        "sessions": [
            {
                "label": "",
                "description": "",
                "order": "",
                "evidence": [],
                "reasoning": "",
                "parts": [{"what": "", "task_label": "", "catalog_task": "", "note": ""}],
            }
        ],
        "tasks": [entry],
    }


def _as_set(value) -> set[str]:
    """Return an answer's value as a set, whether it is one value, a list or empty."""
    if isinstance(value, list):
        return set(value)
    return {value} if value else set()


def _blank(row: dict) -> bool:
    """Say whether a row of a list is one left blank from the template."""
    return not any(v.strip() if isinstance(v, str) else v for v in row.values())


def _evidence(item: dict) -> list[dict]:
    """Return the evidence entries of an item, blank rows left out."""
    return [e for e in item["evidence"] if not _blank(e)]


def _check_evidence(label: str, item: dict, sources: dict[str, str], problems: list[str]) -> None:
    """Check that each evidence entry of an item names a listed source and a passage.

    Parameters:
        label: What to call the item in messages.
        item: Anything with an `evidence` list.
        sources: Source id -> kind, from the file's `sources`.
        problems: The list problems are added to.
    """
    for e in _evidence(item):
        if e["source"] not in sources:
            problems.append(f"{label}: evidence names the source {e['source']!r}, which is not listed under sources")
        if not (e["where"].strip() or e["quote"].strip()):
            problems.append(f"{label}: an evidence entry has neither `where` nor `quote`")


def _gap_named(entry: dict, key: str) -> bool:
    """Say whether a not_in_vocabulary row of an entry names a part of the model.

    Parameters:
        entry: One task entry of a paper model.
        key: The rule, facet or motivator question, or `game_type` or `phases`.
    """
    return any(
        key in re.findall(r"[a-z0-9_]+", row["part"]) and (row["proposed"].strip() or row["description"].strip())
        for row in entry["not_in_vocabulary"]
    )


def _check_answer(
    label: str,
    key: str,
    answer: dict,
    allowed: set[str],
    entry: dict,
    sources: dict[str, str],
    problems: list[str],
    notes: list[str],
) -> None:
    """Check one answer: its values, its basis, its fit and its evidence.

    Parameters:
        label: What to call the answer in messages.
        key: The part of the model it answers, as a not_in_vocabulary row would name it.
        answer: The answer.
        allowed: The vocabulary values the answer may take.
        entry: The task entry, for its not_in_vocabulary rows.
        sources: Source id -> kind, from the file's `sources`.
        problems: The list problems are added to.
        notes: The list notes are added to.
    """
    for v in sorted(_as_set(answer["value"]) - allowed):
        problems.append(f"{label}: {v!r} is not in the vocabulary")
    if _as_set(answer["value"]) and not answer["basis"]:
        problems.append(f"{label}: an answer is given without a basis")
    if answer["basis"] and not answer["fit"]:
        problems.append(f"{label}: an answer with a basis needs a fit (`exact`, `nearest` or `none`)")
    if answer["fit"] == "none" and _as_set(answer["value"]):
        problems.append(f"{label}: fit is `none` but a value is given; empty the value or use `nearest`")
    if answer["fit"] in ("nearest", "none") and not _gap_named(entry, key):
        problems.append(f"{label}: fit is {answer['fit']!r}; name the gap under not_in_vocabulary with {key!r} in its part")
    _check_evidence(label, answer, sources, problems)
    if answer["basis"] == "stated" and not _evidence(answer):
        notes.append(f"{label}: basis is `stated` but no evidence is given")


def _differences(entry: dict, form: dict) -> list[str]:
    """Return the parts on which a paper's task differs from a catalog form.

    Not compared: the facets in `NOT_COMPARED_FACETS`, a facet the catalog form leaves
    unset (it may be anything; not so for `ALWAYS_COMPARED_FACETS`), and a rule left empty
    with fit `none` (no value fits, and the gap is named under not_in_vocabulary). Each
    line starts with its part; the lines for which `decides_relation` is true decide the
    relation.

    Parameters:
        entry: One task entry of a paper model.
        form: The catalog form from `Vocabulary.catalog_form`.
    """
    out = []
    if entry["game_type"]["value"] != form["game_type"]:
        return [f"game_type: {entry['game_type']['value']!r}, catalog {form['game_type']!r}"]
    for rule, answer in entry["rules"].items():
        if not answer["value"] and answer["fit"] == "none":
            continue
        if rule in form["rules"] and answer["value"] != form["rules"][rule]:
            out.append(f"rule {rule}: {answer['value']!r}, catalog {form['rules'][rule]!r}")
    for key, answer in entry["motivators"].items():
        ours, theirs = _as_set(answer["value"]), _as_set(form["motivators"].get(key))
        if ours != theirs:
            out.append(f"motivator {key}: {sorted(ours)}, catalog {sorted(theirs)}")
    if entry["phases"]["value"] != list(form["phases"]):
        out.append(f"phases: {entry['phases']['value']}, catalog {list(form['phases'])}")
    for facet, answer in entry["task_facets"].items():
        if facet in NOT_COMPARED_FACETS:
            continue
        ours, theirs = _as_set(answer["value"]), _as_set(form["task_facets"].get(facet))
        if (theirs or facet in ALWAYS_COMPARED_FACETS) and ours != theirs:
            out.append(f"facet {facet}: {sorted(ours)}, catalog {sorted(theirs)}")
    ours = {(c.get("task") or c.get("game_type"), c.get("how")) for c in entry["combined_with"] if any(c.values())}
    theirs = {(c.get("task") or c.get("game_type"), c.get("how")) for c in form["combined_with"]}
    if ours != theirs:
        out.append(f"combined_with: {sorted(ours)}, catalog {sorted(theirs)}")
    return out


def is_job_difference(line: str) -> bool:
    """Return whether a line of `_differences` is a difference in the participant's job."""
    return line.startswith(JOB_PARTS)


def decides_relation(line: str) -> bool:
    """Return whether a line of `_differences` is one that decides the relation."""
    return line.startswith(RELATION_PARTS)


def _record(task: dict, record_id: str) -> dict | None:
    """Return the variant or version of a catalog task with this id, or None."""
    return next((v for v in task.get("variants", []) if v["variant_id"] == record_id), None)


def catalog_differences(vocab: Vocabulary, entry: dict) -> list[str] | None:
    """Return the differences of a task entry from the catalog form it names.

    Parameters:
        vocab: The vocabulary and the catalog.
        entry: One task entry of a paper model.

    Returns:
        The lines of `_differences`, or None when there is nothing to compare with:
        no catalog task is named, it is unknown, or the entry has no game type.
    """
    match = entry["catalog_match"]
    task = vocab.tasks.get(match["hedtsk_id"])
    if task is None or not entry["game_type"]["value"]:
        return None
    if match["hedvar_id"] and _record(task, match["hedvar_id"]) is None:
        return None
    return _differences(entry, vocab.catalog_form(match["hedtsk_id"], match["hedvar_id"]))


def game_of(vocab: Vocabulary, game_type: str, rules: dict, phases: list, combined_with: list) -> dict:
    """Return a task's game: game type, every rule answer, phases and combined games.

    The game is what a task is identified by at every level (catalog task, paper task,
    dataset task). Rules not given take their default; a rule given with an empty value is
    UNKNOWN, which matches any value. Motivators are not part of the game (decision of
    2026-12-11, "Motivators do not change the relation").

    Parameters:
        vocab: The vocabulary.
        game_type: A game type of data/task_game_defs.json.
        rules: Rule answers, as bare values.
        phases: Phase names, in order.
        combined_with: Combined games, each with `task` or `game_type` and `how`.
    """
    full = {rule: default for rule, (default, _) in vocab.rules.get(game_type, {}).items()}
    for rule, value in (rules or {}).items():
        full[rule] = value if value else UNKNOWN
    # a list, not a set: a game combined twice (a triple task) differs from one combined once
    combined = sorted(
        (c.get("task") or c.get("game_type"), c.get("how") or "")
        for c in combined_with or []
        if c.get("task") or c.get("game_type")
    )
    return {"game_type": game_type, "rules": full, "phases": list(phases or []), "combined_with": combined}


def game_key(vocab: Vocabulary, game: dict) -> str:
    """Return the readable key of a game, its id.

    The game type, then its non-default rule answers in alphabetical order in brackets,
    then its phases in braces, then each combined game with how it is combined:
    `respond_to_rule[response_demand=withhold_on_some]`,
    `experience_passively[instruction=none,report_after=none] + experience_passively(throughout)`.
    Equal games have equal keys.

    Parameters:
        vocab: The vocabulary.
        game: A game from `game_of`.
    """
    if not game["game_type"]:
        return ""
    defaults = {rule: default for rule, (default, _) in vocab.rules.get(game["game_type"], {}).items()}
    rules = [f"{rule}={value}" for rule, value in sorted(game["rules"].items()) if value != defaults.get(rule)]
    key = game["game_type"] + (f"[{','.join(rules)}]" if rules else "")
    if game["phases"]:
        key += "{" + ",".join(game["phases"]) + "}"
    for what, how in game["combined_with"]:
        key += f" + {what}" + (f"({how})" if how else "")
    return key


def game_differences(game: dict, other: dict) -> list[str]:
    """Return the parts on which one game differs from another; UNKNOWN matches anything.

    Parameters:
        game: A game from `game_of`.
        other: The game it is compared with.
    """
    if game["game_type"] != other["game_type"]:
        return [f"game_type: {game['game_type']!r}, other {other['game_type']!r}"]
    out = []
    for rule in sorted(set(game["rules"]) | set(other["rules"])):
        ours, theirs = game["rules"].get(rule, UNKNOWN), other["rules"].get(rule, UNKNOWN)
        if UNKNOWN not in (ours, theirs) and ours != theirs:
            out.append(f"rule {rule}: {ours!r}, other {theirs!r}")
    if game["phases"] != other["phases"]:
        out.append(f"phases: {game['phases']}, other {other['phases']}")
    if game["combined_with"] != other["combined_with"]:
        out.append(f"combined_with: {game['combined_with']}, other {other['combined_with']}")
    return out


def catalog_game(vocab: Vocabulary, hedtsk_id: str, hedvar_id: str = "") -> dict:
    """Return the game of a catalog task's base form, or of one of its records."""
    form = vocab.catalog_form(hedtsk_id, hedvar_id)
    return game_of(vocab, form["game_type"], form["rules"], form["phases"], form["combined_with"])


def catalog_games(vocab: Vocabulary) -> dict[str, dict]:
    """Return the game of every catalog base form and record, by id; computed once."""
    if vocab.games is None:
        vocab.games = {}
        for hedtsk_id, task in vocab.tasks.items():
            vocab.games[hedtsk_id] = catalog_game(vocab, hedtsk_id)
            for record in task.get("variants", []):
                vocab.games[record["variant_id"]] = catalog_game(vocab, hedtsk_id, record["variant_id"])
    return vocab.games


def entry_game(vocab: Vocabulary, entry: dict) -> dict | None:
    """Return the game of a paper model's task entry, or None when it has no game type."""
    if not entry["game_type"]["value"]:
        return None
    rules = {rule: answer["value"] for rule, answer in entry["rules"].items()}
    return game_of(vocab, entry["game_type"]["value"], rules, entry["phases"]["value"], entry["combined_with"])


def _task_of(record_id: str) -> str:
    """Return the catalog task id of a base form or record id (`hedvar_<task>__<slug>`)."""
    return record_id if record_id.startswith("hedtsk_") else "hedtsk_" + record_id[len("hedvar_") :].split("__")[0]


def _played_by(games: dict[str, dict], game: dict, own: str) -> list[str]:
    """Return the base forms and records of catalog tasks other than `own` that play this game.

    A record that plays its own base game is left out: its task's id stands for it.
    """
    out = []
    for record_id, other in games.items():
        task_id = _task_of(record_id)
        if task_id == own or game_differences(game, other):
            continue
        if record_id != task_id and not game_differences(other, games[task_id]):
            continue
        out.append(record_id)
    return out


def compare_game(vocab: Vocabulary, entry: dict) -> dict | None:
    """Return the computed game comparison of a paper task entry with the catalog.

    Returns:
        None when the entry has no game type; otherwise a dict with `key` (the game key),
        `same_as` (`base_form`, the ids of the named records of its catalog task that play
        the same game, or "" when neither), `differences` (from the base form, when
        `same_as` is "") and `played_by` (base forms and records of other catalog tasks
        that play the same game). A record that plays its own base game is not listed:
        its task's id stands for it.
    """
    game = entry_game(vocab, entry)
    if game is None:
        return None
    games = catalog_games(vocab)
    own = entry["catalog_match"]["hedtsk_id"]
    base, records = False, []
    for record_id, other in games.items():
        if _task_of(record_id) != own or game_differences(game, other):
            continue
        if record_id == own:
            base = True
        elif game_differences(other, games[own]):  # a record that plays its base game is its task
            records.append(record_id)
    same_as = "base_form" if base else records or ""
    differences = game_differences(game, games[own]) if own in games and not same_as else []
    played_by = _played_by(games, game, own)
    return {"key": game_key(vocab, game), "same_as": same_as, "differences": differences, "played_by": played_by}


def _proposed_game_type(entry: dict) -> str:
    """Return the game type an entry proposes under not_in_vocabulary, or "".

    An entry may leave `game_type` empty when no game type fits, provided it names the
    gap: a not_in_vocabulary row whose part is `game_type`, with a proposed name and a
    description.

    Parameters:
        entry: One task entry of a paper model.
    """
    for row in entry["not_in_vocabulary"]:
        if row["part"].strip() == "game_type" and row["proposed"].strip() and row["description"].strip():
            return row["proposed"].strip()
    return ""


def check_entry(vocab: Vocabulary, entry: dict, label: str, sources: dict[str, str]) -> tuple[list[str], list[str]]:
    """Check one task entry of a paper model.

    Parameters:
        vocab: The vocabulary and catalog.
        entry: The task entry.
        label: What to call the entry in messages.
        sources: Source id -> kind, from the file's `sources`.

    Returns:
        (problems, notes). A problem makes the file invalid; a note is for the coder.
    """
    problems: list[str] = []
    notes: list[str] = []
    game_type = entry["game_type"]["value"]
    if game_type and game_type not in vocab.game_types:
        return [f"{label}: game_type {game_type!r} is not in the vocabulary"], notes
    if not game_type:
        # No game type fits. That is an answer, but only when the gap is named.
        proposed = _proposed_game_type(entry)
        if not proposed:
            return [
                f"{label}: game_type is empty; give one, or name the gap under not_in_vocabulary "
                "(part `game_type`, with a proposed name and a description)"
            ], notes
        notes.append(f"{label}: no game type fits; proposed {proposed!r}")
        if entry["rules"]:
            problems.append(f"{label}: rules are answered but there is no game type to ask them")
        if entry["catalog_match"]["relation"] in COMPARED_RELATIONS:
            relation = entry["catalog_match"]["relation"]
            problems.append(f"{label}: relation {relation!r} needs a game type; use `new_task` or `unclear`")
    else:
        _check_answer(
            f"{label}: game_type", "game_type", entry["game_type"], set(vocab.game_types), entry, sources, problems, notes
        )
        rules = vocab.rules[game_type]
        for rule in sorted(set(rules) - set(entry["rules"])):
            problems.append(f"{label}: rule {rule} of {game_type} is not answered")
        for rule, answer in entry["rules"].items():
            if rule not in rules:
                problems.append(f"{label}: {rule!r} is not a rule of {game_type}")
                continue
            if not answer["value"] and answer["fit"] != "none":
                problems.append(
                    f"{label}: rule {rule} has no answer; give one, or set its fit to `none` and name the gap "
                    "under not_in_vocabulary"
                )
            _check_answer(f"{label}: rule {rule}", rule, answer, rules[rule][1], entry, sources, problems, notes)

    for key, answer in entry["motivators"].items():
        if key not in vocab.motivators:
            problems.append(f"{label}: {key!r} is not a motivator question")
            continue
        _check_answer(f"{label}: motivator {key}", key, answer, vocab.motivators[key], entry, sources, problems, notes)
    if not _as_set(entry["motivators"].get("incentive", {}).get("value")):
        problems.append(f"{label}: motivator incentive is not answered")

    _check_answer(f"{label}: phases", "phases", entry["phases"], vocab.phases, entry, sources, problems, notes)
    for facet, answer in entry["task_facets"].items():
        if facet not in vocab.facets:
            problems.append(f"{label}: {facet!r} is not a facet")
            continue
        _check_answer(f"{label}: facet {facet}", facet, answer, vocab.facets[facet], entry, sources, problems, notes)

    no_basis = 0
    for s in entry["settings"]:
        if s["setting"] and s["setting"] not in vocab.settings and not _gap_named(entry, s["setting"]):
            notes.append(f"{label}: setting {s['setting']!r} is not in the vocabulary; list it under not_in_vocabulary")
        _check_evidence(f"{label}: setting {s['setting']}", s, sources, problems)
        no_basis += bool(s["setting"] and not s["basis"])
    for name in STATEMENT_LISTS:
        for n, item in enumerate(entry[name], 1):
            _check_evidence(f"{label}: {name} {n}", item, sources, problems)
            no_basis += bool(item["text"].strip() and not item["basis"])
    if no_basis:
        notes.append(f"{label}: {no_basis} settings, steps, manipulations or measurements have no basis")
    for row in (*entry["processes"], *entry["not_in_vocabulary"]):
        _check_evidence(f"{label}: {row.get('process_id') or row.get('part') or 'row'}", row, sources, problems)
    for c in entry["combined_with"]:
        if not any(c.values()):
            continue  # a blank row left from the template
        if c["how"] not in vocab.how:
            problems.append(f"{label}: combined_with how {c['how']!r} is not in the vocabulary")
        if c.get("task") and c["task"] not in vocab.tasks:
            problems.append(f"{label}: combined_with task {c['task']!r} is not in the catalog")
        if c.get("game_type") and c["game_type"] not in vocab.game_types:
            problems.append(f"{label}: combined_with game_type {c['game_type']!r} is not in the vocabulary")
    for p in entry["processes"]:
        if p["process_id"] and p["process_id"] not in vocab.processes:
            problems.append(f"{label}: process {p['process_id']!r} is not in the catalog")

    answers = [entry["game_type"], entry["phases"], *entry["rules"].values()]
    answers += [*entry["motivators"].values(), *entry["task_facets"].values()]
    assumed = sum(1 for a in answers if a["basis"] == "assumed")
    if assumed:
        notes.append(f"{label}: {assumed} answers are still `assumed`")
    for fit, phrase in (("nearest", "use the nearest value"), ("none", "have no value that fits")):
        count = sum(1 for a in answers if a["fit"] == fit)
        if count:
            notes.append(f"{label}: {count} answers {phrase}")
    dataset_only = sum(
        1
        for a in answers
        if a["basis"] == "stated" and _evidence(a) and all(sources.get(e["source"]) == "dataset_file" for e in _evidence(a))
    )
    if dataset_only:
        notes.append(f"{label}: {dataset_only} answers are `stated` only by a dataset file, not by the paper")

    if entry["game_type"]["value"] and not entry["game_type"]["reasoning"].strip():
        notes.append(f"{label}: game_type has no reasoning; say why this game type fits")
    falls_short = any(a["fit"] in ("nearest", "none") for a in answers) or any(
        g["proposed"] for g in entry["not_in_vocabulary"]
    )
    if falls_short and not entry.get("game_model_limits", "").strip():
        notes.append(f"{label}: game_model_limits is empty although an answer does not fit or a value is proposed")

    match = entry["catalog_match"]
    if not match["relation"]:
        notes.append(f"{label}: catalog_match relation is not filled in")
    if match["hedtsk_id"]:
        task = vocab.tasks.get(match["hedtsk_id"])
        if task is None:
            problems.append(f"{label}: catalog task {match['hedtsk_id']!r} is not in the catalog")
        else:
            _check_match_ids(label, entry, task, vocab, game_type, problems, notes)
    elif match["relation"] in COMPARED_RELATIONS:
        problems.append(f"{label}: relation {match['relation']!r} needs a hedtsk_id")
    return problems, notes


def _check_match_ids(label, entry, task, vocab, game_type, problems, notes) -> None:
    """Check `hedvar_id` of a catalog match, and the relation against the job.

    `hedvar_id` must name a record of kind `variant`, not with relation `base_form` (with
    `new_variant`, `new_task` or `unclear` it is the variant compared with); relation
    `variant` needs one. A record of kind `version` is not named; a note may mention it.
    The relation is decided by the job: `base_form` and `variant` with a job
    difference, and `new_variant` without one, are noted.

    Parameters:
        label: The entry's name in messages.
        entry: One task entry of a paper model.
        task: The catalog task it names.
        vocab: The vocabulary and the catalog.
        game_type: The entry's game type, or "".
        problems: The list to append problems to.
        notes: The list to append notes to.
    """
    match = entry["catalog_match"]
    relation, tid = match["relation"], match["hedtsk_id"]
    hedvar_id = match["hedvar_id"]
    variant = _record(task, hedvar_id) if hedvar_id else None
    ok = True
    if hedvar_id and variant is None:
        problems.append(f"{label}: {hedvar_id!r} is not a variant of {tid}")
        ok = False
    elif variant is not None and relation == "base_form":
        problems.append(f"{label}: hedvar_id is given with relation `base_form`; use `variant`, or leave it empty")
    if relation == "variant" and not hedvar_id:
        problems.append(f"{label}: relation `variant` needs a hedvar_id")
    if not ok or not game_type:
        return
    diffs = _differences(entry, vocab.catalog_form(tid, hedvar_id))
    against = hedvar_id or f"the base form of {tid}"
    notes.append(f"{label}: {len(diffs)} differences from {against}")
    notes.extend(f"{label}:   {d}" for d in diffs)
    job = [d for d in diffs if is_job_difference(d)]
    if job and relation in ("base_form", "variant"):
        notes.append(f"{label}: relation is {relation!r} but the job differs ({len(job)} of the lines above)")
    group = [d for d in diffs if decides_relation(d) and not is_job_difference(d)]
    if group and not job and relation in ("base_form", "variant"):
        notes.append(
            f"{label}: relation is {relation!r} but the form is designed for a different group; a form "
            "designed for a group is a variation of its own (provisional)"
        )
    if not job and not group and relation == "new_variant":
        notes.append(
            f"{label}: relation is `new_variant` but no coded part of the job differs; keep it only for a "
            "change of job the vocabulary cannot code, said in the note"
        )


def _squash(text: str) -> str:
    """Reduce text to lowercase letters and digits, so that line breaks and hyphens do not matter."""
    for old, new in (("\ufb00", "ff"), ("\ufb01", "fi"), ("\ufb02", "fl")):
        text = text.replace(old, new)
    return re.sub(r"[^a-z0-9]", "", text.lower())


def _walk_evidence(node, path: str = ""):
    """Yield (path, evidence entry) for every evidence entry in a model."""
    if isinstance(node, dict):
        for key, value in node.items():
            here = f"{path}.{key}" if path else key
            if key == "evidence" and isinstance(value, list):
                for entry in value:
                    yield path, entry
            else:
                yield from _walk_evidence(value, here)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            yield from _walk_evidence(value, f"{path}[{index}]")


def check_quotations(model: dict, stem: str, texts: Path) -> list[str]:
    """Look up the quotations of a model in the text extracted from its sources.

    A quotation is found when it occurs in the text after both are reduced to letters
    and digits. A quotation with `...` or a bracketed insertion is found when each of
    its pieces occurs.

    Parameters:
        model: The content of one paper model file.
        stem: The file name of the model without `.json`.
        texts: The folder holding `<stem>.md` and `<stem>_supplement.md`.

    Returns:
        Notes: one for each quotation not found, and a count.
    """
    notes: list[str] = []
    kinds = {s["id"]: s["kind"] for s in model["sources"]}
    loaded: dict[str, str | None] = {}
    checked = missing = 0
    for path, e in _walk_evidence(model):
        kind = kinds.get(e["source"])
        if kind not in TEXT_SUFFIX or not e["quote"].strip():
            continue
        name = f"{stem}{TEXT_SUFFIX[kind]}.md"
        if name not in loaded:
            file = texts / name
            loaded[name] = _squash(file.read_text(encoding="utf-8")) if file.exists() else None
            if loaded[name] is None:
                notes.append(f"quotations from {e['source']!r} were not checked: {name} is not in {texts}")
        text = loaded[name]
        if text is None:
            continue
        checked += 1
        pieces = [_squash(p) for p in re.split(r"\.\.\.|\[[^\]]*\]", e["quote"])]
        if not all(p in text for p in pieces if p):
            missing += 1
            notes.append(f"quotation not found in {name}: {path}: {e['quote'][:90]!r}")
    if checked:
        notes.append(f"{checked} quotations looked up in the extracted text, {missing} not found")
    return notes


def check_file(vocab: Vocabulary, path: Path, schema: dict, texts: Path | None = None) -> tuple[list[str], list[str]]:
    """Check one paper model file against the schema and the vocabulary.

    Parameters:
        vocab: The vocabulary and catalog.
        path: The model file.
        schema: The loaded JSON Schema of a model file.
        texts: A folder of extracted source texts to look quotations up in, or None.
    """
    import jsonschema

    try:
        model = json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as err:
        return [f"not valid JSON: {err}"], []
    errors = sorted(jsonschema.Draft7Validator(schema).iter_errors(model), key=lambda e: list(e.path))
    if errors:
        return [f"schema, at {'/'.join(str(p) for p in e.path) or '(root)'}: {e.message[:200]}" for e in errors], []
    problems: list[str] = []
    notes: list[str] = []
    if b"\r" in path.read_bytes():
        problems.append('the file has CRLF line ends; write it with newline="\\n"')
    listed = [s for s in model["sources"] if not _blank(s)]
    sources = {s["id"]: s["kind"] for s in listed}
    if len(sources) != len(listed):
        problems.append("sources: two entries have the same id")
    for s in listed:
        if not s["id"] or not s["kind"]:
            problems.append(f"sources: the entry {s['id'] or s['description'][:40]!r} needs an id and a kind")
        elif not s["read"]:
            notes.append(f"sources: {s['id']!r} does not say how it was read")
    for n, entry in enumerate(model["tasks"], 1):
        p, m = check_entry(vocab, entry, entry["task_label"] or f"task {n}", sources)
        problems += p
        notes += m
    for n, session in enumerate(model["sessions"], 1):
        _check_evidence(f"session {session['label'] or n}", session, sources, problems)
    p, m = check_sessions(vocab, model)
    if texts is not None:
        m = m + check_quotations(model, path.stem, texts)
    return problems + p, notes + m


def check_sessions(vocab: Vocabulary, model: dict) -> tuple[list[str], list[str]]:
    """Check the session level of a paper model against its task entries.

    Parameters:
        vocab: The vocabulary and catalog.
        model: The content of one paper model file.

    Returns:
        (problems, notes). A part that names a task entry or a catalog task that does
        not exist is a problem; a task entry that no session places is a note.
    """
    problems: list[str] = []
    notes: list[str] = []
    labels = {entry["task_label"] for entry in model["tasks"]}
    placed: set[str] = set()
    sessions = [s for s in model["sessions"] if s["label"] or s["description"] or any(any(p.values()) for p in s["parts"])]
    for n, session in enumerate(sessions, 1):
        name = f"session {session['label'] or n}"
        parts = [p for p in session["parts"] if any(p.values())]
        if not parts:
            problems.append(f"{name}: no parts are listed")
        if not session["order"]:
            notes.append(f"{name}: order is not filled in")
        for part in parts:
            if part["task_label"]:
                if part["task_label"] not in labels:
                    problems.append(f"{name}: part {part['task_label']!r} is not the task_label of an entry under tasks")
                placed.add(part["task_label"])
            if part["catalog_task"] and part["catalog_task"] not in vocab.tasks:
                problems.append(f"{name}: catalog task {part['catalog_task']!r} is not in the catalog")
            if not part["what"]:
                problems.append(f"{name}: a part has no `what`")
    if not sessions:
        notes.append("no session is described")
    else:
        for label in sorted(labels - placed):
            notes.append(f"{label}: no session places this task")
    return problems, notes


def check_dataset_tasks(stem: str, model: dict, datasets: dict) -> tuple[list[str], list[str]]:
    """Check the links from the task entries of a paper model to the task names of its NEMAR datasets.

    Parameters:
        stem: The file stem of the model.
        model: The content of the model file.
        datasets: The content of data/datasets.json.

    Returns:
        Problems (a link to a dataset the paper does not list, or to a name the dataset
        does not have; a name both linked and listed as not modeled) and notes (a
        dataset that is not in the file; a name the model says nothing about; a dataset the
        model names that also has tasks of its own in the file, which are not read).
    """
    problems: list[str] = []
    notes: list[str] = []
    labels: dict[str, set[str]] = {}
    hand: dict[str, int] = {}
    for entry in datasets["datasets"]:
        nemar = dataset_records.repository_id(entry, "NEMAR")
        if nemar:
            labels[nemar] = set(dataset_records.label_names(entry))
            hand[nemar] = len(entry["tasks"])
    named = dataset_records.nemar_ids(model)
    linked: dict[str, set[str]] = {d: set() for d in named}
    for entry in model["tasks"]:
        for link in entry["dataset_tasks"]:
            if not any(link.values()):
                continue
            where = f"{entry['task_label']}: dataset_tasks {link['dataset_id']} {link['author_task_name']!r}"
            if link["dataset_id"] not in named:
                problems.append(f"{where}: the dataset is not a NEMAR dataset under paper.datasets")
            elif link["dataset_id"] in labels and link["author_task_name"] not in labels[link["dataset_id"]]:
                problems.append(f"{where}: the dataset has no such task label in {dataset_records.DATASETS_FILE.name}")
            else:
                linked[link["dataset_id"]].add(link["author_task_name"])
    for dataset in model["paper"]["datasets"]:
        if dataset["repository"] != "NEMAR" or not dataset["id"]:
            if dataset["tasks_not_modeled"]:
                problems.append(f"paper.datasets {dataset['id']}: tasks_not_modeled is only for a NEMAR dataset")
            continue
        dataset_id = dataset["id"]
        if dataset_id not in labels:
            notes.append(f"dataset {dataset_id} is not in {dataset_records.DATASETS_FILE.name}")
            continue
        if hand[dataset_id]:
            notes.append(
                f"dataset {dataset_id}: {dataset_records.DATASETS_FILE.name} also holds {hand[dataset_id]} tasks of its own "
                "for it, which are not read (provisional: they leave the file when a model covers the dataset)"
            )
        left_out = {item["task_label"] for item in dataset["tasks_not_modeled"]}
        for label in sorted(left_out - labels[dataset_id]):
            problems.append(f"paper.datasets {dataset_id}: tasks_not_modeled names {label!r}, which the dataset does not have")
        for label in sorted(left_out & linked[dataset_id]):
            problems.append(
                f"paper.datasets {dataset_id}: the label {label!r} is both linked from a task entry and listed as not modeled"
            )
        for label in sorted(labels[dataset_id] - left_out - linked[dataset_id]):
            notes.append(
                f"dataset {dataset_id}: no task entry covers the label {label!r}, and it is not listed as not modeled"
            )
    return problems, notes


GAMES_COLUMNS = ("level", "id", "catalog_task", "game_key", "same_as", "differences", "played_by")


def games_report(vocab: Vocabulary, paths: list[Path]) -> list[dict]:
    """Return one row per catalog base form, catalog record and paper task entry, with its game.

    For a catalog record `same_as` is `base_form` when it plays its base game; for a paper
    entry it is the computed comparison of `compare_game`. `played_by` lists the base forms
    and records of other catalog tasks that play the same game.

    Parameters:
        vocab: The vocabulary and the catalog.
        paths: Paper model files.
    """
    games = catalog_games(vocab)
    rows = []
    for hedtsk_id, task in vocab.tasks.items():
        for record_id, level in [(hedtsk_id, "task")] + [(r["variant_id"], "variant") for r in task.get("variants", [])]:
            game = games[record_id]
            base = record_id == hedtsk_id or not game_differences(game, games[hedtsk_id])
            others = _played_by(games, game, hedtsk_id)
            rows.append(
                {
                    "level": level,
                    "id": record_id,
                    "catalog_task": hedtsk_id,
                    "game_key": game_key(vocab, game),
                    "same_as": "base_form" if base and record_id != hedtsk_id else "",
                    "differences": "; ".join([] if base else game_differences(game, games[hedtsk_id])),
                    "played_by": " ".join(others),
                }
            )
    for path in paths:
        model = json.loads(path.read_text(encoding="utf-8"))
        for entry in model["tasks"]:
            found = compare_game(vocab, entry)
            if found is None:
                continue
            same_as = found["same_as"]
            rows.append(
                {
                    "level": "paper",
                    "id": f"{path.stem}#{entry['task_label']}",
                    "catalog_task": entry["catalog_match"]["hedtsk_id"],
                    "game_key": found["key"],
                    "same_as": " ".join(same_as) if isinstance(same_as, list) else same_as,
                    "differences": "; ".join(found["differences"]),
                    "played_by": " ".join(found["played_by"]),
                }
            )
    return rows


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    sub = parser.add_subparsers(dest="command", required=True)
    new = sub.add_parser("new", help="print a blank paper model")
    new.add_argument("game_type", nargs="?", default="", help="game type of the task entry")
    new.add_argument("--from", dest="hedtsk_id", default="", help="catalog task whose base form fills in the answers")
    new.add_argument("--out", type=Path, help="write to this file instead of standard output")
    check = sub.add_parser("check", help="check paper model files")
    check.add_argument("paths", nargs="+", type=Path, help="files, or directories of *.json files")
    check.add_argument("--texts", type=Path, help="folder of extracted source texts to look quotations up in")
    games = sub.add_parser("games", help="print the game key of every catalog form and paper task, as TSV")
    games.add_argument("paths", nargs="*", type=Path, help="paper model files or directories (default: data/paper_models)")
    games.add_argument("--out", type=Path, help="write to this file instead of standard output")
    args = parser.parse_args()
    vocab = Vocabulary(DATA_DIR)

    if args.command == "games":
        files = []
        for path in args.paths or [DATA_DIR / "paper_models"]:
            files += sorted(p for p in path.glob("*.json") if p.name != "template.json") if path.is_dir() else [path]
        lines = ["\t".join(GAMES_COLUMNS)]
        lines += ["\t".join(row[c] for c in GAMES_COLUMNS) for row in games_report(vocab, files)]
        text = "\n".join(lines) + "\n"
        if args.out:
            args.out.write_text(text, encoding="utf-8", newline="\n")
        else:
            sys.stdout.buffer.write(text.encode("utf-8"))
        return

    if args.command == "new":
        if args.game_type and args.game_type not in vocab.game_types:
            sys.exit(f"unknown game type {args.game_type!r}; one of: {', '.join(vocab.game_types)}")
        if args.hedtsk_id and args.hedtsk_id not in vocab.tasks:
            sys.exit(f"unknown catalog task {args.hedtsk_id!r}")
        text = json.dumps(new_model(vocab, args.game_type, args.hedtsk_id), indent=2) + "\n"
        if args.out:
            args.out.write_text(text, encoding="utf-8", newline="\n")
        else:
            sys.stdout.buffer.write(text.encode("utf-8"))  # bytes: text mode would write CRLF on Windows
        return

    schema = load_json(DATA_DIR / "schemas" / "paper_task_model.schema.json")
    files = []
    for path in args.paths:
        files += sorted(p for p in path.glob("*.json") if p.name != "template.json") if path.is_dir() else [path]
    failed = 0
    datasets = dataset_records.load()
    for path in files:
        problems, notes = check_file(vocab, path, schema, args.texts)
        if datasets["datasets"] and not problems:
            p, m = check_dataset_tasks(path.stem, json.loads(path.read_text(encoding="utf-8")), datasets)
            problems += p
            notes += m
        failed += bool(problems)
        print(f"{path}: {len(problems)} problems, {len(notes)} notes")
        for line in problems:
            print(f"  PROBLEM {line}")
        for line in notes:
            print(f"  note    {line}")
    if datasets["datasets"] and any(
        path.is_dir() and path.resolve() == dataset_records.MODELS.resolve() for path in args.paths
    ):
        have = {dataset_records.repository_id(e, "NEMAR") for e in datasets["datasets"]}
        for dataset_id in sorted(set(dataset_records.all_claims()) - have):
            print(
                f"{dataset_records.DATASETS_FILE.name}: PROBLEM the dataset {dataset_id} is named by a paper model but is not in the file"
            )
            failed += 1
    print(f"{len(files)} files checked, {failed} with problems")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
