# Onton et al. (2005)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude Fable 5.2; not reviewed. Every answer may change when the model is checked against the paper.
:::

Onton, J., Delorme, A., &amp; Makeig, S. (2005). Frontal midline EEG dynamics during working memory. NeuroImage, 27(2), 341-356.

**Paper:** DOI [10.1016/j.neuroimage.2005.04.014](https://doi.org/10.1016/j.neuroimage.2005.04.014); [full text read](http://sccn.ucsd.edu/~arno/mypapers/OntonPaper.pdf)

**Datasets:** NEMAR [on004117](https://nemar.org/dataexplorer/detail?dataset_id=on004117); OpenNeuro [ds004117](https://openneuro.org/datasets/ds004117)

**Model file:** `data/paper_models/onton_2005_frontal_midline_theta.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; fragments, 2026-12-03): README.md of dataset on004117 (OpenNeuro ds004117), sections Task details and Independent variables.
- **dataset sidecar** (dataset file; fragments, 2026-12-03): task-WorkingMemory_events.json of dataset on004117 (OpenNeuro ds004117): event_type, task_role and memory_cond levels, with HED.

## Session structure

**recording session.** One EEG session holding only the modified Sternberg task, in blocks of 25 trials; the participant starts each trial. For the 11 subjects who also did the 150-ms condition, long and short blocks of 25 trials alternated. Two of these subjects were recorded in two sessions: long letters only in one, both conditions in the other.

**Order of the parts:** fixed. Methods, Subjects and task: "Task sessions consisted of 100 – 150 trials separated into four to six 25trial blocks." Methods, Subjects and task: "Long and short letter presentation tasks were performed on the same day in alternating blocks of 25 trials" Methods, Long and short letter presentations: "Two other subjects participated in two separate recording sessions. In one session, they performed the Long-presentation task only, in the other, both tasks." There is one task, so there is no order of parts to set; the paper does not say which block type came first.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | modified Sternberg task | modeled below: **Modified Sternberg task (dataset label WorkingMemory)** | Blocks of 25 trials. |

## Modified Sternberg task (dataset label WorkingMemory)

Eight letters appear one at a time. The black ones are to be remembered and the green ones ignored. After a few seconds a red letter appears and the participant presses one of two buttons to say whether it was among the black letters; a beep or a buzz says whether the answer was right.

**In the study:** The only task of the study. Eleven of the 23 subjects also did it with letters shown for 150 ms instead of 1200 ms, in alternating blocks.

**In the dataset:** [on004117](https://nemar.org/dataexplorer/detail?dataset_id=on004117) `WorkingMemory`

### Relation to the catalog

**Variant "Sternberg with Ignored Items" of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** The to-be-ignored letters are inside the study series and nothing is shown during the delay. The paper does not say whether an ignored letter can be the probe; the dataset sidecar has task_role levels for probes that were ignored letters.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | inferred | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial."<br>Letters are shown to be held in mind and, after a few seconds, a probe letter is judged as one of them or not, which is Study, then be tested. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | inferred | Each trial has one letter series and one probe. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | stated | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters." |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters." |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | seconds | stated | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters." |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) | items | stated | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |
| Rule: *What is the player told to remember?* | no value fits | remember or forget by cue | inferred | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored."<br>The only value, remember_or_forget_by_cue, is defined as a cue after each item or list that says whether to remember or forget it. Here the color of each letter, shown with the letter, says to memorize or ignore it, so the value does not mean what the study did and is left empty. The proposed name is in not_in_vocabulary. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | inferred | Letters are viewed; nothing is done with them during the series. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-old-new">old new</a> | old new | stated | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial."<br>The probe was in the set or not. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters."<br>Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial."<br>The test comes after the material it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons ... to indicate whether or not the probe letter had been in the Memorize-letter set in that trial."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment or reward is mentioned in what was read. The beep or buzz is feedback, recorded under the feedback facet. |
| Phases | none | none | inferred | No part beyond study, maintenance and test is described. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods, Subjects and task: "An auditory feedback signal (a confirmatory beep or cautionary buzz), presented 400 ms after the button press, informed the subject whether his/her answer was correct or incorrect."<br>Letters are shown on a screen; the feedback sound is auditory. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>** | numbers, letters (differs) | stated | Methods, Subjects and task: "8 consonant letters"<br>Methods, Subjects and task: "a confirmatory beep or cautionary buzz"<br>Methods, Subjects and task: "An auditory feedback signal (a confirmatory beep or cautionary buzz), presented 400 ms after the button press, informed the subject whether his/her answer was correct or incorrect."<br>The items are letters. The feedback sound is a confirmatory beep or a cautionary buzz, simple signal sounds, which tones covers. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | Methods, Subjects and task: "pressing one of two buttons (with the thumb or index finger of their dominant hand)"<br>The screen is inferred from the visual letters. The device that played the feedback sound is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, Subjects and task: "After a self-selected, variable delay, the subject initiated the next trial by pressing either response button, triggering the reappearance of the fixation cross."<br>Methods, Subjects and task: "Long and short letter presentation tasks were performed on the same day in alternating blocks of 25 trials for a total of 75 trials per experimental condition (total of 150 trials)."<br>Methods, Subjects and task: "(In a separate short-stimulus control condition, letter duration was 0.15 s.)"<br>The fixed letter SOA is a setting, not trial pacing. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Methods, Subjects and task: "An auditory feedback signal (a confirmatory beep or cautionary buzz), presented 400 ms after the button press, informed the subject whether his/her answer was correct or incorrect." |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Subjects and task: "Twenty-three subjects (10 male, 13 female; 21 right-handed; ages 20-40 years)" |

### Settings and material

**Material:** Consonant letters shown one at a time at fixation: black letters to memorize, green letters to ignore, and a red probe letter.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 3, 5 or 7 | letters to memorize | stated | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 5, 3 or 1 | letters to ignore | stated | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 8 | letters shown | stated | Methods, Subjects and task: "8 consonant letters" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 100-150 in four to six blocks of 25; 75 per letter duration (150 in all) for the 11 subjects who did both | trials | stated | Methods, Subjects and task: "Task sessions consisted of 100 – 150 trials separated into four to six 25trial blocks."<br>Methods, Subjects and task: "for a total of 75 trials per experimental condition (total of 150 trials)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant presses either button to start the trial. | stated | Methods, Subjects and task: "After a self-selected, variable delay, the subject initiated the next trial by pressing either response button, triggering the reappearance of the fixation cross." |
| 2 | A fixation cross is shown for 5 s. | stated | Methods, Subjects and task: "Trials began with a 5-s presentation of a central fixation cross" |
| 3 | Eight letters appear one at a time, each for 1.2 s with 0.2 s between; black letters are memorized and green letters ignored. | stated | Methods, Subjects and task: "8 consonant letters (spanning approximately 2- of visual angle) were presented in succession at fixation."<br>Methods, Subjects and task: "Letter stimulus duration was 1.2 s, with stimulus onset asynchrony (SOA) fixed at 1.4 s."<br>The 0.2 s between letters is the 1.4 s SOA minus the 1.2 s duration. |
| 4 | A dash starts a maintenance period of 2 to 4 s, during which the memorized letters are silently rehearsed. | stated | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters." |
| 5 | A red probe letter appears and the participant presses one of two buttons: in the memorized set or not. | stated | Methods, Subjects and task: "A probe letter (colored red) then appeared, prompting the subject to respond by pressing one of two buttons (with the thumb or index finger of their dominant hand) to indicate whether or not the probe letter had been in the Memorize-letter set in that trial." |
| 6 | A beep (correct) or a buzz (incorrect) sounds 400 ms after the button press. | stated | Methods, Subjects and task: "An auditory feedback signal (a confirmatory beep or cautionary buzz), presented 400 ms after the button press, informed the subject whether his/her answer was correct or incorrect." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Memory load: 3, 5 or 7 letters to memorize (with 5, 3 or 1 to ignore) | stated | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |
| Letter category: to memorize (black), to ignore (green) | stated | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |
| Probe: in the memorized set, not in the set | inferred | Methods, Subjects and task: "to indicate whether or not the probe letter had been in the Memorize-letter set in that trial."<br>Results, Behavior: "Table 1 gives mean response times for negative responses (Probe letter not in the memorized set) and positive responses (Probe letter in the memorized set)."<br>The paper compares responses to probes in and not in the set; it does not say the probe type was planned as a manipulation. |
| Letter duration: 1200 ms, 150 ms (11 subjects) | stated | Methods, Subjects and task: "Eleven of the 23 subjects also performed the same task with letter durations shortened from 1200 ms to 150 ms, while letter SOA remained unchanged at 1.4 s." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time to the probe | stated | Results, Behavior: "Table 1 gives mean response times for negative responses (Probe letter not in the memorized set) and positive responses (Probe letter in the memorized set)." |
| Accuracy | stated | Results, Behavior: "Mean percent correct responses in both the Short- and Long-letter presentation conditions were 94%" |
| Spectral power of frontal midline EEG components (theta 5-7 Hz, low beta 12-15 Hz, a 3-Hz burst after the probe) | stated | Abstract: "The same components produced a brief 3-Hz burst 500 ms after onset of the probe letter following each letter sequence."<br>Methods, Component power spectra: "Component power spectra for each task epoch were calculated by averaging fast Fourier transform (FFT) spectra"<br>The abstract names the 5-7 Hz theta band; the low-beta band is from the Results (12-15 Hz). |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Title: "during working memory"<br>The title names working memory as the context of the frontal midline activity. |
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | authors | Methods, Subjects and task: "a dash appeared on the screen to signal the beginning of a variable 2-4 s memory Maintenance period during which subjects silently rehearsed the identities of the memorized letters." |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog | Linked to the variant. |

### Participants and recording

**Participants:** n = 23. Twenty-three subjects (10 male, 13 female; 21 right-handed), ages 20-40 years. The dataset README gives 19-40 and a different sex breakdown.

**Recorded:** EEG (71 channels)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule study_instruction | `remember_cued_subset` | A cue given before or with the material says which part of it to remember - by place (a side, a location) or by a feature (a color) - and the rest is to be ignored: here the color of each letter says, as it appears, whether it is to be memorized or ignored. Defined by the selection of a subset at study, as against a remember/forget cue after the item (directed forgetting). The Vogel and Machizawa (2004) paper model proposes the same value for a side cued by an arrow. | Methods, Subjects and task: "Of these, 3, 5 or 7 (colored black) were to be memorized, while the remaining 5, 3 or 1, respectively (colored green) were to be ignored." |

### Game model limits

The color of each letter, shown with the letter, says whether it is to be memorized or ignored. The only value for the study instruction is a cue after the item to remember or forget it, which does not say this, so the model gives none (proposed value of the rule study_instruction: remember_cued_subset).

### Notes

Not stated in the paper: the instructions' wording, any emphasis on speed or accuracy, practice, and payment. The dataset README agrees with the paper on the task and says participant 5 had no feedback events. Timing: stimulus duration 1200 ms (150 in the short-stimulus condition); onset to onset 1400 ms; study to test 2-4 s.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Modified Sternberg task (dataset label WorkingMemory): 1 answers are still `assumed`
- Modified Sternberg task (dataset label WorkingMemory): 1 answers have no value that fits
- Modified Sternberg task (dataset label WorkingMemory): 3 differences from hedvar_sternberg_item_recognition__sternberg_with_ignored_items
- Modified Sternberg task (dataset label WorkingMemory):   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Modified Sternberg task (dataset label WorkingMemory):   facet stimulus_type: ['letters', 'tones'], catalog ['letters', 'numbers']
- Modified Sternberg task (dataset label WorkingMemory):   facet trial_structure: ['blocked_trials', 'self_paced_trials'], catalog ['fixed_time_trials']
