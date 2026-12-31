# The Catalog's data

Everything the site is generated from lives here and is edited here, by pull request.

| File                         | What it holds                                                                                                                                                                              | Edited how                                                                                     |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| `task_details.json`          | The tasks: identifiers, names and aliases, definitions, inclusion tests, the base form (what defines the task: the game type and the rules, motivators and facets every variation shares, settings, material), the variations (each a complete record), process links, references | By hand, in a PR; validated by the schema and by `src/generate_docs.py`                        |
| `process_details.json`       | The processes and their categories: definitions, aliases, references, linked tasks                                                                                                         | Same                                                                                           |
| `task_game_defs.json`        | The game vocabulary: game types with their rules (question, default, values), motivator questions, phases, settings, ways of combining games, and the list of answers (provisional)        | By hand, in a PR, before any record uses a new value; validated by its schema                  |
| `task_facet_defs.json`       | The twelve facets:  question, description, and values with definitions and HED tags                                                                                                        | Same                                                                                           |
| `task_phase_defs.json`       | The working terms of the phase form (provisional, 2026-12-30): each name a task page shows that is not a stored name, beside the stored name it stands for; how a stored phase is written; the kinds of gap | By hand; see "The phase form" below                                                            |
| `task_phase_entries.json`    | The hand entries of the phase form (provisional, 2026-12-30): what was read from a description to write a task or a variation as a list of phases, and what is not written (gaps)          | By hand; see "The phase form" below                                                            |
| `vocabulary_candidates.json` | The register of values, rules and settings considered for the vocabulary and held back, with where each was seen and when it would be promoted                                             | By hand; a record may cite a candidate in its `candidates` list                                |
| `schemas/*.schema.json`      | JSON Schemas (draft-07) for the five JSON files above and the two BrainMap files; editors that understand them flag shape errors as you type                                                                          | Rarely; when the record shape changes                                                          |
| `datasets.json`              | The datasets of every repository: ids, the task names their authors used, and the tasks the participants do; see "Datasets" below                                                           | By hand; `src/build_nemar_datasets.py` refreshes the keys it owns; checked by `src/generate_docs.py` |
| `mappings/*.tsv`             | The curated correspondence with the Cognitive Atlas, one row per entity; see `mappings/README.md`                                                                                          | By hand; `src/build_atlas_maps.py` refreshes the descriptive columns without touching curation |
| `atlas_summary.json`         | Statistics about the Cognitive Atlas snapshot, for the Atlas essays                                                                                                                        | Recomputed by `src/build_atlas_data.py` from the archive                                       |
| `cogpo_summary.json`         | CogPO (Cognitive Paradigm Ontology) classes by branch, the paradigm list and the six dimension vocabularies                                                                                | Recomputed by `src/build_cogpo_data.py` from the archive                                       |
| `brainmap_summary.json`      | BrainMap's paradigm classes with their definitions, pages and first and most citing papers                                                                                                 | Recomputed by `src/build_brainmap_data.py` from the archive                                    |
| `brainmap_class_map.json`    | The curated correspondence of BrainMap and CogPO paradigm classes with the tasks and variations; one entry per class, with its review state                                                | By hand; checked by `src/generate_docs.py`                                                     |
| `task_family_defs.tsv`       | The task families: display order, name, scope                                                                                                                                              | By hand                                                                                        |
| `eeg_many_labs.json`         | The origin papers of the #EEGManyLabs replication project: page order, a description of each experiment, replication status                                                                | By hand                                                                                        |

`paper_models/` holds the template for modeling the tasks of one paper and, in time, one filled-in file per paper; `paper_models/README.md` says how. Those files are checked by `python src/paper_models.py check data/paper_models/`, not by `src/generate_docs.py`, which reads them only to write the paper pages under `docs/source/papers/`.

The two JSON files began as an export from the research workspace that found the citations (see `src/import_catalog.py`, kept as the record of that one-time migration). Since 2026-09-19 this directory is their home.

## Editing a task or process

1. Edit the JSON. Keep the file ASCII except inside recorded data (author names, titles), keep two-space indentation, and keep records in their existing order. The `inclusion_test` is three lists: `procedure` (ordered steps, each a sentence ending in a period), `manipulations` and `measurements` (one variable or measure per item, no final period; an item begins with a capital unless its first word is an initialism such as fMRI or a conventionally lowercase term such as d-prime). Every list has at least one item.
2. Run `python src/generate_docs.py`. It validates before writing: schema shape, unique identifiers, every `hed_process_ids` entry resolving to a process, every process's `tasks` list agreeing with the tasks that name it, `task_count` and the header counts, reference `roles` from the allowed vocabulary, every game, rule, motivator, facet, setting, phase and candidate value existing in the vocabulary files, no catalog record carrying the facet `population`, every variation having the list `answers`, and every `variant_id` unique and of the form `hedvar_<task slug>__<slug>`. A failure names the record and writes nothing. The run also prints notes, which do not stop it: a variation that leaves a rule unanswered, and a variation whose answer differs from one its base form states.
3. Commit the data and the regenerated pages together. CI regenerates and fails the PR if they disagree.

### Linking a task to a process

Every task is linked to at least one process. Add the process id to the task's `hed_process_ids`, and add the task to the process's `tasks` list (`{"hedtsk_id": ..., "canonical_name": ...}`) and bump its `task_count`. The validator checks that both sides agree.

### Adding a variation or a vocabulary value

Add the record to the task's `variants` with a `name`, a stored `variant_id` of the form `hedvar_<task slug>__<variant slug>`, a `description` in plain language of what the participant sees and does, and every answer of its own: under `rules` an answer to every rule of the task's game type, the `motivators` and `task_facets` that hold for it, its `phases` and `combined_with` when it has them, its `answers`, and `hed_process_ids` for the processes it adds to the task's. `answers` lists the answers the form asks of the participant, one line each, in the terms of the `answers` section of `task_game_defs.json`: a line starts with its label as the key and the form of the answer as the value (`"game_answer": "categories"` for the game's own answer), then `options`, `when`, `told` and an optional `note`. The shape of a line is decided and its values are provisional. A form that asks for several answers of the game's own has a `game_answer` line for each, with a note saying which answer the line is (provisional); an empty list says that no answer is asked, and a variation without `answers` is an error. Nothing is taken from the base form or from a default: the task record states only what defines the task, and a page leaves unsaid what a variation shares with it. A form designed for a group (children, patients) says so under the facet `designed_for`; `population`, who was tested, is not a catalog facet. A named edition that changes only its items, length or norms is not a record but one of the task's `aliases`. The site's [task facets and variations](https://www.hedtags.org/hed-task/methods/task_criteria/04_task_facets_and_variants.html) page says what makes a variation and what is a manipulation instead. `MODEL.md` at the repository root says which of these conventions are decided and which are provisional.

A value the vocabulary lacks goes into `task_game_defs.json` or `task_facet_defs.json` first, with its definition, and is then used in the record. A value seen in only one task goes into `vocabulary_candidates.json` instead, and the record cites its `candidate_id` in `candidates`.

### Adding a reference

A reference carries bibliographic fields, an `ids` block (`doi`, `pmid`, `openalex_id`, `pmcid`, `s2_id`, `arxiv_id`, any may be null), `oa_status`, a `citation_string`, and `roles`. Give every new reference a real role:

- `historical` for a paradigm-defining or foundational paper; it is published under "Key references" (tasks) or "Fundamental references" (processes)
- `review` for a review or meta-analysis, `experiment` for an empirical paper, `dataset` for a dataset paper, `other` when none fits

`unknown` is the legacy value on references imported before roles were curated; do not use it for new entries.

After adding or changing a reference, run `python src/check_references.py`. It compares each reference's citation string with the bibliographic record its DOI resolves to and reports the ones that disagree, which is how a DOI attached to the wrong paper is caught. A tool-filled DOI is not trusted until the two agree.

## Task families and process categories

A family groups tasks by what the participant does, not by which cognitive process the task is thought to measure. That is the same principle the task criteria use to decide whether two experiments are the same task: procedure first. The Catalog's process list covers the other axis, so the two views cross-link rather than duplicate one another. Categories group processes by research tradition in the same organizational spirit.

Families and categories are organizational, not a hierarchy (GitHub issue 28). A task or process may belong to several, so membership is a list on the record itself: `families` on a task in `task_details.json`, `categories` on a process in `process_details.json`. Each entry has:

- `family_id` or `category_id` - must exist in `task_family_defs.tsv` or in the `categories` array
- `role` - `primary` for the one family or category the record is filed under (its page holds the full entry; the sidebar and listings place it there), `secondary` for a cross-listing. Exactly one entry is `primary`.
- `confidence` - `high` (the default when omitted) or `review`. A `review` mark flags a judgement call for a second opinion: on the primary, "not sure this is the right home"; on a secondary, "not sure this belongs here at all". Review entries are listed under "Marked for review" on the family or category page.
- `rationale` - one line saying why; required on a secondary and on any `review` entry, naming the alternative or the doubt

The site documents the same rules in the [task family assignment](https://www.hedtags.org/hed-task/methods/task_criteria/06_task_family_assignment.html) and [process category rules](https://www.hedtags.org/hed-task/methods/process_criteria/04_process_category_rules.html) pages.

`task_family_defs.tsv`

- `family_id` - snake_case identifier, used in page paths and anchors
- `order` - display order on the task index and in the sidebar
- `name` - display name, sentence case
- `scope` - one or two sentences saying what procedure the family covers and what is measured

`src/generate_docs.py` fails if a record has no primary or more than one, lists a family or category twice, names an unknown id, omits a required rationale, or if a family or category has no primary member. A category's `process_count` must equal the number of processes filed under it.

The one-time move from the former `task_families.tsv` to the `families` field is recorded in `src/migrate_memberships.py`.

## Datasets

`datasets.json` (schema `schemas/datasets.schema.json`) has one entry for each dataset the Catalog knows: 900 on 2026-12-20, all of them datasets of [NEMAR](https://nemar.org) (mirror of 2026-10-13), 579 of them also OpenNeuro datasets. It replaces the two NEMAR tables that were kept under `mappings/` (removed on 2026-12-21), which one conversion (`src/convert_nemar_table.py`, kept as its record) turned into this file. Like `brainmap_class_map.json` it has a `description`, `sources` (each named source of what was read, with its date) and a list, `datasets`.

An entry has:

- `dataset_id` - an id minted here, `hedds_<first author>_<year>_<three title words>`, never changed. No part of it comes from a repository's number. Any id of an entry finds it (provisional).
- `ids` - one item for each copy of the dataset: `repository` (from a fixed list), `id`, `name` (the title in that repository, or null), `doi` (or null) and, when known, `role` `original` for the first deposit. The program `src/build_nemar_datasets.py` writes the NEMAR `name` and `doi` and the OpenNeuro `doi`; the OpenNeuro `name` stays null until OpenNeuro is read.
- `author_task_names` - every task name the dataset itself uses, exactly as written, each with where it was `found_in` (`file_names`, `readme`, `events`, `sidecar` or `metadata`). The program adds the names of the file names. A name only helps to find the recordings; it is not evidence of which task was done.
- `tasks` - one item for each task the participants do, written by hand: `does`, `game_type` (null when `basis` is `none`), `combined_with` (a second job done inside the task), `where` (which session, runs or blocks), `author_task_names` (the names it is found under; left out when it is under all of them), `basis`, `same_kind_as`, `confidence`, `read_from`, `checked`, `notes` and `history`. Blocks, runs or sessions that differ in any game are separate tasks; a job done at the same time as the main game is a `combined_with` inside one task (provisional, `MODEL.md`).
- `notes` - anything about the dataset as a whole.

The `basis` of a task is `first_pass` (a game type from a first reading of the dataset's description, README and event files, done by language-model sessions on 2026-12-09), `same_kind` (the same, with a catalog task or a paper model of the same kind of task named in `same_kind_as`) or `none` (no game type: the files do not say what the participant does, or the recording is not a task). On 2026-12-21 the file held 1,079 tasks in 743 entries: 851 `first_pass`, 186 `same_kind` and 42 `none`. Every task is `checked` false: a person has confirmed none of them. A task that the conversion split from a table row that joined games with "; " carries a `history` item saying so, and a task changed when those drafts were read by hand on 2026-12-21 carries one starting "step 10 of the conversion".

The tasks of a dataset that a paper model names under `paper.datasets` are not stored: the entry has none, and `src/dataset_records.py` reads them from the model (`own_paper` for a name that a task entry lists under `dataset_tasks`, `not_modeled` for a name the model lists under `tasks_not_modeled`). 157 datasets are covered so. Nothing derivable from another file here is stored in this one (decided, 2026-12-19). `python src/paper_models.py check data/paper_models/` notes a covered dataset that also has tasks of its own.

`src/generate_docs.py` checks the file before it writes anything: the schema, game types and combination words in `task_game_defs.json`, task names in the entry's list, `same_kind_as` ids that exist, `read_from` in `sources`, no id in two entries, `dataset_id` unique, and ASCII everywhere except the letters of a `name`. The pages read it through `src/dataset_records.py`, which gives each task and name one row, the shape of the old table (361 `own_paper`, 28 `not_modeled`, 2,314 `first_pass`, 183 `same_kind` and 96 `none` rows on 2026-12-20).

To refresh the program's keys from a local mirror: `python src/build_nemar_datasets.py --mirror <dataset_repos directory of a NEMAR mirror>` (`--check` reports whether the file is out of date; it writes nothing else, and a dataset of the mirror that the file lacks is counted, not added).

## The phase form

Provisional (2026-12-30): every name here may change, and both files are meant to go when the stored records are moved to the phase form.

The task pages do not show a stored record as it is. `src/phase_form.py` turns each task of `task_details.json` into a **task file** - the base form and every variation as a list of phases - and the page generators read task files only. Nothing in `task_details.json`, `task_game_defs.json` or `task_facet_defs.json` is changed by this. A task file is computed from the stored record alone where that is enough: one phase `perform_game` for a game played in one stretch, the three phases `perform_game`, `hold_in_memory` and `take_test` for a form of the game Study, then be tested in which the test comes after the study, and a stored phase under its working name. Everything else is a hand entry.

`task_phase_defs.json` holds:

- `terms`: a working term has a `key`, a `kind` (`phase`, `phase_line`, `phase_rule`, `rule` or `facet`), the `game` or the phase (`of_phase`) it belongs to, the stored rule or facet it stands for (`stored_as`), its `question`, and its `values`, each with the stored answers it stands for (`stored_as`) and a `definition`. A `definition` of null means that the stored definition is used or that none is written yet; the page "What is not written" lists the second kind. The term `material_batch` also names the stored answers that are not a batch (`not_a_batch`) and, for each, the test form that says the rest of it (`said_by_test_form`): where a form shows that test form, the stored answer is not repeated in the block "Stored today as rules of this form". The term `tested_on` is a rule of the phase `take_test`, written where the stored phase is `transfer`. The term `goal` (kind `phase_line`) is the line of a phase that says in plain words what the participant is trying to do in the phase; the line is not a word from a list, so the term has no values (provisional, 2026-12-30).
- `stored_phases`: for each phase of `task_game_defs.json`, the working phase it is written as.
- `gap_kinds`: the kinds of gap, each with a definition.

`task_phase_entries.json` holds, by stored id:

- `tasks`: the `base_phases` of a task whose base form is not the one phase `perform_game`, and `goals`: the goal of each phase of the base form, in general words, by the id of the phase.
- `variations`: one entry for a variation that needs one. Its keys: `words` (stored rule -> the words that say its answer for this form; a form of Respond under a rule has them for `rule_asks` and for each of `competitor`, `response_demand`, `cue`, `rule_stability`, `rule_source` and `reference` that is not at its default, and for no rule at its default); `study_strategy`, `judged_property`, `material_batch`, `study_material` and `test_material` (a form of the study game); `phases` (the phases of the form, where they are not the computed ones); `presented` and `answers` (what is presented in a phase, and the phase an answer line belongs to); `order` (the order of the phases, with a repeat group); `said` and `kept` (stored answers that the structure says, or that are kept and not shown as rules); `gaps`, each a `kind` and a sentence; and `goals`, the goal of each phase of the form by the id of the phase. A variation states the goal of every one of its phases in full: where the goal is the goal of the base form, the same words are written again, and the page marks the line as the same. A phase for which no goal can be written has none in `goals`; a gap that names the phase under `no_goal` says why, and the page reads "goal: not written".
- `acts`, also a key of a variation's entry: for a phase in which no answer is collected, the words that say what the participant does in it, by the id of the phase - the movement that is the game, the path through a maze, a judgment made while studying. A verb phrase in lower case with no full stop, taken from the description. The page shows the words after "Responds:", where a phase without them reads "Responds: nothing"; the task file carries them as the key `act` of the phase. An act for a phase that has a stored answer, or for a wait that something fills, stops the conversion (provisional, 2026-12-31).
- The id of a phase is its name and its count among the phases of that name in the form, in order: `perform_game_1`, `take_test_2`; a phase with no name is `unnamed_1`.
- An entry of `phases` names a `phase` (or gives a `label` where no phase name fits) and may give its `rules`, `facets`, `material`, `answers` and whether the phase is run with trials (`run`). A phase `perform_game` with `learns` is one in which the participant learns what a later phase calls on, as in the study of a study game: the rules of the game and the stored answer lines are not written in it unless the entry says so, and its goal says what is learned (provisional, 2026-12-30: no phase is named `learn_something`). In every entry what it leaves out is taken from the stored record.

`python src/phase_form.py check` validates both files and prints counts; `python src/phase_form.py write OUT_DIR` writes the 101 task files as JSON. `src/generate_docs.py` runs the same checks before it writes anything: an id that is not stored, a phase or a kind of gap that is not defined, words that are missing or that belong to a rule at its default, a goal for a phase the form does not have, and a key that is not known are errors. A phase with neither a goal nor a gap that says why is not an error; `check` counts such phases and prints the first ten. There is no JSON Schema for the two files yet (provisional, 2026-12-30).
