% This page is hand-written Markdown: edit it directly.

# Status of the game model

This page says how far the game vocabulary has been filled in: which game types have no
rule questions yet and which have no task in the catalog. It is not part of
[the task game model](task_model.md) itself. The counts are those of 2027-01-01.

## Game types with no rule questions

Four of the twenty game types have no rule questions: Find way, Assess own state, Hold state and Be observed. A rule question is added only when it separates
tasks that are actually there, and the catalog has few tasks of these types: two of Find way, one of Hold state and none of the other two. The tasks modeled from papers and
datasets have more of them - 35 tasks of papers and 90 tasks of datasets are Hold state, and 8 tasks of papers and 71 tasks of datasets are Be observed - so these types
are expected to gain rules as those tasks are compared.

## Game types with no task in the catalog

Five game types have no task in the catalog: Decide together, Keep control, Play competitive game, Assess own state and Be observed. They were added for tasks
modeled from papers and datasets, which the traditional tasks of the catalog do not
include.

| Game type | Added for | Tasks of papers | Tasks of datasets |
|---|---|---|---|
| Decide together | Players who settle one result between them | 1 | 0 |
| Keep control | Driving, tracking and balance | 7 | 17 |
| Play competitive game | Video games and table tennis | 1 | 2 |
| Assess own state | Reports of the player's own state, such as ongoing pain or mood | 0 | 1 |
| Be observed | Recordings in which the person is given nothing to do: sleep, seizure monitoring and other clinical recordings | 8 | 71 |

## What the vocabulary does not yet say

The vocabulary is deliberately small. A value is generally admitted when two or more tasks need
it; a value that only one task needs is written as a note on that task and kept in a
register of candidates (`data/vocabulary_candidates.json` in the
[repository](https://github.com/hed-standard/hed-task)), where it waits for a second
use. Most of what waits there is a new value for a rule, a new rule, or a difference
between two forms of a task that no part of the model can yet record; a few are values
for facets, settings or motivators. The vocabulary was drawn from the traditional tasks
of the catalog, so it is expected to grow as the tasks of papers and datasets are
modeled, and [The modeling process](modeling_process.md) says how a missing value is
recorded.

Some questions are not answered yet. What game a free conversation is, where nothing is
settled and nothing is at stake, is open; a dataset task of that kind keeps the game type
it had. It is open whether `population` stays among the facets or becomes a statement
about the study.
