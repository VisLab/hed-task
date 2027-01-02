# Reed et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Reed, C. L., Siqi-Liu, A., Lydic, K., Lodge, M., Chitre, A., Denaro, C., Petropoulos, A., Joshi, J., Bukach, C. M., &amp; Couperus, J. W. (2022). Selective contributions of executive function ability to the P3. International Journal of Psychophysiology, 176, 54-61.

**Paper:** DOI [10.1016/j.ijpsycho.2022.03.004](https://doi.org/10.1016/j.ijpsycho.2022.03.004); [full text read](https://doi.org/10.1016/j.ijpsycho.2022.03.004)

**Datasets:** NEMAR [on007056](https://nemar.org/dataexplorer/detail?dataset_id=on007056); OpenNeuro [ds007056](https://openneuro.org/datasets/ds007056)

**Model file:** `data/paper_models/reed_2022_selective_contributions_executive.json` (template version 0.10)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper; full text extracted from the PDF, and Figure 1 viewed in the PDF.
- **dataset readme** (dataset file; full text, 2026-12-10): Dataset on007056 (OpenNeuro ds007056), README.md (whole file): project, sites, years, reference to Kappenman et al. (2021), race key.
- **dataset sidecar** (dataset file; full text, 2026-12-10): Dataset on007056, task-VisualOddball_events.json: event codes for rare targets, frequent non-targets and responses.
- **dataset participants** (dataset file; full text, 2026-12-10): Dataset on007056, participants.tsv and participants.json: age, gender, race and handedness of 287 participants.

## Session structure

**study session.** Participants gave demographic data, did three or four working-memory and executive-function tests on an iPad in counterbalanced order, and did the visual oddball task with EEG.

**Order of the parts:** mixed. 2.2 Procedure: "Participants provided demographic data and completed three computer-based measures of visual working memory, spatial working memory, and executive function. Working memory task order was counterbalanced across participants. Participants performed a visual oddball task while EEG was measured (Kappenman et al., 2021)." The order of the working-memory tests was counterbalanced; the paper does not say whether the oddball task came before or after them, nor whether all were done on one day.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | visual working memory (delayed match-to-sample of colored squares, iPad) | not modeled here; catalog task [Delayed Match-to-Sample Task](../tasks/hedtsk_delayed_match_to_sample.md) | Not in the dataset; order of the four tests counterbalanced. |
| 3 | spatial working memory (delayed match-to-sample of dot locations, iPad) | not modeled here; catalog task [Delayed Match-to-Sample Task](../tasks/hedtsk_delayed_match_to_sample.md) | Not in the dataset. |
| 4 | digit symbol substitution (iPad, 90 s) | not modeled here; catalog task [Symbol Substitution Task](../tasks/hedtsk_symbol_substitution.md) | Not in the dataset. |
| 5 | task switching (iPad) | not modeled here; catalog task [Task Switching Task](../tasks/hedtsk_task_switching.md) | Not in the dataset. |
| 6 | visual oddball with EEG | modeled below: **visual oddball** | Five blocks of 40 trials; position relative to the other tests not stated. |

## visual oddball

Letters A to E appear one at a time at the center of the screen. Before each block one letter is named the target; the participant presses one game-pad button for the target and another for any other letter.

**In the study:** The EEG task of the study; the working-memory tests were done separately and are not modeled.

**In the dataset:** [on007056](https://nemar.org/dataexplorer/detail?dataset_id=on007056) `VisualOddball`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** The Visual Oddball variant, as in the ERP CORE P3 task, but with a button for every letter (not a response to targets only) and a target letter that changes from block to block, so that targets and non-targets are the same letters. Neither is a variant in the catalog.

The model differs from the base form on 2 responses; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | 2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>Each letter is answered with one of two buttons under an instructed rule, target or not, and the answer depends only on the letter just shown and the block's target, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | stated | 2.3.1 Visual oddball task: "For each trial (Fig. 1), an uppercase letter was presented for 200 ms in the center of the screen"<br>One letter at a time at the center of the screen, over the fixation point; nothing else is shown with it. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | 2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>No cue comes before each letter; the target letter is named once at the start of the block and holds for its 40 trials, which is part of the rule for the block and is recorded under manipulations. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | 2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>Each letter is judged against the block's target letter, which is part of the instructed rule; no earlier item of the stream is compared. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | stated | 2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>Every letter, target or not, is answered with one of two buttons; nothing is withheld. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | stated | 2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>Abstract: "The P3 component (P300, P3b) is considered to be an effective index of attention and categorization processes when elicited in a visual oddball task, specifically reflecting the selection of a rare target item among frequent non-targets."<br>The question asked of each letter is whether it is the block's target. With a button for each answer it is close to `classify`; `detect` is kept, as in the catalog and in the ERP CORE model, because the two classes are target and everything else. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | 2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>The target letter is named before each block, not learned from feedback. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | stated | 2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "At the beginning of each block of trials, one letter designated as the target; stimuli that were targets in one block were non-targets in other blocks."<br>The rule, target or non-target, stays the same throughout. Which letter is the target changes from block to block; that is a change of the target under the same rule, recorded under manipulations. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | 2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Thus, target probability in a block was 20% and non-target probability was 80%."<br>Eight targets and 32 non-targets in each block of 40. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *In what form is the response given?* | <a href="../tasks/vocabulary.html#response-form-categories">categories</a> | categories | stated | Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>One of two answers is given to every item. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *How many categories or scale steps is the response picked from?* | 2 | 2 | stated | Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand." |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *When is the response asked?* | <a href="../tasks/vocabulary.html#response-when-respond-each-item">respond each item</a> | respond each item | stated | Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>One answer is asked on every trial. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *Was the player told beforehand that the response would be asked?* | <a href="../tasks/vocabulary.html#response-told-told-in-advance">told in advance</a> | told in advance | inferred | Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants pressed one button for the target stimulus and another button for non-target stimuli."<br>2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.1 Participants: "receiving either partial course credit or financial compensation."<br>Course credit or money was given for taking part, not for performance; the paper names no reward, points or feedback in the task, so the participant does it because instructed. The paper does not repeat the speed or accuracy instruction. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | 2.3.1 Visual oddball task: "For each trial (Fig. 1), an uppercase letter was presented for 200 ms in the center of the screen" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | open (not compared) | stated | 2.3.1 Visual oddball task: "For each trial (Fig. 1), an uppercase letter was presented for 200 ms in the center of the screen"<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "For the visual oddball task, single letters (A, B, C, D, E) were presented in random order with probability 20% for each letter."<br>The letters A to E. How the target letter was indicated before each block is not said, so no cue type is listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a> | open (not compared) | stated | 2.3.1 Visual oddball task: "Stimuli were presented on a 35.5 cm"<br>2.3.1 Visual oddball task: "A Logitech Precision Game Pad recorded responses."<br>A ViewPixx monitor shows the letters; the buttons are those of a Logitech Precision game pad, a hand-held controller, so the controller's value is used rather than keys_or_buttons. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | inferred | 2.3.1 Visual oddball task: "with a jittered SOA of 1400 ms to 1600 ms (rect- angular distribution, average of 1500 ms)"<br>2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks."<br>2.3.1 Visual oddball task: "The stimuli were presented in random order."<br>The paper gives a set letter duration and SOA but does not say that a trial moves on whether or not the participant responds, so fixed-time trials are inferred. The blocked variable is the target letter, which the paper treats as counterbalancing and does not analyse; the conditions it analyses, rare targets and frequent non-targets, are mixed in random order within a block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | 2.1 Participants: "Data from 165 adults (ages 18"<br>2.1 Participants: "In total, data from 140 participants"<br>Adults aged 18 to 31, mean age 19.65 in the analysed sample. |

### Settings and material

**Material:** The capital letters A, B, C, D and E, one at a time at the center of the screen over a white fixation point; one of them is the target in each block.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.2 | proportion of trials (8 of 40 per block) | stated | 2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Thus, target probability in a block was 20% and non-target probability was 80%." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200, in five blocks of 40 | trials | stated | 2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | 78 | percent correct in both conditions, below which a participant was excluded | stated | 2.1 Participants: "participants were excluded if their behavioral data on the visual oddball task was below the crite- rion of 78% accuracy in both task conditions to ensure a sufficient number of correct target trials for analysis (n = 10)"<br>A criterion for keeping a participant's data, not one the task acts on during the run. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits 75 cm from the monitor, feet flat on the floor, and responds on a game pad. | stated | 2.3.1 Visual oddball task: "Participants were seated 75 cm from the monitor"<br>2.3.1 Visual oddball task: "A Logitech Precision Game Pad recorded responses." |
| 2 | Before each block the participant is told which of the letters A to E is the target for that block. | stated | 2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "At the beginning of each block of trials, one letter designated as the target; stimuli that were targets in one block were non-targets in other blocks." |
| 3 | A white fixation point stays at the center of the screen; a capital letter appears over it for 200 ms. | stated | 2.3.1 Visual oddball task: "For each trial (Fig. 1), an uppercase letter was presented for 200 ms in the center of the screen"<br>2.3.1 Visual oddball task: "over a continuously visible central white fixation point" |
| 4 | The participant presses one button if the letter is the block's target and another if it is not, with the index or middle finger of the dominant hand; which finger means target is counterbalanced across participants. | stated | 2.3.1 Visual oddball task: "Participants classified each letter stimulus as a target or non-target by pressing a button with either the index or middle finger of their dominant hand."<br>2.3.1 Visual oddball task: "The stimulusresponse mapping was counterbalanced between participants (50% used index finger for target stimuli; 50% used index finger for non-target" |
| 5 | Only the fixation point is shown for 1200 to 1400 ms, then the next letter appears. | stated | Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "For the visual oddball task, single letters (A, B, C, D, E) were presented in random order with probability 20% for each letter."<br>2.3.1 Visual oddball task: "with a jittered SOA of 1400 ms to 1600 ms (rect- angular distribution, average of 1500 ms)"<br>The figure prints the 1200-1400 ms interval between letters. |
| 6 | Each block has 40 letters in random order, 8 targets and 32 non-targets; there are five blocks, each letter the target in one of them, in an order randomized across participants, with breaks between blocks. | stated | 2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks."<br>2.3.1 Visual oddball task: "The stimuli were presented in random order. Block order was randomized between participants."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "At the beginning of each block of trials, one letter designated as the target; stimuli that were targets in one block were non-targets in other blocks."<br>That each letter is the target in exactly one block follows from five blocks, five letters and the caption's statement that a letter that is the target in one block is a non-target in the others; the text does not say it in so many words. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus category: target (p = .2), non-target (p = .8) | stated | 2.3.1 Visual oddball task: "There were eight target trials (probability = 20%) and 32 non-target trials (probability = 80%). A total of 200 trials were completed in five, 40-trial blocks. Participants took breaks between blocks."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Thus, target probability in a block was 20% and non-target probability was 80%." |
| Target letter: A, B, C, D, E (one per block) | inferred | 2.3.1 Visual oddball task: "The target letter was indicated before each block."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "At the beginning of each block of trials, one letter designated as the target; stimuli that were targets in one block were non-targets in other blocks."<br>Five blocks and five letters, and a letter that is a target in one block is a non-target in the others. |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy and response time of correct trials, per condition | stated | 3.1 Behavioral performance: "Proportion accuracy and response times (RTs) for correct trials were"<br>3.1 Behavioral performance: "calculated for each participant and condition for the visual oddball task." |
| P3 amplitude: mean amplitude 300-600 ms at Cz of the rare-minus-frequent difference wave | stated | 2.4.1 Data analysis and reduction: "we selected a 300 ms to 600 ms time window to calculate mean amplitude"<br>2.4.1 Data analysis and reduction: "The P3 Difference Wave, or “P3”, was calculated by subtracting Frequent from Rare waveforms." |
| P3 latency: 50% fractional area latency | stated | 2.4.1 Data analysis and reduction: "We used the 50% fractional area latency to quantify P3 latency." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Abstract: "The P3 component (P300, P3b) is considered to be an effective index of attention and categorization processes when elicited in a visual oddball task, specifically reflecting the selection of a rare target item among frequent non-targets."<br>The authors call the P3 an index of attention and categorization processes in the oddball task. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Abstract: "The P3 component (P300, P3b) is considered to be an effective index of attention and categorization processes when elicited in a visual oddball task, specifically reflecting the selection of a rare target item among frequent non-targets."<br>Selecting a rare target among frequent non-targets. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | authors | Abstract: "These results support context updating theory."<br>The authors read their results as support for context updating. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog | Linked to the Visual Oddball variant. |

### Participants and recording

**Participants:** n = 140. Adults recruited at Hampshire College, the University of Richmond and Claremont McKenna College and their communities, for course credit or pay; 165 with complete data aged 18-31, of whom 140 were analysed (mean age 19.65, SD 1.82; 93 female). Excluded: 8 for EEG quality, 10 for oddball accuracy below 78% in both conditions, 7 for outlying working-memory scores.

**Recorded:** EEG, EOG

### Notes

The paper says only that the task was modified from Kappenman et al. (2021) and does not list the modifications. Compared with the ERP CORE P3 task (hed-task data/paper_models/kappenman_2021_erp_core.json): the letters, their size, 200 ms duration, the 1200-1400 ms interval (SOA 1400-1600 ms), the 200 trials in five blocks of 40, the 20 percent targets, the button for every letter with counterbalanced fingers and the gamepad are the same; the viewing distance is 75 cm (ERP CORE 100 cm), the monitor a ViewPixx and the software Presentation. Not stated in this paper: how the target letter was announced, practice trials, feedback, an instruction on speed or accuracy, an instruction to fixate or to withhold blinks, a response deadline (responses faster than 200 ms or slower than 1000 ms were dropped from analysis only), and where the oddball fell in the session relative to the working-memory tests. The paper reports four working-memory and executive-function tests (visual and spatial delayed match-to-sample, digit symbol substitution, task switching) on an iPad, which are not in the dataset and get no entry; the procedure calls them three measures although four are described. Participant counts: 165 included, 140 analysed after 8 (EEG quality), 10 (accuracy below 78 percent) and 7 (outlying working-memory scores) were excluded; section 3.1 says nine were removed for outlying scores. Link between paper and dataset likely, not confirmed: what agrees is the authors (the dataset's three authors, Couperus, Bukach and Reed, are authors of the paper), the three sites (paper: Hampshire College, University of Richmond, Claremont McKenna College; README: Massachusetts, Virginia, Southern California), the task and the PURSUE project; what does not settle it is that the paper names no dataset and the dataset names no paper, and the counts differ (dataset 287 participants, paper 165 included and 140 analysed), so the paper uses a subset. Dataset files that differ from the paper: (1) on007056 README.md line 3 names the project site pursureerp.com; the paper (2.1 Participants) gives pursue.richmond.edu. (2) on007056 README.md line 3 says the task design is that of Kappenman et al. (2021); the paper says the task was modified from it (viewing distance and monitor differ). (3) on007056 participants.tsv (lines 2-288) lists 287 participants with ages 18 to 33 (278 with an age); the paper's included sample is 165 aged 18 to 31. (4) on007056 task-VisualOddball_events.json lines 44-45 list codes 1 and 221 as Unknown, which the paper does not describe. The sidecar's codes 11-55 (rare target when both digits match, frequent non-target otherwise) and 201/202 (correct, incorrect response) agree with five target letters and a response to every letter. Timing: stimulus duration 200 ms (each letter); between trials 1200-1400 ms, from the end of one letter to the next letter; only the fixation point is on the screen.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- visual oddball: 1 answers are still `assumed`
- visual oddball: 2 differences from the base form of hedtsk_oddball
- visual oddball:   rule response_demand: 'always_respond', catalog 'withhold_on_some'
- visual oddball:   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
