# Pavlov and Kotchoubey (2020)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Pavlov, Y. G., &amp; Kotchoubey, B. (2020). The electrophysiological underpinnings of variation in verbal working memory capacity. Scientific Reports, 10, 16090.

**Paper:** DOI [10.1038/s41598-020-72940-5](https://doi.org/10.1038/s41598-020-72940-5); [full text read](https://doi.org/10.1038/s41598-020-72940-5)

**Datasets:** NEMAR [on003655](https://nemar.org/dataexplorer/detail?dataset_id=on003655); OpenNeuro [ds003655](https://openneuro.org/datasets/ds003655)

**Model file:** `data/paper_models/pavlov_2020_electrophysiological_underpinnings_variation.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary materials (statistical tables and figures); not available as text. The methods are in the paper.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on003655 (OpenNeuro ds003655): a one-line description of the task.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of dataset on003655: sex, age and accuracy per condition for 156 participants.

**Tasks modeled:** Retention task, Manipulation task

## Session structure

**EEG session.** Two practice blocks of 3 and 6 trials, then six blocks of 20 trials - each task at loads 5, 6 and 7 - in random order, seated in a dark room 1 m from the screen.

**Order of the parts:** randomized. Methods, Stimuli: "Two practice blocks with 3 and 6 trials respectively were given shortly before the main experiment." Methods, Stimuli: "These six blocks of 20 trials were presented in a random order." Methods, Stimuli: "the participants were seated in a comfortable armchair in front of a computer screen in a dark room." The six condition blocks were presented in a random order, so the blocks of the two tasks are mixed; the practice comes first.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice: two blocks of 3 and 6 trials | not modeled here | Shortly before the main experiment; the paper does not say which conditions were practised. |
| 2 | Retention task | modeled below: **Retention task** | Three blocks of 20 trials (loads 5, 6, 7), placed at random among the six blocks. |
| 3 | Manipulation task | modeled below: **Manipulation task** | Three blocks of 20 trials (loads 5, 6, 7), placed at random among the six blocks. |

## Retention task

The word 'forward' appears, then a row of 5, 6 or 7 letters for 3 s, then a fixation cross for 6.7 s. A letter appears with a digit, and the participant clicks one mouse button if that letter was at that position in the row as shown and the other button if not.

**In the study:** One of the two tasks of the single EEG experiment; its blocks of 5, 6 and 7 letters are mixed in random order with the blocks of the Manipulation task.

**In the dataset:** [on003655](https://nemar.org/dataexplorer/detail?dataset_id=on003655) `VerbalWorkingMemory`

### Relation to the catalog

**New variant of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** A memory set, a delay and a single yes/no probe, as in the Sternberg task, which the dataset README names; but the set is shown all at once, the probe asks about a letter's serial position rather than its membership, and the set sizes are above the usual range. The README of the dataset calls it a modified Sternberg paradigm.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | inferred | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>README.md, line 3: "EEG in a modified Sternberg working memory paradigm with two types of task: with mental manipulations (alphabetization) and simple retention (TASK) and 3 levels of load: 5, 6, or 7 letter to memorize (LOAD)" (source: dataset readme)<br>A set of letters is shown, held over a delay of several seconds, and then tested with a single probe, which is Study, then be tested. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Methods, Stimuli: "The pool of stimuli comprised 1200 sets of letters (400 per level of load) which were manually checked to not form any meaningful words."<br>Each trial has its own letter set, drawn from a pool of 1200 sets, studied once and tested once. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Only a fixation cross is shown during the delay. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>The delay is 6.7 s. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-sequence-order">sequence order</a>** | items (differs) | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>The probe asks about the position of a letter in the set, so the order of the letters must be kept. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | stated | Methods, Stimuli: "instructed the participants whether they would have to maintain in memory the original set as it was presented (retention task)"<br>All letters of the set are to be held, in the order shown. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Methods, Stimuli: "instructed the participants whether they would have to maintain in memory the original set as it was presented (retention task)"<br>The set is held as it was presented; no other job is given during study. |
| Rule: *What form does the test take?* | no value fits | old new | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>The probe is always a letter of the set, shown with a digit for a serial position, and the participant says whether the letter is at that position. old_new does not fit, because every probe letter was studied; serial_recall and same_changed do not describe a single item-and-position probe. The value is left empty and the proposed one is in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Stimuli: "A trial always began with an exclamation mark presented for 200 ms, which was followed by a fixation cross for 3000 ms."<br>Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms."<br>Each row of letters with its delay and its probe is one trial, and a blank interval separates it from the next. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>The probe is right or wrong. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>The probe comes at the end of the delay. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>The participants were asked to press one of the buttons. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no payment, reward or emphasis on speed or accuracy. |
| Phases | none | none | inferred | No part beyond study, delay and probe is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Stimuli: "Stimuli were presented in white color on a black background in the center of the screen"<br>Everything is shown on the screen; no sound is mentioned. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | numbers (differs) | stated | Methods, Stimuli: "Sets of Cyrillic alphabet letters written in capitals were used as stimuli."<br>Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "presented for 600 ms, instructed the participants whether they would have to maintain in memory the original set"<br>The material is letters; the probe adds a digit for the serial position; the cue that says which task to do on the trial is a word. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>Methods, Stimuli: "the participants were seated in a comfortable armchair in front of a computer screen in a dark room."<br>Responses are clicks of the two mouse buttons; stimuli are on a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Stimuli: "The letter-digit probe was presented for 1000 ms."<br>Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms."<br>Methods, Stimuli: "Each condition had 20 consecutive trials."<br>Methods, Stimuli: "These six blocks of 20 trials were presented in a random order."<br>Every part of the trial has a set duration and the next trial starts after a set blank interval, so the program sets the pace; the paper does not say what happens if no response is made. Each load level of each task is its own block of 20 trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Methods, Participants: "Thus, 156 participants (82 females, mean age = 21.23, SD = 3.22) were included in the final sample."<br>A mean age of 21 with a standard deviation of 3 is young adults; the paper gives no range. |

### Settings and material

**Material:** Rows of 5, 6 or 7 different Cyrillic capital letters in random order that form no word, white on black at the screen center; a letter with a digit as probe; the cue word 'forward'.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5, 6 or 7 | letters | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % of trials with a correct probe | stated | Methods, Stimuli: "The probe was correct in 50% of the trials, and the order of correct and incorrect probes was randomized."<br>The share of trials whose probe letter is at the stated position is set by the design. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 20 per block; 3 blocks (60 trials) in this task | trials | stated | Methods, Stimuli: "Each condition had 20 consecutive trials."<br>Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order."<br>Each of the six conditions had 20 trials; three of them, the three loads, belong to this task. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 1200 (400 per load) | letter sets | stated | Methods, Stimuli: "The pool of stimuli comprised 1200 sets of letters (400 per level of load) which were manually checked to not form any meaningful words."<br>The paper does not say how the 400 sets of a load were divided between the two tasks. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An exclamation mark appears for 200 ms, then a fixation cross for 3000 ms; the participant keeps the eyes on the cross whenever it is shown. | stated | Methods, Stimuli: "A trial always began with an exclamation mark presented for 200 ms, which was followed by a fixation cross for 3000 ms."<br>Methods, Stimuli: "Participants were instructed to fixate on the cross whenever it appeared." |
| 2 | The word 'forward' appears for 600 ms. | stated | Methods, Stimuli: "presented for 600 ms, instructed the participants whether they would have to maintain in memory the original set"<br>The cue is the same on every trial of a block, since each block holds one condition. |
| 3 | A row of 5, 6 or 7 letters is shown for 3000 ms. | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| 4 | A fixation cross is shown for 6700 ms while the participant holds the letters in the order shown. | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Methods, Stimuli: "instructed the participants whether they would have to maintain in memory the original set as it was presented (retention task)" |
| 5 | A letter of the set appears with a digit for 1000 ms. The participant clicks one mouse button if the letter is at that position in the row as shown and the other button if not; which button means which is counterbalanced. | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "The letter-digit probe was presented for 1000 ms."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>Methods, Stimuli: "The two buttons were attributed to the correct and wrong probes in a counterbalanced order." |
| 6 | A blank screen of 5000 to 5500 ms follows before the next trial. | stated | Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Load: 5, 6 or 7 letters (one block of 20 trials each) | stated | Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order."<br>Methods, Stimuli: "Each condition had 20 consecutive trials." |
| Task: retention (forward) or manipulation (alphabetical); this entry is the retention level | stated | Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order." |
| Probe: correct or incorrect position (50% each, random order) | stated | Methods, Stimuli: "The probe was correct in 50% of the trials, and the order of correct and incorrect probes was randomized." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy per task and load, and its mean over all six conditions as the participant's performance | stated | Results, Task performance: "The accuracy was worse in the manipulation task and monotonically decreased"<br>Methods, Statistics: "Performance was calculated as the mean percentage of correct answers averaged over all conditions." |
| EEG spectral power relative to a baseline of -11500 to -10500 ms before the probe (during the fixation cross that precedes the cue), during the last 6 s of the delay: theta at Fz, alpha over posterior sites, beta over central sites | stated | Methods, Statistics: "Then spectral power was averaged in the ROIs in a 6 s time interval corresponding to the delay period"<br>Methods, Time-frequency analysis: "The power was baseline-normalized by computing the percent change of the power in respect to"<br>The bands and sites are given in Methods, Statistics and the figure captions. The baseline window is given in Methods, Time-frequency analysis, with the probe at 0; counting back from the probe (delay 6700 ms, letters 3000 ms, cue 600 ms), it falls inside the 3000 ms fixation cross that follows the exclamation mark, after the trial has begun and before the cue. |
| Executive index: manipulation minus retention delay power (theta at Fz, beta at central sites), or alternatively the residual change score, correlated with overall accuracy | stated | Introduction: "Thus, the differential score between the spectral power in the tasks allowed us to derive a neural index of executive components of WM"<br>Figure 4 caption: "the result of subtraction of beta relative power in the retention task from the power in the manipulation task (executive index)"<br>Discussion: "two EEG indices of the executive components of WM (calculated as the difference between the relative spectral power in the retention and the manipulation conditions or, alternatively, as residual change scores) significantly correlated with WM performance"<br>The index is defined in the Introduction and Results as manipulation minus retention power; the Discussion adds the residual change score as a second form. Performance is the mean percentage of correct answers over all conditions (Methods, Statistics). |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | authors | Title: "variation in verbal working memory capacity" |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Abstract: "Some of the tasks required only storage in WM, others required storage and mental manipulations." |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | authors | Methods, Stimuli: "instructed the participants whether they would have to maintain in memory the original set as it was presented (retention task)"<br>The participants are told to maintain the set in memory over the delay. |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 156. 156 healthy Russian native speakers (82 female; mean age 21.23, SD 3.22) after excluding 8 of 186 with performance below 60% and 22 with too many EEG artefacts. Both tasks were done by everyone.

**Recorded:** EEG (19 channels, 10-20 system, 500 Hz), EOG (horizontal and vertical)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule test_form | `item_in_context_match` | A single probe pairs a studied item with a context - its serial position, its location, its color - and the player says whether the pairing matches what was held. Every probe item was studied, so it is not old_new; only one pairing is judged, so it is not serial_recall or a whole-display same_changed. A probe asking whether a shown object was at a marked location in an array falls in the same class. cand_uncaptured__change_detection_task__single_probe_change_detection is related (a single probed item at its original location) but keeps same_changed for visual arrays. | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)." |

### Game model limits

The test is a letter shown with a serial position, to be judged as at that position or not; no value of test_form says this, so it is left empty (proposed item_in_context_match). The model does not say that the set is shown all at once rather than letter by letter.

### Notes

Not stated in the paper: the wording of the instructions beyond the cue words, any emphasis on speed or accuracy, a response deadline (the probe lasts 1000 ms but the paper does not say whether responses after it counted), whether there was feedback, which conditions the two practice blocks used, and payment. Response times are not reported. The paper says the data are available on request; the NEMAR dataset on003655 (OpenNeuro ds003655) holds them, and its folder in the mirror has no task events files. Dataset files against the paper: no contradiction found. The README (line 3) calls the paradigm a modified Sternberg task, which the paper does not; participants.tsv has 156 rows, 82 female, mean age 21.24, SD 3.22, ages 17 to 34, which agrees with the paper (which gives no range; two participants were 17). dataset_description.json asks that a different paper (Pavlov and Kotchoubey, 2021, bioRxiv) be cited. Timing: stimulus duration 3000 ms (letter set); stimulus duration 600 ms (cue word); stimulus duration 1000 ms (letter-digit probe); between trials 8200-8700 ms (a blank screen of 5000-5500, a 200 ms exclamation mark, then a 3000 ms fixation cross); study to test 6700 ms.

## Manipulation task

The word 'alphabetical' appears, then a row of 5, 6 or 7 letters for 3 s, then a fixation cross for 6.7 s; the participant puts the letters in alphabetical order in mind and holds the result. A letter appears with a digit, and the participant clicks one mouse button if that letter is at that position in the alphabetized row and the other button if not.

**In the study:** One of the two tasks of the single EEG experiment; its blocks of 5, 6 and 7 letters are mixed in random order with the blocks of the Retention task.

**In the dataset:** [on003655](https://nemar.org/dataexplorer/detail?dataset_id=on003655) `VerbalWorkingMemory`

### Relation to the catalog

**New variant of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** A memory set, a delay and a single yes/no probe, as in the Sternberg task, which the dataset README names; but the set is shown all at once, the probe asks about a letter's serial position rather than its membership, and the set sizes are above the usual range. Here the set is also reordered alphabetically in mind, close to the sequencing condition of the Digit Span task (hedtsk_memory_span), which is tested by recall. The README of the dataset calls it a modified Sternberg paradigm.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | inferred | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>README.md, line 3: "EEG in a modified Sternberg working memory paradigm with two types of task: with mental manipulations (alphabetization) and simple retention (TASK) and 3 levels of load: 5, 6, or 7 letter to memorize (LOAD)" (source: dataset readme)<br>A set of letters is shown, held over a delay of several seconds, and then tested with a single probe, which is Study, then be tested. The mental reordering is done on the held material and does not change the game type. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Methods, Stimuli: "The pool of stimuli comprised 1200 sets of letters (400 per level of load) which were manually checked to not form any meaningful words."<br>Each trial has its own letter set, drawn from a pool of 1200 sets, studied once and tested once. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | inferred | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Only a fixation cross is shown during the delay and no other job is given; the mental reordering of the held letters, which may go on into the delay, is the study job, not an unrelated job filling the interval. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>The delay is 6.7 s. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-sequence-order">sequence order</a>** | items (differs) | inferred | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>The probe asks about the position of a letter in the alphabetized set, so what is held is an ordered sequence: the letters in the order the participant has made. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Methods, Stimuli: "first, mentally reorganize the letters into the alphabetical order and then maintain the result in memory (manipulation task)"<br>All letters of the set are to be held, in their alphabetical order; no letter is to be dropped. What is done with them is answered under study_job. |
| Rule: *What does the player do while studying?* | no value fits | view | stated | Methods, Stimuli: "first, mentally reorganize the letters into the alphabetical order and then maintain the result in memory (manipulation task)"<br>Introduction: "which required either only retention of letter strings (Retention task) or retention and manipulation with the letters (mental recombination to the alphabetical order, Manipulation task)"<br>The participant reorders the studied letters into alphabetical order in mind and holds the result. view says there is no job beyond studying, and the other values are judgments about each item; none says the material is transformed by a rule. The value is left empty and the proposed one is in not_in_vocabulary. |
| Rule: *What form does the test take?* | no value fits | old new | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>The probe is always a letter of the set, shown with a digit for a serial position, and the participant says whether the letter is at that position. old_new does not fit, because every probe letter was studied; serial_recall and same_changed do not describe a single item-and-position probe. The value is left empty and the proposed one is in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Stimuli: "A trial always began with an exclamation mark presented for 200 ms, which was followed by a fixation cross for 3000 ms."<br>Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms."<br>Each row of letters with its delay and its probe is one trial, and a blank interval separates it from the next. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>The probe is right or wrong. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>The probe comes at the end of the delay. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>The participants were asked to press one of the buttons. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no payment, reward or emphasis on speed or accuracy. |
| Phases | none | none | inferred | No part beyond study, delay and probe is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Stimuli: "Stimuli were presented in white color on a black background in the center of the screen"<br>Everything is shown on the screen; no sound is mentioned. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | numbers (differs) | stated | Methods, Stimuli: "Sets of Cyrillic alphabet letters written in capitals were used as stimuli."<br>Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "presented for 600 ms, instructed the participants whether they would have to maintain in memory the original set"<br>The material is letters; the probe adds a digit for the serial position; the cue that says which task to do on the trial is a word. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>Methods, Stimuli: "the participants were seated in a comfortable armchair in front of a computer screen in a dark room."<br>Responses are clicks of the two mouse buttons; stimuli are on a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Stimuli: "The letter-digit probe was presented for 1000 ms."<br>Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms."<br>Methods, Stimuli: "Each condition had 20 consecutive trials."<br>Methods, Stimuli: "These six blocks of 20 trials were presented in a random order."<br>Every part of the trial has a set duration and the next trial starts after a set blank interval, so the program sets the pace; the paper does not say what happens if no response is made. Each load level of each task is its own block of 20 trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Methods, Participants: "Thus, 156 participants (82 females, mean age = 21.23, SD = 3.22) were included in the final sample."<br>A mean age of 21 with a standard deviation of 3 is young adults; the paper gives no range. |

### Settings and material

**Material:** Rows of 5, 6 or 7 different Cyrillic capital letters in random order that form no word, white on black at the screen center; a letter with a digit as probe; the cue word 'alphabetical'.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5, 6 or 7 | letters | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % of trials with a correct probe | stated | Methods, Stimuli: "The probe was correct in 50% of the trials, and the order of correct and incorrect probes was randomized."<br>The share of trials whose probe letter is at the stated position is set by the design. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 20 per block; 3 blocks (60 trials) in this task | trials | stated | Methods, Stimuli: "Each condition had 20 consecutive trials."<br>Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order."<br>Each of the six conditions had 20 trials; three of them, the three loads, belong to this task. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 1200 (400 per load) | letter sets | stated | Methods, Stimuli: "The pool of stimuli comprised 1200 sets of letters (400 per level of load) which were manually checked to not form any meaningful words."<br>The paper does not say how the 400 sets of a load were divided between the two tasks. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An exclamation mark appears for 200 ms, then a fixation cross for 3000 ms; the participant keeps the eyes on the cross whenever it is shown. | stated | Methods, Stimuli: "A trial always began with an exclamation mark presented for 200 ms, which was followed by a fixation cross for 3000 ms."<br>Methods, Stimuli: "Participants were instructed to fixate on the cross whenever it appeared." |
| 2 | The word 'alphabetical' appears for 600 ms. | stated | Methods, Stimuli: "presented for 600 ms, instructed the participants whether they would have to maintain in memory the original set"<br>The cue is the same on every trial of a block, since each block holds one condition. |
| 3 | A row of 5, 6 or 7 letters is shown for 3000 ms. | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms." |
| 4 | The participant reorders the letters into alphabetical order in mind and holds the result while a fixation cross is shown for 6700 ms. | stated | Methods, Stimuli: "After that, sets of 5, 6 or 7 letters were demonstrated for 3000 ms followed by a delay period where a fixation cross was demonstrated for 6700 ms."<br>Methods, Stimuli: "first, mentally reorganize the letters into the alphabetical order and then maintain the result in memory (manipulation task)" |
| 5 | A letter of the set appears with a digit for 1000 ms. The participant clicks one mouse button if the letter is at that position in the alphabetized row and the other button if not; which button means which is counterbalanced. | stated | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "The letter-digit probe was presented for 1000 ms."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)."<br>Methods, Stimuli: "The participants were asked to press one of the computer mouse buttons (left or right) if the probe was correct and the other button otherwise."<br>Methods, Stimuli: "The two buttons were attributed to the correct and wrong probes in a counterbalanced order." |
| 6 | A blank screen of 5000 to 5500 ms follows before the next trial. | stated | Methods, Stimuli: "The next trial started after a blank interval that varied between 5000 and 5500 ms." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Load: 5, 6 or 7 letters (one block of 20 trials each) | stated | Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order."<br>Methods, Stimuli: "Each condition had 20 consecutive trials." |
| Task: retention (forward) or manipulation (alphabetical); this entry is the manipulation level | stated | Methods, Stimuli: "The experiment entailed six different conditions: maintenance in memory of 5, 6 or 7 letters in the alphabetical (manipulation condition) or forward (retention condition) order." |
| Probe: correct or incorrect position (50% each, random order) | stated | Methods, Stimuli: "The probe was correct in 50% of the trials, and the order of correct and incorrect probes was randomized." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy per task and load, and its mean over all six conditions as the participant's performance | stated | Results, Task performance: "The accuracy was worse in the manipulation task and monotonically decreased"<br>Methods, Statistics: "Performance was calculated as the mean percentage of correct answers averaged over all conditions." |
| EEG spectral power relative to a baseline of -11500 to -10500 ms before the probe (during the fixation cross that precedes the cue), during the last 6 s of the delay: theta at Fz, alpha over posterior sites, beta over central sites | stated | Methods, Statistics: "Then spectral power was averaged in the ROIs in a 6 s time interval corresponding to the delay period"<br>Methods, Time-frequency analysis: "The power was baseline-normalized by computing the percent change of the power in respect to"<br>The bands and sites are given in Methods, Statistics and the figure captions. The baseline window is given in Methods, Time-frequency analysis, with the probe at 0; counting back from the probe (delay 6700 ms, letters 3000 ms, cue 600 ms), it falls inside the 3000 ms fixation cross that follows the exclamation mark, after the trial has begun and before the cue. |
| Executive index: manipulation minus retention delay power (theta at Fz, beta at central sites), or alternatively the residual change score, correlated with overall accuracy | stated | Introduction: "Thus, the differential score between the spectral power in the tasks allowed us to derive a neural index of executive components of WM"<br>Figure 4 caption: "the result of subtraction of beta relative power in the retention task from the power in the manipulation task (executive index)"<br>Discussion: "two EEG indices of the executive components of WM (calculated as the difference between the relative spectral power in the retention and the manipulation conditions or, alternatively, as residual change scores) significantly correlated with WM performance"<br>The index is defined in the Introduction and Results as manipulation minus retention power; the Discussion adds the residual change score as a second form. Performance is the mean percentage of correct answers over all conditions (Methods, Statistics). |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | authors | Title: "variation in verbal working memory capacity" |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Abstract: "Some of the tasks required only storage in WM, others required storage and mental manipulations." |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | authors | Methods, Stimuli: "first, mentally reorganize the letters into the alphabetical order and then maintain the result in memory (manipulation task)"<br>The participants are told to maintain the set in memory over the delay. |
| [Manipulation](../processes/short_term_and_working_memory.md#hed-manipulation) | authors | Abstract: "Some of the tasks required only storage in WM, others required storage and mental manipulations." |
| [Executive attention](../processes/inhibitory_control_and_conflict_monitoring.md#hed-executive-attention) | coder | Abstract: "Our data indicate a close relationship between frontal midline theta, central beta activity and the executive components of WM."<br>The authors attribute the extra theta and beta of this task to executive components of working memory and conclude that control of attention matters; the process id is the coder's choice. |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 156. 156 healthy Russian native speakers (82 female; mean age 21.23, SD 3.22) after excluding 8 of 186 with performance below 60% and 22 with too many EEG artefacts. Both tasks were done by everyone.

**Recorded:** EEG (19 channels, 10-20 system, 500 Hz), EOG (horizontal and vertical)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule study_job | `transform_held_material` | The player changes the studied material by a stated rule - reorders, reverses, sorts or computes with it - and holds the result for the test, instead of holding it as presented. Defined by a transformation of the held material that the test then checks. Backward digit span and letter-number sequencing (hedtsk_memory_span) fall in it. No candidate in data/vocabulary_candidates.json is the same idea; cand_study_then_be_tested__interval_filler__active_tracking (keeping what is held up to date) is about updating with new input, not transforming what is held. | Methods, Stimuli: "first, mentally reorganize the letters into the alphabetical order and then maintain the result in memory (manipulation task)" |
| rule test_form | `item_in_context_match` | A single probe pairs a studied item with a context - its serial position, its location, its color - and the player says whether the pairing matches what was held. Every probe item was studied, so it is not old_new; only one pairing is judged, so it is not serial_recall or a whole-display same_changed. A probe asking whether a shown object was at a marked location in an array falls in the same class. cand_uncaptured__change_detection_task__single_probe_change_detection is related (a single probed item at its original location) but keeps same_changed for visual arrays. | Methods, Stimuli: "At the end of the delay period, a randomly chosen letter from the previously presented set appeared on the screen together with a digit that represented the serial number of this letter."<br>Methods, Stimuli: "Depending on the task, the participants indicated whether the probe was on the corresponding position either in the original set (retention task), or in the set resulted from alphabetical reordering (manipulation task)." |

### Game model limits

The model has no value for the mental reordering of the letters into alphabetical order, which is the point of this task (proposed study_job value transform_held_material), so apart from the empty answer its rules read like those of the Retention task. The test, a letter with a serial position to be judged, has no test_form value either (proposed item_in_context_match).

### Notes

Not stated in the paper: the wording of the instructions beyond the cue words, any emphasis on speed or accuracy, a response deadline (the probe lasts 1000 ms but the paper does not say whether responses after it counted), whether there was feedback, which conditions the two practice blocks used, and payment. Response times are not reported. The paper says the data are available on request; the NEMAR dataset on003655 (OpenNeuro ds003655) holds them, and its folder in the mirror has no task events files. Dataset files against the paper: no contradiction found. The README (line 3) calls the paradigm a modified Sternberg task, which the paper does not; participants.tsv has 156 rows, 82 female, mean age 21.24, SD 3.22, ages 17 to 34, which agrees with the paper (which gives no range; two participants were 17). dataset_description.json asks that a different paper (Pavlov and Kotchoubey, 2021, bioRxiv) be cited. Timing: stimulus duration 3000 ms (letter set); stimulus duration 600 ms (cue word); stimulus duration 1000 ms (letter-digit probe); between trials 8200-8700 ms (a blank screen of 5000-5500, a 200 ms exclamation mark, then a 3000 ms fixation cross); study to test 6700 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Retention task: 2 answers are still `assumed`
- Retention task: 1 answers have no value that fits
- Retention task: 4 differences from the base form of hedtsk_sternberg_item_recognition
- Retention task:   rule studied_material: 'sequence_order', catalog 'items'
- Retention task:   facet stimulus_type: ['letters', 'numbers', 'words'], catalog ['numbers']
- Retention task:   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Retention task:   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Manipulation task: 2 answers are still `assumed`
- Manipulation task: 2 answers have no value that fits
- Manipulation task: 4 differences from the base form of hedtsk_sternberg_item_recognition
- Manipulation task:   rule studied_material: 'sequence_order', catalog 'items'
- Manipulation task:   facet stimulus_type: ['letters', 'numbers', 'words'], catalog ['numbers']
- Manipulation task:   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Manipulation task:   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
