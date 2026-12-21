"""One-time conversion: turn the NEMAR dataset tables into data/datasets.json.

Usage (from the repository root)::

    python src/convert_nemar_table.py --mirror <path to nemar-metadata/datasets/dataset_repos>

Reads ``data/mappings/nemar_task_to_hed.tsv`` (one row per dataset and task label) and
``data/mappings/nemar_datasets.tsv`` (title and DOI per dataset), and the
``dataset_description.json`` and ``CHANGES`` of each dataset in a local NEMAR mirror, and
writes ``data/datasets.json`` (schema ``data/schemas/datasets.schema.json``): one entry per
dataset with its ids, its authors' task names and the tasks the participants do. Kept as the
record of the conversion of December 2026, like ``src/import_catalog.py``. The two TSVs were
removed from the repository after the conversion (they are last present at ``6eff3b2``), so
the script no longer runs as it stands. The conversion ran in two stages within one run, each
followed by a check:

Stage a, grouping. One entry per dataset, in the order of ``nemar_datasets.tsv``.

- ``dataset_id`` is ``hedds_<first author>_<year>_<three title words>``, else the first five
  title words; ``_2``, ``_3`` on a collision, in entry order. The first author is the first
  item of ``Authors``; the year is ``PublicationYear``, else for an ``on`` dataset the
  earliest date in ``CHANGES`` (the OpenNeuro first snapshot), else the earliest year before
  2026 in ``HowToAcknowledge``, ``Acknowledgements``, ``ReferencesAndLinks`` or
  ``SourceDatasets`` (provisional, 2026-12-20). The title words leave out stop words, the
  first author's surname, "et", "al", four-digit years and a word joining the surname and a
  year (provisional, 2026-12-20).
- ``ids`` holds the NEMAR copy and, for an ``on`` dataset, the OpenNeuro copy of the same
  number as the original deposit.
- ``author_task_names`` are the task labels of the table, ``found_in`` ``file_names``.
- Rows of the table that a paper model generates (``own_paper``, ``not_modeled``) are not
  written: the models are their source. Hand rows (``first_pass``, ``same_kind``, ``none``)
  with the same game type, basis, catalog task, paper model and note become one task.
- A note is split into ``confidence`` (the prefix "First pass, <x> confidence:"),
  ``history`` (a final "Recoded <date>: was <cell>; <why>" or "Swept <date> ..." sentence),
  ``does`` (the first sentence after the prefix) and ``notes`` (the rest). A note that cannot
  be rebuilt exactly from these parts, and every note of basis ``none``, stays whole in
  ``notes`` with ``does`` empty.

Check a: the rows rebuilt from the tasks equal the hand rows of the table in every cell.

Stage b, drafting. Each task whose game type joins games with "; " is drafted into tasks of
one game each; see :func:`draft_split`. The drafts, and the single-game tasks whose note
names a second job, are listed in a TSV for checking by hand (step 10 of the plan).

Check b: each draft's games are exactly the games of its old cell; every other task is as
stage a left it; the file validates against the schema.
"""

from __future__ import annotations

import argparse
import copy
import csv
import datetime
import json
import re
import sys
import unicodedata
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).parent.parent
DATA_DIR = ROOT / "data"
LINKS = DATA_DIR / "mappings" / "nemar_task_to_hed.tsv"
DATASETS_TSV = DATA_DIR / "mappings" / "nemar_datasets.tsv"
OUT = DATA_DIR / "datasets.json"
SCHEMA = DATA_DIR / "schemas" / "datasets.schema.json"
GAME_DEFS = DATA_DIR / "task_game_defs.json"
DRAFTS = ROOT / ".status" / "scratch" / "datasets_json_conversion" / "drafts.tsv"
SOURCE = "nemar_mirror_2026_10_13"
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
HAND = ("first_pass", "same_kind", "none")
STOP = {"a", "an", "the", "of", "and", "for", "in", "on", "with", "to", "during", "from", "dataset", "data"}
PLACEHOLDER = re.compile(r"^(n/?a|none|unknown|tbd|todo|author\s*\d*|first\s*name\s*last\s*name|john doe|jane doe)$", re.I)
SUFFIXES = {"jr", "sr", "ii", "iii", "iv", "phd", "md"}
YEAR = re.compile(r"\b(19[89]\d|20[0-2]\d)\b")
PREFIX = re.compile(r"^First pass, (high|medium|low) confidence: ")
RECODED = re.compile(r"Recoded (\d{4}-\d{2}-\d{2}): was (.*)$")
SWEPT = re.compile(r"Swept (\d{4}-\d{2}-\d{2}) for the game types added on (\d{4}-\d{2}-\d{2}): was (.*)$")
SWEPT_WHY = re.compile(r"^swept for the game types added on (\d{4}-\d{2}-\d{2}); the note then read: (.*)$")
SENTENCE_END = re.compile(r"(?<=[.!?]) (?=[A-Z])")


# ---------------------------------------------------------------- reading


def read_tsv(path: Path) -> list[dict[str, str]]:
    """Return the rows of a tab-separated file as dictionaries.

    Parameters:
        path: The file, with a header row.
    """
    with path.open(encoding="utf-8", newline="") as handle:
        return list(csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE))


def ascii_words(text: str) -> list[str]:
    """Return the lowercase ASCII words of `text`, accents dropped.

    Parameters:
        text: Any text.
    """
    folded = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode().lower()
    return re.findall(r"[a-z0-9]+", folded)


def surname(name: str) -> str:
    """Return the surname of an author as id words joined by underscores, or "".

    Parameters:
        name: An author as written: "First Last" or "Last, First".
    """
    name = name.strip()
    if not name or PLACEHOLDER.match(name):
        return ""
    if "," in name:
        last = name.split(",")[0]
    else:
        tokens = [t for t in name.split() if t.lower().strip(",.") not in SUFFIXES]
        if not tokens:
            return ""
        last = tokens[-1]
    return "_".join(ascii_words(last))


def first_author(description: dict) -> str:
    """Return the surname of the first author of a dataset, or "" when there is none.

    Parameters:
        description: The dataset's dataset_description.json.
    """
    authors = description.get("Authors")
    if isinstance(authors, str):
        authors = [a for a in re.split(r";|\band\b", authors) if a.strip()]
    if not isinstance(authors, list) or not authors or not isinstance(authors[0], str):
        return ""
    return surname(authors[0])


def deposit_year(description: dict, repo: Path, dataset_id: str) -> int | None:
    """Return the year of a dataset's first deposit, or None when no source gives one.

    The order is the provisional answer of 2026-12-20: ``PublicationYear``; for an ``on``
    dataset the earliest date in ``CHANGES``; else the earliest year before 2026 in the
    acknowledgement and reference fields. For an ``nm`` dataset ``CHANGES`` dates NEMAR's
    repackaging, not the first deposit, so it is not used.

    Parameters:
        description: The dataset's dataset_description.json.
        repo: The dataset's directory in the mirror.
        dataset_id: The NEMAR number.
    """
    year = str(description.get("PublicationYear", "")).strip()
    if re.fullmatch(r"(19|20)\d\d", year):
        return int(year)
    changes = repo / "CHANGES"
    if dataset_id.startswith("on") and changes.exists():
        dates = re.findall(r"\b((?:19|20)\d\d)-\d\d-\d\d\b", changes.read_text(encoding="utf-8", errors="replace"))
        if dates:
            return min(int(d) for d in dates)
    for key in ("HowToAcknowledge", "Acknowledgements", "ReferencesAndLinks", "SourceDatasets"):
        if key in description:
            years = [int(y) for y in YEAR.findall(json.dumps(description[key])) if int(y) < 2026]
            if years:
                return min(years)
    return None


def openneuro_doi(description: dict, openneuro_id: str) -> str | None:
    """Return the OpenNeuro DOI a NEMAR dataset gives for its source, or None.

    The DOI is read from ``SourceDatasets`` of dataset_description.json and must name the
    OpenNeuro dataset of the same number; it names one snapshot (``.v<version>``). The name
    of the OpenNeuro copy is not read: NEMAR has edited some titles, and OpenNeuro itself is
    not read here (Kay, once, 2026-12-20).

    Parameters:
        description: The dataset's dataset_description.json.
        openneuro_id: The OpenNeuro id, such as ds004194.
    """
    text = json.dumps(description.get("SourceDatasets", ""))
    found = re.search(r"10\.18112/openneuro\." + re.escape(openneuro_id) + r"\.v[0-9][0-9A-Za-z.\-]*[0-9A-Za-z]", text)
    return found.group(0) if found else None


def id_base(title: str, author: str, year: int | None) -> str:
    """Return the hedds_ id of a dataset before any collision suffix.

    Parameters:
        title: The dataset's title.
        author: The first author's surname as id words, or "".
        year: The year of the first deposit, or None.
    """
    words = [w for w in ascii_words(title) if w not in STOP]
    if author and year:
        drop = set(author.split("_")) | {"et", "al"}
        last = author.split("_")[-1]
        words = [
            w
            for w in words
            if w not in drop and not re.fullmatch(r"(19|20)\d\d", w) and not (w.startswith(last) and re.search(r"\d", w))
        ]
        return "_".join(["hedds", author, str(year), *words[:3]])
    return "_".join(["hedds", *words[:5]])


# ---------------------------------------------------------------- notes


def split_history(body: str, game_types: set[str]) -> tuple[str, list[dict]]:
    """Split a final "Recoded" or "Swept" sentence off a note body.

    Parameters:
        body: The note after its confidence prefix.
        game_types: The game types of the vocabulary, to tell where the old cell ends.

    Returns:
        The body without the sentence, and a history list of zero or one item.
    """
    for pattern in (RECODED, SWEPT):
        found = list(re.finditer(r"(?:^| )(" + pattern.pattern[:-1] + r")$", body))
        if not found:
            continue
        match = pattern.search(found[-1].group(1))
        rest = match.group(match.lastindex)
        parts = rest.split("; ")
        n = 0
        while n < len(parts) - 1 and parts[n] in game_types:
            n += 1
        if n == 0:
            return body, []
        was, why = "; ".join(parts[:n]), "; ".join(parts[n:])
        if pattern is SWEPT:
            why = f"swept for the game types added on {match.group(2)}; the note then read: {why}"
        head = body[: found[-1].start(1)].rstrip(" ")
        return head, [{"date": match.group(1), "was": was, "why": why}]
    return body, []


def history_sentence(item: dict) -> str:
    """Return the note sentence a history item was split from.

    Parameters:
        item: A history item of stage a.
    """
    swept = SWEPT_WHY.match(item["why"])
    if swept:
        return f"Swept {item['date']} for the game types added on {swept.group(1)}: was {item['was']}; {swept.group(2)}"
    return f"Recoded {item['date']}: was {item['was']}; {item['why']}"


def split_note(note: str, basis: str, game_types: set[str]) -> dict:
    """Split a note of the table into the fields of a task.

    Parameters:
        note: The ``notes`` cell.
        basis: The row's basis.
        game_types: The game types of the vocabulary.

    Returns:
        ``confidence``, ``does``, ``notes``, ``history`` and ``whole`` (true when the note was
        kept whole in ``notes``).
    """
    prefix = PREFIX.match(note)
    confidence = prefix.group(1) if prefix else None
    whole = {"confidence": confidence, "does": "", "notes": note, "history": [], "whole": True}
    if basis == "none" or not prefix:
        return whole
    body, history = split_history(note[prefix.end() :], game_types)
    cut = SENTENCE_END.search(body)
    does, rest = (body[: cut.start()], body[cut.end() :]) if cut else (body, "")
    parts = {"confidence": confidence, "does": does, "notes": rest, "history": history, "whole": False}
    if not does or join_note(parts) != note:
        return whole
    return parts


def join_note(task: dict) -> str:
    """Return the note a task's fields were split from (the inverse of :func:`split_note`).

    Parameters:
        task: A task of stage a, or the parts returned by :func:`split_note`.
    """
    if not task["does"]:
        return task["notes"]
    pieces = [f"First pass, {task['confidence']} confidence: {task['does']}"]
    if task["notes"]:
        pieces.append(task["notes"])
    pieces.extend(history_sentence(h) for h in task["history"])
    return " ".join(pieces)


# ---------------------------------------------------------------- stage a


def stage_a(
    rows: list[dict], datasets: list[dict], mirror: Path, game_types: set[str]
) -> tuple[list[dict], dict[int, bool], list[str]]:
    """Build one entry per dataset with its grouped hand tasks.

    Parameters:
        rows: The rows of nemar_task_to_hed.tsv.
        datasets: The rows of nemar_datasets.tsv.
        mirror: The dataset_repos directory of the mirror.
        game_types: The game types of the vocabulary.

    Returns:
        The entries; for each task (by ``id()``) whether its note was kept whole; and one
        line for each id that fell back to title words or collided (the latter starting
        with "collision").
    """
    by_dataset: dict[str, list[dict]] = {}
    for row in rows:
        by_dataset.setdefault(row["dataset_id"], []).append(row)
    entries, whole, fallbacks, seen = [], {}, [], Counter()
    for info in datasets:
        did = info["dataset_id"]
        own = by_dataset[did]
        repo = mirror / did
        description = json.loads((repo / "dataset_description.json").read_text(encoding="utf-8-sig"))
        author, year = first_author(description), deposit_year(description, repo, did)
        base = id_base(info["title"], author, year)
        if not (author and year):
            fallbacks.append(f"{did}\t{base}\tauthor={author or '-'}\tyear={year or '-'}")
        seen[base] += 1
        ids = [{"repository": "NEMAR", "id": did, "name": info["title"] or None, "doi": info["dataset_doi"] or None}]
        if own[0]["openneuro_id"]:
            ids.append(
                {
                    "repository": "OpenNeuro",
                    "id": own[0]["openneuro_id"],
                    "name": None,
                    "doi": openneuro_doi(description, own[0]["openneuro_id"]),
                    "role": "original",
                }
            )
        labels = [r["task_label"] for r in own]
        names = [{"name": label, "found_in": "file_names"} for label in labels if label]
        notes = []
        if not info["title"]:
            notes.append("The dataset has no title in the mirror.")
        doi = info["dataset_doi"]
        if doi and doi != f"10.82901/nemar.{did}":
            notes.append(f"The stored DOI {doi} is not the NEMAR DOI of this dataset (10.82901/nemar.{did}).")
        hand = [r for r in own if r["basis"] in HAND]
        if hand and len(hand) != len(own):
            raise SystemExit(f"{did}: has both hand rows and paper-model rows")
        groups: dict[tuple, list[dict]] = {}
        for row in hand:
            key = (row["game_type"], row["basis"], row["hedtsk_id"], row["paper_model"], row["notes"])
            groups.setdefault(key, []).append(row)
        tasks = []
        all_names = {label for label in labels if label}
        for (game_type, basis, hedtsk_id, paper_model, note), members in groups.items():
            if any(m["paper_task"] or m["hed_variant_id"] for m in members):
                raise SystemExit(f"{did}: a hand row has a paper task or a variant")
            parts = split_note(note, basis, game_types)
            task = {"does": parts["does"], "game_type": game_type or None}
            group_names = [m["task_label"] for m in members if m["task_label"]]
            if group_names and set(group_names) != all_names:
                task["author_task_names"] = group_names
            task["basis"] = basis
            if basis == "same_kind":
                task["same_kind_as"] = {"hedtsk_id": hedtsk_id or None, "paper_model": paper_model or None}
            elif hedtsk_id or paper_model:
                raise SystemExit(f"{did}: basis {basis} with a catalog task or model")
            task.update(
                confidence=parts["confidence"],
                read_from=SOURCE,
                checked=all(m["checked"] == "yes" for m in members),
                notes=parts["notes"],
                history=parts["history"],
            )
            if any(m["checked"] not in ("yes", "no") for m in members) or len({m["checked"] for m in members}) > 1:
                raise SystemExit(f"{did}: the rows of one task differ in checked")
            whole[id(task)] = parts["whole"]
            tasks.append(task)
        entries.append({"dataset_id": base, "ids": ids, "author_task_names": names, "tasks": tasks, "notes": " ".join(notes)})
    counts = Counter()
    collisions = []
    for entry in entries:
        base = entry["dataset_id"]
        counts[base] += 1
        if seen[base] > 1:
            collisions.append(f"{entry['ids'][0]['id']}\t{base}\t{seen[base]} datasets")
        if counts[base] > 1:
            entry["dataset_id"] = f"{base}_{counts[base]}"
    if len({e["dataset_id"] for e in entries}) != len(entries):
        raise SystemExit("a suffixed dataset_id collides with another id")
    return entries, whole, fallbacks + ["collision\t" + c for c in collisions]


def rebuilt_rows(entries: list[dict]) -> list[tuple]:
    """Return the table rows the hand tasks of stage a stand for, as tuples of cells.

    Parameters:
        entries: The entries of stage a.
    """
    out = []
    for entry in entries:
        nemar = next(i for i in entry["ids"] if i["repository"] == "NEMAR")
        openneuro = next((i["id"] for i in entry["ids"] if i["repository"] == "OpenNeuro"), "")
        every = [n["name"] for n in entry["author_task_names"]] or [""]
        for task in entry["tasks"]:
            same = task.get("same_kind_as") or {}
            for label in task.get("author_task_names", every):
                row = {
                    "dataset_id": nemar["id"],
                    "openneuro_id": openneuro,
                    "task_label": label,
                    "game_type": task["game_type"] or "",
                    "paper_model": same.get("paper_model") or "",
                    "paper_task": "",
                    "hedtsk_id": same.get("hedtsk_id") or "",
                    "hed_variant_id": "",
                    "basis": task["basis"],
                    "checked": "yes" if task["checked"] else "no",
                    "notes": join_note(task),
                }
                out.append(tuple(row[c] for c in COLUMNS))
    return out


def check_a(rows: list[dict], entries: list[dict]) -> int:
    """Check that the hand tasks of stage a rebuild the hand rows of the table exactly.

    Parameters:
        rows: The rows of nemar_task_to_hed.tsv.
        entries: The entries of stage a.

    Returns:
        The number of hand rows.
    """
    want = Counter(tuple(r[c] for c in COLUMNS) for r in rows if r["basis"] in HAND)
    got = Counter(rebuilt_rows(entries))
    if want != got:
        missing, extra = list((want - got).elements()), list((got - want).elements())
        print(f"check a FAILED: {len(missing)} rows not rebuilt, {len(extra)} rows extra", file=sys.stderr)
        for item in (missing + extra)[:5]:
            print("  ", item[:4], item[-1][:120], file=sys.stderr)
        raise SystemExit(1)
    return sum(want.values())


# ---------------------------------------------------------------- stage b

# Words of a note that say how the games of a joined cell fit together, in order of priority.
# The first group found decides. Provisional: the guess is checked by hand (step 10).
IN_TURN_PARTS = re.compile(r"\b(sessions?|in some runs|in others|in another part|another part|in turn)\b", re.I)
AT_ONCE_THROUGHOUT = re.compile(r"\b(while|during|at the same time|concurrent|together)\b", re.I)
AT_ONCE_INTERLEAVED = re.compile(r"\b(mix|mixes|mixed|alternates|alternating|alternate)\b", re.I)
IN_TURN_ORDER = re.compile(r"\b(then|afterwards|later|followed by|follows|successive)\b", re.I)


def how_combined(note: str) -> tuple[str, str, str]:
    """Guess from a note's wording whether joined games are done in turn or at once.

    The words are taken in this order, and the first found decides:

    1. "session", "sessions", "in some runs", "in others", "in another part", "another part",
       "in turn": in turn (separate tasks).
    2. "while", "during", "at the same time", "concurrent", "together": at once, combined
       ``throughout``.
    3. "mix", "mixes", "mixed", "alternate", "alternates", "alternating": at once, combined
       ``interleaved``.
    4. "then", "afterwards", "later", "followed by", "follows", "successive": in turn.

    With none of these words the draft is one task with a combined game ``throughout``, the
    commonest case among the joined rows (a detection job on top of viewing). The guess is
    provisional and is checked by hand in step 10 of the plan.

    Parameters:
        note: The note of the task (its ``does`` and ``notes``).

    Returns:
        ``in_turn``, ``at_once`` or ``no_word``; the combination word (empty for in turn); and
        the word of the note the guess went by (empty when none was found).
    """
    for pattern, guess, how in (
        (IN_TURN_PARTS, "in_turn", ""),
        (AT_ONCE_THROUGHOUT, "at_once", "throughout"),
        (AT_ONCE_INTERLEAVED, "at_once", "interleaved"),
        (IN_TURN_ORDER, "in_turn", ""),
    ):
        found = pattern.search(note)
        if found:
            return guess, how, found.group(1).lower()
    return "no_word", "throughout", ""


def where_of(note: str, game_type: str) -> str:
    """Return the part of the recording a note gives for one game, or "".

    Only the form "<part> (<game_type>" is read, such as "session 1 is watch then answer
    multiple-choice questions (study_then_test)"; the part runs back to the previous comma,
    semicolon or sentence end, and is taken only when it names a session, run, block, part or
    phase.

    Parameters:
        note: The note of the task.
        game_type: One of the joined games.
    """
    found = re.search(r"([^,;.()]{3,120}) \(" + re.escape(game_type) + r"\b", note)
    if not found or not re.search(r"\b(sessions?|runs?|blocks?|parts?|phases?)\b", found.group(1), re.I):
        return ""
    return found.group(1).strip()


def main_game(note: str, games: list[str]) -> str:
    """Return the game a note names as main ("<game_type> is (taken as) the main game"), or the first.

    Parameters:
        note: The note of the task.
        games: The joined games, in the order of the cell.
    """
    for game in games:
        if re.search(re.escape(game) + r" is (?:taken as )?the main", note):
            return game
    return games[0]


def draft_split(task: dict, date: str, rows: int) -> tuple[list[dict], dict]:
    """Draft the tasks of one task whose game type joins games with "; ".

    The games are split and de-duplicated; each draft copies the task's names, ``does`` and
    ``notes``. In turn gives one task per game, with ``where`` when the note states it in
    the form read by :func:`where_of`. At once (and no word found) gives one task whose main
    game is the one the note names as main, else the first of the cell, with the others as
    ``combined_with``. Every draft gets a history item with today's date, the old cell as
    ``was`` and a ``why`` that names the word the guess went by.

    Parameters:
        task: A task of stage a.
        date: Today's date, for the history item.
        rows: How many table rows the task was grouped from.

    Returns:
        The drafted tasks and a record of the guess for the list of drafts.
    """
    cell = task["game_type"]
    games = list(dict.fromkeys(cell.split("; ")))
    note = join_note(task)
    guess, how, word = how_combined(note)
    source = "one table row" if rows == 1 else f"{rows} table rows"
    if guess == "in_turn":
        why = f"split by the converter from {source}; in turn, from the word '{word}' in the note."
    elif guess == "at_once":
        why = f"drafted by the converter from {source}; at once, from the word '{word}' in the note."
    else:
        why = f"drafted by the converter from {source}; no word in the note says how the games fit, so drafted as one task with a combined game."
    entry = {"date": date, "was": cell, "why": why}
    drafts = []
    if guess == "in_turn":
        for game in games:
            draft = copy.deepcopy(task)
            draft["game_type"] = game
            where = where_of(note, game)
            if where:
                draft = _with_where(draft, where)
            draft["history"].append(dict(entry))
            drafts.append(draft)
    else:
        main = main_game(note, games)
        draft = copy.deepcopy(task)
        draft["game_type"] = main
        draft = _with_combined(draft, [{"game_type": g, "how": how} for g in games if g != main])
        draft["history"].append(dict(entry))
        drafts.append(draft)
    return drafts, {"guess": guess, "word": word, "main": drafts[0]["game_type"] if guess != "in_turn" else ""}


def _reordered(task: dict, key: str, value, after: str) -> dict:
    """Return a copy of a task with `key` set to `value`, placed right after the key `after`."""
    out = {}
    for k, v in task.items():
        if k == key:
            continue
        out[k] = v
        if k == after:
            out[key] = value
    return out


def _with_combined(task: dict, combined: list[dict]) -> dict:
    """Return a task with ``combined_with`` after ``game_type``; unchanged when there is none."""
    return _reordered(task, "combined_with", combined, "game_type") if combined else task


def _with_where(task: dict, where: str) -> dict:
    """Return a task with ``where`` after ``combined_with`` or ``game_type``."""
    return _reordered(task, "where", where, "combined_with" if "combined_with" in task else "game_type")


SEVERAL_JOBS = re.compile(
    r"(one label covers|the label covers|label holds|holding all tasks|holds (?:all|both|two|three|several) "
    r"(?:tasks|parts|jobs)|covers (?:two|three|several) (?:tasks|parts)|in (?:a|another|a second|a separate) "
    r"(?:separate )?session|separate session|mixed blocks|alternating tasks|one of (?:two|three|four|five|six|several) "
    r"(?:mental )?tasks|other recordings are|some blocks are|a standing baseline is also recorded|in another part)",
    re.I,
)
GAME_WORD = re.compile(r"\b([a-z]+(?:_[a-z]+)+)\b")


def second_job_named(task: dict, game_types: set[str]) -> list[str]:
    """Return why a single-game task's note looks like it names a second job, or [].

    A guess for the list of drafts: the note, outside its history, uses one of the phrases of
    ``SEVERAL_JOBS`` ("one label covers", "in another session", "one of five mental
    tasks", ...). The other game types the note names are added for the reader.

    Parameters:
        task: A task of stage a with one game type.
        game_types: The game types of the vocabulary.
    """
    text = task["does"] + " " + task["notes"] if task["does"] else task["notes"]
    text = re.split(r" (?:Recoded|Swept) \d{4}-", text)[0]
    phrase = SEVERAL_JOBS.search(text)
    if not phrase:
        return []
    others = [g for g in dict.fromkeys(GAME_WORD.findall(text)) if g in game_types and g != task["game_type"]]
    return [f"'{phrase.group(1)}'", *others]


def stage_b(entries: list[dict], game_types: set[str], date: str) -> tuple[list[dict], list[dict]]:
    """Draft the split of every joined game type and list the drafts.

    Parameters:
        entries: The entries of stage a.
        game_types: The game types of the vocabulary.
        date: Today's date, for the history items.

    Returns:
        The entries of the file, and one record per drafted or note-only task.
    """
    out, listed = [], []
    for entry in entries:
        new_tasks = []
        for task in entry["tasks"]:
            names = task.get("author_task_names") or [n["name"] for n in entry["author_task_names"]]
            nemar = entry["ids"][0]["id"]
            if task["game_type"] and "; " in task["game_type"]:
                rows = len(names) if names else 1
                drafts, record = draft_split(task, date, rows)
                new_tasks.extend(drafts)
                for draft in drafts:
                    listed.append(
                        {
                            "kind": "draft",
                            "dataset": nemar,
                            "dataset_id": entry["dataset_id"],
                            "names": ", ".join(names),
                            "old_cell": task["game_type"],
                            "old_note": join_note(task),
                            "guess": record["guess"],
                            "word": record["word"],
                            "new_game_type": draft["game_type"],
                            "combined_with": ", ".join(f"{c['game_type']} {c['how']}" for c in draft.get("combined_with", [])),
                            "where": draft.get("where", ""),
                        }
                    )
            else:
                new_tasks.append(task)
                others = second_job_named(task, game_types) if task["game_type"] else []
                if others:
                    listed.append(
                        {
                            "kind": "note_only",
                            "dataset": nemar,
                            "dataset_id": entry["dataset_id"],
                            "names": ", ".join(names),
                            "old_cell": task["game_type"],
                            "old_note": join_note(task),
                            "guess": "",
                            "word": "",
                            "new_game_type": task["game_type"],
                            "combined_with": "note: " + ", ".join(others),
                            "where": "",
                        }
                    )
        out.append({**entry, "tasks": new_tasks})
    return out, listed


def check_b(before: list[dict], after: list[dict]) -> int:
    """Check that the drafts keep the games of their cells and that nothing else changed.

    Parameters:
        before: The entries of stage a.
        after: The entries of stage b.

    Returns:
        The number of drafted tasks.
    """
    drafted = 0
    for old, new in zip(before, after, strict=True):
        if {k: v for k, v in old.items() if k != "tasks"} != {k: v for k, v in new.items() if k != "tasks"}:
            raise SystemExit(f"check b FAILED: {old['dataset_id']} changed outside its tasks")
        plain_old = [t for t in old["tasks"] if not (t["game_type"] and "; " in t["game_type"])]
        plain_new = [
            t
            for t in new["tasks"]
            if not any(h["why"].startswith(("split by the converter", "drafted by the converter")) for h in t["history"])
        ]
        if plain_old != plain_new:
            raise SystemExit(f"check b FAILED: {old['dataset_id']} changed a task that is not a draft")
        joined = [t for t in old["tasks"] if t not in plain_old]
        drafts = [t for t in new["tasks"] if t not in plain_new]
        drafted += len(drafts)

        def source(t: dict, drafted_task: bool) -> tuple:
            """The joined task a task stands for: its old cell, names, does and notes."""
            return (
                t["history"][-1]["was"] if drafted_task else t["game_type"],
                tuple(t.get("author_task_names", [])),
                t["does"],
                t["notes"],
            )

        games: dict[tuple, set[str]] = {}
        for t in drafts:
            games.setdefault(source(t, True), set()).update(
                {t["game_type"], *(c["game_type"] for c in t.get("combined_with", []))}
            )
        if set(games) != {source(t, False) for t in joined}:
            raise SystemExit(f"check b FAILED: {old['dataset_id']} drafts do not match its joined tasks one to one")
        for key, found in games.items():
            if found != set(key[0].split("; ")):
                raise SystemExit(f"check b FAILED: {old['dataset_id']} drafts of {key[0]!r} hold {sorted(found)}")
    return drafted


# ---------------------------------------------------------------- main


def write_drafts(path: Path, listed: list[dict]) -> None:
    """Write the list of drafted and note-only tasks as a tab-separated file.

    Parameters:
        path: The file to write.
        listed: The records of :func:`stage_b`.
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    keys = list(listed[0].keys())
    with path.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write("\t".join(keys) + "\n")
        for record in listed:
            handle.write("\t".join(str(record[k]).replace("\t", " ") for k in keys) + "\n")


def main() -> None:
    """Run both stages and both checks, and write data/datasets.json and the list of drafts."""
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--mirror", type=Path, required=True, help="the dataset_repos directory of a NEMAR mirror")
    parser.add_argument("--out", type=Path, default=OUT)
    parser.add_argument("--drafts", type=Path, default=DRAFTS)
    parser.add_argument("--date", default=datetime.date.today().isoformat(), help="date of the drafts' history items")
    args = parser.parse_args()

    game_defs = json.loads(GAME_DEFS.read_text(encoding="utf-8"))
    game_types = {g["game_type"] for g in game_defs["game_types"]}
    rows, datasets = read_tsv(LINKS), read_tsv(DATASETS_TSV)
    if {r["dataset_id"] for r in rows} != {d["dataset_id"] for d in datasets}:
        raise SystemExit("the two tables do not name the same datasets")

    entries, whole, fallbacks = stage_a(rows, datasets, args.mirror, game_types)
    hand_rows = check_a(rows, entries)
    tasks_a = [t for e in entries for t in e["tasks"]]
    kept_whole = [t for t in tasks_a if whole[id(t)] and t["basis"] != "none"]
    print(
        f"stage a: {len(entries)} entries, {sum(1 for e in entries if not e['tasks'])} without hand tasks, "
        f"{len(tasks_a)} tasks from {hand_rows} hand rows"
    )
    print(f"check a: passed, {hand_rows} hand rows rebuilt in every cell")
    print(f"notes kept whole: {len(kept_whole)} (besides {sum(1 for t in tasks_a if t['basis'] == 'none')} of basis none)")
    for t in kept_whole:
        print("   ", t["notes"][:150])
    collided = [f for f in fallbacks if f.startswith("collision")]
    fallbacks = [f for f in fallbacks if not f.startswith("collision")]
    bases = {c.split("\t")[2] for c in collided}
    print(f"id fallbacks to title words: {len(fallbacks)}")
    print(f"colliding ids: {len(bases)} bases over {len(collided)} datasets, {len(collided) - len(bases)} given a suffix")

    final, listed = stage_b(entries, game_types, args.date)
    drafted = check_b(entries, final)
    guesses = Counter((r["guess"]) for r in listed if r["kind"] == "draft")
    joined_tasks = sum(1 for t in tasks_a if t["game_type"] and "; " in t["game_type"])
    print(
        f"stage b: {joined_tasks} joined tasks drafted into {drafted} tasks; {sum(len(e['tasks']) for e in final)} tasks in all"
    )
    by_task = Counter()
    for e in entries:
        for t in e["tasks"]:
            if t["game_type"] and "; " in t["game_type"]:
                by_task[how_combined(join_note(t))[0]] += 1
    print(f"guesses by joined task: {dict(by_task)}; by drafted task: {dict(guesses)}")
    print(f"note-only tasks listed: {sum(1 for r in listed if r['kind'] == 'note_only')}")

    document = {
        "description": (
            "Datasets of every repository: one entry per dataset, with its ids, the task names its authors used, "
            "and the tasks the participants do. Tasks of a dataset that a paper model of its own paper covers are not "
            "stored here; the pages take them from data/paper_models/. Converted on "
            f"{args.date} from data/mappings/nemar_task_to_hed.tsv and data/mappings/nemar_datasets.tsv by "
            "src/convert_nemar_table.py; edited by hand since."
        ),
        "sources": {SOURCE: "The local mirror of the NEMAR dataset repositories (nemarDatasets on GitHub) of 2026-10-13."},
        "datasets": final,
    }
    import jsonschema

    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    errors = list(jsonschema.Draft7Validator(schema).iter_errors(document))
    if errors:
        for error in errors[:10]:
            print("schema:", list(error.absolute_path), error.message, file=sys.stderr)
        raise SystemExit("check b FAILED: the file does not match its schema")
    print("check b: passed; the file matches its schema")
    with args.out.open("w", encoding="utf-8", newline="\n") as handle:
        handle.write(json.dumps(document, indent=2, ensure_ascii=False) + "\n")
    write_drafts(args.drafts, listed)
    print(
        f"wrote {args.out.relative_to(ROOT) if args.out.is_relative_to(ROOT) else args.out} and {len(listed)} rows to {args.drafts.name}"
    )


if __name__ == "__main__":
    main()
