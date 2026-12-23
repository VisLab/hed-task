"""Generate the page on the origin papers of the #EEGManyLabs replication project.

File written: docs/source/papers/eeg_many_labs.md (inside a generated path).

The page has an overview table and then one section per paper, in the groups and the
order of data/eeg_many_labs.json: the experiment in plain words, where the paper stands
in the replication project, and the game model of each of its tasks in short, with a
link to the paper's own page. The title, the introduction, the descriptions and the
replication status are data, kept in data/eeg_many_labs.json; the game models are read
from the paper models already loaded for docs/source/papers/. For a paper with several
tasks, the first task of a game type is given in full and a later one of the same game
type by the answers that differ from it.
"""

from __future__ import annotations

import html
import sys
from pathlib import Path

from generators.utils import load_json, table, task_link, vocab_label, write_page
from paper_models import gap_words

DATA_FILE = "eeg_many_labs.json"
PAGE = "eeg_many_labs.md"

_RELATIONS = {
    "base_form": "base form of",
    "variant": "variant of",
    "new_variant": "new variant of",
    "new_task": "new task; the nearest catalog task is",
    "unclear": "unclear; compared with",
}
_REPORT_KINDS = {"stage_1": "Stage 1 report", "journal": "published report"}
_NOT_SHOWN_FACETS = {"population"}
_GROUPS = [("rules", "Rules"), ("motivators", "Motivators"), ("phases", "Phases"), ("facets", "Facets")]


def load_data(data_dir: Path) -> dict | None:
    """Return the content of data/eeg_many_labs.json, or None when the file is absent."""
    path = data_dir / DATA_FILE
    return load_json(path) if path.is_file() else None


def check_data(data: dict, model_stems: set[str]) -> list[str]:
    """Return the problems of the data file; an empty list when it is consistent.

    Parameters:
        data: The content of data/eeg_many_labs.json.
        model_stems: The file stems of the valid paper models.

    Returns:
        One line per problem: a paper listed in no group or in two, a group entry with no
        paper record, a paper with no valid model, a missing description or heading, a
        paper on the project list with no stage.
    """
    problems = []
    listed = [stem for group in data["groups"] for stem in group["papers"]]
    for stem in sorted(set(listed)):
        if listed.count(stem) > 1:
            problems.append(f"{DATA_FILE}: {stem} is listed in more than one group")
        if stem not in data["papers"]:
            problems.append(f"{DATA_FILE}: {stem} is in a group but has no entry under papers")
    for stem, paper in data["papers"].items():
        if stem not in listed:
            problems.append(f"{DATA_FILE}: {stem} is in no group")
        if stem not in model_stems:
            problems.append(f"{DATA_FILE}: {stem} has no valid file in data/paper_models/")
        for key in ("heading", "description"):
            if not paper.get(key):
                problems.append(f"{DATA_FILE}: {stem} has no {key}")
        replication = paper.get("replication", {})
        if replication.get("on_project_list") and not replication.get("stage"):
            problems.append(f"{DATA_FILE}: {stem} is on the project list but has no stage")
    return problems


def generate(docs_dir: Path, data_dir: Path, models: list[dict]) -> int:
    """Write docs/source/papers/eeg_many_labs.md.

    Parameters:
        docs_dir: The docs/source/ root.
        data_dir: The data/ directory.
        models: The result of `paper_pages.load_models`.

    Returns:
        The number of files written: 1, or 0 when data/eeg_many_labs.json is absent.
    """
    data = load_data(data_dir)
    if data is None:
        return 0
    by_stem = {m["stem"]: m for m in models}
    problems = check_data(data, set(by_stem))
    if problems:
        sys.exit("\n".join(problems))
    tasks = load_json(data_dir / "task_details.json")
    names = {
        "tasks": {t["hedtsk_id"]: t["canonical_name"] for t in tasks},
        "variants": {v["variant_id"]: v["name"] for t in tasks for v in t.get("variants", [])},
        "games": {g["game_type"]: g["name"] for g in load_json(data_dir / "task_game_defs.json")["game_types"]},
    }
    write_page(docs_dir / "papers" / PAGE, page_text(data, by_stem, names))
    return 1


def page_text(data: dict, by_stem: dict[str, dict], names: dict[str, dict]) -> str:
    """Return the Markdown of the page.

    Parameters:
        data: The content of data/eeg_many_labs.json.
        by_stem: The loaded paper models keyed by file stem.
        names: Display names: `tasks` by hedtsk_id, `variants` by variant id, `games` by game type.
    """
    lines = [f"# {data['title']}", ""]
    for paragraph in data["intro"]:
        lines += [paragraph, ""]
    if any(by_stem[stem]["model"]["coding"]["status"] != "reviewed" for stem in data["papers"]):
        lines += [
            ":::{warning}",
            "Models marked **draft** on their own pages have not been reviewed against their papers.",
            ":::",
            "",
        ]
    lines += ["## Overview", ""]
    rows = []
    for group in data["groups"]:
        for stem in group["papers"]:
            paper = data["papers"][stem]
            rows.append(
                [
                    f"[{paper['heading']}]({stem}.md)",
                    group["title"],
                    str(len(by_stem[stem]["model"]["tasks"])),
                    _stage(paper["replication"]),
                ]
            )
    lines += [table(["Paper", "Kind of task", "Tasks modeled", "Replication"], rows), ""]
    source = data["source"]
    lines += [f"Replication status as read on {source['status_read_on']} from <{source['project_site']}>.", ""]
    for group in data["groups"]:
        lines += [f"## {group['title']}", "", group["lead"], ""]
        for stem in group["papers"]:
            lines += _paper_section(stem, data["papers"][stem], by_stem[stem]["model"], names)
    lines += ["## Source", "", source["project_paper"], ""]
    return "\n".join(lines).rstrip() + "\n"


def _stage(replication: dict) -> str:
    return replication["stage"] if replication.get("on_project_list") else "not on the project's list"


def _paper_section(stem: str, paper: dict, model: dict, names: dict[str, dict]) -> list[str]:
    source = model["paper"]
    citation = source["citation"]
    if source.get("doi"):
        citation += f" DOI [{source['doi']}](https://doi.org/{source['doi']})"
    lines = [f"### {paper['heading']}", "", citation, "", f"**The experiment.** {paper['description']}", ""]
    lines += ["**In the replication project.**", ""] + _replication_lines(paper["replication"]) + [""]
    lines += [f"**Game model.** The full model is on [the page of this paper]({stem}.md).", ""]
    earlier: list[dict] = []
    for entry in model["tasks"]:
        game = entry["game_type"].get("value", "")
        same_game = [e for e in earlier if e["game_type"].get("value", "") == game]
        lines += _task_lines(entry, same_game[0] if same_game else None, names)
        earlier.append(entry)
    return lines


def _replication_lines(replication: dict) -> list[str]:
    if not replication.get("on_project_list"):
        return [
            "- Status: among the 27 papers chosen, but not on the project's list of replications; no team or report is listed."
        ]
    lines = [f"- Status: {replication['stage']}."]
    lines.append(f"- What is replicated: {replication.get('replicated') or 'not yet stated; no Stage 1 report is listed.'}")
    if replication.get("lead"):
        lines.append(f"- Lead: {replication['lead']}")
    reports = [
        f"{_REPORT_KINDS.get(r['kind'], vocab_label(r['kind']))} [{r['doi']}](https://doi.org/{r['doi']})"
        for r in replication.get("reports", [])
    ]
    if reports:
        lines.append("- Reports: " + "; ".join(reports))
    if replication.get("outcome"):
        lines.append(f"- Outcome: {replication['outcome']}")
    return lines


def _answer(item: dict) -> str:
    """Return one answer of a model as text; empty when it has no value."""
    value = item.get("value")
    if not value:
        return ""
    text = ", ".join(vocab_label(v) for v in value) if isinstance(value, list) else vocab_label(value)
    return text + (" (nearest value)" if item.get("fit") == "nearest" else "")


def _answers(entry: dict) -> dict[tuple[str, str], str]:
    """Return the rules, motivators, phases and facets of a task as {(group, name): text}."""
    out = {}
    for key, item in entry.get("rules", {}).items():
        out[("rules", vocab_label(key))] = _answer(item)
    for key, item in entry.get("motivators", {}).items():
        out[("motivators", vocab_label(key))] = _answer(item)
    out[("phases", "phases")] = _answer(entry.get("phases", {}))
    for key, item in entry.get("task_facets", {}).items():
        if key not in _NOT_SHOWN_FACETS:
            out[("facets", vocab_label(key))] = _answer(item)
    return out


def _catalog_text(match: dict, names: dict[str, dict]) -> str:
    relation = match.get("relation", "")
    task_id = match.get("hedtsk_id", "")
    if not task_id:
        return "new task; no catalog task is near" if relation == "new_task" else "not stated"
    text = f"{_RELATIONS.get(relation, 'compared with')} {task_link(task_id, names['tasks'].get(task_id, task_id), 'papers')}"
    variant = match.get("hedvar_id", "")
    return text + (f", variant *{names['variants'].get(variant, variant)}*" if variant else "")


def _task_lines(entry: dict, earlier: dict | None, names: dict[str, dict]) -> list[str]:
    """Return the short game model of one task: in full, or as differences from `earlier`."""
    game = entry["game_type"].get("value", "")
    game_text = names["games"].get(game, "no game type fits")
    if entry["game_type"].get("fit") == "nearest":
        game_text += " (nearest value)"
    lines = [
        f"**{entry['task_label']}**",
        "",
        f"- Game type: {game_text}",
        f"- Catalog: {_catalog_text(entry['catalog_match'], names)}",
    ]
    answers = _answers(entry)
    if earlier is None:
        for group, title in _GROUPS:
            text = "; ".join(
                name if group == "phases" else f"{name}: {value}"
                for (g, name), value in answers.items()
                if g == group and value
            )
            if group == "phases":
                text = answers[("phases", "phases")]
            if text:
                lines.append(f"- {title}: {text}")
    else:
        before = _answers(earlier)
        differences = [
            f"{key[1]}: {answers.get(key) or 'none'} (there: {before.get(key) or 'none'})"
            for key in list(answers) + [k for k in before if k not in answers]
            if answers.get(key, "") != before.get(key, "")
        ]
        if differences:
            lines.append(f"- Differs from *{earlier['task_label']}* in: " + "; ".join(differences))
        else:
            lines.append(f"- Rules, motivators and facets as for *{earlier['task_label']}*; the two differ in their settings.")
    combined = [
        f"{names['games'].get(c.get('game_type', ''), c.get('task', ''))} ({vocab_label(c.get('how', ''))})"
        for c in entry.get("combined_with", [])
        if c.get("game_type") or c.get("task")
    ]
    if combined:
        lines.append("- Combined with: " + "; ".join(combined))
    gaps = [
        f"`{row['proposed']}` ({gap_words(row['part'], row['name'])})"
        for row in entry.get("not_in_vocabulary", [])
        if row.get("proposed")
    ]
    if gaps:
        lines.append("- Not in the vocabulary (proposed): " + "; ".join(gaps))
    if entry.get("game_model_limits"):
        lines.append(f"- Game model limits: {html.escape(entry['game_model_limits'], quote=False)}")
    return lines + [""]
