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

## NEMAR datasets

The task labels of the NEMAR datasets and their titles are no longer a table here. They are in `data/datasets.json`, described under "Datasets" in `data/README.md`. The two tables that held them, and the table of datasets that share a battery, were removed on 2026-12-21; git keeps them (last at `6eff3b2`).
