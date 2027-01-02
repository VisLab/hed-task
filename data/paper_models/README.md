# Task models of papers

One JSON file per paper. Each file models the tasks the paper runs as games, in the same terms as the task catalog, and says how each relates to a catalog task. The site page [The modeling process](https://www.hedtags.org/hed-task/modeling_process.html) explains the steps; this file says how to fill the template in.

This is an early version of the template (`template_version` 0.10; 0.2 added `sessions`, 0.3 added `sources`, structured `evidence`, `fit`, and a basis for the procedure, manipulations, measurements and settings, 0.4 renamed the motivator question `drive` to `incentive`, 0.5 added the facet `deception`, 0.6 added `dataset_tasks` and `tasks_not_modeled`, which tie the task entries to the task labels of the paper's NEMAR datasets, 0.7 added the facet `designed_for`, 0.8 added `responses`, the list of the responses the task asks for, 0.9 split the `part` of a `not_in_vocabulary` row into `part` and `name`, and 0.10 dropped the rule `temporal_structure` and added `material_batch`), and it is expected to change. Every file is of the present version, and the checker accepts no other. The papers modeled with it so far are drafts that nobody has reviewed; the site lists them under [Task models of papers](https://www.hedtags.org/hed-task/papers/index.html).

| File                                      | What it is                                                        |
| ----------------------------------------- | ----------------------------------------------------------------- |
| `template.json`                           | The blank template, written by `python src/paper_models.py new`   |
| `../schemas/paper_task_model.schema.json` | The JSON Schema of a filled-in file (shape only)                  |
| `<first_author>_<year>_<short_slug>.json` | One paper, for example `stroop_1935_serial_verbal_reactions.json` |

## Starting a file

```bash
# Blank, when the game type is not yet known (this is template.json):
python src/paper_models.py new --out data/paper_models/<name>.json

# With every rule question of a game type, answered with its default:
python src/paper_models.py new respond_based_on_rules --out data/paper_models/<name>.json

# With the answers of the base form of a catalog task, to confirm or change:
python src/paper_models.py new --from hedtsk_stroop --out data/paper_models/<name>.json
```

A paper with several tasks has one entry per task in `tasks`; copy the entry, or run `new` again and paste its entry in.

## Filling it in

First list the `sources`: what the model is made from. Each has an `id` that evidence entries use (`paper`, `supplement`, `dataset_readme`), a `kind` (`paper`, `supplement`, `dataset_file`, `task_code` or `other`), a `description`, how it was `read` (`full_text`, `fragments` or `not_read`) and when. List a supplement that holds the methods even if it was not read.

Then work through the entry in the order of the steps on the site.

01. `task_label`, `experiment`, `summary` - the name the paper gives the task, which experiment or session it belongs to, and one or two plain sentences on what the participant did.
02. `game_type` - one of the twenty game types of `data/task_game_defs.json`. When none fits, leave `value` empty and name the gap under `not_in_vocabulary` with the `part` `game_type`; `rules` is then `{}` and the relation to the catalog is `new_task` or `unclear`. The game type is answered as the task is presented to the player: a guessing game whose result is fixed in advance is still `choose_for_payoff`, and that the player is misled is said under the facet `deception`.
03. `rules` - one answer for every rule question of that game type, defaults included. When no value of a rule means what the study did, leave its `value` empty, set its `fit` to `none` and name the gap under `not_in_vocabulary`.
    `responses` (required) - one entry for each response the task asks of the participant; see [The list of responses](#the-list-of-responses).
04. `motivators` - `incentive` always; `sign`, `earned_by`, `outcome_type` and `real` only when something is won, lost or delivered. Payment for taking part in the study is not a motivator.
05. `phases` - phase names in order, or an empty list.
06. `task_facets` - for each of the twelve facets, the values that are present. An empty list means the facet has nothing to say. `trial_structure` has `no_trial_boundaries` when play runs on and nothing marks a trial (a drive, a display that never stops, free movement); rest, meditation and being recorded do not state it, because the game says it. `trial_structure` has `deadline_trials` when a response counts only within a set time; how long that time is goes in `notes`. `population` says who was tested (the age groups, and `patients` when the participants are patients - a group defined by a diagnosis counts, whether or not it is in treatment); no catalog record has it. `designed_for` names the group the form of the task was designed for, if any; an ordinary form has an empty list, whoever was tested with it. `stimulus_type` lists the material of the task and any cue that says what to do on a trial; fixation marks and general instructions are left out.
07. `settings` - each quantity the study chose, with its `value` and `unit` as the paper gives them, and its `basis` and `evidence`. A time within a trial or between study and test (how long a stimulus is shown, a gap between events or between trials, a response deadline, a delay before feedback, a retention interval) is not a setting: say it under `notes` in the paper's words, without converting between the paper's terms; a time the study varies is also an item under `manipulations`. A length of time that the player is asked to produce, to reproduce or to judge against is what the response is about and is the setting `target_duration`. `material_batch` - how much of the material comes to the participant at one time, where the material does not come as single items: `rapid_series` (items that follow one another with no pause set aside for a response to each) or `continuous_episode` (one film, story or talk), a value of the term `material_batch` in `data/task_phase_defs.json`. It is an answer like any other, with a basis, a fit and evidence. Leave it empty otherwise, and in Study, then be tested, where the rule `studied_material` says it (provisional, 2027-01-01). `material` - one sentence. `combined_with` - a second job, as a `game_type` or a catalog `task`, with `how` it is combined. An instruction to keep the eyes on a fixation mark during a task is not a second job: it is said in the procedure and not coded as a combined `hold_state` game.
08. `procedure`, `manipulations`, `measurements` - in the form of a catalog inclusion test: ordered steps; one variable per item with its levels; one measure per item. Each item has its `text`, a `basis`, its `evidence` and, when it is inferred, the `reasoning`.
09. `catalog_match` - `hedtsk_id` of the catalog task whose procedure this matches, the `relation` - `base_form`, `variant`, `new_variant`, `new_task` or `unclear`, decided by the participant's job (game type, rules, phases, `combined_with`), not by delivery or motivators, except that a form designed for a group (`designed_for`) is a variant of its own (provisional since 2026-12-16) - `hedvar_id` of the catalog variant matched or compared with (empty with `base_form`). A catalog record of kind `version` is not named; the note may mention it.
10. `processes` - a process id of `data/process_details.json` and its `source`: `authors` (the paper says so), `catalog` (linked to the matched catalog task) or `coder` (your inference).
11. `participants`, `recording` - in the paper's own words.
12. `not_in_vocabulary` - anything the vocabulary could not say: the `part` it belongs to (one of `game_type`, `rule`, `setting`, `facet`, `motivator`, `phases`, `combined_with`, `response`), its `name` (the rule, setting, facet or motivator question, or the part of a response: `label`, `form`, `options`, `when` or `told`; an underscore slug, which may be a new one, and empty for `game_type`, `phases` and `combined_with`), a `proposed` name for the value, a `description` and the passage. Do not force the nearest value.
13. `game_model_limits` - two to four plain sentences on what the game model does not say about this task, or says only roughly: an answer whose fit is `nearest` or `none`, a row of `not_in_vocabulary`, a game type with no rule answers that leaves the structure of the task unsaid, a `catalog_match` whose game type differs from the catalog's. Leave it empty when there is nothing to report. What the paper leaves unstated goes under `notes`, not here.

14. `dataset_tasks` - when the paper has a NEMAR dataset under `paper.datasets`: every task of that dataset that this entry models, as `dataset_id` (the NEMAR number), `author_task_name` (a name under which the dataset's recordings of the task are found, exactly as written where it was found: the file names, the README, the events files, the sidecars, other metadata, or the paper or its supplement; empty when there is none), `found_in` (where the name was found: a source id of this file, or one of `file_names`, `readme`, `events`, `sidecar`, `metadata`; omit it for a name from the file names) and a `note` for anything that is not plain. Several labels may belong to one entry (runs, levels or conditions of one task), and one label may belong to several entries (a recording that holds two tasks). An entry for a task that is in no dataset has `[]`. Then, under the dataset in `paper.datasets`, list in `tasks_not_modeled` every label of the dataset that no entry covers, with `why` (a rest recording the model has only as a session part; a task the paper does not describe). The names of a dataset are the `author_task_names` of its entry in `data/datasets.json`; the pages read the links from the models, so nothing is rewritten after editing. The checker notes a name that is neither linked nor listed.

Then, once for the file, `sessions` - what a participant goes through, in order. One entry per kind of session, with a `label`, a `description`, how the `order` of its parts is set (`fixed`, `randomized`, `counterbalanced`, `mixed` or `not_stated`), the `evidence` and the `reasoning`. Each of its `parts` says `what` it is; a part that is modeled in this file gives the `task_label` of its entry under `tasks`, and a part that is not (rest, practice, a questionnaire) gives the `catalog_task` it is, if there is one, such as `hedtsk_rest` or `hedtsk_take_questionnaire`. A `note` holds the duration, the repeats, or where the part falls when the order varies. A study with a single task still has one session with one part.

Every answer under `game_type`, `rules`, `motivators`, `phases` and `task_facets`, and every part of an entry of `responses`, has five keys:

- `value` - a value, or a list of values, from the vocabulary.
- `basis` - `stated` (a source says it), `inferred` (it follows from what the sources say) or `assumed` (the sources are silent, and the default or the usual form was taken). `new` writes `assumed` on everything it fills in.
- `fit` - how well the vocabulary says it: `exact` (the value means what the study did), `nearest` (the closest value, which does not quite fit) or `none` (no value fits, and the value is left empty). For a facet, `fit` is about the facet as a whole: when the listed values fit but something the study used has no value, the fit is `nearest`. `nearest` and `none` need a `not_in_vocabulary` row that names the part. `new` writes `exact` on everything it fills in.
- `evidence` - the passages the answer rests on. Each is a `source` (the `id` of an entry under `sources`), `where` in that source ("Methods, Procedure", "Table 2", "Fig. 1 caption") and the `quote`, copied exactly, with `...` for words left out. The `quote` is empty only when `where` points to a table or a figure.
- `reasoning` - your own argument, in sentences: why the passages give this answer, or why none is needed. No quotations here.

Settings, the items of the procedure, manipulations and measurements, the sessions, the processes and the `not_in_vocabulary` rows carry `evidence` and `reasoning` in the same form.

A list of objects starts with one blank row that shows its keys. Fill it in or leave it blank; the checker skips a blank row.

### The list of responses

`responses` holds one line for each response the task asks of the participant, in the terms of the `responses` section of `data/task_game_defs.json`. The shape of a line is decided: the label is a key and the form is its value. Everything else in this section is provisional. A line has four parts, each with the five keys of every answer, and a note:

- the label, which comes first - the key says which response this is: `game_response`, the game's own response, or a label for a response beyond it, such as `confidence_in_own_response`. Its `value` is the form the response is given in: `categories`, `ordered_scale`, `continuous`, `number` or `free_response`. The basis, the fit and the evidence are those of the label and the form together; where the two differ, write the weaker basis and the poorer fit. The template shows the line with the key `game_response`; an extra response takes its own label as the key in its place.
- `options` - how many categories or scale steps the response is picked from, as a string of digits. Empty when the form is another one, or when the paper gives no number.
- `when` - when the response is asked, read against the material or the event that the response is about.
- `told` - whether the participant was told beforehand that the response would be asked; `not_stated` when the paper does not say.
- `note` - a plain string, always present: one sentence for what the other parts cannot say, or empty.

A task that asks for more than one response of the game's own has a `game_response` line for each, and the note of each says which response the line is. A game with no response of its own has no `game_response` line, and a task that asks for nothing has an empty list. A judgment that a rule or a combined game already states is not repeated. A part whose `fit` is `nearest` or `none` needs a `not_in_vocabulary` row whose `part` is `response` and whose `name` is `label` or `form` (for the label and its form), `options`, `when` or `told`.

Every task entry has the list; an entry without the key is a problem. Each fact about a response is stated once, in the list (provisional): how many options the response is picked from is `options`, not a setting. In a game with no response of its own, such as an imagined or a real movement, the number of different actions asked for is the setting `number_of_actions`.

## Checking

```bash
python src/paper_models.py check data/paper_models/
```

With the text of the sources at hand, the checker also looks the quotations up:

```bash
python src/paper_models.py check data/paper_models/ --texts <folder>
```

`<folder>` holds the text extracted from each PDF as `<model file stem>.md`, and from a supplement as `<model file stem>_supplement.md`. A quotation is found when it is in the text once both are reduced to letters and digits, so line breaks and hyphens do not matter. Quotations from other kinds of source are not looked up. The texts are not kept in this repository.

The checker validates each file against the schema and the vocabulary, and reports for each task:

- **problems**, which make the file invalid: a value that is not in the vocabulary, a rule question left out, an unknown task or process id, an evidence entry naming a source that is not listed, an answer with a basis and no `fit`, a `nearest` or `none` whose gap is not named, a `part` of a `not_in_vocabulary` row that is not in the list above or a `name` with a blank, a task entry without `responses`, a line of the list that has not exactly one label key, `options` on a form that has none, a `template_version` that is not the present one;
- **notes**: a game type with no reasoning, an empty `game_model_limits` although an answer does not fit or a value is proposed, how many answers are still `assumed`, how many use the nearest value or have none, how many are `stated` only by a dataset file, a `stated` answer with no evidence, a setting that is not in the vocabulary, a `name` of a `not_in_vocabulary` row that the vocabulary does not have for its part, a list of responses whose `game_response` lines do not agree with the game type, one of several `game_response` lines with no note, a form with `options` whose number is empty, a quotation not found in the text;
- **the sessions**: a part that names a task entry or a catalog task that does not exist is a problem; a task entry that no session places is a note;
- **the differences from the catalog**: each part on which the task differs from the base form of the catalog task it names, or from the variant it names. A `base_form` or `variant` relation whose job differs, and a `new_variant` whose job does not, are flagged; delivery and motivator differences are listed only, except a difference in `designed_for`, which is flagged like a difference of job (provisional since 2026-12-16). `population` is not compared, because it says who was tested. A response beyond the game's own that only one side asks for is a difference of the job; a difference in the game's own responses is listed only (provisional). With one `game_response` line on each side the two are compared part by part; otherwise the lines are compared line for line on form, options, when and told, an equal line counted each time, and those only one side has are listed. A base form with no original-form record has no list, and its answers are not compared.

The differences are computed, so they are never typed into the file.

## Game keys

```bash
python src/paper_models.py games --out game_keys.tsv
```

prints, as TSV, the game of every catalog base form, variant and version and of every task entry here. A game is the game type, every rule answer, the phases, the combined games and the responses beyond the game's own; motivators, facets and the game's own responses are not part of it. Its key is the game type followed by its non-default rule answers, phases and combined games, for example `respond_based_on_rules[response_demand=withhold_on_some]`, and then each response beyond the game's own with when it is asked, for example `monitor_own_state[response_asked=count] & confidence_in_own_response(respond_each_item)`; equal games have equal keys, and a rule left empty because no value fits is `?`, which matches any value. For each task entry the report gives whether it plays the base game of its catalog task or the game of one of its named variants, otherwise the rules on which it differs from the base game, and the other catalog tasks that play the same game.
