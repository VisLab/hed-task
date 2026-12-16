# The Catalog's data

Everything the site is generated from lives here and is edited here, by pull request.

| File                         | What it holds                                                                                                                                                                              | Edited how                                                                                     |
| ---------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | ---------------------------------------------------------------------------------------------- |
| `task_details.json`          | The tasks: identifiers, names and aliases, definitions, inclusion tests, the base form (game type, rules, motivators, facets, settings, material), variants and versions, process links, references | By hand, in a PR; validated by the schema and by `src/generate_docs.py`                        |
| `process_details.json`       | The processes and their categories: definitions, aliases, references, linked tasks                                                                                                         | Same                                                                                           |
| `task_game_defs.json`        | The game vocabulary: game types with their rules (question, default, values), motivator questions, phases, settings, and ways of combining games                                           | By hand, in a PR, before any record uses a new value; validated by its schema                  |
| `task_facet_defs.json`       | The eleven facets:  question, description, and values with definitions and HED tags                                                                                                        | Same                                                                                           |
| `vocabulary_candidates.json` | The register of values, rules and settings considered for the vocabulary and held back, with where each was seen and when it would be promoted                                             | By hand; a record may cite a candidate in its `candidates` list                                |
| `schemas/*.schema.json`      | JSON Schemas (draft-07) for the five JSON files above and the two BrainMap files; editors that understand them flag shape errors as you type                                                                          | Rarely; when the record shape changes                                                          |
| `mappings/*.tsv`             | The curated correspondence with the Cognitive Atlas, one row per entity; see `mappings/README.md`                                                                                          | By hand; `src/build_atlas_maps.py` refreshes the descriptive columns without touching curation |
| `atlas_summary.json`         | Statistics about the Cognitive Atlas snapshot, for the Atlas essays                                                                                                                        | Recomputed by `src/build_atlas_data.py` from the archive                                       |
| `cogpo_summary.json`         | CogPO (Cognitive Paradigm Ontology) classes by branch, the paradigm list and the six dimension vocabularies                                                                                | Recomputed by `src/build_cogpo_data.py` from the archive                                       |
| `brainmap_summary.json`      | BrainMap's paradigm classes with their definitions, pages and first and most citing papers                                                                                                 | Recomputed by `src/build_brainmap_data.py` from the archive                                    |
| `brainmap_class_map.json`    | The curated correspondence of BrainMap and CogPO paradigm classes with the tasks and variations; one entry per class, with its review state                                                | By hand; checked by `src/generate_docs.py`                                                     |
| `task_family_defs.tsv`       | The task families: display order, name, scope                                                                                                                                              | By hand                                                                                        |
| `eeg_many_labs.json`         | The origin papers of the #EEGManyLabs replication project: page order, a description of each experiment, replication status                                                                | By hand                                                                                        |

`paper_models/` holds the template for modeling the tasks of one paper and, in time, one filled-in file per paper; `paper_models/README.md` says how. Those files are checked by `python src/paper_models.py check data/paper_models/`, not by `src/generate_docs.py`, and nothing on the site is generated from them yet.

The two JSON files began as an export from the research workspace that found the citations (see `src/import_catalog.py`, kept as the record of that one-time migration). Since 2026-09-19 this directory is their home.

## Editing a task or process

1. Edit the JSON. Keep the file ASCII except inside recorded data (author names, titles), keep two-space indentation, and keep records in their existing order. The `inclusion_test` is three lists: `procedure` (ordered steps, each a sentence ending in a period), `manipulations` and `measurements` (one variable or measure per item, no final period; an item begins with a capital unless its first word is an initialism such as fMRI or a conventionally lowercase term such as d-prime). Every list has at least one item.
2. Run `python src/generate_docs.py`. It validates before writing: schema shape, unique identifiers, every `hed_process_ids` entry resolving to a process, every process's `tasks` list agreeing with the tasks that name it, `task_count` and the header counts, reference `roles` from the allowed vocabulary, every game, rule, motivator, facet, setting, phase and candidate value existing in the vocabulary files, no catalog record carrying the paper-model facet `population`, no version setting a rule, motivator, phase or `combined_with`, and every `variant_id` unique and of the form `hedvar_<task slug>__<slug>`. A failure names the record and writes nothing. The run also prints notes, which do not stop it: a variation that leaves a rule unanswered, and a variation whose answer differs from one its base form states.
3. Commit the data and the regenerated pages together. CI regenerates and fails the PR if they disagree.

### Linking a task to a process

Every task is linked to at least one process. Add the process id to the task's `hed_process_ids`, and add the task to the process's `tasks` list (`{"hedtsk_id": ..., "canonical_name": ...}`) and bump its `task_count`. The validator checks that both sides agree.

### Adding a variant, a version or a vocabulary value

Add the record to the task's `variants` with a `name`, a stored `variant_id` of the form `hedvar_<task slug>__<variant slug>`, a one-paragraph `note` in plain language, its `kind` (`variant` when it changes the participant's job: a rule, motivator, phase, combined game, or a change the vocabulary cannot yet code; `version` when it keeps the job and changes only the delivery; a named edition that changes only its items, length or norms is not a record but one of the task's `aliases`), and every answer of its own: under `rules` an answer to every rule of the task's game type, the `motivators` and `task_facets` that hold for it, its `phases` and `combined_with` when it has them, and `hed_process_ids` for the processes it adds to the task's. Nothing is taken from the base form or from a default: the task record states only what defines the task, and a page leaves unsaid what a variation shares with it. A form designed for a group (children, patients) says so under the facet `designed_for`; `population`, who was tested, belongs to the task models of papers. The site's [task facets and variants](https://www.hedtags.org/hed-task/methods/task_criteria/04_task_facets_and_variants.html) page says what makes a variant and what is a manipulation instead.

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
