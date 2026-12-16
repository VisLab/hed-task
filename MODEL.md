# The HED task model as it stands

This page states what the HED task model is today. Every statement is tagged decided, provisional or open. It holds no history: when the model changes, the page is rewritten, and git keeps the earlier text. Nothing on it is permanent. Read it before any modeling work; it, not the record of past decisions, says what holds.

## How to read the tags

- **decided** - a worker does not change this, reopen it or work around it without asking Kay. It may be checked as an error and stated on the site. Kay can change it at any time.
- **provisional** - the working choice. Apply it, say "provisional" wherever you pass it on, and report every case where it gives a result that looks wrong or forced. It is not checked as an error and not stated on the site as a rule. The reason after it says what it rests on; a case outside that reason is a case to report.
- **open** - not answered. Do not pick an answer; leave things as they are and report the case.

## The game model

- **decided** - Every task is modeled as a game: a game type, rules, motivators, phases and facets, plus settings, material and combined games.
- **decided** - The game type is chosen by what the player does and what is measured, not by the construct the task is meant to study. Where the two point to different game types, what the player does wins: a judgment asked on each item makes the game `respond_to_rule`, even when the judgment is only there to hold attention and the study analyses something else.
- **decided** - The game type and the motivator `earned_by` are answered as the task is presented to the player. A rigged game is still a choice game; the rigging is the facet `deception`.
- **decided** - Being told whether a response was right is feedback, not an outcome: the incentive is `instructions_only`.
- **decided** - A vocabulary value names a class, not one paper's name for a thing.
- **provisional** - There are thirteen game types. A task has one main game type; a second job is a combined game. (Four types were added recently, so the list is still moving.)
- **provisional** - A value enters the vocabulary when two or more tasks need it; a single use waits in the candidates file. (A plainly standard concept has been let in on one use.)
- **provisional** - Times within a trial are not settings; they go in one "Timing:" sentence in the notes. (This replaced two earlier schemes within days.)
- **provisional** - Motivators are not part of the game key. (Kay's "for now".)

## The game key

- **provisional** - The game key is a one-line summary produced from a model: game type, the rule answers that differ from the default, phases and combined games. It is never stored. It leaves out facets (how the game is delivered), settings (numbers) and motivators. It is used to tell whether two forms play the same game.
- **open** - Whether the game key is shown on the public site.

## The catalog

- **decided** - A task record holds a general base form. Every form that was actually run, the original included, is a variation, and the variations are equals.
- **decided** - A base-task name is general; a variation name may be specific.
- **decided** - Families organize tasks and nothing more. A task may be in several, with one primary; they are not a hierarchy.
- **decided** - `designed_for` says which group a form is designed for. The catalog does not record who is usually tested: `young_adults` and `adults` are not written, and a catalog record has no `population`.
- **provisional** - The `hedtsk_` and `hedvar_` ids are provisional: they may change, and task pages do not show them. (Kay's word; how tasks will be named in HED annotations is not settled.)
- **provisional** - A form designed for a group is a variation of its own: one built for the group, or whose procedure, stimuli, instructions or length were changed to suit it. Testing a group with a form that was not changed for it is not a variation. (New; it may turn some aliases into variations.)
- **provisional** - A variation is a complete record: it stores its own answer to every rule of its game type, and its own motivators, facets, phases and combined games. It takes nothing from its base form or from a default. (New; the checks around it are notes.)
- **provisional** - A base form states only the answers that define the task. A rule it does not state is not fixed by the task. (New; see the first open question below.)
- **provisional** - A page shows only what differs from the base form or the default. What is shown and what is stored are separate matters.
- **provisional** - Two forms are one task when they play the same defining game and make the same kind of comparison. As a working rule, modality, material, emotional content, reward type and device do not separate tasks. (It has hard cases; report them.)
- **provisional** - A task is defined by all the comparisons its standard version makes.
- **provisional** - A variation whose game differs from its task's moves to a task that plays its game. (Eight variations currently differ from an answer their base form states.)
- **provisional** - Processes are hypotheses about the comparison. Those every variation shares stay on the base form; the others go on the variations.
- **provisional** - The detailed naming rules of hed-task `docs/source/methods/task_criteria/02_task_naming_rules.md`.

## Task models of papers

- **decided** - `designed_for` is a facet of paper models as well as of the catalog, and it is compared with the catalog form.
- **provisional** - Every answer has a basis, a fit, a quotation copied exactly from the source, and reasoning. (Kay's mark; the template is still an early version.)
- **provisional** - A paper model is made from the paper and its supplement only. It takes nothing from a NEMAR dataset's files. (Not yet true of the data: many models still cite a dataset file.)
- **provisional** - `population` says who was tested. Paper models and datasets carry it; it is not compared with the catalog.
- **provisional** - A form counts as designed for a group when the paper says the task was built, simplified, shortened or adapted for the group, or the task only makes sense for it. Running the ordinary form on a group does not count.
- **provisional** - A paper's form designed for a group is a variation of its own: `designed_for` decides the relation along with the participant's job. (The catalog already has sixteen such variations with the same game as their base form.)

## Datasets

- **decided** - A NEMAR link runs from a task label of a dataset to a task entry, never to a paper as a whole.
- **provisional** - A model is stored once: a catalog variation or a task entry of a paper model. A dataset record holds no model. It names the model it uses, says how that is known, and gives a state for every answer of that model: `not_checked`, `same`, `differs` (with the dataset's answer) or `unknown`. (Nothing of this is built yet.)
- **provisional** - A dataset's full model is put together on output from the model it points to and its listed differences. Its level of agreement is counted from the states.
- **provisional** - The link is stored on the dataset side only, in one JSON file with a review state. (Today the links are still inside the paper models.)
- **provisional** - What comes from a README, a sidecar or a NEMAR summary is marked provisional on the dataset record. No full model is written from a dataset's documentation alone; that waits for the NEMAR curation.
- **provisional** - A dataset with a paper gets a paper model. One without points to a catalog variation when one fits, and otherwise carries only what is known.
- **provisional** - Every NEMAR dataset task is to get a dataset record, largest datasets first.

## BrainMap and CogPO

- **decided** - The correspondence is one JSON file with a review state, and no entry becomes decided without Kay's word.

## The checks

- **provisional** - The validator has two tiers. A break of integrity (schema, ids, links that resolve, vocabulary values that exist) is an error and stops the run. A departure from a modeling convention is a printed note and does not.

## Open questions

- What the game key of a base form should be. It still fills the rules the base form leaves open with defaults, although the base form does not fix them.
- What a paper task's relation to the catalog should be called. The words `base_form`, `variant`, `new_variant` and `new_task` were made when a task had one standard form. Now the base form is a general description and every real form is a variation, so "the paper ran the base form" no longer has a clear meaning.
- Whether two tasks that play the same game become one task when the only comparison each makes is harder against easier. Today this would touch only the Random Dot Kinematogram and the first Useful Field of View subtest, which are kept apart for another reason.
- Where a variation belongs when it makes no comparison of its own (a single condition): in the task whose game it plays, or elsewhere.
- Whether `population` stays among the task facets or becomes a statement about the study.
- The rule `temporal_structure` and the facet `trial_structure` both have a way to say "no trial boundaries".
- How a replication is tied to the paper it replicates.
