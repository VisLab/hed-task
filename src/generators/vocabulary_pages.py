"""Generate the game vocabulary page and the by-facet listing built on it.

Files written, all under docs/source/tasks/ (a generated path):

- vocabulary.md     every term a task page uses to model a task as a game, in the order
                    of the five parts of the model: the game types, the rules of each
                    game type with their defaults and values, the motivator questions,
                    the phases, and the eleven facets with their values, definitions and
                    HED tags; then the settings, the list of answers and the ways of
                    combining games
- by_facet.md       one section per facet, one line per value: the tasks whose base
                    form carries the value, then the variants that state it

The vocabulary comes from data/task_game_defs.json and data/task_facet_defs.json. Every
value on vocabulary.md has one stable anchor, from `vocab_anchor` in utils.py; the task
pages link to it. The task index's toctree (task_pages.py) lists both pages. The
listing of tasks by game type is by_base_task.md, written by task_pages.py.
"""

from __future__ import annotations

import html
from pathlib import Path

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


def generate(docs_dir: Path, data_dir: Path, tasks: list[dict]) -> int:
    """Write vocabulary.md and by_facet.md under docs/source/tasks/.

    Parameters:
        docs_dir: The docs/source/ root.
        data_dir: The data/ directory, for the two vocabulary files.
        tasks: Task records from data/task_details.json.

    Returns:
        The number of files written.
    """
    games = load_json(data_dir / "task_game_defs.json")
    facets = load_json(data_dir / "task_facet_defs.json")["facets"]
    tasks_dir = docs_dir / "tasks"
    by_name = sorted(tasks, key=lambda t: t["canonical_name"])
    write_page(tasks_dir / "vocabulary.md", _vocabulary(games, facets))
    write_page(tasks_dir / "by_facet.md", _by_facet(facets, by_name))
    return 2


# What a rule or setting flagged `replaced_by_answers` is shown with (provisional).
_REPLACED = "being replaced by the list of answers"


def _target(anchor: str, value: str) -> str:
    """Return a table cell that carries a value's anchor and shows the value."""
    return f'<span id="{anchor}"></span>`{value}`'


def _vocabulary(games: dict, facets: list[dict]) -> str:
    """Return the Markdown of vocabulary.md."""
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
        "## Game types\n\n",
    ]
    rows = [
        [
            _target(vocab_anchor("game", g["game_type"]), g["game_type"]),
            cell(g["name"]),
            cell(g["what_the_player_does"]),
            cell(g.get("boundary")),
        ]
        for g in games["game_types"]
    ]
    parts.append(table(["Game type", "Name", "What the player does", "Boundary"], rows) + "\n\n")

    parts.append("## Game rules\n\n")
    no_rules = [g["name"] for g in games["game_types"] if not g.get("rules")]
    parts.append(
        "Each game type has its own rules. A rule a task does not state takes its default; a\n"
        "task states a rule only to give another answer. "
        f"{count_phrase(len(no_rules), 'game type')} have no rules: {', '.join(no_rules)}.\n\n"
    )
    for g in games["game_types"]:
        if not g.get("rules"):
            continue
        parts.append(f"### {g['name']}\n\n")
        parts.append(f"Rules of the game type `{g['game_type']}`.\n\n")
        for r in g["rules"]:
            replaced = f"; {_REPLACED}" if r.get("replaced_by_answers") else ""
            parts.append(
                f'<span id="{vocab_anchor("rule", g["game_type"], r["rule"])}"></span>'
                f"**{r['question']}** Rule `{r['rule']}`, default `{r['default']}`{replaced}.\n\n"
            )
            rows = [
                [_target(vocab_anchor("rule", g["game_type"], r["rule"], v["value"]), v["value"]), cell(v["definition"])]
                for v in r["values"]
            ]
            parts.append(table(["Value", "Definition"], rows) + "\n\n")

    parts.append("## Game motivators\n\n")
    parts.append("Why the player tries. Every task answers the first question; the others are answered where they apply.\n\n")
    for m in games["motivators"]:
        required = " Every task answers it." if m.get("required") else ""
        parts.append(
            f'<span id="{vocab_anchor("motivator", m["key"])}"></span>**{m["question"]}** Key `{m["key"]}`.{required}\n\n'
        )
        rows = [
            [_target(vocab_anchor("motivator", m["key"], v["value"]), v["value"]), cell(v["definition"])] for v in m["values"]
        ]
        parts.append(table(["Value", "Definition"], rows) + "\n\n")

    parts.append(
        _simple_section(
            "Game phases",
            "Named parts of a game beyond the structure its game type already has, which a study\n"
            "reports separately. A task with no such part names no phase.",
            games["phases"],
            "phase",
            "Phase",
        )
    )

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
        parts.append(table(["Value", "Definition", "HED tags"], rows) + "\n\n")

    parts.append(
        _simple_section(
            "Settings",
            "Quantities a study chooses when it runs the game. A task model names them; a model of\n"
            "the task in one paper gives their values.",
            games["settings"],
            "setting",
            "Setting",
        )
    )
    parts.append(_answers_section(games))
    parts.append(
        _simple_section(
            "Ways of combining games",
            "How a second game is played alongside the main one.",
            games["combinations"],
            "how",
            "Way",
        )
    )
    return "".join(parts).rstrip("\n") + "\n"


def _simple_section(heading: str, intro: str, items: list[dict], key: str, column: str) -> str:
    """Return one section of vocabulary.md that is a single table of name and definition.

    Parameters:
        heading: The section heading.
        intro: The sentence under the heading.
        items: The vocabulary entries.
        key: The key of an entry that holds its name; also the anchor kind.
        column: The header of the name column.
    """
    rows = [
        [
            _target(vocab_anchor(key, i[key]), i[key]),
            cell(i["definition"]) + (f" ({_REPLACED})" if i.get("replaced_by_answers") else ""),
        ]
        for i in items
    ]
    return f"## {heading}\n\n{intro}\n\n" + table([column, "Definition"], rows) + "\n\n"


def _answers_section(games: dict) -> str:
    """Return the section on the list of answers: its parts with their values, then who has a game answer.

    Parameters:
        games: The loaded data/task_game_defs.json.
    """
    answers = games["answers"]
    parts = [f"## Answers\n\n{answers['definition']}\n\n"]
    for p in answers["parts"]:
        # the label is itself a key and the form its value, so neither part has a key of its own
        key = "" if p["part"] in ("label", "form") else f" Key `{p['part']}`."
        text = " ".join(p[key] for key in ("definition", "note") if p.get(key))
        parts.append(
            f'<span id="{vocab_anchor("answer", p["part"])}"></span>**{p["question"]}**{key}{" " + text if text else ""}\n\n'
        )
        if p.get("values"):
            rows = [
                [_target(vocab_anchor("answer", p["part"], v["value"]), v["value"]), cell(v["definition"])]
                for v in p["values"]
            ]
            parts.append(table(["Value", "Definition"], rows) + "\n\n")
    names = {g["game_type"]: g["name"] for g in games["game_types"]}

    def link(game_type: str) -> str:
        return f'<a href="#{vocab_anchor("game", game_type)}">{names[game_type]}</a>'

    who = answers["game_answer"]
    sometimes = [
        link(case["game_type"]) + (f" (when the rule `{case['rule']}` is not `{case['is_not']}`)" if case.get("rule") else "")
        for case in who["sometimes"]
    ]
    parts.append("**Which game types have a game answer?**\n\n")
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
