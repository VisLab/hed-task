"""Generate the pages that present the task models of papers.

Files written, all under docs/source/papers/ (a generated path):

- index.md            one row per modeled task: the paper, the dataset, the game type,
                      the relation to the catalog, and how much of the model is assumed
- <file stem>.md      one page per file of data/paper_models/: the paper and its
                      datasets, then for each task the game model answer by answer
                      beside the catalog form it is compared with, with the basis and
                      the evidence of every answer
- vocabulary_gaps.md  everything the models list under `not_in_vocabulary`, grouped by
                      the part of the model it belongs to
- nemar_datasets.md   the task labels of the NEMAR datasets that a model covers, from
                      data/datasets.json and the models (`dataset_records.rows`)

The models are read from data/paper_models/*.json (template.json excepted) and checked
with src/paper_models.py; a file with problems is reported and left out, so that a
broken model never stops the catalog from being generated. A model whose coding status
is `draft` is shown with a notice saying so. `study_lines` gives the task pages their
"Studies compared with this task" lists.
"""

from __future__ import annotations

import html
import re
from pathlib import Path

import dataset_records
from generators.utils import (
    cell,
    count_phrase,
    facet_label,
    load_json,
    primary_category,
    process_link,
    table,
    task_link,
    vocab_anchor,
    vocab_label,
    vocab_link,
    write_page,
)
from paper_models import (
    ALWAYS_COMPARED_FACETS,
    ANSWER_PARTS,
    GAME_ANSWER,
    NOT_COMPARED_FACETS,
    Vocabulary,
    answer_label,
    bare_answers,
    catalog_differences,
    check_file,
    extra_answers,
    game_answer_differences,
    game_answer_lines,
    given_answers,
    same_line,
    unmatched_answers,
    unmatched_game_answers,
)

_VOCAB = "../tasks/"  # from papers/ to the directory of tasks/vocabulary.md
_RELATIONS = {
    "base_form": "Base form of",
    "variant": "Variant of",
    "new_variant": "New variant of",
    "new_task": "New task",
    "unclear": "Unclear",
    "": "Not stated",
}
_PART_ORDER = ["game_type", "rule", "answer", "motivator", "phases", "facet", "setting"]


def load_models(data_dir: Path) -> list[dict]:
    """Return the valid paper models, each with its file stem, vocabulary notes and title.

    Parameters:
        data_dir: The data/ directory.

    Returns:
        One dict per valid file: `stem`, `title`, `model` (the file's content) and
        `vocab` (the shared Vocabulary). Files with problems are printed and skipped.
    """
    folder = data_dir / "paper_models"
    if not folder.is_dir():
        return []
    vocab = Vocabulary(data_dir)
    schema = load_json(data_dir / "schemas" / "paper_task_model.schema.json")
    out = []
    for path in sorted(folder.glob("*.json")):
        if path.name == "template.json":
            continue
        problems, notes = check_file(vocab, path, schema)
        if problems:
            print(f"  paper model {path.name} has {len(problems)} problems and is left out:")
            for problem in problems:
                print(f"    {problem}")
            continue
        model = load_json(path)
        out.append(
            {
                "stem": path.stem,
                "title": _short_title(model["paper"]["citation"], path.stem),
                "model": model,
                "vocab": vocab,
                "notes": notes,
            }
        )
    return out


def study_lines(models: list[dict]) -> dict[str, list[str]]:
    """Return, for each catalog task, the Markdown lines of the studies modeled as it.

    Parameters:
        models: The result of `load_models`.

    Returns:
        hedtsk_id -> list items, written for a page in docs/source/tasks/.
    """
    out: dict[str, list[str]] = {}
    for m in models:
        for entry in m["model"]["tasks"]:
            match = entry["catalog_match"]
            if not match["hedtsk_id"]:
                continue
            diffs = catalog_differences(m["vocab"], entry)
            line = f"[{m['title']}](../papers/{m['stem']}.md), {entry['task_label']}: {_relation_text(match, m['vocab'], linked=False)}"
            if diffs is not None:
                line += f"; {count_phrase(len(diffs), 'difference')}"
            if m["model"]["coding"]["status"] != "reviewed":
                line += " (draft model)"
            out.setdefault(match["hedtsk_id"], []).append(line)
    return out


def generate(docs_dir: Path, data_dir: Path, models: list[dict], processes_by_id: dict[str, dict]) -> int:
    """Write docs/source/papers/: the index, one page per paper and the gaps page.

    Parameters:
        docs_dir: The docs/source/ root.
        data_dir: The data/ directory, for the game vocabulary.
        models: The result of `load_models`.
        processes_by_id: Process records keyed by process_id.

    Returns:
        The number of files written.
    """
    games = load_json(data_dir / "task_game_defs.json")
    papers_dir = docs_dir / "papers"
    for m in models:
        write_page(papers_dir / f"{m['stem']}.md", _paper_page(m, games, processes_by_id))
    write_page(papers_dir / "vocabulary_gaps.md", _gaps_page(models))
    write_page(papers_dir / "nemar_datasets.md", _datasets_page(data_dir, models, games))
    write_page(papers_dir / "index.md", _index_page(models, games))
    return len(models) + 3


# ---------------------------------------------------------------------------
# Small helpers
# ---------------------------------------------------------------------------


def _short_title(citation: str, stem: str) -> str:
    """Return "Surname et al. (year)" from a citation, or the file stem if it has no year."""
    year = re.search(r"\((\d{4})\)", citation)
    surname = citation.split(",")[0].strip()
    if not year or not surname:
        return stem
    authors = citation[: year.start()]
    if "&" not in authors and " and " not in authors:
        return f"{surname} ({year.group(1)})"
    if authors.count(".,") > 1:
        return f"{surname} et al. ({year.group(1)})"
    second = re.split(r"&| and ", authors)[-1].split(",")[0].strip()
    return f"{surname} and {second} ({year.group(1)})"


def _text(value: str) -> str:
    """Escape free text for a table cell: HTML characters and pipes."""
    return cell(html.escape(value or "", quote=False))


def _evidence_cell(item: dict, sources: dict[str, dict]) -> str:
    """Return the evidence and the reasoning of an item as one table cell.

    Each passage is shown as its place and its quotation; a passage that is not from the
    paper names its source. The coder's reasoning follows the passages.

    Parameters:
        item: Anything with an `evidence` list and a `reasoning` string.
        sources: Source id -> source entry, from the model's `sources`.
    """
    bits = []
    for e in item["evidence"]:
        if not any(v.strip() for v in e.values()):
            continue
        text = e["where"].strip()
        if e["quote"].strip():
            text += (": " if text else "") + f'"{e["quote"].strip()}"'
        if sources.get(e["source"], {}).get("kind") != "paper":
            text += f" (source: {e['source'].replace('_', ' ')})"
        bits.append(_text(text))
    if item.get("reasoning", "").strip():
        bits.append(_text(item["reasoning"].strip()))
    return "<br>".join(bits)


def _statement_rows(items: list[dict], sources: dict[str, dict], numbered: bool) -> list[list[str]]:
    """Return table rows for the items of a procedure, manipulation or measurement list."""
    rows = []
    for n, item in enumerate((i for i in items if i["text"].strip()), 1):
        row = [str(n)] if numbered else []
        rows.append(row + [_text(item["text"]), item["basis"] or "-", _evidence_cell(item, sources)])
    return rows


def _as_list(value) -> list[str]:
    if not value:
        return []
    return [value] if isinstance(value, str) else list(value)


def _links(values, anchor_of) -> str:
    """Return vocabulary values as links to the vocabulary page, or "none"."""
    values = _as_list(values)
    return ", ".join(vocab_link(v, anchor_of(v), _VOCAB) for v in values) if values else "none"


def _plain(values) -> str:
    values = _as_list(values)
    return ", ".join(vocab_label(v) for v in values) if values else "none"


def _relation_text(match: dict, vocab: Vocabulary, linked: bool = True) -> str:
    """Return the relation of a paper's task to the catalog as a phrase."""
    relation = match["relation"]
    phrase = _RELATIONS.get(relation, relation)
    task = vocab.tasks.get(match["hedtsk_id"])
    if not task:
        return phrase if linked else phrase.lower()
    variant = next((v for v in task.get("variants", []) if v["variant_id"] == match["hedvar_id"]), None)
    of_variant = f'the variant "{variant["name"]}"' if variant else ""
    if not linked:
        # On the catalog task's own page: the task is not named again.
        if relation in ("new_task", "unclear", ""):
            return f"{phrase.lower()}, compared with {of_variant or 'the base form'}"
        if relation == "variant" and variant:
            return of_variant
        return phrase.lower().removesuffix(" of") + (f" of {of_variant}" if variant else "")
    name = task_link(task["hedtsk_id"], task["canonical_name"], "papers")
    target = f"{of_variant} of {name}" if variant else name
    if relation in ("new_task", "unclear", ""):
        return f"{phrase}; compared with {target}"
    if relation == "variant" and variant:
        return f'Variant "{variant["name"]}" of {name}'
    return f"{phrase} {target}"


def _proposed_game_type(entry: dict) -> str:
    for row in entry["not_in_vocabulary"]:
        if row["part"].strip() == "game_type" and row["proposed"].strip():
            return row["proposed"].strip()
    return ""


def _game_type_cell(entry: dict, games: dict) -> str:
    gt = entry["game_type"]["value"]
    if not gt:
        proposed = _proposed_game_type(entry)
        return f"none fits (proposed: `{proposed}`)" if proposed else "none"
    name = next((g["name"] for g in games["game_types"] if g["game_type"] == gt), gt)
    return f'<a href="{_VOCAB}vocabulary.html#{vocab_anchor("game", gt)}">{name}</a>'


def _counts(entry: dict) -> tuple[int, int, int, int]:
    """Return (answers given, answers assumed, answers not exact, vocabulary gaps) for one task entry."""
    answers = [entry["game_type"], entry["phases"], *entry["rules"].values()]
    answers += [*entry["motivators"].values(), *entry["task_facets"].values()]
    answers += [part for asked in given_answers(entry) or [] for key, part in asked.items() if key != "note"]
    given = [a for a in answers if a["basis"]]
    assumed = sum(1 for a in given if a["basis"] == "assumed")
    forced = sum(1 for a in answers if a["fit"] in ("nearest", "none"))
    gaps = sum(1 for row in entry["not_in_vocabulary"] if any(row.values()))
    return len(given), assumed, forced, gaps


# ---------------------------------------------------------------------------
# One paper
# ---------------------------------------------------------------------------


def _paper_page(m: dict, games: dict, processes_by_id: dict[str, dict]) -> str:
    model, vocab = m["model"], m["vocab"]
    paper, coding = model["paper"], model["coding"]
    parts = [f"# {m['title']}\n\n"]
    if coding["status"] != "reviewed":
        parts.append(
            ":::{warning}\n"
            f"**Draft model.** Coded{' ' + coding['coded_on'] if coding['coded_on'] else ''}"
            f" by {coding['coded_by'] or 'an unnamed coder'}. "
            "Every answer may change when the model is checked against the paper.\n"
            ":::\n\n"
        )
    parts.append(f"{html.escape(paper['citation'], quote=False)}\n\n")
    links = []
    if paper["doi"]:
        links.append(f"DOI [{paper['doi']}](https://doi.org/{paper['doi']})")
    if paper["pmid"]:
        links.append(f"PMID [{paper['pmid']}](https://pubmed.ncbi.nlm.nih.gov/{paper['pmid']}/)")
    if paper["url"]:
        links.append(f"[full text read]({paper['url']})")
    if links:
        parts.append("**Paper:** " + "; ".join(links) + "\n\n")
    datasets = [d for d in paper["datasets"] if d["id"]]
    if datasets:
        shown = [
            f"{d['repository']} [{d['id']}]({d['url']})" if d["url"] else f"{d['repository']} {d['id']}" for d in datasets
        ]
        parts.append("**Datasets:** " + "; ".join(shown) + "\n\n")
    parts.append(f"**Model file:** `data/paper_models/{m['stem']}.json` (template version {model['template_version']})\n\n")
    listed = [s for s in model["sources"] if s["id"]]
    sources = {s["id"]: s for s in listed}
    if listed:
        lines = []
        for s in listed:
            how = vocab_label(s["read"]).lower() if s["read"] else "reading not recorded"
            when = f", {s['read_on']}" if s["read_on"] else ""
            lines.append(
                f"- **{s['id'].replace('_', ' ')}** ({vocab_label(s['kind']).lower()}; {how}{when}): "
                f"{html.escape(s['description'], quote=False)}"
            )
        parts.append("**Sources:**\n\n" + "\n".join(lines) + "\n\n")
    tasks = model["tasks"]
    if len(tasks) > 1:
        parts.append("**Tasks modeled:** " + ", ".join(t["task_label"] for t in tasks) + "\n\n")
    parts.append(_sessions_section(model, vocab))
    for entry in tasks:
        parts.append(_task_section(entry, vocab, games, processes_by_id, sources))
    if m["notes"]:
        parts.append("## Checker notes\n\n")
        parts.append("What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.\n\n")
        parts.append("\n".join(f"- {html.escape(note.strip(), quote=False)}" for note in m["notes"]) + "\n")
    return "".join(parts)


def _sessions_section(model: dict, vocab: Vocabulary) -> str:
    """Return the session level of a paper model: what a participant goes through, in order."""
    sessions = [s for s in model["sessions"] if s["label"] or s["description"] or any(any(p.values()) for p in s["parts"])]
    if not sessions:
        return ""
    parts = ["## Session structure\n\n"]
    for session in sessions:
        if session["label"]:
            parts.append(f"**{html.escape(session['label'], quote=False)}.** ")
        parts.append(f"{html.escape(session['description'], quote=False)}\n\n")
        order = vocab_label(session["order"]) if session["order"] else "not filled in"
        sources = {s["id"]: s for s in model["sources"] if s["id"]}
        evidence = _evidence_cell(session, sources).replace("<br>", " ")
        parts.append(f"**Order of the parts:** {order}.{' ' + evidence if evidence else ''}\n\n")
        rows = []
        for n, part in enumerate((p for p in session["parts"] if any(p.values())), 1):
            task = vocab.tasks.get(part["catalog_task"])
            if part["task_label"]:
                modeled = f"modeled below: **{cell(part['task_label'])}**"
            elif task:
                modeled = "not modeled here; catalog task " + task_link(task["hedtsk_id"], task["canonical_name"], "papers")
            else:
                modeled = "not modeled here"
            rows.append([str(n), _text(part["what"]), modeled, _text(part["note"])])
        parts.append(table(["Step", "Part", "Model", "Note"], rows) + "\n\n")
    return "".join(parts)


def _task_section(
    entry: dict, vocab: Vocabulary, games: dict, processes_by_id: dict[str, dict], sources: dict[str, dict]
) -> str:
    match = entry["catalog_match"]
    parts = [f"## {entry['task_label']}\n\n"]
    if entry["summary"]:
        parts.append(f"{html.escape(entry['summary'], quote=False)}\n\n")
    if entry["experiment"]:
        parts.append(f"**In the study:** {html.escape(entry['experiment'], quote=False)}\n\n")
    links = [link for link in entry["dataset_tasks"] if link["dataset_id"]]
    if links:
        shown = ", ".join(
            f"{_nemar_link(link['dataset_id'])} "
            + (f"`{link['author_task_name']}`" if link["author_task_name"] else "(no task label)")
            for link in links
        )
        parts.append(f"**In the dataset:** {shown}\n\n")

    # Relation to the catalog, with the differences the checker computes.
    parts.append("### Relation to the catalog\n\n")
    parts.append(f"**{_relation_text(match, vocab)}.**")
    if match["note"]:
        parts.append(f" {html.escape(match['note'], quote=False)}")
    parts.append("\n\n")
    diffs = catalog_differences(vocab, entry)
    form = vocab.catalog_form(match["hedtsk_id"], match["hedvar_id"]) if diffs is not None else None
    if diffs is not None:
        against = "that variant" if match["hedvar_id"] else "the base form"
        if diffs:
            parts.append(
                f"The model differs from {against} on {count_phrase(len(diffs), 'answer')}; they are marked in the table below.\n\n"
            )
        else:
            parts.append(f"The model does not differ from {against} on any answer.\n\n")

    parts.append("### Game model\n\n")
    parts.append(
        "Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or\n"
        "**assumed** because they are silent. The evidence is the passage, with its place, and then\n"
        "the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,\n"
        "and *no value fits* means the answer was left empty.\n\n"
    )
    parts.append(_game_table(entry, form, games, sources))
    parts.append("\n\n")

    settings = [s for s in entry["settings"] if s["setting"]]
    if settings or entry["material"]:
        parts.append("### Settings and material\n\n")
        if entry["material"]:
            parts.append(f"**Material:** {html.escape(entry['material'], quote=False)}\n\n")
        if settings:
            rows = [
                [
                    vocab_link(s["setting"], vocab_anchor("setting", s["setting"]), _VOCAB)
                    if s["setting"] in vocab.settings
                    else f"`{s['setting']}`",
                    _text(s["value"]),
                    _text(s["unit"]),
                    s["basis"] or "-",
                    _evidence_cell(s, sources),
                ]
                for s in settings
            ]
            parts.append(table(["Setting", "Value", "Unit", "Basis", "Evidence"], rows) + "\n\n")

    combined = [c for c in entry["combined_with"] if any(c.values())]
    if combined:
        parts.append("### Combined games\n\n")
        for c in combined:
            other = (
                vocab.tasks[c["task"]]["canonical_name"]
                if c.get("task") in vocab.tasks
                else vocab_label(c.get("game_type", ""))
            )
            note = f" {html.escape(c['note'], quote=False)}" if c["note"] else ""
            parts.append(f"- {other}, {vocab_label(c['how'])}.{note}\n")
        parts.append("\n")

    steps = _statement_rows(entry["procedure"], sources, numbered=True)
    varied = _statement_rows(entry["manipulations"], sources, numbered=False)
    measured = _statement_rows(entry["measurements"], sources, numbered=False)
    if steps or varied or measured:
        parts.append("### Procedure, manipulations and measurements\n\n")
        if steps:
            parts.append(table(["Step", "What happens", "Basis", "Evidence"], steps) + "\n\n")
        if varied:
            parts.append(table(["Manipulation", "Basis", "Evidence"], varied) + "\n\n")
        if measured:
            parts.append(table(["Measurement", "Basis", "Evidence"], measured) + "\n\n")

    processes = [p for p in entry["processes"] if p["process_id"]]
    if processes:
        parts.append("### Cognitive processes\n\n")
        parts.append(
            "The source says who links the process to the task: the **authors** of the paper, the\n"
            "**catalog** task it matches, or the **coder** of this model.\n\n"
        )
        rows = []
        for p in processes:
            proc = processes_by_id.get(p["process_id"])
            name = (
                process_link(p["process_id"], proc["process_name"], primary_category(proc), "papers")
                if proc
                else f"`{p['process_id']}`"
            )
            rows.append([name, p["source"] or "-", _evidence_cell(p, sources)])
        parts.append(table(["Process", "Source", "Evidence"], rows) + "\n\n")

    people = entry["participants"]
    if people["n"] is not None or people["description"] or entry["recording"]:
        parts.append("### Participants and recording\n\n")
        if people["n"] is not None or people["description"]:
            n = f"n = {people['n']}. " if people["n"] is not None else ""
            parts.append(f"**Participants:** {n}{html.escape(people['description'], quote=False)}\n\n")
        if entry["recording"]:
            parts.append(f"**Recorded:** {html.escape(', '.join(entry['recording']), quote=False)}\n\n")

    gaps = [row for row in entry["not_in_vocabulary"] if any(row.values())]
    if gaps:
        parts.append("### What the vocabulary could not say\n\n")
        rows = [
            [
                _text(g["part"]),
                f"`{g['proposed']}`" if g["proposed"] else "-",
                _text(g["description"]),
                _evidence_cell(g, sources),
            ]
            for g in gaps
        ]
        parts.append(table(["Part of the model", "Proposed", "What it means", "Evidence"], rows) + "\n\n")

    if entry.get("game_model_limits"):
        parts.append(f"### Game model limits\n\n{html.escape(entry['game_model_limits'], quote=False)}\n\n")
    if entry["notes"]:
        parts.append(f"### Notes\n\n{html.escape(entry['notes'], quote=False)}\n\n")
    return "".join(parts)


def _add_answers(entry: dict, form: dict | None, games: dict, add) -> None:
    """Add the rows of a task entry's list of answers to its game table.

    One row for each part of each answer and one for its note; the label is in the name of
    the rows. Beside a catalog form that also has the list, the game's own answer is compared
    part by part when each side has one, and otherwise an answer that only one side asks for
    is marked, as an extra answer is. An entry that has not been filled adds no row.

    Parameters:
        entry: One task entry of a paper model.
        form: The catalog form compared with, or None.
        games: The loaded data/task_game_defs.json.
        add: The function of `_game_table` that adds a row.
    """
    given = given_answers(entry)
    if given is None:
        return
    blank = {"basis": "", "fit": "", "evidence": [], "reasoning": ""}
    if not given:
        add("Answers", "no answer is asked", "", blank, False)
    questions = {p["part"]: p["question"] for p in games["answers"]["parts"]}
    bare = bare_answers(entry)
    listed = form["answers"] if form is not None else None
    catalog = game_answer_lines(listed)
    differing = game_answer_differences(bare, listed)
    game_only, catalog_only = unmatched_game_answers(bare, listed)
    ours_only, theirs_only = unmatched_answers(extra_answers(bare), extra_answers(listed))
    for n, (asked, values) in enumerate(zip(given, bare, strict=True), 1):
        label = answer_label(asked)
        beside = None  # the catalog's line for this answer, when it is one of the game's own
        if label == GAME_ANSWER:
            line = game_answer_lines([values])[0]
            alone = line in game_only
            beside = catalog[0] if differing else next((other for other in catalog if same_line(line, other)), None)
        else:
            extra = extra_answers([values])[0]
            alone = extra in ours_only
            if alone:
                ours_only.remove(extra)
        name = f"Answer {n}, {_links(label, lambda v: vocab_anchor('answer', 'label', v))}"
        for i, part in enumerate(ANSWER_PARTS[1:]):
            key = label if part == "form" else part
            if part == "options" and not any(asked[key][k] for k in ("value", "basis", "fit", "reasoning")):
                continue
            if part == "options":
                ours = values[key] or "no number given"
            else:
                ours = _links(values[key], lambda v, p=part: vocab_anchor("answer", p, v))
            if listed is None:
                theirs = "not filled in (not compared)"
            elif beside:
                theirs = _plain(beside[i]) if beside[i] else "open"
            elif part == "form":
                theirs = "not asked" if alone else "asked"
            else:
                theirs = "not compared"
            differs = part in differing if beside else alone and part == "form"
            add(f"{name}: *{questions[part]}*", ours, theirs, asked[key], differs)
        if asked["note"].strip():
            add(f"{name}: note", _text(asked["note"].strip()), "-", blank, False)
    for label, when in theirs_only:
        add(f"Answer: {vocab_label(label)}, {vocab_label(when)}", "not asked", "asked", blank, True)
    for line in catalog_only:
        parts = ", ".join(vocab_label(value) for value in line if value)
        add(f"Answer: {vocab_label(GAME_ANSWER)}, {parts}", "not asked", "asked", blank, True)


def _game_table(entry: dict, form: dict | None, games: dict, sources: dict[str, dict]) -> str:
    """Return the game model of one task as a table, beside the catalog form if there is one."""
    gt = entry["game_type"]["value"]
    rule_defs = {r["rule"]: r for g in games["game_types"] if g["game_type"] == gt for r in g["rules"]}
    motivator_defs = {q["key"]: q for q in games["motivators"]}
    rows = []

    def add(part: str, ours: str, theirs, answer: dict, differs: bool) -> None:
        if answer["fit"] == "none" and part != "Game type":
            ours = "no value fits"
        elif answer["fit"] == "nearest":
            ours += " (nearest value)"
        row = [part, f"**{ours}**" if differs else ours]
        if form is not None:
            row.append(theirs + (" (differs)" if differs else ""))
        row += [answer["basis"] or "-", _evidence_cell(answer, sources)]
        rows.append(row)

    theirs_gt = ""
    if form is not None:
        theirs_gt = next((g["name"] for g in games["game_types"] if g["game_type"] == form["game_type"]), form["game_type"])
    add(
        "Game type", _game_type_cell(entry, games), theirs_gt, entry["game_type"], form is not None and form["game_type"] != gt
    )

    replaced = {rule for rule, r in rule_defs.items() if r.get("replaced_by_answers")}
    for rule, answer in entry["rules"].items():
        if rule in replaced and "answers" in entry:
            continue
        question = rule_defs.get(rule, {}).get("question", vocab_label(rule))
        theirs = form["rules"].get(rule) if form is not None else None
        ours = _links(answer["value"], lambda v, r=rule: vocab_anchor("rule", gt, r, v))
        if rule_defs.get(rule, {}).get("default") == answer["value"]:
            ours += " (default)"
        # not compared: an answer no value fits, and a rule the list of answers replaces
        not_compared = rule in replaced or (not answer["value"] and answer["fit"] == "none")
        catalog = _plain(theirs)
        if rule in replaced and form is not None and answer["value"] and theirs != answer["value"]:
            catalog = f"{catalog} (not compared)" if theirs else "not compared"
        add(
            f"Rule: *{question}*",
            ours,
            catalog,
            answer,
            form is not None and not not_compared and theirs != answer["value"],
        )

    _add_answers(entry, form, games, add)

    for key, answer in entry["motivators"].items():
        theirs = _as_list(form["motivators"].get(key)) if form is not None else []
        if not _as_list(answer["value"]) and not theirs and answer["fit"] != "none":
            continue
        question = motivator_defs.get(key, {}).get("question", vocab_label(key))
        ours = _links(answer["value"], lambda v, k=key: vocab_anchor("motivator", k, v))
        add(
            f"Motivator: *{question}*",
            ours,
            _plain(theirs),
            answer,
            form is not None and set(theirs) != set(_as_list(answer["value"])),
        )

    theirs = list(form["phases"]) if form is not None else []
    ours = _links(entry["phases"]["value"], lambda v: vocab_anchor("phase", v))
    add("Phases", ours, _plain(theirs), entry["phases"], form is not None and theirs != entry["phases"]["value"])

    for facet, answer in entry["task_facets"].items():
        theirs = _as_list(form["task_facets"].get(facet)) if form is not None else []
        if not _as_list(answer["value"]) and not theirs and answer["fit"] != "none":
            continue
        ours = _links(answer["value"], lambda v, f=facet: vocab_anchor("facet", f, v))
        # population (who was tested) is no facet of a catalog form; a facet the catalog
        # form leaves open is not compared either, except designed_for, where no value
        # means an ordinary form
        always = facet in ALWAYS_COMPARED_FACETS
        compared = form is not None and facet not in NOT_COMPARED_FACETS and (bool(theirs) or always)
        if facet in NOT_COMPARED_FACETS:
            catalog = "not a catalog facet"
        elif always and not theirs:
            catalog = "ordinary form"
        else:
            catalog = (_plain(theirs) if theirs else "open") + (" (not compared)" if form is not None and not compared else "")
        add(
            f"Facet: {facet_label(facet)}",
            ours,
            catalog,
            answer,
            compared and set(theirs) != set(_as_list(answer["value"])),
        )

    headers = ["Part", "This study"] + (["Catalog form"] if form is not None else []) + ["Basis", "Evidence"]
    return table(headers, rows)


# ---------------------------------------------------------------------------
# The index and the gaps page
# ---------------------------------------------------------------------------


def _index_page(models: list[dict], games: dict) -> str:
    n_tasks = sum(len(m["model"]["tasks"]) for m in models)
    parts = [
        "# Task models of papers\n\n",
        "Each page models the tasks that one paper runs as games, in the terms of\n"
        "[the task model](../task_model.md), and compares them with the task catalog.\n"
        "[The modeling process](../modeling_process.md) says how a model is made. Every answer\n"
        "carries its basis (stated by a source, inferred, or assumed), how well the vocabulary\n"
        "fits it, and the passage it rests on, so that it can be checked against the paper.\n\n",
        f"{count_phrase(len(models), 'paper')} and {count_phrase(n_tasks, 'task')} have been modeled so far.\n"
        "What the models could not say with the present vocabulary is collected under\n"
        "[Vocabulary gaps](vocabulary_gaps.md). The papers chosen for replication by the #EEGManyLabs\n"
        "project are taken together under [The #EEGManyLabs origin papers](eeg_many_labs.md).\n"
        "[NEMAR datasets](nemar_datasets.md) lists the modeled datasets by their NEMAR number.\n\n",
    ]
    if any(m["model"]["coding"]["status"] != "reviewed" for m in models):
        parts.append(":::{warning}\nModels marked **draft** have not been reviewed against their papers.\n:::\n\n")
    rows = []
    for m in models:
        datasets = ", ".join(
            f"[{d['id']}]({d['url']})" if d["url"] else d["id"] for d in m["model"]["paper"]["datasets"] if d["id"]
        )
        for entry in m["model"]["tasks"]:
            given, assumed, forced, gaps = _counts(entry)
            diffs = catalog_differences(m["vocab"], entry)
            rows.append(
                [
                    f"[{m['title']}]({m['stem']}.md)",
                    cell(entry["task_label"]),
                    datasets or "-",
                    _game_type_cell(entry, games).replace(_VOCAB, "../tasks/"),
                    _relation_text(entry["catalog_match"], m["vocab"]),
                    "-" if diffs is None else str(len(diffs)),
                    f"{assumed} of {given}",
                    str(forced),
                    str(gaps),
                    m["model"]["coding"]["status"],
                ]
            )
    headers = [
        "Paper",
        "Task",
        "Datasets",
        "Game type",
        "Relation to the catalog",
        "Differences",
        "Answers assumed",
        "Nearest or no value",
        "Gaps",
        "Status",
    ]
    if rows:
        parts.append(table(headers, rows) + "\n\n")
    parts.append("```{toctree}\n:hidden:\n:maxdepth: 1\n\n")
    parts += [f"{m['title']} <{m['stem']}>\n" for m in models]
    parts.append("vocabulary_gaps\nnemar_datasets\neeg_many_labs\n```\n")
    return "".join(parts)


def _gaps_page(models: list[dict]) -> str:
    parts = [
        "# Vocabulary gaps\n\n",
        "What the [task models of papers](index.md) could not say with the present\n"
        "[game vocabulary](../tasks/vocabulary.md): each row is a value, a rule or a game type\n"
        "that one model proposes. A proposal named by two or more models is a candidate for\n"
        "the vocabulary.\n\n",
    ]
    by_part: dict[str, list[list[str]]] = {}
    for m in models:
        for entry in m["model"]["tasks"]:
            for row in entry["not_in_vocabulary"]:
                if not any(row.values()):
                    continue
                kind = row["part"].split()[0] if row["part"].strip() else "other"
                by_part.setdefault(kind, []).append(
                    [
                        _text(row["part"]),
                        f"`{row['proposed']}`" if row["proposed"] else "-",
                        _text(row["description"]),
                        f"[{m['title']}]({m['stem']}.md), {cell(entry['task_label'])}",
                    ]
                )
    if not by_part:
        parts.append("No model lists a gap.\n")
        return "".join(parts)
    headings = {
        "game_type": "Game types",
        "rule": "Game rules",
        "answer": "Answers",
        "motivator": "Game motivators",
        "phases": "Game phases",
        "facet": "Game facets",
        "setting": "Settings",
    }
    ordered = [k for k in _PART_ORDER if k in by_part] + sorted(k for k in by_part if k not in _PART_ORDER)
    for kind in ordered:
        parts.append(f"## {headings.get(kind, kind.capitalize())}\n\n")
        parts.append(table(["Part of the model", "Proposed", "What it means", "Proposed by"], by_part[kind]) + "\n\n")
    return "".join(parts)


_BASIS_TEXT = {
    "own_paper": "modeled",
    "not_modeled": "not modeled",
    "unmatched": "not yet matched",
    "same_kind": "same kind of task as a modeled one",
}


def _nemar_link(dataset_id: str) -> str:
    return f"[{dataset_id}](https://nemar.org/dataexplorer/detail?dataset_id={dataset_id})"


def _datasets_page(data_dir: Path, models: list[dict], games: dict) -> str:
    """Return the page that lists the task labels of the NEMAR datasets a model covers.

    Parameters:
        data_dir: The data/ directory, for datasets.json and the paper models.
        models: The result of `load_models`; a link is made only to a model among them.
        games: The game vocabulary, for the names of the game types.
    """
    rows = dataset_records.rows(
        dataset_records.load(data_dir / "datasets.json"), dataset_records.all_claims(data_dir / "paper_models")
    )
    titles = {m["stem"]: m["title"] for m in models}
    names = {g["game_type"]: g["name"] for g in games["game_types"]}
    lines = []
    datasets: set[str] = set()
    counts: dict[str, int] = {}
    for row in rows:
        if row["basis"] not in _BASIS_TEXT or not row["paper_model"]:
            continue
        datasets.add(row["dataset_id"])
        counts[row["basis"]] = counts.get(row["basis"], 0) + 1
        stems = row["paper_model"].split("; ")
        game_types = [names.get(g, g) for g in row["game_type"].split("; ")] if row["game_type"] else []
        openneuro = row["openneuro_id"]
        lines.append(
            [
                _nemar_link(row["dataset_id"]),
                f"[{openneuro}](https://openneuro.org/datasets/{openneuro})" if openneuro else "-",
                f"`{row['task_label']}`" if row["task_label"] else "(none)",
                ", ".join(f"[{titles[s]}]({s}.md)" if s in titles else f"`{s}`" for s in stems),
                cell(row["paper_task"]) or "-",
                "; ".join(game_types) or "-",
                _BASIS_TEXT[row["basis"]],
                cell(row["notes"]) or "-",
            ]
        )
    parts = [
        "# NEMAR datasets\n\n",
        "The tasks of the [NEMAR](https://nemar.org) datasets that a [task model of a paper](index.md)\n"
        "covers, by dataset number and task label. Each row is one task label of one dataset, with\n"
        "the task of the paper's model that it runs. A label that several tasks of the model share\n"
        "lists them all; a label that the model has no task for is marked not modeled. A dataset\n"
        "whose number begins with `on` is the OpenNeuro dataset of the same number.\n\n"
        "The status says how the row is tied to the model. **Modeled**: the model was written from\n"
        "the dataset's own paper. **Same kind of task as a modeled one**: a first reading of the\n"
        "dataset's files put the task beside a model of another paper; no task of that model has\n"
        "been matched to it, and nobody has checked it.\n\n",
        f"{count_phrase(len(lines), 'task label')} of {count_phrase(len(datasets), 'dataset')}: "
        + ", ".join(f"{counts[b]} {_BASIS_TEXT[b]}" for b in _BASIS_TEXT if b in counts)
        + ".\n\n",
    ]
    if lines:
        headers = ["Dataset", "OpenNeuro", "Task label", "Paper", "Task in the model", "Game type", "Status", "Note"]
        parts.append(table(headers, lines) + "\n")
    return "".join(parts)
