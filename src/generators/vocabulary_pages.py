"""Generate the game vocabulary page and the by-facet listing built on it.

Files written, all under docs/source/tasks/ (a generated path):

- vocabulary.md     every term a task page uses to model a task as a game, in the order
                    of the five parts of the model: the game types, the rules of each
                    game type with their defaults and values, the motivator questions,
                    the phases, and the eleven facets with their values, definitions and
                    HED tags; then the settings, the list of responses, the ways of
                    combining games and the working names of the phase form
- by_facet.md       one section per facet, one line per value: the tasks whose base
                    form carries the value, then the variants that state it

The vocabulary comes from data/task_game_defs.json and data/task_facet_defs.json. Every
value on vocabulary.md has one stable anchor, from `vocab_anchor` in utils.py; the task
pages link to it. The task index's toctree (task_pages.py) lists both pages.

The working names of the phase form (provisional, 2026-12-30) come from
data/task_phase_defs.json; each stands beside the stored name it stands for. When the
rendered phase form is given, every table has a column "In use": the number of tasks
and variations whose page shows the term, and one of them (see phase_form_pages.py).
"""

from __future__ import annotations

import html
from pathlib import Path

from game_defs import EVERY_GAME, SHARED_KEY, load_game_defs, own_rules
from generators.phase_form_pages import WORKING_SECTION, PhasePages
from generators.utils import (
    cell,
    count_phrase,
    facet_label,
    load_json,
    table,
    variation_anchor,
    vocab_anchor,
    vocab_link,
    write_page,
)
from paper_models import PAPER_ONLY_FACETS


def generate(docs_dir: Path, data_dir: Path, tasks: list[dict], phase: PhasePages | None = None) -> int:
    """Write vocabulary.md and by_facet.md under docs/source/tasks/.

    Parameters:
        docs_dir: The docs/source/ root.
        data_dir: The data/ directory, for the two vocabulary files.
        tasks: Task records from data/task_details.json.
        phase: The rendered phase form of the catalog, for the working names and the
            column "In use"; without it the page has neither.

    Returns:
        The number of files written.
    """
    games = load_game_defs(data_dir / "task_game_defs.json")
    facets = load_json(data_dir / "task_facet_defs.json")["facets"]
    tasks_dir = docs_dir / "tasks"
    by_name = sorted(tasks, key=lambda t: t["canonical_name"])
    write_page(tasks_dir / "vocabulary.md", _vocabulary(games, facets, phase))
    write_page(tasks_dir / "by_facet.md", _by_facet(facets, by_name))
    return 2


def _target(anchor: str, value: str) -> str:
    """Return a table cell that carries a value's anchor and shows the value."""
    return f'<span id="{anchor}"></span>`{value}`'


def _use_table(headers: list[str], rows: list[list], anchors: list[str], phase: PhasePages | None) -> str:
    """Return a table of vocabulary entries, with the column "In use" when the phase form is given.

    Parameters:
        headers: The column headers.
        rows: The rows.
        anchors: The anchor of each row, by which its use is counted.
        phase: The rendered phase form of the catalog, or None.
    """
    if phase is None:
        return table(headers, rows)
    used = [[*row, phase.terms.in_use(anchor)] for row, anchor in zip(rows, anchors, strict=True)]
    return table([*headers, "In use"], used)


def _vocabulary(games: dict, facets: list[dict], phase: PhasePages | None = None) -> str:
    """Return the Markdown of vocabulary.md.

    Parameters:
        games: The loaded data/task_game_defs.json.
        facets: The facets of data/task_facet_defs.json.
        phase: The rendered phase form of the catalog, or None for the stored vocabulary alone.
    """
    parts = [
        "# Game vocabulary\n\n",
        "The terms in which a task is modeled as a game; [the task model](../task_model.md)\n"
        "explains them. A model has five parts. The base form of a task is one\n"
        "**game type**; it states the **game rules** on which it departs from the default,\n"
        "the **game motivators** (why the player tries), any **game phases** beyond the\n"
        "game's own structure, and one or more values of each **game facet** that applies.\n"
        "A model may also name the **settings** a study chooses and other games it is\n"
        "**combined** with. A variant states only what it changes. Each value below has its\n"
        "own anchor, which the task pages link to. The source files are\n"
        "`data/task_game_defs.json` and `data/task_facet_defs.json`.\n\n",
    ]
    if phase is not None:
        parts.append(
            "The task pages show the base form and the variations in the phase form, which is\n"
            "provisional (2026-12-30) and uses some working names; they are listed at the end, in\n"
            f"[working names of the phase form](#{WORKING_SECTION}). The column **In use** of every\n"
            "table gives the number of tasks and of variations whose page shows the term, and one of\n"
            'them as an example; "one task only" marks a term that the page of a single task shows.\n\n'
        )
    parts.append("## Game types\n\n")
    rows = [
        [
            _target(vocab_anchor("game", g["game_type"]), g["game_type"]),
            cell(g["name"]),
            cell(g["what_the_player_does"]),
            cell(g.get("boundary")),
        ]
        for g in games["game_types"]
    ]
    anchors = [vocab_anchor("game", g["game_type"]) for g in games["game_types"]]
    parts.append(_use_table(["Game type", "Name", "What the player does", "Boundary"], rows, anchors, phase) + "\n\n")

    parts.append("## Game rules\n\n")
    no_rules = [g["name"] for g in games["game_types"] if not own_rules(g)]
    shared = games.get(SHARED_KEY, [])
    every = (
        f"{count_phrase(len(shared), 'rule')} {'is' if len(shared) == 1 else 'are'} asked of every game type and listed "
        'last, under "Every game type". '
        if shared
        else ""
    )
    parts.append(
        "Each game type has its own rules. A rule a task does not state takes its default; a\n"
        "task states a rule only to give another answer. "
        f"{every}{count_phrase(len(no_rules), 'game type')} have no rules of their own: {', '.join(no_rules)}.\n\n"
    )
    sections = [
        (g["name"], f"Rules of the game type `{g['game_type']}`.", g["game_type"], own_rules(g)) for g in games["game_types"]
    ]
    sections.append(("Every game type", "Rules that every game type has.", EVERY_GAME, games.get(SHARED_KEY, [])))
    for heading, intro, home, rules in sections:
        if not rules:
            continue
        parts.append(f"### {heading}\n\n")
        parts.append(f"{intro}\n\n")
        for r in rules:
            parts.append(
                f'<span id="{vocab_anchor("rule", home, r["rule"])}"></span>'
                f"**{r['question']}** Rule `{r['rule']}`, default `{r['default']}`.\n\n"
            )
            anchors = [vocab_anchor("rule", home, r["rule"], v["value"]) for v in r["values"]]
            rows = [
                [_target(anchor, v["value"]), cell(v["definition"])] for anchor, v in zip(anchors, r["values"], strict=True)
            ]
            parts.append(_use_table(["Value", "Definition"], rows, anchors, phase) + "\n\n")

    parts.append("## Game motivators\n\n")
    parts.append("Why the player tries. Every task answers the first question; the others are answered where they apply.\n\n")
    for m in games["motivators"]:
        required = " Every task answers it." if m.get("required") else ""
        parts.append(
            f'<span id="{vocab_anchor("motivator", m["key"])}"></span>**{m["question"]}** Key `{m["key"]}`.{required}\n\n'
        )
        anchors = [vocab_anchor("motivator", m["key"], v["value"]) for v in m["values"]]
        rows = [[_target(anchor, v["value"]), cell(v["definition"])] for anchor, v in zip(anchors, m["values"], strict=True)]
        parts.append(_use_table(["Value", "Definition"], rows, anchors, phase) + "\n\n")

    parts.append(_phases_section(games, phase))

    parts.append("## Game facets\n\n")
    parts.append(
        "How the game is delivered: what the participant sees, uses and is, recorded as values\n"
        f"that are present (there are no 'none' values). There are {len(facets)} facets. The HED\n"
        "tags column gives the tags a value corresponds to.\n\n"
    )
    for f in facets:
        parts.append(f"### {facet_label(f['facet'])}\n\n")
        parts.append(f'<span id="{vocab_anchor("facet", f["facet"])}"></span>**{f["question"]}** Facet `{f["facet"]}`.\n\n')
        parts.append(f"{f['description']}\n\n")
        rows = []
        for v in f["values"]:
            tags = ", ".join(f"`{t}`" for t in v.get("hed_tags") or [])
            note = v.get("hed_note") or ""
            rows.append(
                [
                    _target(vocab_anchor("facet", f["facet"], v["value"]), v["value"]),
                    cell(v["definition"]),
                    cell(f"{tags} {note}".strip()),
                ]
            )
        anchors = [vocab_anchor("facet", f["facet"], v["value"]) for v in f["values"]]
        parts.append(_use_table(["Value", "Definition", "HED tags"], rows, anchors, phase) + "\n\n")

    parts.append(
        _simple_section(
            "Settings",
            "Quantities a study chooses when it runs the game. A task model names them; a model of\n"
            "the task in one paper gives their values.",
            games["settings"],
            "setting",
            "Setting",
            phase,
        )
    )
    parts.append(_answers_section(games, phase))
    parts.append(
        _simple_section(
            "Ways of combining games",
            "How a second game is played alongside the main one.",
            games["combinations"],
            "how",
            "Way",
            phase,
        )
    )
    if phase is not None:
        parts.append(_working_section(phase))
    return "".join(parts).rstrip("\n") + "\n"


# The kinds of working term of data/task_phase_defs.json, in page order, with their headings.
_WORKING_KINDS = (
    ("phase_line", "Lines of a phase in plain words"),
    ("phase_rule", "Rules of a phase"),
    ("rule", "Rules under a working name"),
    ("facet", "Facets under a working name"),
)


_STORED_PHASES_INTRO = (
    "Named parts of a game beyond the structure its game type already has, which a study\n"
    "reports separately. A task with no such part names no phase."
)


def _phases_section(games: dict, phase: PhasePages | None) -> str:
    """Return the section "Game phases".

    With the phase form, the section lists the phases in which the task pages write a form of a
    task, each beside the stored names it stands for, and then, in a subsection, the phase names
    of the stored records, which the task models of papers use. Without the phase form it is
    the table of the stored names alone.

    Parameters:
        games: The game vocabulary of data/task_game_defs.json.
        phase: The rendered phase form of the catalog, or None.
    """
    if phase is None:
        return _simple_section("Game phases", _STORED_PHASES_INTRO, games["phases"], "phase", "Phase")
    term = next(t for t in phase.phase_defs["terms"] if t["kind"] == "phase")
    parts = [
        "## Game phases\n\n",
        "The task pages write each form of a task as a list of phases, in order. The names and the\n"
        'definitions are provisional (2026-12-30) and may change. The column "Stored as" gives the\n'
        "older names under which the stored records hold a phase.\n\n",
        _valued_term(phase, term, ["Phase", "Stored as", "Definition"]),
        _simple_section(
            "Phase names of the stored records",
            "The stored records and the task models of papers name a phase by an older name: a named\n"
            "part of a game beyond the structure its game type already has, which a study reports\n"
            "separately. A task page shows each under the phase named beside it.",
            games["phases"],
            "phase",
            "Stored name",
            phase,
            level="###",
        ),
    ]
    return "".join(parts)


def _here(anchor: str | None, text: str) -> str:
    """Return a name as a link to an anchor of the vocabulary page, or as code where there is no anchor."""
    return f'<a href="#{anchor}">`{text}`</a>' if anchor else f"`{text}`"


def _valued_term(phase: PhasePages, term: dict, headers: list[str]) -> str:
    """Return a working term that has answers of its own: its question, then a table of the answers.

    Parameters:
        phase: The rendered phase form of the catalog.
        term: The term of data/task_phase_defs.json.
        headers: The headers of the name, the stored names and the definition.
    """
    terms = phase.terms
    key = term["key"]
    anchor = vocab_anchor("working", key)
    stored_key = _here(terms.stored_key_anchor(term), term["stored_as"]) if term.get("stored_as") else "-"
    where = ""
    if term.get("of_phase"):
        where = f", of the phase {_here(vocab_anchor('working', 'phase', term['of_phase']), term['of_phase'])}"
    elif term.get("game"):
        where = f", of the game type {_here(vocab_anchor('game', term['game']), term['game'])}"
    stands = f" It stands for the stored `{term['stored_as']}` ({stored_key})." if term.get("stored_as") else ""
    head = f'<span id="{anchor}"></span>**{terms.question(term)}** Key `{key}`{where}.{stands}\n\n'
    rows, anchors = [], []
    for value in term["values"]:
        value_anchor = vocab_anchor("working", key, value["value"])
        stored = ", ".join(_here(terms.stored_anchor(term, name), name) for name in value.get("stored_as") or [])
        rows.append(
            [
                _target(value_anchor, value["value"]),
                stored or "-",
                cell(terms.definition(term, value), "no written definition"),
            ]
        )
        anchors.append(value_anchor)
    return head + _use_table(headers, rows, anchors, phase) + "\n\n"


def _working_section(phase: PhasePages) -> str:
    """Return the section of the working names of the phase form, each beside the stored name it stands for.

    A term with answers of its own has a table of them; the terms without (a stored rule or
    facet shown under another name with its stored answers) share one table
    for each kind. The definitions are those of data/task_phase_defs.json; none is written here.

    Parameters:
        phase: The rendered phase form of the catalog.
    """
    terms = phase.terms
    here = _here

    parts = [
        "## Working names of the phase form\n\n",
        "Provisional (2026-12-30): every name and every definition here may change. The task pages\n"
        "write a form as a list of phases; the phases are in the section [Game phases](#game-phases).\n"
        "In a phase they name some things that are not stored, and show some\n"
        "stored terms under a working name; each is listed here beside the stored name it stands\n"
        "for. The source file is `data/task_phase_defs.json`.\n\n",
    ]
    for kind, heading in _WORKING_KINDS:
        mine = [t for t in phase.phase_defs["terms"] if t["kind"] == kind]
        if not mine:
            continue
        parts.append(f"### {heading}\n\n")
        plain = []
        for term in mine:
            key = term["key"]
            anchor = vocab_anchor("working", key)
            stored_key = here(terms.stored_key_anchor(term), term["stored_as"]) if term.get("stored_as") else "-"
            if not term.get("values"):
                asks = terms.question(term)
                if term.get("value_suffix"):
                    asks += f" Each answer is the stored value with `{term['value_suffix']}` added."
                plain.append(([_target(anchor, key), stored_key, cell(asks)], anchor))
                continue
            parts.append(_valued_term(phase, term, ["Working name", "Stands for", "Definition"]))
        if plain:
            rows, anchors = [row for row, _ in plain], [anchor for _, anchor in plain]
            parts.append(_use_table(["Working name", "Stands for", "What it asks"], rows, anchors, phase) + "\n\n")
    return "".join(parts)


def _simple_section(
    heading: str, intro: str, items: list[dict], key: str, column: str, phase: PhasePages | None = None, level: str = "##"
) -> str:
    """Return one section of vocabulary.md that is a single table of name and definition.

    Parameters:
        heading: The section heading.
        intro: The sentence under the heading.
        items: The vocabulary entries.
        key: The key of an entry that holds its name; also the anchor kind.
        column: The header of the name column.
        phase: The rendered phase form of the catalog, or None.
        level: The Markdown mark of the heading.
    """
    anchors = [vocab_anchor(key, i[key]) for i in items]
    rows = [[_target(anchor, i[key]), cell(i["definition"])] for anchor, i in zip(anchors, items, strict=True)]
    return f"{level} {heading}\n\n{intro}\n\n" + _use_table([column, "Definition"], rows, anchors, phase) + "\n\n"


def _answers_section(games: dict, phase: PhasePages | None = None) -> str:
    """Return the section on the list of answers: its parts with their values, then who has a game answer.

    Parameters:
        games: The loaded data/task_game_defs.json.
        phase: The rendered phase form of the catalog, or None.
    """
    answers = games["responses"]
    parts = [f"## Responses\n\n{answers['definition']}\n\n"]
    for p in answers["parts"]:
        # the label is itself a key and the form its value, so neither part has a key of its own
        key = "" if p["part"] in ("label", "form") else f" Key `{p['part']}`."
        text = " ".join(p[key] for key in ("definition", "note") if p.get(key))
        parts.append(
            f'<span id="{vocab_anchor("response", p["part"])}"></span>**{p["question"]}**{key}{" " + text if text else ""}\n\n'
        )
        if p.get("values"):
            anchors = [vocab_anchor("response", p["part"], v["value"]) for v in p["values"]]
            rows = [
                [_target(anchor, v["value"]), cell(v["definition"])] for anchor, v in zip(anchors, p["values"], strict=True)
            ]
            parts.append(_use_table(["Value", "Definition"], rows, anchors, phase) + "\n\n")
    names = {g["game_type"]: g["name"] for g in games["game_types"]}

    def link(game_type: str) -> str:
        return f'<a href="#{vocab_anchor("game", game_type)}">{names[game_type]}</a>'

    who = answers["game_response"]
    sometimes = [
        link(case["game_type"]) + (f" (when the rule `{case['rule']}` is not `{case['is_not']}`)" if case.get("rule") else "")
        for case in who["sometimes"]
    ]
    parts.append("**Which game types have a game response?**\n\n")
    parts.append(f"- Always: {'; '.join(link(g) for g in who['always'])}.\n")
    parts.append(f"- Sometimes: {'; '.join(sometimes)}.\n")
    parts.append(f"- Never: {'; '.join(link(g) for g in who['never'])}.\n\n")
    return "".join(parts)


def _task_md(t: dict) -> str:
    return f"[{t['canonical_name']}]({t['hedtsk_id']}.md)"


def _by_facet(facets: list[dict], tasks: list[dict]) -> str:
    """Return the Markdown of by_facet.md."""
    parts = [
        "# Tasks by facet\n\n",
        "For each facet value, the tasks whose base form carries it and, after them, the\n"
        "variants whose list for the facet is not the base form's. A facet that only the task\n"
        "models of papers carry is left out. The values are defined on the\n"
        "[game vocabulary](vocabulary.md) page.\n\n",
    ]
    for f in facets:
        fid = f["facet"]
        if fid in PAPER_ONLY_FACETS:
            continue
        parts.append(f"## {facet_label(fid)}\n\n{f['question']}\n\n")
        for v in f["values"]:
            value = v["value"]
            std = [_task_md(t) for t in tasks if value in (t.get("task_facets") or {}).get(fid, [])]
            var = [
                f'<a href="{t["hedtsk_id"]}.html#{variation_anchor(x["name"])}">{html.escape(t["canonical_name"])}: {html.escape(x["name"])}</a>'
                for t in tasks
                for x in t.get("variants") or []
                if value in (x.get("task_facets") or {}).get(fid, [])
                # a variation stores every facet list; it is listed where its list is its own
                and set(x["task_facets"][fid]) != set((t.get("task_facets") or {}).get(fid, []))
            ]
            line = f"- {vocab_link(value, vocab_anchor('facet', fid, value))}: "
            line += ", ".join(std) if std else "no task's base form"
            if var:
                line += f"; variants: {', '.join(var)}"
            parts.append(line + "\n")
        parts.append("\n")
    return "".join(parts).rstrip("\n") + "\n"
