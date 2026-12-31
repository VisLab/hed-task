"""Generate the task section of the site.

Files written:

- docs/tasks/index.md            the task landing page: what a task page holds, the
                                 families at a glance, and the two ways in
- docs/tasks/tasks_by_family.md        the catalog grouped by task family, one section
                                 per family; its toctree nests the family pages
- docs/tasks/families/<id>.md    one page per family, whose toctree nests its tasks
- docs/tasks/tasks_alphabetically.md   every task and every variation in name order, one
                                 sentence each; its toctree lists every task
- docs/tasks/hedtsk_*.md         one page per task: the base form, the processes, then
                                 each variation in a section of its own

The sections "Base form" and "Variations" of a task page are the phase form
(provisional, 2026-12-30). They are rendered by phase_form_pages.py from the task files
of phase_form.py, not from the stored records; this module adds what a task page has
besides them.

The vocabulary page and the by-facet listing under docs/tasks/ are written by
vocabulary_pages.py, and the index of base tasks (by_base_task.md), the catalog in phase
form and what is not written by phase_form_pages.py; the task index's toctree lists them.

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
from pathlib import Path

from generators.phase_form_pages import PROVISIONAL_LINE, PhasePages
from generators.utils import (
    REVIEW_NOTE,
    cell,
    citation_line,
    count_phrase,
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
    write_page,
)

ATLAS_TASK_URL = "https://www.cognitiveatlas.org/task/id/"


def generate(
    docs_dir: Path,
    tasks: list[dict],
    processes_by_id: dict[str, dict],
    families: list[dict],
    atlas_map: dict[str, dict] | None = None,
    brainmap_links: dict[str, list[str]] | None = None,
    atlas_variant_map: dict[str, list[dict]] | None = None,
    studies: dict[str, list[str]] | None = None,
    datasets: dict[str, list[dict]] | None = None,
    phase: PhasePages | None = None,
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
        studies: hedtsk_id -> list items naming the papers modeled as the task, from
            `paper_pages.study_lines`.
        datasets: hedtsk_id -> the rows of `dataset_records.rows` (from data/datasets.json and
            the paper models) that link a NEMAR dataset to the task, each with its `title` and
            `dataset_doi` from `dataset_records.titles`.
        phase: The rendered phase form of the catalog, for the sections "Base form" and
            "Variations" of every task page.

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
    if phase is None:
        raise ValueError("task_pages.generate needs the rendered phase form of the catalog")

    count = 0
    count += _write_task_index(tasks_dir, families, tasks_by_family, also_by_family, n_review)
    count += _write_by_family(tasks_dir, families, tasks_by_family, also_by_family, processes_by_id, family_by_id)
    for fam in families:
        fid = fam["family_id"]
        count += _write_family_page(tasks_dir, fam, tasks_by_family[fid], also_by_family[fid], family_by_id, processes_by_id)
    count += _write_alphabetical(tasks_dir, sorted_tasks)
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
            (studies or {}).get(task["hedtsk_id"], []),
            (datasets or {}).get(task["hedtsk_id"], []),
            phase,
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
    as text, variants as links to their sections on the task page.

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
        "name and aliases, a description, the base form of the task as a list of phases (the game and\n"
        "its rules, what is presented, what the player responds with, and what holds for the whole\n"
        "task, in the terms of the [game vocabulary](vocabulary.md)), the cognitive processes it\n"
        "engages, each of its variations written in full in a section of its own, and references.\n"
        "The phase form of the task pages is provisional (2026-12-30).\n\n",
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
        "- [Tasks by base task](by_base_task.md) is the index of the base tasks in name order, each with its\n"
        "  game, its base phases and the number of its variations.\n",
        "- [Tasks by family](tasks_by_family.md) lists every task under its family, with the\n  family's scope statement.\n",
        "- [Tasks alphabetically](tasks_alphabetically.md) lists every task and every variation in\n"
        "  name order, one sentence each, for when you know the name.\n",
        "- [Tasks by facet](by_facet.md) lists, for each facet value, the tasks and variants that carry it.\n",
        "- The [game vocabulary](vocabulary.md) defines every game type, rule, motivator, phase and facet\n"
        "  value used on the task pages, with the settings, the ways of combining games and the\n"
        "  working names of the phase form, and says how much each term is in use.\n",
        "- The [catalog in phase form](phase_form.md) has one row for each game and leads to a page for\n"
        "  each game: its tasks, and the variations that depart from their base form.\n",
        "- [What is not written](not_written.md) counts what the task pages leave open, by kind.\n\n",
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
                ("Tasks by base task", "by_base_task"),
                ("Tasks by family", "tasks_by_family"),
                ("Tasks alphabetically", "tasks_alphabetically"),
                ("Tasks by facet", "by_facet"),
                ("Game vocabulary", "vocabulary"),
                ("Catalog in phase form", "phase_form"),
                ("What is not written", "not_written"),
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
    """Write docs/tasks/tasks_alphabetically.md: every task and every variation in name order.

    One line each, under a heading per initial letter: the linked name, for a variation the
    task it belongs to, and one sentence (the first of the task's short definition or of
    the variation's note). A variation links to its section on its task's page. The page keeps the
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
                    f"- {link}, variation of [{name}]({tid}.md): {_first_sentence(var.get('note') or var.get('description', ''))}\n",
                )
            )
    entries.sort(key=lambda e: (e[0].casefold(), e[1]))
    n_variants = len(entries) - len(sorted_tasks)

    parts: list[str] = [
        "# Tasks alphabetically\n\n",
        f"All {len(sorted_tasks)} tasks and {n_variants} variations in name order, one sentence each. A\n"
        "variation links to its section on the page of its base task. [Tasks by base task](by_base_task.md)\n"
        "is the index of the base tasks alone, and [Tasks by family](tasks_by_family.md) groups the\n"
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


def _variations_section(
    task: dict,
    phase: PhasePages,
    processes_by_id: dict[str, dict],
    atlas_variant_map: dict[str, list[dict]],
) -> str:
    """Return "Variations": every attested form of the task, each in a section of its own.

    The variations are in the stored order, all on the same level, each written in full as
    a table of phases (see phase_form_pages.py). A section ends with the processes the
    variation engages beyond the base form's and with its Cognitive Atlas entries. No
    identifier is shown; the anchor of a section is made from the variation's name.

    Parameters:
        task: The task record.
        phase: The rendered phase form of the catalog.
        processes_by_id: Process records keyed by process_id.
        atlas_variant_map: Variant id -> the Atlas rows matched to it.
    """
    tid = task["hedtsk_id"]
    stored = {v["variant_id"]: v for v in task.get("variants", [])}
    parts = ["## Variations\n\n", phase.variations_intro(tid)]
    for var in phase.files[tid]["variations"]:
        extra = []
        added = []
        for pid in stored[var["id"]].get("hed_process_ids") or []:
            proc = processes_by_id.get(pid)
            added.append(process_link(pid, proc["process_name"], primary_category(proc), "tasks") if proc else f"`{pid}`")
        if added:
            extra.append(f"**Also engages:** {', '.join(added)}")
        atlas_links = [
            f"[{r['atlas_name']}]({ATLAS_TASK_URL}{r['atlas_id']})"
            + (f" ({r['match_type']} match)" if r["match_type"] != "exact" else "")
            for r in atlas_variant_map.get(var["id"], [])
        ]
        if atlas_links:
            extra.append(f"**Cognitive Atlas:** {', '.join(atlas_links)}")
        parts.append(phase.variation_section(tid, var, 3, extra))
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
    studies: list[str] | None = None,
    datasets: list[dict] | None = None,
    phase: PhasePages | None = None,
) -> int:
    """Write an individual task page docs/tasks/{hedtsk_id}.md.

    The page describes the task in general terms ("Base form": what defines
    it), then the processes, then its variations on an equal footing, each in a section of
    its own. The base form and the variations are in the phase form, which is provisional
    and is rendered by phase_form_pages.py. No identifier is shown; the MyST label at the
    top is for cross-references only.
    """
    hedtsk_id = task["hedtsk_id"]
    canonical_name = task["canonical_name"]
    aliases = task.get("aliases", [])
    variations = task.get("variants", [])
    hed_process_ids = task.get("hed_process_ids", [])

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

    parts.append(PROVISIONAL_LINE + "\n\n")
    parts.append(phase.base_form_section(hedtsk_id))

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
        parts.append(_variations_section(task, phase, processes_by_id, atlas_variant_map or {}))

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
