"""Generate the BrainMap and CogPO mapping fragments in docs/source/_generated/.

The source of record is data/brainmap_class_map.json: one entry per BrainMap paradigm
class, and one per CogPO paradigm class that BrainMap no longer has, each matched to a
task or variant of the Catalog (or to nothing). Both directions of the mapping are
generated from it, so they cannot disagree:

- brainmap_to_catalog_*.md   one row per entry
- catalog_to_brainmap_*.md   one row per catalog task, with every entry that names it

Each direction has three sections, each its own fragment, in this order:

- settled       provisional or decided entries (review "draft" or "decided")
- undecided     entries with an open question for the curator (review "question")
- out_of_scope  entries whose would_need is out_of_scope

An open question wins over out of scope: an out-of-scope entry with a question is
undecided, since its scope is not settled either.

Other fragments: one sentence of section counts per direction, a table of the classes by
what they are and how well they match, and one sentence on how CogPO's classes carry over
to BrainMap's. Links inside a fragment are relative to the including page
(docs/source/cogpo/).

The module also holds the checks that src/generate_docs.py runs on the JSON before
anything is written, and the per-task links that the task pages show.
"""

from __future__ import annotations

import collections
import urllib.parse
from pathlib import Path

from generators.utils import cell as _cell
from generators.utils import load_json, variation_anchor, write_page
from generators.utils import table as _table

GROUP_ORDER = ["paradigm", "broad_class", "single_act", "stimulus_class", "motor_act", "physiological", "imaging_protocol"]
GROUP_LABELS = {
    "paradigm": "Paradigm",
    "broad_class": "Family of paradigms",
    "single_act": "Single act or viewing condition",
    "stimulus_class": "Stimulus class",
    "motor_act": "Motor act",
    "physiological": "Physiological procedure or state",
    "imaging_protocol": "Imaging protocol",
}
MATCH_TYPES = ("exact", "close", "related", "none")
WOULD_NEED_LABELS = {
    "new_task": "a new task",
    "new_variant": "a new variation",
    "game_or_facet": "a game type or facet, not a task",
    "out_of_scope": "nothing: out of scope",
}
REVIEW_LABELS = {"draft": "provisional", "decided": "decided"}
COGPO_LINK_LABELS = {"brainmap_definition": "by BrainMap's definition", "guess": "a guess"}
SECTIONS = ("settled", "undecided", "out_of_scope")

# A CogPO class is readable online only on the CogPO wiki, whose TLS certificate is
# invalid, so the link is plain http.
COGPO_WIKI_URL = "http://www.wiki.cogpo.org/index.php?title="


# ---------------------------------------------------------------------------
# Rules shared by the checks, the pages and the tests
# ---------------------------------------------------------------------------


def section(entry: dict) -> str:
    """Return the page section an entry belongs to: settled, undecided or out_of_scope.

    Parameters:
        entry: One entry of data/brainmap_class_map.json.
    """
    if entry["review"] == "question":
        return "undecided"
    if entry["would_need"] == "out_of_scope":
        return "out_of_scope"
    return "settled"


def entry_name(entry: dict) -> str:
    """Return the name an entry is shown under: its BrainMap class, or its CogPO class."""
    return entry["brainmap_class"] or entry["cogpo"][0]["cogpo_label"]


def task_links(entry: dict, variant_parent: dict[str, str]) -> list[tuple[str, str, str]]:
    """Return every catalog task an entry names, as (hedtsk_id, role, hed_variant_id).

    The role is the entry's match type for its primary target and "also" for each further
    candidate; a variant named under `also` counts for its task.

    Parameters:
        entry: One entry of data/brainmap_class_map.json.
        variant_parent: hed_variant_id -> hedtsk_id.
    """
    links = []
    if entry["hedtsk_id"]:
        links.append((entry["hedtsk_id"], entry["match_type"], entry["hed_variant_id"] or ""))
    for other in entry["also"]:
        if other.startswith("hedvar_"):
            links.append((variant_parent[other], "also", other))
        else:
            links.append((other, "also", ""))
    return links


def cogpo_classes(cogpo_summary: dict) -> dict[str, str]:
    """Return every CogPO paradigm class as id -> label, the wiki-only ones keyed by title."""
    classes = {p["id"]: p["label"] for p in cogpo_summary["paradigms"]}
    classes.update({p["title"]: p["label"] for p in cogpo_summary["paradigm_comparison"]["wiki_only"]})
    return classes


def validate(class_map: dict, brainmap_summary: dict, cogpo_summary: dict, tasks: list[dict]) -> list[str]:
    """Check data/brainmap_class_map.json against the catalog and the two vocabularies.

    The schema has already checked each entry's shape. These are the checks across files
    and across fields. Returns one message per problem; an empty list means consistent.

    Parameters:
        class_map: data/brainmap_class_map.json.
        brainmap_summary: data/brainmap_summary.json.
        cogpo_summary: data/cogpo_summary.json.
        tasks: data/task_details.json.
    """
    problems: list[str] = []
    task_ids = {t["hedtsk_id"] for t in tasks}
    variant_parent = {v["variant_id"]: t["hedtsk_id"] for t in tasks for v in t.get("variants") or []}
    cogpo = cogpo_classes(cogpo_summary)
    brainmap = [c["name"] for c in brainmap_summary["paradigm_classes"]]
    seen_brainmap: collections.Counter = collections.Counter()
    seen_cogpo: set[str] = set()
    cogpo_only: collections.Counter = collections.Counter()

    for entry in class_map["entries"]:
        where = f"brainmap_class_map.json: {entry_name(entry)}"
        if entry["brainmap_class"] is not None:
            seen_brainmap[entry["brainmap_class"]] += 1
        for link in entry["cogpo"]:
            seen_cogpo.add(link["cogpo_id"])
            if link["cogpo_id"] not in cogpo:
                problems.append(f"{where}: unknown CogPO class {link['cogpo_id']!r}")
            elif cogpo[link["cogpo_id"]] != link["cogpo_label"]:
                problems.append(
                    f"{where}: CogPO {link['cogpo_id']} is {cogpo[link['cogpo_id']]!r}, not {link['cogpo_label']!r}"
                )
            if (link["link"] == "cogpo_only") != (entry["brainmap_class"] is None):
                problems.append(f"{where}: a cogpo_only link belongs exactly to an entry with no BrainMap class")
            if link["link"] == "cogpo_only":
                cogpo_only[link["cogpo_id"]] += 1
        if entry["brainmap_class"] is None and len(entry["cogpo"]) != 1:
            problems.append(f"{where}: an entry with no BrainMap class names exactly one CogPO class")

        target = entry["hedtsk_id"]
        if target and target not in task_ids:
            problems.append(f"{where}: unknown task {target}")
        variant = entry["hed_variant_id"]
        if variant:
            if variant not in variant_parent:
                problems.append(f"{where}: unknown variant {variant}")
            elif variant_parent[variant] != target:
                problems.append(f"{where}: variant {variant} belongs to {variant_parent[variant]}, not {target}")
        if (entry["match_type"] == "none") != (target is None):
            problems.append(f"{where}: an entry has a task exactly when its match type is not none")
        expected_level = None if target is None else ("variant" if variant else "task")
        if entry["match_level"] != expected_level:
            problems.append(f"{where}: match_level should be {expected_level}")
        if (entry["match_type"] in ("related", "none")) != (entry["would_need"] is not None):
            problems.append(f"{where}: would_need is set exactly for related and none entries")
        for other in entry["also"]:
            if other.startswith("hedvar_") and other not in variant_parent:
                problems.append(f"{where}: unknown variant {other} in also")
            if other.startswith("hedtsk_") and other not in task_ids:
                problems.append(f"{where}: unknown task {other} in also")
            if other in (target, variant):
                problems.append(f"{where}: {other} is both the target and in also")

    for name in brainmap:
        if seen_brainmap[name] != 1:
            problems.append(f"brainmap_class_map.json: BrainMap class {name!r} has {seen_brainmap[name]} entries, not 1")
    for name in set(seen_brainmap) - set(brainmap):
        problems.append(f"brainmap_class_map.json: {name!r} is not a class in brainmap_summary.json")
    for cid in sorted(set(cogpo) - seen_cogpo):
        problems.append(f"brainmap_class_map.json: CogPO class {cid} ({cogpo[cid]}) appears in no entry")
    for cid, n in cogpo_only.items():
        if n > 1:
            problems.append(f"brainmap_class_map.json: CogPO class {cid} has {n} entries of its own")
    return problems


# ---------------------------------------------------------------------------
# Links and cells
# ---------------------------------------------------------------------------


class _Names:
    """Names and link targets for classes, tasks and variants."""

    def __init__(self, brainmap_summary: dict, cogpo_summary: dict, tasks: list[dict]):
        base = brainmap_summary["source"]["page_base"]
        self.brainmap_url = {c["name"]: base + c["page"] for c in brainmap_summary["paradigm_classes"]}
        self.definition = {c["name"]: c["definition"] for c in brainmap_summary["paradigm_classes"]}
        self.cogpo_wiki = {p["id"]: p["wiki"]["title"] for p in cogpo_summary["paradigms"] if p.get("wiki")}
        self.cogpo_wiki.update({p["title"]: p["title"] for p in cogpo_summary["paradigm_comparison"]["wiki_only"]})
        cogpo_defs = {p["id"]: p["definition"] for p in cogpo_summary["paradigms"]}
        cogpo_defs.update({p["title"]: p["definition"] for p in cogpo_summary["paradigm_comparison"]["wiki_only"]})
        self.cogpo_definition = cogpo_defs
        self.task_name = {t["hedtsk_id"]: t["canonical_name"] for t in tasks}
        self.variant_name = {v["variant_id"]: v["name"] for t in tasks for v in t.get("variants") or []}
        self.variant_parent = {v["variant_id"]: t["hedtsk_id"] for t in tasks for v in t.get("variants") or []}

    def entry_link(self, entry: dict) -> str:
        name = entry_name(entry)
        if entry["brainmap_class"]:
            return f"[{_cell(name)}]({self.brainmap_url[name]})"
        return self.cogpo_link(entry["cogpo"][0]["cogpo_id"], name) + " (CogPO only)"

    def entry_definition(self, entry: dict) -> str:
        if entry["brainmap_class"]:
            return _cell(self.definition[entry["brainmap_class"]])
        return _cell(self.cogpo_definition.get(entry["cogpo"][0]["cogpo_id"], ""))

    def cogpo_link(self, cogpo_id: str, label: str) -> str:
        title = self.cogpo_wiki.get(cogpo_id)
        if not title:
            return _cell(label)
        return f"[{_cell(label)}]({COGPO_WIKI_URL}{urllib.parse.quote(title, safe='')})"

    def cogpo_cell(self, entry: dict) -> str:
        if entry["brainmap_class"] is None:
            return "-"
        parts = []
        for c in entry["cogpo"]:
            text = self.cogpo_link(c["cogpo_id"], c["cogpo_label"])
            if c["link"] in COGPO_LINK_LABELS:
                text += f" ({COGPO_LINK_LABELS[c['link']]})"
            parts.append(text)
        return "; ".join(parts) or "-"

    def task_link(self, hedtsk_id: str) -> str:
        return f"[{_cell(self.task_name[hedtsk_id])}](../tasks/{hedtsk_id}.md)"

    def target(self, hedtsk_id: str | None, hed_variant_id: str | None) -> str:
        if not hedtsk_id:
            return "-"
        text = self.task_link(hedtsk_id)
        if hed_variant_id:
            vname = self.variant_name[hed_variant_id]
            text += f" (variation [{_cell(vname)}](../tasks/{hedtsk_id}.md#{variation_anchor(vname)}))"
        return text

    def also(self, entry: dict) -> str:
        items = []
        for other in entry["also"]:
            if other.startswith("hedvar_"):
                items.append(self.target(self.variant_parent[other], other))
            else:
                items.append(self.task_link(other))
        return "; ".join(items) or "-"


def _match_cell(entry: dict) -> str:
    text = entry["match_type"]
    if entry["would_need"] and entry["would_need"] != "out_of_scope":
        text += f"; would need {WOULD_NEED_LABELS[entry['would_need']]}"
    return text


def _sort_key(entry: dict) -> tuple:
    return (GROUP_ORDER.index(entry["group"]), entry_name(entry).lower())


# ---------------------------------------------------------------------------
# Fragments
# ---------------------------------------------------------------------------


def _class_tables(entries: list[dict], names: _Names) -> dict[str, str]:
    by_section = {s: sorted((e for e in entries if section(e) == s), key=_sort_key) for s in SECTIONS}
    settled = _table(
        [
            "BrainMap class",
            "What it is",
            "BrainMap definition",
            "CogPO class",
            "Match",
            "Catalog task",
            "Also",
            "Review",
            "Note",
        ],
        [
            [
                names.entry_link(e),
                GROUP_LABELS[e["group"]],
                names.entry_definition(e),
                names.cogpo_cell(e),
                _match_cell(e),
                names.target(e["hedtsk_id"], e["hed_variant_id"]),
                names.also(e),
                REVIEW_LABELS[e["review"]],
                _cell(e["notes"]),
            ]
            for e in by_section["settled"]
        ],
    )
    undecided = _table(
        ["BrainMap class", "What it is", "BrainMap definition", "CogPO class", "Current answer", "Question"],
        [
            [
                names.entry_link(e),
                GROUP_LABELS[e["group"]],
                names.entry_definition(e),
                names.cogpo_cell(e),
                f"{_match_cell(e)}: {names.target(e['hedtsk_id'], e['hed_variant_id'])}",
                _cell(e["question"]),
            ]
            for e in by_section["undecided"]
        ],
    )
    out_of_scope = _table(
        ["BrainMap class", "What it is", "BrainMap definition", "CogPO class", "Nearest catalog task", "Note"],
        [
            [
                names.entry_link(e),
                GROUP_LABELS[e["group"]],
                names.entry_definition(e),
                names.cogpo_cell(e),
                names.target(e["hedtsk_id"], e["hed_variant_id"]),
                _cell(e["notes"]),
            ]
            for e in by_section["out_of_scope"]
        ],
    )
    return {
        "brainmap_to_catalog_settled.md": settled,
        "brainmap_to_catalog_undecided.md": undecided,
        "brainmap_to_catalog_out_of_scope.md": out_of_scope,
    }


def _link_details(entry: dict, role: str, variant: str, names: _Names) -> str:
    """Describe one link of an entry to a task: its role, its variation, its review state."""
    details = [role]
    if variant:
        vname = names.variant_name[variant]
        details.append(f"variation [{_cell(vname)}](../tasks/{names.variant_parent[variant]}.md#{variation_anchor(vname)})")
    if section(entry) == "settled":
        details.append(REVIEW_LABELS[entry["review"]])
    return ", ".join(details)


def _link_text(entry: dict, role: str, variant: str, names: _Names) -> str:
    return f"{names.entry_link(entry)} ({_link_details(entry, role, variant, names)})"


def _task_tables(entries: list[dict], names: _Names) -> dict[str, str]:
    settled: dict[str, list[tuple]] = collections.defaultdict(list)
    undecided: list[tuple] = []
    role_order = {m: i for i, m in enumerate(MATCH_TYPES + ("also",))}
    for e in entries:
        for tid, role, variant in task_links(e, names.variant_parent):
            if section(e) == "settled":
                settled[tid].append((role_order[role], entry_name(e).lower(), _link_text(e, role, variant, names)))
            elif section(e) == "undecided":
                undecided.append((names.task_name[tid].lower(), entry_name(e).lower(), tid, e, role, variant))
    task_ids = sorted(names.task_name, key=lambda t: names.task_name[t].lower())
    settled_table = _table(
        ["Catalog task", "BrainMap classes"],
        [[names.task_link(t), "; ".join(x[2] for x in sorted(settled[t])) or "-"] for t in task_ids],
    )
    undecided_table = _table(
        ["Catalog task", "BrainMap class", "Current link", "Question"],
        [
            [names.task_link(tid), names.entry_link(e), _link_details(e, role, variant, names), _cell(e["question"])]
            for _, _, tid, e, role, variant in sorted(undecided, key=lambda x: (x[0], x[1]))
        ],
    )
    out = sorted((e for e in entries if section(e) == "out_of_scope"), key=_sort_key)
    out_table = _table(
        ["BrainMap class", "What it is", "Nearest catalog task", "Note"],
        [
            [
                names.entry_link(e),
                GROUP_LABELS[e["group"]],
                names.target(e["hedtsk_id"], e["hed_variant_id"]),
                _cell(e["notes"]),
            ]
            for e in out
        ],
    )
    return {
        "catalog_to_brainmap_settled.md": settled_table,
        "catalog_to_brainmap_undecided.md": undecided_table,
        "catalog_to_brainmap_out_of_scope.md": out_table,
    }


def _summary_fragments(entries: list[dict], names: _Names, cogpo_summary: dict) -> dict[str, str]:
    counts = collections.Counter(section(e) for e in entries)
    decided = sum(1 for e in entries if e["review"] == "decided")
    n_brainmap = sum(1 for e in entries if e["brainmap_class"])
    class_line = (
        f"The {len(entries)} entries cover the {n_brainmap} BrainMap paradigm classes and the "
        f"{len(entries) - n_brainmap} CogPO classes that BrainMap no longer has: "
        f"{counts['settled']} are provisional or decided ({decided} decided), {counts['undecided']} are undecided "
        f"and {counts['out_of_scope']} are out of scope."
    )
    with_class = set()
    undecided_links = 0
    for e in entries:
        for tid, _, _ in task_links(e, names.variant_parent):
            if section(e) == "settled":
                with_class.add(tid)
            elif section(e) == "undecided":
                undecided_links += 1
    task_line = (
        f"{len(with_class)} of the {len(names.task_name)} tasks in the Catalog have at least one provisional or "
        f"decided BrainMap class; {undecided_links} links between a task and a class are undecided, and "
        f"{counts['out_of_scope']} classes are out of scope."
    )
    rows = []
    for g in GROUP_ORDER:
        group = [e for e in entries if e["group"] == g]
        c = collections.Counter(e["match_type"] for e in group)
        rows.append([GROUP_LABELS[g], len(group)] + [c[m] for m in MATCH_TYPES])
    total = collections.Counter(e["match_type"] for e in entries)
    rows.append(["All", len(entries)] + [total[m] for m in MATCH_TYPES])
    match_table = _table(["What the class is", "Classes"] + list(MATCH_TYPES), rows)

    # How each CogPO class reaches BrainMap: its closest link over all entries.
    rank = {"same_label": 0, "renamed": 1, "brainmap_definition": 2, "guess": 3, "cogpo_only": 4}
    best: dict[str, str] = {}
    for e in entries:
        for c in e["cogpo"]:
            if c["cogpo_id"] not in best or rank[c["link"]] < rank[best[c["cogpo_id"]]]:
                best[c["cogpo_id"]] = c["link"]
    k = collections.Counter(best.values())
    cogpo_line = (
        f"Of the {len(cogpo_classes(cogpo_summary))} CogPO paradigm classes, {k['same_label']} have a BrainMap class "
        f"of the same name, {k['renamed']} were renamed or split, {k['brainmap_definition']} are placed by a BrainMap "
        f"definition, {k['guess']} are placed by a guess that awaits review, and {k['cogpo_only']} have no "
        f"BrainMap class."
    )
    return {
        "brainmap_sections_line.md": class_line,
        "catalog_sections_line.md": task_line,
        "brainmap_match_by_group.md": match_table,
        "brainmap_cogpo_line.md": cogpo_line,
    }


def task_page_links(class_map: dict, brainmap_summary: dict, cogpo_summary: dict, tasks: list[dict]) -> dict[str, list[str]]:
    """Return, per task, the BrainMap lines its page shows under "External links".

    A task page names the classes whose primary target is the task and whose match is
    exact or close, provisional ones marked as such; undecided and related entries are
    left to the mapping pages. Each line carries the class's CogPO counterpart when the
    link is by name or by BrainMap's definition.

    Parameters:
        class_map: data/brainmap_class_map.json.
        brainmap_summary: data/brainmap_summary.json.
        cogpo_summary: data/cogpo_summary.json.
        tasks: data/task_details.json.
    """
    names = _Names(brainmap_summary, cogpo_summary, tasks)
    found: dict[str, list[tuple]] = collections.defaultdict(list)
    for e in class_map["entries"]:
        if section(e) != "settled" or e["match_type"] not in ("exact", "close") or not e["brainmap_class"]:
            continue
        details = []
        if e["match_type"] != "exact":
            details.append(f"{e['match_type']} match")
        if e["hed_variant_id"]:
            vname = names.variant_name[e["hed_variant_id"]]
            details.append(f"variation [{_cell(vname)}](#{variation_anchor(vname)})")
        if e["review"] == "draft":
            details.append("provisional")
        text = f"[{_cell(e['brainmap_class'])}]({names.brainmap_url[e['brainmap_class']]})"
        if details:
            text += f" ({', '.join(details)})"
        cogpo = [names.cogpo_link(c["cogpo_id"], c["cogpo_label"]) for c in e["cogpo"] if c["link"] != "guess"]
        if cogpo:
            text += "; CogPO: " + ", ".join(cogpo)
        found[e["hedtsk_id"]].append((MATCH_TYPES.index(e["match_type"]), e["brainmap_class"].lower(), text))
    return {tid: [x[2] for x in sorted(items)] for tid, items in found.items()}


def generate(docs_dir: Path, data_dir: Path, tasks: list[dict]) -> int:
    """Write every BrainMap fragment. Returns the number of files written.

    Parameters:
        docs_dir: The docs/source/ root.
        data_dir: The data/ directory.
        tasks: data/task_details.json.
    """
    class_map = load_json(data_dir / "brainmap_class_map.json")
    brainmap_summary = load_json(data_dir / "brainmap_summary.json")
    cogpo_summary = load_json(data_dir / "cogpo_summary.json")
    names = _Names(brainmap_summary, cogpo_summary, tasks)
    entries = class_map["entries"]
    fragments = {}
    fragments.update(_class_tables(entries, names))
    fragments.update(_task_tables(entries, names))
    fragments.update(_summary_fragments(entries, names, cogpo_summary))
    out = docs_dir / "_generated"
    for name, body in fragments.items():
        write_page(out / name, body + "\n")
    return len(fragments)
