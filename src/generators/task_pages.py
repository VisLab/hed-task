"""Generate the task section of the site.

Files written:

- docs/tasks/index.md            the task landing page: what a task page holds, the
                                 families at a glance, and the two ways in
- docs/tasks/tasks_by_family.md        the catalog grouped by task family, one section
                                 per family; its toctree nests the family pages
- docs/tasks/families/<id>.md    one page per family, whose toctree nests its tasks
- docs/tasks/tasks_alphabetically.md   every task and every variant in name order, one
                                 sentence each; its toctree lists every task
- docs/tasks/by_base_task.md     every task under its game type: its base game
                                 described, then its variants linked
- docs/tasks/hedtsk_*.md         one page per task: a "Game model" block for the
                                 base form, the inclusion test, and the variants
                                 grouped by the game they play

The games are computed by paper_models.py (`catalog_games`, `game_key`): a variant's
game is made of its own rules, phases, combined games and extra answers. No
kind is stored on a variant; whether it plays the base game is computed.

The vocabulary page and the by-facet listing under docs/tasks/ are written by
vocabulary_pages.py; the task index's toctree lists them.

The document tree is Tasks > Tasks by family > family > task, and Tasks >
Tasks alphabetically > task. Each task page sits in two toctrees, which Sphinx allows
(it picks the first as the parent for prev/next links). The left sidebar shows only the
first two levels; a rule in docs/source/_static/custom.css hides the family and task
entries, and the right-hand contents menu of the two listing pages takes over from
there. Listing headings and sidebar labels drop a trailing "Task", "tasks" or "tests"
from a name; page titles keep it. See `_short_name`.

Families are defined in data/task_family_defs.tsv and each task lists its memberships; see
data/README.md. The assignment is validated in generate_docs.py before anything is
written, so this module can assume every task has exactly one known family.
"""

from __future__ import annotations

import html
import re
import sys
from collections import Counter
from pathlib import Path

from generators.utils import (
    REVIEW_NOTE,
    cell,
    citation_line,
    count_phrase,
    facet_label,
    pop_card,
    primary_category,
    primary_family,
    primary_membership,
    process_anchor,
    process_link,
    secondary_memberships,
    split_references,
    table,
    variation_anchor,
    vocab_anchor,
    vocab_label,
    vocab_link,
    write_page,
)
from paper_models import Vocabulary, answer_label, catalog_games, game_key, unmatched_answers

ATLAS_TASK_URL = "https://www.cognitiveatlas.org/task/id/"


def generate(
    docs_dir: Path,
    tasks: list[dict],
    processes_by_id: dict[str, dict],
    families: list[dict],
    atlas_map: dict[str, dict] | None = None,
    brainmap_links: dict[str, list[str]] | None = None,
    atlas_variant_map: dict[str, list[dict]] | None = None,
    game_defs: dict | None = None,
    studies: dict[str, list[str]] | None = None,
    vocab: Vocabulary | None = None,
    datasets: dict[str, list[dict]] | None = None,
) -> int:
    """Write the task index, the family pages, the two listings and the task pages.

    Parameters:
        docs_dir: The docs/source/ root.
        tasks: Task records from data/task_details.json, each with its `families`.
        processes_by_id: Process records keyed by process_id.
        families: Rows of data/task_family_defs.tsv, already sorted by `order`.
        atlas_map: Rows of data/mappings/hed_task_to_atlas.tsv keyed by hedtsk_id.
        brainmap_links: hedtsk_id -> the BrainMap lines of the task's "External links",
            from `crossref_brainmap_pages.task_page_links`.
        atlas_variant_map: Rows of data/mappings/atlas_task_to_hed.tsv matched exact or
            close at the variant level, keyed by hed_variant_id.
        game_defs: data/task_game_defs.json, for the game type names and the questions
            of the "Base form" section.
        studies: hedtsk_id -> list items naming the papers modeled as the task, from
            `paper_pages.study_lines`.
        vocab: The paper-model vocabulary over the same catalog, from which the game of
            every base form and variant is computed.
        datasets: hedtsk_id -> the rows of `dataset_records.rows` (from data/datasets.json and
            the paper models) that link a NEMAR dataset to the task, each with its `title` and
            `dataset_doi` from `dataset_records.titles`.

    Returns the number of files written.
    """
    tasks_dir = docs_dir / "tasks"
    sorted_tasks = sorted(tasks, key=lambda t: t["canonical_name"])
    family_of = {t["hedtsk_id"]: primary_family(t) for t in tasks}
    family_by_id = {f["family_id"]: f for f in families}
    tasks_by_family: dict[str, list[dict]] = {f["family_id"]: [] for f in families}
    # Secondary memberships, keyed by the family they cross-list into.
    also_by_family: dict[str, list[tuple[dict, dict]]] = {f["family_id"]: [] for f in families}
    for task in sorted_tasks:
        tasks_by_family[family_of[task["hedtsk_id"]]].append(task)
        for member in secondary_memberships(task, "families"):
            also_by_family[member["family_id"]].append((task, member))
    n_review = sum(1 for t in tasks for m in t["families"] if m.get("confidence") == "review")
    task_names = {t["hedtsk_id"]: t["canonical_name"] for t in tasks}
    games = _Games(vocab, game_defs or {}, task_names)

    count = 0
    count += _write_task_index(tasks_dir, families, tasks_by_family, also_by_family, n_review)
    count += _write_by_family(tasks_dir, families, tasks_by_family, also_by_family, processes_by_id, family_by_id)
    for fam in families:
        fid = fam["family_id"]
        count += _write_family_page(tasks_dir, fam, tasks_by_family[fid], also_by_family[fid], family_by_id, processes_by_id)
    count += _write_alphabetical(tasks_dir, sorted_tasks)
    count += _write_by_base_task(tasks_dir, sorted_tasks, game_defs or {}, games)
    for task in sorted_tasks:
        fam = family_by_id[family_of[task["hedtsk_id"]]]
        count += _write_task_page(
            tasks_dir,
            task,
            fam,
            family_by_id,
            processes_by_id,
            atlas_map or {},
            brainmap_links or {},
            atlas_variant_map or {},
            game_defs or {},
            task_names,
            (studies or {}).get(task["hedtsk_id"], []),
            games,
            (datasets or {}).get(task["hedtsk_id"], []),
        )
    return count


# ---------------------------------------------------------------------------
# Index and family pages
# ---------------------------------------------------------------------------


def _short_name(name: str) -> str:
    """Return the short display form of a task or family name.

    The short form drops a trailing " Task" (canonical task names), " tasks" or
    " tests" (family names). It is used for sidebar labels and for the headings of the
    task listings, where the page already says these are tasks. A
    name that ends some other way is left alone. Page titles,
    aliases and prose always use the full canonical name.

    Parameters:
        name: The canonical task name or the family name.
    """
    for suffix in (" Task", " tasks", " tests"):
        if name.endswith(suffix):
            return name[: -len(suffix)]
    return name


def _toctree(entries: list[tuple[str, str]], maxdepth: int) -> str:
    """Return a hidden toctree whose entries carry explicit sidebar titles.

    Parameters:
        entries: (sidebar title, document path) pairs.
        maxdepth: The toctree's maxdepth option.
    """
    lines = ["```{toctree}", ":hidden:", f":maxdepth: {maxdepth}", ""]
    lines += [f"{title} <{doc}>" for title, doc in entries]
    lines.append("```")
    return "\n".join(lines) + "\n"


def _entry_details(
    task: dict,
    link_prefix: str,
    processes_by_id: dict[str, dict],
    family_by_id: dict[str, dict],
    with_family: bool,
) -> str:
    """Return the one-sentence detail line of a listing entry, with pop-up counts.

    "Engages N processes. N aliases, N variants, also filed under N other families."
    Each count opens a card listing the items: processes and families as links, aliases
    as text, variants as links to their rows on the task page.

    Parameters:
        task: The task record.
        link_prefix: Path prefix from the page being written to the task pages.
        processes_by_id: Process records keyed by process_id, for names and anchors.
        family_by_id: Family definitions keyed by id.
        with_family: Whether to open with "Filed under <family>" (the alphabetical page).
    """
    tid = task["hedtsk_id"]
    proc_ids = task.get("hed_process_ids", [])
    proc_items = []
    for pid in proc_ids:
        proc = processes_by_id.get(pid)
        if proc is None:
            proc_items.append(html.escape(pid))
        else:
            href = f"{link_prefix}../processes/{primary_category(proc)}.html#{process_anchor(pid)}"
            proc_items.append(f'<a href="{href}">{html.escape(proc["process_name"])}</a>')
    engages = pop_card(count_phrase(len(proc_ids), "process", "processes"), proc_items)

    aliases = task.get("aliases", [])
    alias_part = (
        pop_card(count_phrase(len(aliases), "alias", "aliases"), [html.escape(a) for a in aliases])
        if aliases
        else "no aliases"
    )
    variants = task.get("variants", [])
    var_items = [
        f'<a href="{link_prefix}{tid}.html#{variation_anchor(v["name"])}">{html.escape(v["name"])}</a>' for v in variants
    ]
    var_part = pop_card(count_phrase(len(variants), "variant"), var_items) if variants else "no variants"
    also_items = [
        f'<a href="{link_prefix}families/{m["family_id"]}.html">{html.escape(family_by_id[m["family_id"]]["name"])}</a>'
        for m in secondary_memberships(task, "families")
    ]

    lead = ""
    if with_family:
        fam = family_by_id[primary_family(task)]
        lead = f"Filed under [{fam['name']}]({link_prefix}families/{fam['family_id']}.md). "
    sentence = f"{lead}Engages {engages}. {alias_part[0].upper()}{alias_part[1:]}, {var_part}"
    if also_items:
        sentence += (
            f", also filed under {pop_card(count_phrase(len(also_items), 'other family', 'other families'), also_items)}"
        )
    return sentence + "."


def _task_sections(
    fam_tasks: list[dict],
    link_prefix: str,
    level: int,
    processes_by_id: dict[str, dict],
    family_by_id: dict[str, dict],
) -> str:
    """Return one short section per task: a linked heading, the full short definition,
    and a detail line whose counts pop up the items (see `_entry_details`).

    The family listings used to be tables, which truncated the short definitions. A
    section per task shows the whole definition and puts every task in the page's
    right-hand contents menu.

    Parameters:
        fam_tasks: The tasks to list, in display order.
        link_prefix: Path prefix from the page being written to the task pages.
        level: Markdown heading level for each task.
        processes_by_id: Process records keyed by process_id.
        family_by_id: Family definitions keyed by id.
    """
    parts: list[str] = []
    for task in fam_tasks:
        name = _short_name(task["canonical_name"])
        parts.append(f"{'#' * level} [{name}]({link_prefix}{task['hedtsk_id']}.md)\n\n")
        details = _entry_details(task, link_prefix, processes_by_id, family_by_id, with_family=False)
        parts.append(f"{task.get('short_definition', '').strip()} {details}\n\n")
    return "".join(parts)


def _write_task_index(
    tasks_dir: Path,
    families: list[dict],
    tasks_by_family: dict[str, list[dict]],
    also_by_family: dict[str, list[tuple[dict, dict]]],
    n_review: int,
) -> int:
    """Write docs/tasks/index.md."""
    all_tasks = [t for v in tasks_by_family.values() for t in v]
    n_tasks = len(all_tasks)
    n_also = len({t["hedtsk_id"] for pairs in also_by_family.values() for t, _ in pairs})

    parts: list[str] = [
        "# Tasks\n\n",
        f"The task catalog holds {n_tasks} traditional cognitive and behavioral neuroscience tasks, the\n"
        "starting point of the HED task models. They were drawn from the Cognitive Atlas, with gaps\n"
        "filled from the literature, and each is modeled as a game. Each task page gives the canonical\n"
        "name and aliases, a description, the game model of the base form of the task (its game\n"
        "type, rules, motivators, phases and facets, in the terms of the\n"
        "[game vocabulary](vocabulary.md)), the inclusion test that decides whether an experiment is\n"
        "an instance of the task, its variants, the cognitive processes it engages, and references.\n"
        "[The task model](../task_model.md) explains the parts.\n\n",
        f"Tasks are filed under {len(families)} **task families** by what the participant does,\n"
        "not by which process the task is thought to measure. The list of cognitive processes covers that\n"
        "other axis, and the two cross-link. Families are organizational, not a hierarchy. Every\n"
        "task has one **primary** family, where its page is filed, and may be cross-listed under\n"
        f"others as a **secondary** member; {n_also} tasks are cross-listed at present. The\n"
        "assignments are curation decisions and are expected to change as the task catalog grows;\n"
        f"{n_review} memberships are marked `review`. The\n"
        "[task family assignment rules](../methods/task_criteria/06_task_family_assignment.md)\n"
        "say how families are assigned.\n\n",
        REVIEW_NOTE.format(unit="family") + "\n",
        "Ways in:\n\n",
        "- [Tasks by family](tasks_by_family.md) lists every task under its family, with the\n  family's scope statement.\n",
        "- [Tasks and variants alphabetically](tasks_alphabetically.md) lists every task and every\n"
        "  variant in name order, one sentence each, for when you know the name.\n",
        "- [Tasks by base task](by_base_task.md) lists every task under its game type, describes the\n"
        "  game its base form plays, and links its variants.\n",
        "- [Tasks by facet](by_facet.md) lists, for each facet value, the tasks and variants that carry it.\n",
        "- The [game vocabulary](vocabulary.md) defines every game type, rule, motivator, phase and facet\n"
        "  value used on the task pages, with the settings and the ways of combining games.\n\n",
        "## Families at a glance\n\n",
    ]

    rows = [
        [
            f"[{fam['name']}](families/{fam['family_id']}.md)",
            str(len(tasks_by_family[fam["family_id"]])),
            str(len(also_by_family[fam["family_id"]])) if also_by_family[fam["family_id"]] else "-",
        ]
        for fam in families
    ]
    parts.append(table(["Family", "Tasks filed", "Cross-listed"], rows))
    parts.append("\n\n")
    parts.append(
        _toctree(
            [
                ("Tasks by family", "tasks_by_family"),
                ("Tasks and variants alphabetically", "tasks_alphabetically"),
                ("Tasks by base task", "by_base_task"),
                ("Tasks by facet", "by_facet"),
                ("Game vocabulary", "vocabulary"),
            ],
            3,
        )
    )

    write_page(tasks_dir / "index.md", "".join(parts))
    return 1


def _write_by_family(
    tasks_dir: Path,
    families: list[dict],
    tasks_by_family: dict[str, list[dict]],
    also_by_family: dict[str, list[tuple[dict, dict]]],
    processes_by_id: dict[str, dict],
    family_by_id: dict[str, dict],
) -> int:
    """Write docs/tasks/tasks_by_family.md: one section per family, nesting the family pages.

    A family's section lists the tasks filed under it in full, then the tasks cross-listed
    into it as a short "Also filed here" list, each naming its own family and the reason.
    """
    parts: list[str] = [
        "# Tasks by family\n\n",
        f"The {len(families)} task families, each with its scope statement and the tasks filed\n"
        "under it. Every task is in exactly one family. The family pages repeat these entries\n"
        "and add the assignments marked for review. The [alphabetical list](tasks_alphabetically.md)\n"
        "has the same tasks, and their variants, in name order.\n\n",
        # The right-hand contents menu is this page's navigation: the families are always
        # listed, and a family's tasks unfold while that family is the current section.
        # Furo's scroll-spy marks the current heading's entry and its ancestors with
        # scroll-current, so a click on a family opens it. Page-specific, hence inline.
        "<style>\n"
        ".toc-tree li li > ul { display: none; }\n"
        ".toc-tree li li.scroll-current > ul { display: block; }\n"
        "</style>\n\n",
    ]
    for fam in families:
        fam_tasks = tasks_by_family[fam["family_id"]]
        parts.append(f"## [{fam['name']}](families/{fam['family_id']}.md)\n\n")
        parts.append(f"{fam['scope']}\n\n")
        parts.append(_task_sections(fam_tasks, "", 3, processes_by_id, family_by_id))
        also = also_by_family[fam["family_id"]]
        if also:
            parts.append("### Also filed here\n\n")
            for t, m in also:
                home = family_by_id[primary_family(t)]
                parts.append(
                    f"- [{_short_name(t['canonical_name'])}]({t['hedtsk_id']}.md), filed under "
                    f"[{home['name']}](families/{home['family_id']}.md): {m.get('rationale', '')}\n"
                )
            parts.append("\n")

    parts.append(_toctree([(_short_name(fam["name"]), f"families/{fam['family_id']}") for fam in families], 2))
    write_page(tasks_dir / "tasks_by_family.md", "".join(parts))
    return 1


def _write_family_page(
    tasks_dir: Path,
    fam: dict,
    fam_tasks: list[dict],
    also: list[tuple[dict, dict]],
    family_by_id: dict[str, dict],
    processes_by_id: dict[str, dict],
) -> int:
    """Write docs/tasks/families/<family_id>.md.

    Parameters:
        fam: The family definition.
        fam_tasks: Tasks filed under it (primary membership), in name order.
        also: (task, membership) pairs cross-listed here (secondary membership).
        family_by_id: Family definitions keyed by id, for naming a task's own family.
    """
    fid = fam["family_id"]

    def link(t: dict) -> str:
        return f"[{_short_name(t['canonical_name'])}](../{t['hedtsk_id']}.md)"

    review_rows: list[list[str]] = []
    for t in fam_tasks:
        m = primary_membership(t, "families")
        if m.get("confidence") == "review":
            review_rows.append([link(t), "filed here", cell(m.get("rationale", ""))])
    for t, m in also:
        if m.get("confidence") == "review":
            review_rows.append([link(t), "cross-listed", cell(m.get("rationale", ""))])

    summary = f"This family contains {len(fam_tasks)} tasks"
    summary += f" and cross-lists {len(also)} more.\n\n" if also else ".\n\n"
    parts: list[str] = [
        f"({fid})=\n",
        f"# {fam['name']}\n\n",
        f"{fam['scope']}\n\n",
        summary,
        _task_sections(fam_tasks, "../", 2, processes_by_id, family_by_id),
    ]

    if also:
        parts.append("## Also filed here\n\n")
        parts.append("These tasks are filed under another family and cross-listed here; the note says why.\n\n")
        rows = [
            [link(t), f"[{family_by_id[primary_family(t)]['name']}]({primary_family(t)}.md)", cell(m.get("rationale", ""))]
            for t, m in also
        ]
        parts.append(table(["Task", "Filed under", "Note"], rows))
        parts.append("\n\n")

    if review_rows:
        parts.append("## Marked for review\n\n")
        parts.append(REVIEW_NOTE.format(unit="family") + "\n")
        parts.append(table(["Task", "Membership", "Note"], review_rows))
        parts.append("\n\n")

    parts.append(_toctree([(_short_name(t["canonical_name"]), f"../{t['hedtsk_id']}") for t in fam_tasks], 1))

    write_page(tasks_dir / "families" / f"{fid}.md", "".join(parts))
    return 1


# Words that end in a period without ending a sentence.
_ABBREVIATIONS = ("e.g.", "i.e.", "vs.", "et al.", "cf.", "approx.", "etc.", "Fig.", "No.", "St.")


def _first_sentence(text: str) -> str:
    """Return the first sentence of `text`, or all of it when no sentence end is found.

    A sentence ends at ".", "!" or "?" followed by a space and a capital letter, an
    opening parenthesis or a quote, unless the period closes an abbreviation or an
    initial ("J.").

    Parameters:
        text: A definition or a note.
    """
    text = " ".join(text.split())
    for match in re.finditer(r"[.!?](?=\s+[A-Z(\"'])", text):
        head = text[: match.end()]
        if head.endswith(_ABBREVIATIONS) or re.search(r"\b[A-Z]\.$", head):
            continue
        return head
    return text


def _write_alphabetical(tasks_dir: Path, sorted_tasks: list[dict]) -> int:
    """Write docs/tasks/tasks_alphabetically.md: every task and every variant in name order.

    One line each, under a heading per initial letter: the linked name, for a variant the
    task it belongs to, and one sentence (the first of the task's short definition or of
    the variant's note). A variant links to its row on its task's page. The page keeps the
    toctree of the task pages, so that each task page sits under it as well as under its
    family.
    """
    entries: list[tuple[str, str]] = []
    for task in sorted_tasks:
        tid, name = task["hedtsk_id"], task["canonical_name"]
        entries.append((name, f"- [{name}]({tid}.md): {_first_sentence(task.get('short_definition', ''))}\n"))
        for var in task.get("variants", []):
            link = f'<a href="{tid}.html#{variation_anchor(var["name"])}">{html.escape(var["name"])}</a>'
            entries.append(
                (
                    var["name"],
                    f"- {link}, variant of [{name}]({tid}.md): {_first_sentence(var.get('note') or var.get('description', ''))}\n",
                )
            )
    entries.sort(key=lambda e: (e[0].casefold(), e[1]))
    n_variants = len(entries) - len(sorted_tasks)

    parts: list[str] = [
        "# Tasks and variants alphabetically\n\n",
        f"All {len(sorted_tasks)} tasks and {n_variants} variants in name order, one sentence each. A\n"
        "variant links to its row on its task's page. [Tasks by base task](by_base_task.md) lists\n"
        "the same variants under their task, and [Tasks by family](tasks_by_family.md) groups the\n"
        "tasks by family.\n\n",
    ]
    letter = ""
    for name, line in entries:
        initial = name[0].upper() if name[0].isalpha() else "0-9"
        if initial != letter:
            if letter:
                parts.append("\n")  # a blank line closes the previous letter's list
            parts.append(f"## {initial}\n\n")
            letter = initial
        parts.append(line)
    parts.append("\n")
    parts.append(_toctree([(_short_name(t["canonical_name"]), t["hedtsk_id"]) for t in sorted_tasks], 1))
    write_page(tasks_dir / "tasks_alphabetically.md", "".join(parts))
    return 1


def _write_by_base_task(tasks_dir: Path, sorted_tasks: list[dict], game_defs: dict, games: _Games) -> int:
    """Write docs/tasks/by_base_task.md: every task under its game type, with its variants.

    For each task: its base game's key, the tasks that play the same base game, a
    description of the base game built from the vocabulary (the answer of each rule that
    is not the default, the phases and the combined games), then its variants as links,
    each that plays another game followed by how that game differs from the base game.

    Parameters:
        sorted_tasks: The tasks in name order.
        game_defs: data/task_game_defs.json, for the game types in order.
        games: The computed games of the catalog.
    """
    parts: list[str] = [
        "# Tasks by base task\n\n",
        "Every task under the game type of its base form. Each task's entry describes the game\n"
        "its base form plays, in the terms of the [game vocabulary](vocabulary.md), and lists\n"
        "its variants. A variant that plays another game says how that game differs from the\n"
        "base game; the others play the base game and change only how it is delivered, what\n"
        "motivates the player, or the processes named. [The task model](../task_model.md)\n"
        "explains the parts.\n\n",
    ]
    for g in game_defs.get("game_types", []):
        gt = g["game_type"]
        members = [t for t in sorted_tasks if t["game_type"] == gt]
        parts.append(f"## {g['name']}\n\n")
        link = vocab_link(gt, vocab_anchor("game", gt))
        parts.append(f"{g['what_the_player_does']} Game type {link}; {count_phrase(len(members), 'task')}.\n\n")
        for task in members:
            tid = task["hedtsk_id"]
            parts.append(f"### [{_short_name(task['canonical_name'])}]({tid}.md)\n\n")
            parts.append(games.base_description(task) + "\n\n")
            for var in task.get("variants", []):
                line = f'- <a href="{tid}.html#{variation_anchor(var["name"])}">{html.escape(var["name"])}</a>'
                changes = games.changes(var["variant_id"], tid, linked=True)
                if changes:
                    line += f" - another game: {'; '.join(changes)}"
                parts.append(line + "\n")
            if task.get("variants"):
                parts.append("\n")
    write_page(tasks_dir / "by_base_task.md", "".join(parts).rstrip("\n") + "\n")
    return 1


class _Games:
    """The computed games of the catalog's base forms and variants, and their wording.

    Parameters:
        vocab: The paper-model vocabulary over the catalog.
        game_defs: data/task_game_defs.json, for the questions and value definitions.
        task_names: Task id -> canonical name, for combined games that name a task.
    """

    def __init__(self, vocab: Vocabulary | None, game_defs: dict, task_names: dict[str, str]) -> None:
        if vocab is None:
            raise ValueError("task_pages.generate needs the paper-model vocabulary to compute the games")
        self.games = catalog_games(vocab)
        self.keys = {rid: game_key(vocab, game) for rid, game in self.games.items()}
        self.task_names = task_names
        self.questions = {
            (g["game_type"], r["rule"]): r["question"] for g in game_defs.get("game_types", []) for r in g.get("rules", [])
        }
        self.definitions = {
            (g["game_type"], r["rule"], v["value"]): v["definition"]
            for g in game_defs.get("game_types", [])
            for r in g.get("rules", [])
            for v in r.get("values", [])
        }
        self.replaced_rules = vocab.replaced_rules
        self.defaults = {gt: {rule: d for rule, (d, _) in rules.items()} for gt, rules in vocab.rules.items()}
        self.base_ids = {rid for rid in self.games if rid.startswith("hedtsk_")}
        # The order of the vocabulary files, in which a page lists rules, motivators and facets.
        self.rule_order = {gt: {r: i for i, r in enumerate(rules)} for gt, rules in vocab.rules.items()}
        self.motivator_order = {m: i for i, m in enumerate(vocab.motivators)}
        self.facet_order = {f: i for i, f in enumerate(vocab.facets)}

    def same_base_game(self, tid: str) -> list[str]:
        """Return the other tasks whose base form plays the same game as `tid`'s."""
        return sorted((o for o in self.base_ids if o != tid and self.keys[o] == self.keys[tid]), key=self.task_names.get)

    def _combined_name(self, what: str, linked: bool) -> str:
        if what.startswith("hedtsk_"):
            name = self.task_names.get(what, what)
            return f"[{name}]({what}.md)" if linked else name
        return vocab_link(what, vocab_anchor("game", what)) if linked else vocab_label(what)

    def changes(self, rid: str, tid: str, linked: bool) -> list[str]:
        """Return how the game of record `rid` differs from the base game of task `tid`.

        One phrase per rule answer, phase list, combined game and extra answer that differs;
        empty when the record plays the base game.

        Parameters:
            rid: A variant id (or the task id itself).
            tid: The task.
            linked: Whether to link the values to the vocabulary page.
        """
        game, base = self.games[rid], self.games[tid]
        gt = game["game_type"]
        out = []
        for rule in sorted(game["rules"]):
            value, was = game["rules"][rule], base["rules"].get(rule)
            if value == was:
                continue
            shown = vocab_link(value, vocab_anchor("rule", gt, rule, value)) if linked else vocab_label(value)
            out.append(f"{vocab_label(rule)}: {shown} (base: {vocab_label(was or '')})")
        if game["phases"] != base["phases"]:
            shown = ", ".join(vocab_link(p, vocab_anchor("phase", p)) if linked else vocab_label(p) for p in game["phases"])
            out.append(f"phases: {shown}" if shown else "no phases")
        ours, theirs = Counter(game["combined_with"]), Counter(base["combined_with"])
        for (what, how), n in (ours - theirs).items():
            out.extend([f"combined with {self._combined_name(what, linked)} ({vocab_label(how)})"] * n)
        for (what, how), n in (theirs - ours).items():
            out.extend([f"without {self._combined_name(what, linked)} ({vocab_label(how)})"] * n)
        ours, theirs = unmatched_answers(game["extra_answers"], base["extra_answers"])
        out.extend(f"also asks for {_extra_answer(a, linked)}" for a in ours)
        out.extend(f"does not ask for {_extra_answer(a, linked)}" for a in theirs)
        return out

    def base_description(self, task: dict) -> str:
        """Return the paragraph that describes a task's base game on by_base_task.md."""
        tid, gt = task["hedtsk_id"], task["game_type"]
        game = self.games[tid]
        sentences = [f"Base game `{self.keys[tid]}`."]
        same = self.same_base_game(tid)
        if same:
            sentences.append("Same base game as " + ", ".join(f"[{self.task_names[o]}]({o}.md)" for o in same) + ".")
        stated = [r for r in sorted(game["rules"]) if game["rules"][r] != self.defaults.get(gt, {}).get(r)]
        for rule in stated:
            value = game["rules"][rule]
            definition = self.definitions.get((gt, rule, value), vocab_label(value))
            sentences.append(f"*{self.questions.get((gt, rule), vocab_label(rule))}* {definition}")
        if not stated and self.defaults.get(gt):
            sentences.append("Every rule takes the default of the game type.")
        if game["phases"]:
            sentences.append(
                "Played in phases: " + ", ".join(vocab_link(p, vocab_anchor("phase", p)) for p in game["phases"]) + "."
            )
        for c in task.get("combined_with") or []:
            sentences.append(f"Combined with: {_combined_line(c, self.task_names)}.")
        if game["extra_answers"]:
            sentences.append("Also asks for: " + ", ".join(_extra_answer(a, True) for a in game["extra_answers"]) + ".")
        return " ".join(sentences)


# ---------------------------------------------------------------------------
# Task pages
# ---------------------------------------------------------------------------


def _references(parts: list[str], heading: str, refs: list[dict]) -> None:
    citations = [citation_line(r) for r in refs if r.get("citation_string")]
    if not citations:
        return
    parts.append(f"## {heading}\n\n")
    for citation in citations:
        parts.append(f"- {citation}\n")
    parts.append("\n")


class _Questions:
    """The questions of data/task_game_defs.json, looked up by key.

    Parameters:
        game_defs: The loaded data/task_game_defs.json.
    """

    def __init__(self, game_defs: dict) -> None:
        self.rules = {
            (g["game_type"], r["rule"]): r["question"] for g in game_defs.get("game_types", []) for r in g.get("rules", [])
        }
        self.defaults = {
            (g["game_type"], r["rule"]): r["default"] for g in game_defs.get("game_types", []) for r in g.get("rules", [])
        }
        self.motivators = {m["key"]: m["question"] for m in game_defs.get("motivators", [])}
        self.game_names = {g["game_type"]: g["name"] for g in game_defs.get("game_types", [])}


def _values(values, anchor_of) -> str:
    """Return vocabulary values as comma-separated links to the vocabulary page.

    Parameters:
        values: One value or a list of values.
        anchor_of: A function from a value to its anchor (see `vocab_anchor`).
    """
    values = values if isinstance(values, list) else [values]
    return ", ".join(vocab_link(v, anchor_of(v)) for v in values)


def _combined_line(c: dict, task_names: dict[str, str]) -> str:
    """Return one combined game as "<how>, <game type or linked task>", then its note.

    Parameters:
        c: One entry of `combined_with`.
        task_names: Task id -> canonical name, for an entry that names a task.
    """
    how = vocab_link(c["how"], vocab_anchor("how", c["how"]))
    if "task" in c:
        other = f"[{task_names.get(c['task'], c['task'])}]({c['task']}.md)"
    else:
        other = vocab_link(c.get("game_type", ""), vocab_anchor("game", c.get("game_type", "")))
    note = f" ({c['note'].rstrip('.')})" if c.get("note") else ""
    return f"{how}, {other}{note}"


# The plain words for the values of an answer, by part (see `_answer_line`).
_ANSWER_WORDS = {
    "form": {
        "categories": "one of a set of categories",
        "ordered_scale": "one step on an ordered scale",
        "continuous": "a place on a continuous scale",
        "number": "a number",
        "free_response": "a free response",
    },
    "when": {
        "answer_each_item": "on each item",
        "answer_later": "asked later",
        "answer_when_probed": "when probed during the run",
    },
    "told": {
        "told_in_advance": "the player is told beforehand",
        "not_told_in_advance": "the player is not told beforehand",
        "not_stated": "whether the player is told beforehand is not stated",
    },
}


def _answer_word(part: str, value: str) -> str:
    return _ANSWER_WORDS[part].get(value, vocab_label(value))


def _extra_answer(answer: tuple[str, str], linked: bool) -> str:
    """Return an extra answer of a game, (label, when), as "<label> (<when>)"."""
    label, when = answer
    shown = vocab_link(label, vocab_anchor("answer", "label", label)) if linked else vocab_label(label)
    return f"{shown} ({_answer_word('when', when)})"


def _answer_line(asked: dict) -> str:
    """Return one line of a list of answers in plain words.

    "Game answer: one of 4 categories, on each item; the player is told beforehand."

    Parameters:
        asked: A line of a catalog record's `answers`.
    """
    label, options = answer_label(asked), asked.get("options")
    form = _answer_word("form", asked[label])
    if options and asked[label] == "categories":
        form = f"one of {options} categories" if options > 1 else "a single category"
    elif options:
        form = f"one step on a scale of {count_phrase(options, 'step')}"
    line = f'<a href="vocabulary.html#{vocab_anchor("answer", "label", label)}">{_capital(vocab_label(label))}</a>: {form}, '
    line += f"{_answer_word('when', asked['when'])}; {_answer_word('told', asked['told'])}."
    return line + (f" {asked['note']}" if asked.get("note") else "")


def _capital(text: str) -> str:
    """Return `text` with its first letter in upper case."""
    return text[:1].upper() + text[1:]


# The parts of the game model a record may state, in the order a page shows them. Each
# part is keyed (kind, name): a rule, a motivator question, a facet, or one of the
# list-valued parts, whose name is "".
_LIST_PARTS = ("settings", "phases", "combined_with")


def _stated_parts(record: dict) -> dict[tuple[str, str], object]:
    """Return the parts of the game model a record (base form or variation) states."""
    parts: dict[tuple[str, str], object] = {}
    for rule, value in (record.get("rules") or {}).items():
        parts[("rule", rule)] = value
    if "answers" in record:
        parts[("answers", "")] = record["answers"]
    for question, answer in (record.get("motivators") or {}).items():
        parts[("motivator", question)] = answer
    for facet, values in (record.get("task_facets") or {}).items():
        if values:
            parts[("facet", facet)] = values
    for kind in _LIST_PARTS:
        if record.get(kind):
            parts[(kind, "")] = record[kind]
    return parts


def _own_parts(variation: dict, task: dict, games: _Games) -> dict[tuple[str, str], object]:
    """Return the parts on which a variation differs from its base form: what a page shows.

    A variation stores every answer of its own. A page shows an answer only where it is
    not the base form's - or, for a rule the base form leaves open, not the default of the
    game type. Settings are stated by a variation only when it has its own. A rule that the
    list of answers replaces is left out of a variation that has the list.

    Parameters:
        variation: The variation record.
        task: The task record, which holds the base form.
        games: The computed games, for the rule defaults.
    """
    base = _stated_parts(task)
    defaults = games.defaults.get(task["game_type"], {})
    parts: dict[tuple[str, str], object] = {}
    replaced = games.replaced_rules.get(task["game_type"], set()) if "answers" in variation else set()
    for part, value in _stated_parts(variation).items():
        if part[0] == "rule" and part[1] in replaced:
            continue
        if part[0] == "settings":
            parts[part] = value
            continue
        was = base.get(part, defaults.get(part[1]) if part[0] == "rule" else None)
        if was is None or not _same(value, was):
            parts[part] = value
    return parts


def _same(a: object, b: object) -> bool:
    """Compare two stated answers; lists of names compare as sets."""
    if isinstance(a, list) and isinstance(b, list) and all(isinstance(x, str) for x in a + b):
        return set(a) == set(b)
    return a == b


def _part_lines(part: tuple[str, str], value: object, gt: str, task_names: dict[str, str]) -> list[str]:
    """Return the bullets of one stated part: one for each answer of a list of answers, else one."""
    if part[0] == "answers":
        return [_answer_line(asked) for asked in value] or ["No answer is asked."]
    return [_part_line(part, value, gt, task_names)]


def _part_line(part: tuple[str, str], value: object, gt: str, task_names: dict[str, str]) -> str:
    """Return one stated part as "<label>: <linked values>"."""
    kind, name = part
    if kind == "rule":
        return f"{_capital(vocab_label(name))}: {vocab_link(value, vocab_anchor('rule', gt, name, value))}"
    if kind == "motivator":
        return f"{_capital(vocab_label(name))}: {_values(value, lambda v: vocab_anchor('motivator', name, v))}"
    if kind == "facet":
        return f"{facet_label(name)}: {_values(value, lambda v: vocab_anchor('facet', name, v))}"
    if kind == "settings":
        return f"Settings: {_values(value, lambda v: vocab_anchor('setting', v))}"
    if kind == "phases":
        return f"Phases: {_values(value, lambda v: vocab_anchor('phase', v))}"
    return "Combined with: " + "; ".join(_combined_line(c, task_names) for c in value)


def _ordered(parts, games: _Games, gt: str) -> list[tuple[str, str]]:
    """Return part keys in page order: rules, answers, motivators, facets, then the list parts.

    Within a kind, the order of the vocabulary files.
    """
    rank = {"rule": 0, "answers": 1, "motivator": 2, "facet": 3, "settings": 4, "phases": 5, "combined_with": 6}
    within = {
        "rule": games.rule_order.get(gt, {}),
        "motivator": games.motivator_order,
        "facet": games.facet_order,
    }
    return sorted(parts, key=lambda p: (rank[p[0]], within.get(p[0], {}).get(p[1], 99), p[1]))


def _effective_rules(record: dict, gt: str, games: _Games) -> dict[str, str]:
    """Return a record's value of every rule of its game type.

    A variation stores them all; for a base form, a rule it does not state takes the default.
    A record that has a list of answers has no value of a rule that the list replaces.
    """
    rules = dict(games.defaults.get(gt, {}))
    rules.update(record.get("rules") or {})
    replaced = games.replaced_rules.get(gt, set()) if "answers" in record else set()
    return {rule: value for rule, value in rules.items() if rule not in replaced}


def _task_section(task: dict, variations: list[dict], questions: _Questions, task_names: dict[str, str], games: _Games) -> str:
    """Return "Base form": what every variation of the task has, as "Label: value" bullets.

    The bullets have the form of the "Variation differences" column of the variations
    table. A rule takes the base form's value, or else the value every variation has
    (stated or by default); a rule the variations answer differently, and a motivator only
    some of them state, reads "Depends on the variation". A rule whose value is "none"
    says nothing and is left out. The inclusion test follows: the variables an instance
    varies and the measures it records.

    Parameters:
        task: The task record, which holds the base form.
        variations: Its variations.
        questions: The game type names.
        task_names: Task id -> canonical name, for combined games that name a task.
        games: The computed games, for the rule defaults and the order of the vocabulary.
    """
    gt = task["game_type"]
    inclusion = task.get("inclusion_test") or {}
    base = _stated_parts(task)
    depends = "Depends on the variation"
    lines = []
    if inclusion.get("procedure"):
        lines.append(f"Does: {' '.join(inclusion['procedure'])}")
    if inclusion.get("comparison"):
        lines.append(f"Compares: {inclusion['comparison']}")
    name = questions.game_names.get(gt, vocab_label(gt))
    lines.append(f'Game type: <a href="vocabulary.html#{vocab_anchor("game", gt)}">{name}</a>')
    rule_values = [_effective_rules(v, gt, games) for v in variations] or [_effective_rules(task, gt, games)]
    rules = {r for values in rule_values for r in values}
    for rule in sorted(rules, key=lambda r: (games.rule_order.get(gt, {}).get(r, 99), r)):
        if ("rule", rule) in base:
            lines.append(_part_line(("rule", rule), base[("rule", rule)], gt, task_names))
            continue
        values = {values[rule] for values in rule_values if rule in values}
        if len(values) > 1:
            lines.append(f"{_capital(vocab_label(rule))}: {depends}")
        elif values != {"none"}:
            lines.append(_part_line(("rule", rule), values.pop(), gt, task_names))
    stated = [_own_parts(v, task, games) for v in variations]
    motivators = {p for s in stated for p in s if p[0] == "motivator"} | {p for p in base if p[0] == "motivator"}
    for part in _ordered(motivators, games, gt):
        if part in base:
            lines.append(_part_line(part, base[part], gt, task_names))
        else:
            lines.append(f"{_capital(vocab_label(part[1]))}: {depends}")
    for part in _ordered(base, games, gt):
        if part[0] not in ("rule", "motivator"):
            lines.extend(_part_lines(part, base[part], gt, task_names))
    if task.get("material"):
        lines.append(f"Material: {task['material']}")
    parts = [
        "## Base form\n\n",
        "What every variation of the task has. The terms of the game are defined in the\n"
        "[game vocabulary](vocabulary.md).\n\n",
        "".join(f"- {line}\n" for line in lines),
        "\n",
    ]
    if inclusion.get("manipulations") or inclusion.get("measurements"):
        parts.append("An experiment is an instance of the task when it has the base form, varies at least\n")
        parts.append("one of the variables and records at least one of the measures below.\n\n")
        for label, key in (("Varies", "manipulations"), ("Measures", "measurements")):
            if inclusion.get(key):
                parts.append(f"- {label}:\n" + "".join(f"  - {_capital(item.rstrip('.'))}\n" for item in inclusion[key]))
        parts.append("\n")
    return "".join(parts)


def _variations_section(
    task: dict,
    variations: list[dict],
    processes_by_id: dict[str, dict],
    atlas_variant_map: dict[str, list[dict]],
    task_names: dict[str, str],
    games: _Games,
) -> str:
    """Return "Variations": every attested form of the task, on an equal footing.

    One sentence names what every variation has beyond the base form. The table then has
    one row per variation, in name order: its name, its description, and as bullets its
    comparison, its value of every part that differs between the variations, and the
    processes it engages beyond the base form's. No identifier is shown; each row's anchor
    is made from the variation's name.

    Parameters:
        task: The task record.
        variations: Its variations.
        processes_by_id: Process records keyed by process_id.
        atlas_variant_map: Variant id -> the Atlas rows matched to it.
        task_names: Task id -> canonical name, for combined games that name a task.
        games: The computed games, for the rule defaults and the order of the vocabulary.
    """
    gt = task["game_type"]
    base = _stated_parts(task)
    stated = [_own_parts(v, task, games) for v in variations]
    keys = set().union(*stated) - set(base)
    common = {p for p in keys if all(p in s and _same(s[p], stated[0][p]) for s in stated)}
    differing = _ordered(keys - common, games, gt)

    parts = ["## Variations\n\n", "The forms of the task that studies use, each described in full.\n\n"]
    if common:
        who = "Every variation listed here" if len(variations) > 1 else "The variation"
        parts.append(f"{who} also has, beyond the base form:\n\n")
        for p in _ordered(common, games, gt):
            parts.extend(f"- {line}\n" for line in _part_lines(p, stated[0][p], gt, task_names))
        parts.append("\n")

    with_diffs = len(variations) > 1
    if with_diffs:
        parts.append("```{list-table}\n:widths: 20 40 40\n:header-rows: 1\n\n")
        parts.append("* - Variation\n  - Description\n  - Variation differences\n")
    else:
        parts.append("```{list-table}\n:widths: 25 75\n:header-rows: 1\n\n")
        parts.append("* - Variation\n  - Description\n")
    for v, s in sorted(zip(variations, stated, strict=True), key=lambda x: x[0]["name"].casefold()):
        parts.append(f'* - <span id="{variation_anchor(v["name"])}"></span>{v["name"]}\n')
        atlas_links = [
            f"[{r['atlas_name']}]({ATLAS_TASK_URL}{r['atlas_id']})"
            + (f" ({r['match_type']} match)" if r["match_type"] != "exact" else "")
            for r in atlas_variant_map.get(v["variant_id"], [])
        ]
        if atlas_links:
            parts.append(f"\n    Cognitive Atlas: {', '.join(atlas_links)}\n")
        parts.append(f"  - {v.get('description') or v.get('note', '')}\n")
        if not with_diffs:
            continue
        bullets = []
        if v.get("comparison"):
            bullets.append(f"Compares: {v['comparison']}")
        for part in differing:
            if part in s:
                bullets.extend(_part_lines(part, s[part], gt, task_names))
            elif part[0] == "rule" and not ("answers" in v and part[1] in games.replaced_rules.get(gt, set())):
                # The variation's answer is the default here; "none" says nothing.
                default = games.defaults.get(gt, {}).get(part[1])
                if default and default != "none":
                    bullets.append(_part_line(part, default, gt, task_names))
        added = []
        for pid in v.get("hed_process_ids") or []:
            proc = processes_by_id.get(pid)
            added.append(process_link(pid, proc["process_name"], primary_category(proc), "tasks") if proc else f"`{pid}`")
        if added:
            bullets.append(f"Also engages: {', '.join(added)}")
        parts.append("  - " + ("\n    ".join(f"- {b}" for b in bullets) if bullets else "-") + "\n")
    parts.append("```\n\n")
    return "".join(parts)


# How a NEMAR link was made (the `basis` of a row of `dataset_records.rows`): from the task
# model of the dataset's own paper, or a guess not yet checked against the dataset.
_DATASET_FROM_MODEL = ("own_paper",)
_DATASET_GUESSED = ("same_kind", "first_pass")


def _dataset_line(row: dict, variation_names: dict[str, str]) -> str:
    """Return one dataset as a list item: its title, then its DOI linked to doi.org.

    A dataset without a DOI shows its NEMAR number, linked to its NEMAR page.
    """
    title = row.get("title") or row["dataset_id"]
    doi = row.get("dataset_doi") or ""
    if doi:
        line = f"- {title}: [{doi}](https://doi.org/{doi})"
    else:
        line = f"- {title}: [{row['dataset_id']}](https://nemar.org/dataexplorer/detail?dataset_id={row['dataset_id']})"
    name = variation_names.get(row.get("hed_variant_id") or "")
    if name:
        line += f" (variation [{name}](#{variation_anchor(name)}))"
    return line + "\n"


def _datasets_part(rows: list[dict], variations: list[dict]) -> str:
    """Return the "Datasets" part of the external links: the NEMAR datasets with the task.

    Datasets whose link comes from a task model come first; links that are still guesses
    follow under their own heading. Each list is in dataset order.

    Parameters:
        rows: The task's rows of `dataset_records.rows`, with title and DOI.
        variations: The task's variations, to name the one a dataset runs.
    """
    names = {v["variant_id"]: v["name"] for v in variations}
    modeled = sorted((r for r in rows if r.get("basis") in _DATASET_FROM_MODEL), key=lambda r: r["dataset_id"])
    guessed = sorted((r for r in rows if r.get("basis") in _DATASET_GUESSED), key=lambda r: r["dataset_id"])
    if not modeled and not guessed:
        return ""
    parts = ["### Datasets\n\n"]
    if modeled:
        parts.append("Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:\n\n")
        parts.extend(_dataset_line(r, names) for r in modeled)
        parts.append("\n")
    if guessed:
        parts.append("Datasets that may run the task, not yet checked:\n\n")
        parts.extend(_dataset_line(r, names) for r in guessed)
        parts.append("\n")
    return "".join(parts)


def _write_task_page(
    tasks_dir: Path,
    task: dict,
    fam: dict,
    family_by_id: dict[str, dict],
    processes_by_id: dict[str, dict],
    atlas_map: dict[str, dict],
    brainmap_links: dict[str, list[str]] | None = None,
    atlas_variant_map: dict[str, list[dict]] | None = None,
    game_defs: dict | None = None,
    task_names: dict[str, str] | None = None,
    studies: list[str] | None = None,
    games: _Games | None = None,
    datasets: list[dict] | None = None,
) -> int:
    """Write an individual task page docs/tasks/{hedtsk_id}.md.

    The page describes the task in general terms ("Base form": what defines
    it), then the processes, then its variations on an equal footing. No identifier is
    shown; the MyST label at the top is for cross-references only.
    """
    hedtsk_id = task["hedtsk_id"]
    canonical_name = task["canonical_name"]
    aliases = task.get("aliases", [])
    variations = task.get("variants", [])
    hed_process_ids = task.get("hed_process_ids", [])
    questions = _Questions(game_defs or {})

    # The curated mapping in data/mappings/ is the only Atlas cross-reference. Task
    # records no longer carry an atlas_id of their own; that field produced dead links
    # and links to the wrong paradigm, and was removed.
    atlas_row = atlas_map.get(hedtsk_id) or {}
    atlas_id = atlas_row.get("atlas_id") or ""
    atlas_name = atlas_row.get("atlas_name") or ""
    atlas_match = atlas_row.get("match_type") or ""

    parts: list[str] = []
    parts.append(f"({hedtsk_id})=\n")
    parts.append(f"# {canonical_name}\n\n")
    family_line = f"**Family:** [{fam['name']}](families/{fam['family_id']}.md)"
    also = [family_by_id[m["family_id"]] for m in secondary_memberships(task, "families")]
    if also:
        family_line += " (also " + ", ".join(f"[{f['name']}](families/{f['family_id']}.md)" for f in also) + ")"
    parts.append(family_line + "\n\n")
    if aliases:
        parts.append(f"**Also known as:** {', '.join(aliases)}\n\n")
    parts.append(f"{task.get('description', '')}\n\n")

    parts.append(_task_section(task, variations, questions, task_names or {}, games))

    if hed_process_ids:
        parts.append("## Cognitive processes\n\n")
        lead = "Every variation of the task is designed to engage:" if variations else "The task is designed to engage:"
        parts.append(f"{lead}\n\n")
        for pid in hed_process_ids:
            proc = processes_by_id.get(pid)
            if proc is None:
                print(
                    f"WARNING: process '{pid}' referenced by task '{hedtsk_id}' not found in process_details.json",
                    file=sys.stderr,
                )
                parts.append(f"- `{pid}`\n")
            else:
                parts.append(f"- {process_link(pid, proc['process_name'], primary_category(proc), 'tasks')}\n")
        parts.append("\n")
        if any(v.get("hed_process_ids") for v in variations):
            parts.append("Each variation lists the further processes it engages.\n\n")

    if variations:
        parts.append(_variations_section(task, variations, processes_by_id, atlas_variant_map or {}, task_names or {}, games))

    if studies:
        parts.append("## Studies compared with this task\n\n")
        parts.extend(f"- {line}\n" for line in studies)
        parts.append("\n")

    key_refs, further_refs = split_references(task)
    _references(parts, "Key references", key_refs)
    _references(parts, "Further references", further_refs)

    # The BrainMap lines name the classes matched exact or close to this task; related
    # and undecided matches are comparison-page facts, left to the mapping pages.
    brainmap_line = "".join(f"- BrainMap: {line}\n\n" for line in (brainmap_links or {}).get(hedtsk_id, []))

    dataset_part = _datasets_part(datasets or [], variations)
    if atlas_id or brainmap_line or dataset_part:
        parts.append("## External links\n\n")
    if atlas_id:
        label = atlas_name or "Cognitive Atlas entry"
        qualifier = f" ({atlas_match} match)" if atlas_match and atlas_match != "exact" else ""
        parts.append(f"- Cognitive Atlas: [{label}]({ATLAS_TASK_URL}{atlas_id}){qualifier}\n\n")
    parts.append(brainmap_line)
    parts.append(dataset_part)

    write_page(tasks_dir / f"{hedtsk_id}.md", "".join(parts))
    return 1
