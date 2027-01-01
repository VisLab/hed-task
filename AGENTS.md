# hed-task

Purpose: HED task models - every behavioral and neuroimaging task modeled as a game (game type, rules, motivators, phases, facets) and linked to the cognitive processes it is hypothesized to engage, so that tasks can be compared; published as a Sphinx website. The task catalog of traditional tasks from the Cognitive Atlas is the starting point; the tasks of papers are modeled with the template in `data/paper_models/`. Not in scope: HED tooling, schema definitions, and the validation test suite - those live in `hed-python`, `hed-schemas`, and `hed-tests`.

## Commands

Test framework: unittest. Never convert the suite to pytest style as a side effect of other work. Run the suite with `python -m unittest discover -s tests`.

Always run in the virtual environment - the system interpreter does not have the docs dependencies installed.

- Install dev env: `pip install -e ".[dev,docs]"`
- Lint: `python -m ruff check .`
- Format check: `python -m ruff format --check .`
- Audit reference identifiers against their citations: `python src/check_references.py` (prints; does not fail)
- Generate the docs pages: `python src/generate_docs.py`
- Build the site: `python -m sphinx -b html docs/source docs/_build/html`. After a toctree change build clean (`-E -a`); an incremental build leaves the old sidebar on pages whose source did not change.

Local development uses `pip`; GitHub Actions uses `uv`. Do not use `uv` locally unless asked.

## Layout

- `src/` - the generators. `generate_docs.py` is the entry point; `src/generators/` holds one module per page family.
- `docs/source/` - Sphinx sources, built into `docs/_build/`. Two kinds of page: **narrative pages** (`index.md`, `introduction.md`, `task_model.md`, `task_model_status.md`, `process_model.md`, `modeling_process.md`, `tasks_papers_and_datasets.md`, `how_to_use_the_catalog.md`, `atlas/what_is_the_cognitive_atlas.md`, `atlas/the_catalog_vs_the_atlas.md`, `atlas/task_mapping.md`, `atlas/process_mapping.md`, everything under `cogpo/` and `methods/`) are hand-written Markdown, edited directly, each marked by a comment at the top; **catalog pages** (`tasks/`, `processes/`, `task_process_links.md`, `_generated/`) are generated - edit the generator or the data, not these files. `generate_docs.py` lists the generated paths in `GENERATED_PATHS` and touches nothing else.
- `data/` - the Catalog: `task_details.json`, `process_details.json`, `schemas/`, `mappings/`, `atlas_summary.json`, `cogpo_summary.json`, `brainmap_summary.json`, `brainmap_class_map.json` (the BrainMap and CogPO correspondence), `datasets.json` (the datasets: their ids, their authors' task names and the tasks their participants do), the game vocabulary (`task_game_defs.json`, `task_facet_defs.json`), the phase form (`task_phase_defs.json`, `task_phase_entries.json`: provisional working terms and hand entries from which `src/phase_form.py` computes the task files that the task pages show; the stored records are not changed), the task-family definitions, and `paper_models/` (the template and the task models of papers; checked by `python src/paper_models.py check data/paper_models/`, not by `generate_docs.py`). Edited here by pull request; `generate_docs.py` validates all of it except `paper_models/` before writing. See `data/README.md`.
- `tests/` - unit tests.
- `MODEL.md` - the model as it stands: every modeling statement tagged decided, provisional or open. Read it before any modeling work, and name it in every agent brief. It is rewritten, not appended to, when the model changes.
- `.status/` - working notes. Gitignored; local to each machine.

## Conventions that differ from defaults

- **ASCII only** in prose, code, comments, and filenames: `-` not em or en dashes, `->` not arrows, `...` not an ellipsis character, straight quotes. Exception: genuine data - author names, dataset titles, recorded API responses - keeps whatever characters it actually contains.
- **Sentence case for every markdown heading**: capitalize the first word and proper nouns or acronyms (HED, BIDS, JSON, AI) only. `## Task structure overview`, not `## Task Structure Overview`. This applies to generated pages too, so it is a property of the generator output.
- **No name of the person who gave a ruling** in a record, a page, `MODEL.md` or a code comment: write the status and the date, `(provisional, 2026-12-21)`, with no name, no answer letter and no step label. Authors in citations and credits keep their names.
- Google-style docstrings, with `Parameters:` rather than `Args:`.
- `snake_case.py` for Python, `snake_case.md` or `.rst` for documentation.
- Use `pathlib` and relative paths; never hardcode an absolute path.

## Rules that are easy to get wrong

- The catalog pages under `docs/source/` are generated. `src/generate_docs.py` deletes and rewrites them in one pass, so running it as a "does this work" check will show up as a large diff. Run it only when regeneration is the intended change. Narrative pages are never generated; do not add prose to `src/generators/`.
- The criteria documents are the hand-maintained pages under `docs/source/methods/`. `src/import_catalog.py` is the record of the one-time 2026-09-18 import from the task-research workspace, not part of the workflow; do not point it at anything without asking.
- `mdformat` must not be run over `docs/source/`. It rewrites the generated MyST directives into a form Sphinx cannot parse. The CI check is scoped to the repository root for this reason.
- Lint config lives in `pyproject.toml`. Do not restate the rule list anywhere else, and never let an autofix reorder an `__init__.py` - their import order is curated to avoid circular imports.

## Where the thinking lives

`.status/` is gitignored - local to this machine, absent from clones and worktrees.

- `.status/README.md` - the index. Read this first; it lists what is active.
- `.status/decisions.md` - the history of how things came to be. It does not say what holds now: `MODEL.md` at the repository root does, and an old entry may have been replaced since. Read an entry only when Kay names it or when you need the reason behind a statement. Append entries; never rewrite one.
- `.status/plans/*.md` - active plans. Check the `Status:` header and the `[ ]` markers before starting work.
- File names in `.status/plans/` and `.status/prompts/` start with the date the file is created, as notes do: `YYYY-MM-DD_slug.md` (`2026-12-11_paper_batch_10_models.md`). The name keeps that date when the file is later edited.
- IMPORTANT: do not read `.status/archive/` or `.status/notes/` unless I name a file. Do not delete or rewrite anything under `.status/` without asking.

## Working agreements

- Lead with the conclusion. Three or four sentences of takeaway, then the detail.
- Show evidence, not assertions: the command you ran and its real output. For catalog work, include counts and a sample of records.
- Give the file name and the line number when reporting a finding or a change.
- Temporary scripts, experiments, and one-off test files go in `.status/scratch/` - never the repository root.
- Say so explicitly when you are guessing about an external API or data format.
- Never ask Kay to review a list of records (provisional, 2026-12-20). Prove the mechanical part by script, read every judgment case yourself and fix the plain errors, merge the rest into the few questions they turn on, and bring Kay one worked example per question - a handful in all. Apply each answer to its group yourself and report only counts and exceptions.

## Choice questions and answer words

Provisional since 2026-12-16: these words are being tried.

- Ask Kay a choice in the chat as lettered text, never in a selection dialog: one line per option saying what will be done, then your pick and its reason. End with: "Answer with a letter and decided, provisional or once - or open, explain, rethink." A general rule gets its own option; never fold a rule into an option about one case.
- Kay answers with a letter and one word:
  - `decided` - final. It may be written as a rule, enforced by the validator as an error and stated on the site. Changing it needs a new question to Kay.
  - `provisional` - the working choice. Do it now and apply it to cases of the same kind without asking again. Write "provisional" wherever you record it or pass it on, ask in any brief for the cases where it gives a bad result, and do not enforce it as an error or state it on the site as a rule.
  - `once` - this item only. No rule follows; do not apply it to other cases or cite it as a precedent.
- Or with one word alone:
  - `open` - no choice. Leave things as they are, record the question as open, and do not ask again without new evidence.
  - `explain` - restate the question and the options in plain words, with one concrete example of what changes under each, then ask again.
  - `rethink` - none of the options is right; come back with different ones.
- A bare letter, "yes", "okay", "go ahead", "for now" and "let's try this" mean provisional. Nothing is decided without the word "decided".
- The word covers what the option says will be done. A rule that rides inside an option is provisional at most.
- Record the answer with Kay's exact words. A `.status/decisions.md` heading starts with `[decided]`, `[provisional]` or `[once]`.
