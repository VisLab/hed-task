% This page is hand-written Markdown: edit it directly.

# Tasks, papers and datasets

```{admonition} DRAFT
:class: warning

This page is a draft. It describes work that is still under way, and it will change.
```

The site holds four kinds of record: the tasks of the catalog, the forms of each task
that studies run, the task models of individual papers, and the datasets those papers
recorded. This page says what each one is, how they are linked, and what changed in the
catalog in December 2026. The game model that all of them share is described in
[The task game model](task_model.md); how a model is made is in
[The modeling process](modeling_process.md).

## Four kinds of record

- **A catalog task** is a traditional task that many laboratories run under one name,
  such as the Stroop task or the Go/No-Go task. The catalog has {{ n_tasks }} of them.
  A task is described by its **base form**: what every form of the task has.
- **A variation** is one form of a catalog task that studies run, such as Color-Word
  Stroop or Emotional Stroop. It is described in full, as a complete game. The catalog
  has {{ n_variants }} variations.
- **A task model of a paper** describes the tasks that one paper ran, each as a
  complete game with the values the study chose, and says which catalog task and which
  variation each one is.
- **A dataset** is a recording published on [NEMAR](https://nemar.org). Its files name
  the task of each recording by a task label, such as `stroop` or `gonogo`.

They are linked in a chain:

```text
dataset task label  ->  task of a paper model  ->  catalog task and variation  ->  cognitive processes
```

## A catalog task: its base form and its variations

A task is not one game but a family of related ones. The Stroop task, for example, is
run with color words read aloud, with color words answered by key press, with number
words that the participant counts, with emotional words, and in other ways. All of
them are the same task because they make the same comparison: the participant responds
to one feature of an item and ignores another part of it, and responses are compared
between trials on which the ignored part matters and trials on which it is neutral.

The task's page describes it in two parts.

- **The base form** says what defines the task, whatever the variation: what the
  participant does, the general form of what is compared, the game the task plays as
  far as every variation plays it, and the cognitive processes that every variation is
  designed to engage. Where the variations play the game differently, the base form
  says so ("Depends on the variation"). The base form is therefore not a game that can
  be run on its own; it is what the variations have in common.
- **The variations** are the forms that studies run, side by side and on an equal
  footing. The form in which the task was first described is one of them. Each is
  described as a whole, so that it can be read without the others, together with the
  comparison it makes and the ways in which it differs from the other variations.

What defines a task is its game together with the general form of its comparison, not
the game alone. Two tasks can play the same game and still be different tasks: the
Color-Word Stroop and the Simon task both ask the participant to classify an item
while an irrelevant feature competes with the response, but the Simon task compares
trials by where the item appears, not by what it says. And one task can have variations
that play different games: Counting Stroop asks the participant to count, not to name,
but it makes the Stroop comparison.

## Games

A game is described by its game type, its rules, its motivators, its phases and its
facets ([The task game model](task_model.md)). Every variation of a catalog task is a
complete game, and so is every task of a paper model. Games are how forms are compared,
within a task and across tasks: two forms play the same game when they agree on the
game type, on every rule, on the phases and on any second game combined with it. The
motivators and the facets, such as the device or the kind of stimulus, do not change
the game.

## Task models of papers

A task model of a paper describes what the participants of one study actually did. For
each task the paper ran it gives the game, with the values the study chose; the
procedure, the conditions that were varied and the measures that were taken; the
passage of the paper that each answer rests on; and the paper's match in the catalog.
The models are listed under [Task models of papers](papers/index.md).

The match names a catalog task and says how the paper's task relates to it:

- it is a form the catalog already lists, either the task's original form or one of its
  other variations;
- it is a **new variation**: it makes the task's comparison, but in a form the catalog
  does not list yet;
- it is a **new task**: no catalog task makes its comparison.

New variations and new tasks are the evidence for what the catalog still lacks. What a
model could not say with the present vocabulary is collected under
[Vocabulary gaps](papers/vocabulary_gaps.md).

The relations in the models were set before the catalog was given its base forms, and
the relation "base form" there still means that the paper ran the task's original
form. They will be revised to name the variation a paper ran.

## Datasets

A paper model lists the datasets the paper published and, for each of its tasks, the
task labels under which that task appears in each dataset. The file `data/datasets.json`
holds the 900 NEMAR datasets: their ids, the task names their authors used and, for a
dataset whose paper is not modeled, the tasks its participants do. For a modeled dataset the
pages read the tasks from the paper model, so each task label of each dataset says which task
of which paper model it is and how that is known.
[NEMAR datasets](papers/nemar_datasets.md) lists the modeled datasets.

A link from a dataset to a catalog task is known in one of two ways.

- **From a task model.** The model of the dataset's own paper names the dataset and the
  task label (or the dataset ran the same tasks as a dataset whose paper is modeled).
  The catalog task is the one that the model's task matches.
- **From a first reading** of the dataset's own files, made in December 2026 for every
  NEMAR dataset whose paper is not modeled yet. It names the game type and, where the
  task was plain, a catalog task of the same kind. These links have not been checked.

Each task page ends with the datasets linked to the task, from task models first and
then, in a list of their own, the links that have not been checked. A dataset is shown
by its title and its DOI.

## How the links are recorded

| Link | Recorded in | How it is made |
|---|---|---|
| Dataset task label to the task of a paper model | `dataset_tasks` of the paper model; the names of the dataset in `data/datasets.json` | The model is written by hand; the pages read the links from the models |
| Task of a paper model to a catalog task and variation | `catalog_match` of the paper model | Written with the model, checked against the catalog by a script |
| Catalog task to cognitive processes | The task's base form | Written in the catalog |
| Variation to further cognitive processes | The variation | Written in the catalog |
| Catalog task to the Cognitive Atlas, BrainMap and CogPO | `data/mappings/` (Atlas); `data/brainmap_class_map.json` (BrainMap and CogPO) | See [Task mapping (Atlas)](atlas/task_mapping.md), [BrainMap and CogPO to Catalog](cogpo/brainmap_to_catalog.md) and [Catalog to BrainMap and CogPO](cogpo/catalog_to_brainmap.md) |

No dataset is linked to a catalog task by hand: every link goes through the task of a
paper model, or is a first reading marked as unchecked.

## Changes in December 2026

- **Every task has a base form, and its original form is one variation.** Before, a
  task's record described the form in which the task was first published, and its
  variants said only how they differed from it. Now the record says what every form
  has, and the original form is listed and described like the others, under a name of
  its own (Color-Word Stroop, Letter Go/No-Go). The base forms of the Stroop and
  Go/No-Go tasks and of the conflict and response-inhibition tasks have been written;
  those of the other tasks are being written.
- **Only a catalog task is named "... Task".** A variation is named for the form it is
  (Visual Simon, Stop-Change), so that a name shows whether it is a task or a form of
  one.
- **Some forms moved to the task whose game they play.** The Mackworth Clock, in which
  the participant responds only to a rare double step of a clock hand, is now a
  variation of the Oddball Task instead of the Sustained Attention to Response Task,
  whose forms are now variations of the Go/No-Go Task; the Hybrid Simon-Flanker form is
  now a variation of the Eriksen Flanker Task instead of the Simon task. With them gone,
  the base forms of the Go/No-Go Task and the Simon task can state the rule that defines
  them.
- **Variants and versions are no longer told apart.** A form either plays the same game
  as another or a different one; the task page shows how each variation differs.
- **Emotional Stroop is part of the Stroop task.** It makes the Stroop comparison with
  an emotional word as the part to ignore, so it is now a variation of the Stroop task
  and no longer a task of its own.
- **Task pages show no identifiers.** The identifiers in the data are not stable until a
  formal release; a page names tasks and variations by their names.
- **Task pages list datasets**, with their titles and DOIs.
