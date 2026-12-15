# HED to Cognitive Atlas mappings

Four TSV tables, each keyed by a unique entity id, generated and refreshed by `src/build_atlas_maps.py` from the `.cog_data/` archive.

| File                       | Rows | Key                | Direction                    |
| -------------------------- | ---- | ------------------ | ---------------------------- |
| `hed_task_to_atlas.tsv`    | 113  | `hedtsk_id`        | HED task -> Atlas task       |
| `atlas_task_to_hed.tsv`    | 857  | `atlas_id`         | Atlas task -> HED task       |
| `hed_process_to_atlas.tsv` | 172  | `hed_process_id`   | HED process -> Atlas concept |
| `atlas_concept_to_hed.tsv` | 918  | `atlas_concept_id` | Atlas concept -> HED process |

A HED task often corresponds to several Atlas entries. The forward table holds the primary match; the reverse table holds every Atlas entry and the HED entity it maps to, so the fan-out lives there. Filter the reverse table by `hedtsk_id` to get all Atlas entries for one HED task.

## Columns

`match_type` is one of `exact`, `close`, `related`, `none`, or empty.

- `exact` - the same paradigm or construct under the same or an aliased name
- `close` - the same family, but the Atlas entry is a variant, is broader, or is narrower than the HED entry
- `related` - the Atlas has entries in the same area but none that corresponds
- `none` - nothing in the Atlas corresponds
- empty - not yet reviewed

`match_level` in `atlas_task_to_hed.tsv` is `task` or `variant`. A `variant` row resolves to a variant of a HED task rather than the task itself, identified by `hed_variant_id` (for example `hedvar_stroop__counting_stroop`), with the variant's name in `hed_variant_name`. `src/build_atlas_maps.py` fails if that id is not a variant in `data/task_details.json` or if its parent task disagrees with `hedtsk_id`. A row whose form is now a manipulation or the standard form of a task, rather than a variant, is a `task` row and says so in `notes`.

`scope_class` in `atlas_task_to_hed.tsv` is rule-derived from the entry name (`paradigm`, `questionnaire`, `battery`, `imaging_protocol`, `physiological`). It is a heuristic, not a hand-checked judgement.

Atlas names are reproduced exactly as the API returns them, so a few contain a curly apostrophe or an en dash.

## Curation state

All four tables are curated. Every row carries a `match_type`, every matched row was checked against the archived Atlas record, and every `none` row carries a reason.

| Table                      | Rows | exact | close | related | none |
| -------------------------- | ---- | ----- | ----- | ------- | ---- |
| `hed_task_to_atlas.tsv`    | 113  | 76    | 14    | 4       | 19   |
| `atlas_task_to_hed.tsv`    | 857  | 101   | 190   | 24      | 542  |
| `hed_process_to_atlas.tsv` | 172  | 102   | 14    | 23      | 33   |
| `atlas_concept_to_hed.tsv` | 918  | 102   | 14    | 16      | 786  |

The two reverse tables hold fewer distinct matches than their forward counterparts because several HED entries share one Atlas record: both metacognitive processes map to `metacognition`, for instance. That is a property of the Atlas, not an error.

`scope_class` on unmatched Atlas task rows remains rule-derived. The `none` verdict itself was reviewed in every case.

## Editing

The TSVs are hand-editable and are the authoritative source for any generated view. `src/build_atlas_maps.py` never overwrites `match_type`, the mapped id, or `notes`. It refreshes the descriptive columns from the archive, re-deriving them from whichever id the curator chose, and reports entities added to or removed from the Atlas since the last run.

## BrainMap and CogPO

The correspondence with BrainMap's paradigm classes and with CogPO, the Cognitive Paradigm Ontology (Turner and Laird, 2012), is not a TSV here. It is `data/brainmap_class_map.json`, one entry per BrainMap class and per CogPO class that BrainMap no longer has, checked against `data/schemas/brainmap_class_map.schema.json` and the catalog by `src/generate_docs.py`. The two CogPO tables that held it until 2026-12-15, `hed_task_to_cogpo.tsv` and `cogpo_paradigm_to_hed.tsv`, were retired then; the methods page `docs/source/methods/cogpo_mapping_method.md` describes the JSON.

## NEMAR tasks to task models

`nemar_task_to_hed.tsv` says, for each task of each dataset of [NEMAR](https://nemar.org), which task model covers it and how that is known. It has one row per dataset and BIDS task label (2946 rows over 900 datasets, mirror of 2026-10-13). The key is the NEMAR dataset number together with the task label; a dataset with several tasks has several rows, and each is answered on its own.

| Column | Content |
| --- | --- |
| `dataset_id` | The NEMAR number (`on...` or `nm...`) |
| `openneuro_id` | For an `on...` dataset, the OpenNeuro dataset of the same number (`ds...`); else empty |
| `task_label` | The BIDS task label as it appears in the dataset's file names; empty when the dataset has none |
| `game_type` | The game type of the task entry that models the row |
| `paper_model` | File stem of the paper model in `data/paper_models/` |
| `paper_task` | The `task_label` of the task entry in that model |
| `hedtsk_id`, `hed_variant_id` | The catalog task and variant of that entry, when it has one |
| `basis` | How the row is tied to a model or task; see below |
| `checked` | `yes` once a person has confirmed the row, else `no` |
| `notes` | What is not plain about the link, or why the label is not modeled |

When one label is modeled by several task entries (a recording that holds two tasks), `paper_task` lists them separated by `; `, and `game_type`, `hedtsk_id` and `hed_variant_id` list one value per entry in the same order, with `-` for an entry that has none; a value all entries share is written once.

| `basis` | Rows | Datasets | Meaning |
| --- | --- | --- | --- |
| `own_paper` | 320 | 116 | A task entry of the model of the dataset's own paper lists this dataset and label under `dataset_tasks` |
| `not_modeled` | 28 | 6 | The paper has a model, and the model lists this label under `tasks_not_modeled`: no task entry covers it |
| `unmatched` | 0 | 0 | The paper has a model that says nothing about this label yet |
| `same_battery` | 6 | 6 | The dataset ran the tasks of a modeled dataset; the row carries the task entry of the label named in `nemar_same_battery.tsv` |
| `same_kind` | 194 | 177 | First pass: the game type, with a paper model or a catalog task of the same kind of task. No task entry is matched, so `paper_task` is empty |
| `first_pass` | 2301 | 601 | First pass: a game type only |
| `none` | 99 | 38 | No game type: the dataset's files do not say what the participant does, or the recording is not a task |

The first four bases are generated: `python src/build_nemar_links.py` reads every paper model and `nemar_same_battery.tsv` and rewrites the rows they name; it never touches a row with another basis. Do not type such a row; edit `dataset_tasks` or `tasks_not_modeled` in the paper model, or the same-battery list, and run the script. `python src/paper_models.py check data/paper_models/` and the unit tests fail when the table is out of date.

`nemar_same_battery.tsv` lists the labels of datasets that ran the tasks of a modeled dataset (the PURSUE datasets, which ran the ERP CORE tasks). Its columns are `dataset_id` and `task_label` (the row of the table), `like_dataset_id` and `like_task_label` (an `own_paper` label whose task entry it takes), and `note` (how it is known). A dataset is listed here only when its own paper is not modeled; when it is, the model's `dataset_tasks` says it.

The `same_kind` and `first_pass` rows were written on 2026-12-09 from a first reading of each dataset's description, README and event files, done by language-model sessions; each note gives the confidence of the reading and what the participant does. They are provisional: every one is `checked` `no`, and a row is replaced when a model of the dataset's own paper names it. A name-matched catalog task that the first pass did not take is recorded in the note, not in `hedtsk_id`.

The links were made on 2026-12-09 from the task labels, the task entries and session descriptions of the models, and the dataset descriptions; every row is still `checked` `no`. The table began as the automatic name matching of `src/match_nemar_tasks.py` over an inventory written by `src/build_nemar_inventory.py`; that script no longer writes this table, and no row keeps the basis `name_match`. That an `on...` number is the OpenNeuro dataset of the same number holds for every dataset the paper models name, and is assumed for the rest.

`nemar_datasets.tsv` gives the title (`title`) and the DOI (`dataset_doi`) of each of the 900 datasets of `nemar_task_to_hed.tsv`, keyed by `dataset_id`, for the dataset lists of the task pages. It is generated: `python src/build_nemar_datasets.py --mirror <dataset_repos directory of a local NEMAR mirror>` reads the `Name` and `DatasetDOI` of each dataset's `dataset_description.json` and rewrites the table (`--check` reports whether it is out of date). Titles keep their letters as written and have their symbols made ASCII; a DOI loses a leading `doi:`. Written 2026-12-12 from the mirror of 2026-10-13.
