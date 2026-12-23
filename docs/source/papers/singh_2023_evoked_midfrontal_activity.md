# Singh et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Singh, A., Cole, R. C., Espinoza, A. I., Wessel, J. R., Cavanagh, J. F., &amp; Narayanan, N. S. (2023). Evoked mid-frontal activity predicts cognitive dysfunction in Parkinson’s disease. Journal of Neurology, Neurosurgery &amp; Psychiatry, 94, 945-953.

**Paper:** DOI [10.1136/jnnp-2022-330154](https://doi.org/10.1136/jnnp-2022-330154); [full text read](https://doi.org/10.1136/jnnp-2022-330154)

**Datasets:** NEMAR [on004574](https://nemar.org/dataexplorer/detail?dataset_id=on004574); OpenNeuro [ds004574](https://openneuro.org/datasets/ds004574); NEMAR [on004579](https://nemar.org/dataexplorer/detail?dataset_id=on004579); OpenNeuro [ds004579](https://openneuro.org/datasets/ds004579); NEMAR [on004580](https://nemar.org/dataexplorer/detail?dataset_id=on004580); OpenNeuro [ds004580](https://openneuro.org/datasets/ds004580); NEMAR [on004584](https://nemar.org/dataexplorer/detail?dataset_id=on004584); OpenNeuro [ds004584](https://openneuro.org/datasets/ds004584)

**Model file:** `data/paper_models/singh_2023_evoked_midfrontal_activity.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper (J Neurol Neurosurg Psychiatry 2023); full text extracted from the PDF. The datasets cite the medRxiv preprint of the same paper.
- **supplement** (supplement; not read): Online supplemental material of the paper, with further details of the Simon task and supplemental figures.
- **dataset readme oddball** (dataset file; full text, 2026-12-09): README.md of dataset on004574 (OpenNeuro ds004574), Cross-modal Oddball Task.
- **dataset sidecar oddball** (dataset file; full text, 2026-12-09): task-Oddball_events.json of dataset on004574: event value levels.
- **dataset readme timing** (dataset file; full text, 2026-12-09): README.md of dataset on004579 (OpenNeuro ds004579), Interval Timing Task.
- **dataset sidecar timing** (dataset file; full text, 2026-12-09): task-IntervalTiming_events.json of dataset on004579: event value levels.
- **dataset readme simon** (dataset file; full text, 2026-12-09): README.md of dataset on004580 (OpenNeuro ds004580), Simon-conflict Task.
- **dataset readme rest** (dataset file; full text, 2026-12-09): README.md of dataset on004584 (OpenNeuro ds004584), Rest eyes open.
- **participants tsv** (dataset file; full text, 2026-12-09): participants.tsv of the four datasets: group, age, sex, MOCA and UPDRS per participant.

**Tasks modeled:** Simon task (dataset label Simon), Cross-modal oddball distractor task (dataset label Oddball), Peak interval-timing task (dataset label IntervalTiming), Eyes-open rest (dataset label Rest)

## Session structure

**single EEG session.** One session of 4-5 hours with EEG in which participants did a series of cognitive and motor tasks, among them the Simon, oddball and interval-timing tasks. The paper says all data were collected during the single 4-5 hour session with EEG; this plausibly includes the MOCA, UPDRS and NIH Toolbox tests, but their order relative to the EEG tasks is not stated. The eyes-open rest recording is known from the dataset only.

**Order of the parts:** not stated. Methods, Participants: "All data were collected during a single session of 4–5 hours with EEG." Methods, Participants: "We recruited a total of 100 patients with PD and 49 controls to perform a variety of cognitive and motor tasks" Methods, Participants: "Executive Function scores from the National Institutes of Health (NIH) Toolbox Cognition Battery, which included the Eriksen Flanker Test and the Dimension Change Card Sort" The paper gives no order of the tasks. Not every participant completed every task.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Simon task | modeled below: **Simon task (dataset label Simon)** | 240 trials in 4 blocks. |
| 2 | cross-modal oddball distractor task | modeled below: **Cross-modal oddball distractor task (dataset label Oddball)** | 240 trials in 4 blocks. |
| 3 | peak interval-timing task | modeled below: **Peak interval-timing task (dataset label IntervalTiming)** | 160 trials in 4 blocks. |
| 4 | eyes-open rest | modeled below: **Eyes-open rest (dataset label Rest)** | Two minutes; from the dataset README only, position in the session not known. |
| 5 | Montreal Cognitive Assessment | not modeled here | Used to group the patients; when it was given is not stated. |
| 6 | NIH Toolbox Cognition Battery: Flanker and Dimension Change Card Sort | not modeled here | Averaged into an executive function score; when they were given is not stated. |
| 7 | Unified Parkinson's Disease Rating Scale examination | not modeled here | Patients only. |

## Simon task (dataset label Simon)

A colored shape appears on the left or the right of the screen. The participant presses a left key for yellow or red and a right key for cyan or blue, so the side of the shape matches the response hand on half of the trials and not on the other half.

**In the study:** One of the cognitive control tasks of the single 4-5 hour EEG session; 48 controls and 99 patients completed it.

**In the dataset:** [on004580](https://nemar.org/dataexplorer/detail?dataset_id=on004580) `Simon`

### Relation to the catalog

**Base form of [Simon Task](../tasks/hedtsk_simon.md).** Color classified, irrelevant side of the screen, 50% congruent. The one computed difference, trial_structure, is because the paper states only that congruent and incongruent trials were mixed at random; whether trials moved on at a set time is in the supplement, which was not read.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>Each stimulus is answered by an instructed color-to-key rule, which is Respond under a rule. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | stated | Methods, Simon task: "These presentations were thus either spatially congruent, with the screen side matching the response hand (ie, right-­sided stimulus and responding with the right hand), or incongruent, with the screen side contralateral to the response hand (ie, right-s­ ided stimulus and responding with the left hand) as in a standard Simon task."<br>The side of the screen on which the shape appears is irrelevant to the color rule and favours the key on that side. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | assumed | Methods, Simon task: "each stimulus was presented to the left or right side of the screen"<br>No cue before the stimulus is described in the paper; the supplement, which was not read, may describe a fixation mark. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>The response depends on the color of the present stimulus alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>Every stimulus is answered with one of the two keys; no withheld trials are described. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>The color of the stimulus is classified into two classes, each with its own key. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60."<br>One color-to-key mapping is described for all four blocks. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60."<br>The task is run as trials, one stimulus each. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>Every stimulus calls for a response by its color. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment, points or reward for performance are mentioned. Payment for taking part is not stated either. |
| Phases | none | none | assumed | No phases such as acquisition or test are described; the blocks repeat one task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Simon task: "each stimulus was presented to the left or right side of the screen" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | shapes | stated | Methods, Simon task: "Stimuli consisted of four randomly assigned unique shapes."<br>Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>Four unique shapes in four colors. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue."<br>Methods, Simon task: "each stimulus was presented to the left or right side of the screen"<br>Keys are pressed; the stimulus is on a screen presented with Psychtoolbox. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60."<br>Congruent and incongruent trials are mixed at random in each block. Whether a trial waits for the response or moves on at a set time is in the supplement, which was not read. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Methods, Participants: "We recruited a total of 100 patients with PD and 49 controls to perform a variety of cognitive and motor tasks"<br>Table 1<br>Methods, Simon task: "participants with PDMCI and 18 participants with PDD were able to complete the Simon task"<br>participants.tsv of each dataset, column AGE (source: participants tsv)<br>Patients with Parkinson's disease and controls of similar age, sex and education. Table 1 gives mean ages of 66 to 71 years per group; the paper gives no range, and the AGE column of the participants.tsv files runs from 48 to 86, so adults under 60 are included. |

### Settings and material

**Material:** Four unique shapes in yellow, red, cyan or blue, shown on the left or the right of the screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 240 (120 congruent, 120 incongruent) in 4 blocks of 60 | trials | stated | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % congruent | inferred | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60."<br>120 congruent of 240 trials. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A shape in one of four colors appears on the left or the right side of the screen. | stated | Methods, Simon task: "each stimulus was presented to the left or right side of the screen"<br>Methods, Simon task: "Stimuli consisted of four randomly assigned unique shapes." |
| 2 | The participant presses the left key for yellow or red and the right key for cyan or blue, whatever the side. | stated | Methods, Simon task: "participants were instructed to press a left key when the stimulus was yellow or red, and a right key when it was cyan or blue." |
| 3 | Four blocks of 60 trials are run, congruent and incongruent trials mixed at random. | stated | Methods, Simon task: "There were 120 congruent and 120 incongruent trials presented randomly in 4 blocks of 60." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Spatial congruency: stimulus side matches the response hand (congruent), or is opposite it (incongruent) | stated | Methods, Simon task: "These presentations were thus either spatially congruent, with the screen side matching the response hand (ie, right-­sided stimulus and responding with the right hand), or incongruent, with the screen side contralateral to the response hand (ie, right-s­ ided stimulus and responding with the left hand) as in a standard Simon task."<br>Methods, Simon task: "Data from congruent and incongruent trials were analysed separately." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time on congruent and incongruent trials | stated | Results: "First, we examined RTs during the Simon, oddball and interval-­timing tasks (figure 1 and table 2)."<br>Methods, Statistical analyses: "we used a linear model (lm in R) with main effects of group (control/PD/PDMCI/ PDD) and trial type (congruent vs incongruent or standard vs oddball) and group×trial type interaction." |
| ERP at Cz (P3, 0.4-0.5 s from the cue) | stated | Methods, EEG recordings: "We calculated the average ERP for each trial type and each group (PD and control)."<br>The time window of the P3 is in a part of the sentence broken by a page break; it is in the Methods, EEG recordings. |
| Cue-evoked delta (1-4 Hz) and theta (4-7 Hz) power at Cz | stated | Methods, EEG recordings: "Our primary interest was in mid-­frontal delta/theta rhythms; consequently, we used time–frequency analyses." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | authors | Introduction: "We used three well-­described cognitive control tasks that are reliably associated with impairments in mid-­ frontal delta/theta rhythms in PD: (1) the Simon-­ conflict task,10 14 15 (2) an oddball task9 11 and (3) an interval-t­iming task."<br>Introduction: "Cognitive dysfunction in PD can impair executive processes such as conflict resolution, attention and timing."<br>The paper calls it the Simon-conflict task and names conflict resolution among the functions tested. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 147. 48 controls, 47 patients with PD (cognitively normal), 34 with PD and mild cognitive impairment and 18 with PD dementia completed the task (of 49 controls and 100 patients recruited).

**Recorded:** EEG (64 channels, BrainVision; analyses at Cz)

### Notes

The paper sends the reader to the online supplement for further task details (timing of the stimulus, intertrial interval, response window, practice, fixation); the supplement was not read, so those are not modeled. Payment and instructions about speed are not stated. The dataset README (on004580 README.md:3) says 146 subjects, 98 with PD and 48 controls, while its participants.tsv lists 99 PD and 48 controls (147); the paper reports 48 controls and 99 patients completing the Simon task. The 64-channel BrainVision cap is from the dataset README (README.md:5); the paper refers to earlier work for the recording methods.

## Cross-modal oddball distractor task (dataset label Oddball)

On each trial a tone (with a visual cue) comes shortly before a white arrow, and the participant presses 'q' for a left arrow or 'p' for a right arrow as quickly as possible. On 10% of trials the tone is replaced by a new, unexpected sound, and on another 10% the visual cue is unexpected; these rare events are to be ignored.

**In the study:** One of the cognitive control tasks of the single 4-5 hour EEG session; 41 controls and 90 patients completed it.

**In the dataset:** [on004574](https://nemar.org/dataexplorer/detail?dataset_id=on004574) `Oddball`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** A cross-modal oddball distractor task: the rare novel sounds come before an arrow that is classified on every trial and are not responded to, so it is not a target-detection oddball. The variant hedvar_oddball__cross_modal_oddball has responses to rare events in either sense and does not match; the three-stimulus novelty oddball still has a rare target.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>Each arrow is answered by an instructed direction-to-key rule; the rare sounds call for no response of their own. This is Respond under a rule. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) (nearest value) | none | inferred | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>Methods, Oddball task: "We modified a cross-­modal oddball distractor task, as described in detail previously."<br>Nothing favours the wrong key: the rare sound before the arrow is irrelevant to the direction rule and draws attention away from the task rather than toward the other response. No value of the rule says a rare task-irrelevant distractor before the target, so the nearest value, none, is given and the gap is named in not_in_vocabulary. |
| Rule: *Does a cue come before the target?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-alerting-cue">alerting cue</a>** | none (differs) | inferred | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>Fig. 1 caption: "(C) Oddball task, in which standard stimuli (80% of trials) and novel auditory cues (10% of trials) precede a left or right response as cued by an arrow."<br>README.md, lines 8-9: "was preceeded by a visual pre-cue and an auditory pre-cue, which occurred at the same time (500ms before arrow cue). Each trial had either standard for both pre-cues, oddball visual pre-cue, or oddball auditory pre-cue." (source: dataset readme oddball)<br>The paper says the standard cues and the auditory oddballs precede the arrow and the oddball sound comes in place of the expected tone. The dataset README says the visual and auditory pre-cues come together 500 ms before the arrow. They say nothing about the direction, so they tell the participant only that the arrow is about to appear. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>The response depends on the present arrow alone. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>Every arrow is answered. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>The direction of the arrow, left or right, is classified, each with its own key. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Oddball task: "Participants completed four blocks of 60 trials each, for a total of 240 trials."<br>One arrow-to-key mapping is described for all four blocks. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Oddball task: "Participants completed four blocks of 60 trials each, for a total of 240 trials."<br>Trials, each with a cue and an arrow. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default)** | rare (differs) | inferred | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>Fig. 1 caption: "(C) Oddball task, in which standard stimuli (80% of trials) and novel auditory cues (10% of trials) precede a left or right response as cued by an arrow."<br>The stimulus that calls for the main response is the arrow, which comes on every trial. The rare events are the distractor sounds, whose share is the setting target_probability. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>The participant is asked to respond as quickly as possible; nothing is won or lost, and the instruction does not set speed against accuracy, so it is taken as the ordinary instruction. |
| Phases | none | none | assumed | No phases such as acquisition or test are described; the blocks repeat one task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | open (not compared) | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>The arrow is a symbol. The standard is called a tone and the novel sound a randomly created sine wave, both simple synthesized sounds. What the visual cues looked like is not stated in the paper or the dataset files, so no value is listed for them. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible."<br>The 'q' and 'p' keys of a keyboard and the screen. Whether the sounds came through headphones or a loudspeaker is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | inferred | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>Standard and oddball trials are mixed within the blocks, as the oddball cues are called unexpected; the order is not stated otherwise. Whether trials wait for the response is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Methods, Participants: "We recruited a total of 100 patients with PD and 49 controls to perform a variety of cognitive and motor tasks"<br>Table 1<br>Methods, Oddball task: "44 participants with PD, 29 participants with PDMCI and 17 participants with PDD were able to complete the oddball task."<br>participants.tsv of each dataset, column AGE (source: participants tsv)<br>Patients with Parkinson's disease and controls of similar age, sex and education. Table 1 gives mean ages of 66 to 71 years per group; the paper gives no range, and the AGE column of the participants.tsv files runs from 48 to 86, so adults under 60 are included. |

### Settings and material

**Material:** A white arrow pointing left or right on a black screen, preceded by a standard tone and visual cue, or by a novel sine-wave sound or a novel visual cue.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 240 in 4 blocks of 60 | trials | stated | Methods, Oddball task: "Participants completed four blocks of 60 trials each, for a total of 240 trials." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 10 auditory novel, 10 visual novel (80 standard) | % of trials | stated | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>The rare items are distractors, not targets; the setting gives how often the rare item appears. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A visual cue and a tone come together, 500 ms before the arrow; on 10% of trials the tone is replaced by a new random sound lasting 0.2 s, and on 10% the visual cue is a new one. | stated | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>README.md, lines 8-9: "was preceeded by a visual pre-cue and an auditory pre-cue, which occurred at the same time (500ms before arrow cue). Each trial had either standard for both pre-cues, oddball visual pre-cue, or oddball auditory pre-cue." (source: dataset readme oddball)<br>The timing and the simultaneous visual cue are from the dataset README. |
| 2 | A white arrow appears in the centre of a black screen. | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible." |
| 3 | The participant presses 'q' for a left arrow or 'p' for a right arrow as quickly as possible. | stated | Methods, Oddball task: "A white arrow appeared in the centre of a black screen, and the participant was required to press the key that corresponded with the direction of the arrow (‘q’ for left arrow, ‘p’ for right arrow) as quickly as possible." |
| 4 | Four blocks of 60 trials are run. | stated | Methods, Oddball task: "Participants completed four blocks of 60 trials each, for a total of 240 trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Pre-cue: standard (80%), novel auditory (10%), novel visual (10%; not analysed) | stated | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>Methods, Oddball task: "Data from standard and oddball trials were analysed separately." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time to the arrow after standard and auditory oddball cues | stated | Results: "First, we examined RTs during the Simon, oddball and interval-­timing tasks (figure 1 and table 2)."<br>Methods, Statistical analyses: "we used a linear model (lm in R) with main effects of group (control/PD/PDMCI/ PDD) and trial type (congruent vs incongruent or standard vs oddball) and group×trial type interaction." |
| ERP at Cz (N1, 0.05-0.15 s; P3, 0.25-0.35 s) | stated | Methods, EEG recordings: "We calculated the average ERP for each trial type and each group (PD and control)."<br>The time windows are in a sentence broken by a page break, in the Methods, EEG recordings. |
| Cue-evoked delta (1-4 Hz) and theta (4-7 Hz) power at Cz | stated | Methods, EEG recordings: "Our primary interest was in mid-­frontal delta/theta rhythms; consequently, we used time–frequency analyses." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Introduction: "are proposed to signal a need for cognitive control5 18 19 during simple responses to novelty"<br>Methods, Oddball task: "We modified a cross-­modal oddball distractor task, as described in detail previously."<br>The paper ties the task to responses to novelty from a distractor. |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | authors | Discussion: "These findings imply that patients with PD have cognitive deficits because they fail to engage basic orienting processes."<br>The paper concludes that patients fail to engage basic orienting processes. |
| [Alerting](../processes/selective_and_sustained_attention.md#hed-alerting) | coder | The standard pre-cue says the arrow is about to come. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Left or right key by arrow direction. |

### Participants and recording

**Participants:** n = 131. 41 controls, 44 patients with PD (cognitively normal), 29 with PD and mild cognitive impairment and 17 with PD dementia completed the task (of 49 controls and 100 patients recruited).

**Recorded:** EEG (64 channels, BrainVision; analyses at Cz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule competitor | `rare_irrelevant_distractor` | A rare, task-irrelevant event, often in another sense, comes before or with the target and draws attention away from the task without favouring either response: the novel sounds of a cross-modal oddball distraction task, or a deviant sound in an auditory-visual distraction paradigm with a visual categorization. Defined by attention capture rather than response competition. Same idea as candidate cand_census__respond_under_a_rule__novel_deviants (novel non-target deviants present or absent). | Methods, Oddball task: "Of the 240 trials, 80% contained the standard cues as described previously; 10% contained an unexpected auditory oddball cue (non-r­epeating, randomly-c­reated sine wave lasting 0.2 s in duration) in place of the expected tone; and 10% contained an unexpected visual oddball cue which were not analysed."<br>Methods, Oddball task: "We modified a cross-­modal oddball distractor task, as described in detail previously." |

### Game model limits

The rare novel sounds and visual cues that come before the arrow are distractors to be ignored; the rule competitor has no value for a rare irrelevant event that captures attention without favouring a response, so it is given as none, fit nearest (proposed: rare_irrelevant_distractor). The form of the visual cues is not known, so stimulus_type lists only the arrow and the sounds.

### Notes

The paper refers to earlier papers for the details of the task (Cole et al. 2022, Parmentier et al.); the timing of the pre-cue (500 ms before the arrow) and the fact that a visual and an auditory pre-cue come together are from the dataset README (on004574 README.md:8). The form of the standard and novel visual cues, the intertrial interval, the response window, the sound device and practice are not stated. The dataset README (on004574 README.md:3) says 146 subjects, 98 with PD and 48 controls; the paper reports 41 controls and 90 patients completing the task (the README counts those recorded, the paper those analysed). The 64-channel cap is from the README (README.md:5). Timing: stimulus duration 0.2 s (novel sound); onset to onset 500 ms (pre-cue to arrow).

## Peak interval-timing task (dataset label IntervalTiming)

A text instruction is shown for 1 s, then a solid box appears in the centre of the screen and stays on. The participant presses the space bar when they judge that the target interval (7 s on long trials; 3 s on short trials per the dataset README) has passed since the box appeared.

**In the study:** One of the cognitive control tasks of the single 4-5 hour EEG session; 41 controls and 92 patients completed it.

**In the dataset:** [on004579](https://nemar.org/dataexplorer/detail?dataset_id=on004579) `IntervalTiming`

### Relation to the catalog

**New task.** Peak interval-timing (interval production) task; the catalog has no interval timing task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Methods, Interval-timing task: "estimated the duration of an interval after reading instructions were displayed as text at the centre of a video screen."<br>The box appears and the participant applies an instructed rule - press when the target interval has elapsed - with one response per trial, so Respond under a rule. The answer is a duration given by producing it, which rule_asks estimate covers (MODEL.md:18, provisional; Kay, 2026-12-21: producing an interval is respond_to_rule with estimate, as judging one is). The interval to produce is held from earlier trials (reference held_in_mind). |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Nothing favours a different response. The distractor vowels of the dataset README are there to stop counting, not to call for a response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-rule-cue">rule cue</a> (nearest value) | inferred | Methods, Interval-timing task: "estimated the duration of an interval after reading instructions were displayed as text at the centre of a video screen."<br>Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing)<br>The paper says instructions are shown as text for 1 s before the box; the dataset README says the text reads Short interval or Long interval. The cue says which interval to produce, a value of the instructed response under one rule rather than a different rule, so rule_cue is only the nearest value; the gap is named in not_in_vocabulary. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a> | inferred | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing)<br>The elapsed time is compared with the target interval, which the participant keeps in memory; the README says the durations were never told, so they are learned over the trials. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>One press on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a> | inferred | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress."<br>The rule asks for a judgment of a duration, given by pressing when the target interval is judged to have elapsed; estimate includes an answer given by reproducing the magnitude (MODEL.md:18, provisional; Kay, 2026-12-21). |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>The rule to press when the interval has elapsed is instructed. The README says the durations themselves were not told, so they must be learned, presumably from the feedback events of the sidecar; the paper does not say. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals."<br>Short and long intervals are mixed, but the rule is the same; the length of the interval is a manipulation. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>The box that starts the interval comes on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress."<br>The answer is the time of one press, with no fixed steps. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The time from the start of the box to the press. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward is mentioned. The sidecar lists feedback events, which are feedback, not an outcome to play for. |
| Phases | none | assumed | No phases such as acquisition or test are described; the blocks repeat one task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | stated | Methods, Interval-timing task: "estimated the duration of an interval after reading instructions were displayed as text at the centre of a video screen."<br>Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>README.md, lines 12-13: "Participants were directed not to count, and a distractor vowel appeared at random intervals in the screen center." (source: dataset readme timing)<br>task-IntervalTiming_events.json, value levels: ""distractor": "S6: Distractor vowel"" (source: dataset sidecar timing)<br>Text instructions and a solid box are in the paper; the distractor vowels are in the dataset README and sidecar only. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>The keyboard space bar and the computer screen. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals."<br>Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>README.md, lines 10-11: "The cue was displayed on the screen for the entire trial, which lasted 6 s for 3-s intervals and 14 s for 7-s intervals." (source: dataset readme timing)<br>Short and long intervals are randomly intermixed. The box stays on for a set time (at least 14 s for 7-s intervals; per the README 6 s or 14 s), whatever the participant does, so the program sets the pace. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | inferred | task-IntervalTiming_events.json, value levels: ""feedback": "S7: Feedback"" (source: dataset sidecar timing)<br>The paper does not mention feedback; the events sidecar of the dataset lists a feedback event, taken to come on each trial. What it shows is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "We recruited a total of 100 patients with PD and 49 controls to perform a variety of cognitive and motor tasks"<br>Table 1<br>Methods, Interval-timing task: "43 participants with PD, 31 participants with PDMCI and 18 participants with PDD estimated"<br>participants.tsv of each dataset, column AGE (source: participants tsv)<br>Patients with Parkinson's disease and controls of similar age, sex and education. Table 1 gives mean ages of 66 to 71 years per group; the paper gives no range, and the AGE column of the participants.tsv files runs from 48 to 86, so adults under 60 are included. |

### Settings and material

**Material:** A text instruction (Short interval or Long interval, per the dataset README), then a solid box in the centre of the screen; per the README, distractor vowels at random times.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 160 in 4 blocks of 40 | trials | stated | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals." |
| `target_interval` | 7 (long); 3 (short, per the dataset README) | s | stated | Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress."<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing)<br>The paper gives only the 7-s interval; the 3-s short interval is from the dataset README. Not a setting of the vocabulary; see not_in_vocabulary. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A text instruction is shown in the centre of the screen for 1 s; per the dataset README it reads Short interval or Long interval. | stated | Methods, Interval-timing task: "estimated the duration of an interval after reading instructions were displayed as text at the centre of a video screen."<br>Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7"<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing) |
| 2 | A solid box appears in the centre of the screen, marking the start of the interval, and stays on (at least 14 s on 7-s trials). | stated | Methods, Interval-timing task: "After the instructions were displayed for 1 s, the start of the interval was indicated by the appearance of an image of a solid box in the centre of the computer screen (figure 1C), which was displayed for at least 14 s for intervals of 7" |
| 3 | The participant presses the space bar when they judge the target interval to have elapsed; per the dataset README they are told not to count, and vowels appear now and then to discourage it. | stated | Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>README.md, lines 12-13: "Participants were directed not to count, and a distractor vowel appeared at random intervals in the screen center." (source: dataset readme timing) |
| 4 | Four blocks of 40 trials, short and long intervals mixed at random. | stated | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target interval: short (3 s per the dataset README), long (7 s) | stated | Methods, Interval-timing task: "All participants performed four blocks of 40 trials of randomly intermixed short and long intervals."<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing) |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time (the time of the press after the box appears) on 7-s trials | stated | Results: "First, we examined RTs during the Simon, oddball and interval-­timing tasks (figure 1 and table 2)."<br>Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress."<br>Methods, Statistical analyses: "analyses only had group-­level analyses."<br>Figure 1 and Table 2 report response times for the 7-s interval only. |
| ERP at Cz (first negative wave, 0.15-0.35 s) | stated | Methods, EEG recordings: "We calculated the average ERP for each trial type and each group (PD and control)."<br>The time window is in a sentence broken by a page break, in the Methods, EEG recordings. |
| Cue-evoked delta (1-4 Hz) and theta (4-7 Hz) power at Cz | stated | Methods, EEG recordings: "Our primary interest was in mid-­frontal delta/theta rhythms; consequently, we used time–frequency analyses." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor timing](../processes/motor_preparation_timing_and_execution.md#hed-motor-timing) | coder | Introduction: "Cognitive dysfunction in PD can impair executive processes such as conflict resolution, attention and timing."<br>Methods, Interval-timing task: "Participants were instructed to press the keyboard space-b­ar at the start of when they judged the target interval to have elapsed (figure 1C)."<br>The paper names timing among the functions tested; producing a press at a learned interval is timing of a motor response. |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | coder | The target interval is kept in mind across trials. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Attention to elapsed time is kept up for several seconds on each trial. |

### Participants and recording

**Participants:** n = 133. 41 controls, 43 patients with PD (cognitively normal), 31 with PD and mild cognitive impairment and 18 with PD dementia completed the task (of 49 controls and 100 patients recruited).

**Recorded:** EEG (64 channels, BrainVision; analyses at Cz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule cue | `parameter_cue` | A cue before the target says which value of the one instructed response to produce - which interval to time, which force level to reach - without changing the rule. Example outside this paper: a cue for the force level in a grip task. | Methods, Interval-timing task: "estimated the duration of an interval after reading instructions were displayed as text at the centre of a video screen."<br>README.md, lines 5-8: "This task presented black instructional text on the center of a white screen that read "Short interval" on 3-second interval trials and "Long interval" on 7-second interval trials. The researchers never communicated the actual interval durations to the patient." (source: dataset readme timing) |
| setting target_interval | `target_duration` | The duration the participant is to produce, reproduce or judge: the 3-s and 7-s intervals of a peak interval task, the standard of a temporal bisection task. No setting of the vocabulary gives a duration that is the content of the response. | Fig. 1 caption: "participants must estimate an interval of 7 s with a keypress." |

### Game model limits

Producing an interval is coded respond_to_rule with rule_asks estimate (MODEL.md:18, provisional; Kay, 2026-12-21); the proposed game type produce_an_interval and rule_asks value produce_interval are withdrawn. The text cue that says which interval to time is given as rule_cue, fit nearest (proposed parameter_cue), and the target interval itself has no setting (proposed target_duration).

### Notes

The paper states only the 7-s interval and that short and long intervals were intermixed; the 3-s short interval, the cue texts Short interval and Long interval, the instruction not to count, the distractor vowels, and that durations were never told are from the dataset README (on004579 README.md:5-13), and a feedback event from the events sidecar (task-IntervalTiming_events.json, level feedback). What the feedback showed is not stated. The paper says the box stayed on for at least 14 s on 7-s trials; the README (README.md:10-11) says 14 s for 7-s and 6 s for 3-s intervals. The dataset README (README.md:3) says 139 subjects, 94 with PD and 45 controls; the paper reports 41 controls and 92 patients completing the task. Practice and payment are not stated. Timing: stimulus duration 1 s (instruction text); stimulus duration at least 14 for 7-s intervals (6 for 3-s intervals per the dataset README) s (box).

## Eyes-open rest (dataset label Rest)

The participant sits in a quiet room with eyes open for two minutes while EEG is recorded.

**In the study:** A resting-state recording in the dataset on004584 of the same study; the paper does not mention it.

**In the dataset:** [on004584](https://nemar.org/dataexplorer/detail?dataset_id=on004584) `Rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes open, two minutes.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | README.md, lines 4-6: "Resting-state EEG was collected from patients sitting in a quiet room with their eyes open for two minutes." (source: dataset readme rest)<br>Sitting at rest with eyes open, nothing presented and nothing to respond to, is Hold a state. The source is the dataset README only. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing to win or lose; the participant is presumably asked to rest. |
| Phases | none | none | assumed | No phases are described; the dataset README describes one two-minute eyes-open recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | README.md, lines 4-6: "Resting-state EEG was collected from patients sitting in a quiet room with their eyes open for two minutes." (source: dataset readme rest)<br>One unbroken two-minute recording. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | README.md, lines 3-4: "This experiment includes 149 subjects: 100 individuals with Parkinsons disease, and 49 controls." (source: dataset readme rest)<br>participants.tsv of each dataset, column AGE (source: participants tsv)<br>Patients with Parkinson's disease and controls; ages in participants.tsv run from 48 to 86. |

### Settings and material

**Material:** None; a quiet room.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | README.md, lines 4-6: "Resting-state EEG was collected from patients sitting in a quiet room with their eyes open for two minutes." (source: dataset readme rest) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a quiet room with eyes open for two minutes while EEG is recorded. | stated | README.md, lines 4-6: "Resting-state EEG was collected from patients sitting in a quiet room with their eyes open for two minutes." (source: dataset readme rest) |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (no analysis in this paper) | inferred | README.md, lines 4-6: "Resting-state EEG was collected from patients sitting in a quiet room with their eyes open for two minutes." (source: dataset readme rest)<br>The paper analyses only the three tasks. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 149. 100 patients with PD and 49 controls, per the dataset README; the paper does not say how many were recorded at rest.

**Recorded:** EEG (64 channels, BrainVision)

### Notes

This task is known only from the dataset README of on004584 (README.md:4-6); the paper does not mention a rest recording, so the instruction, fixation, where it fell in the session and whether it was in the same session are not known. The motivator is assumed.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Simon task (dataset label Simon): 4 answers are still `assumed`
- Simon task (dataset label Simon): 1 differences from the base form of hedtsk_simon
- Simon task (dataset label Simon):   facet trial_structure: ['interleaved_trials'], catalog ['fixed_time_trials']
- Cross-modal oddball distractor task (dataset label Oddball): 2 answers are still `assumed`
- Cross-modal oddball distractor task (dataset label Oddball): 1 answers use the nearest value
- Cross-modal oddball distractor task (dataset label Oddball): 5 differences from the base form of hedtsk_oddball
- Cross-modal oddball distractor task (dataset label Oddball):   rule cue: 'alerting_cue', catalog 'none'
- Cross-modal oddball distractor task (dataset label Oddball):   rule response_demand: 'always_respond', catalog 'withhold_on_some'
- Cross-modal oddball distractor task (dataset label Oddball):   rule rule_asks: 'classify', catalog 'detect'
- Cross-modal oddball distractor task (dataset label Oddball):   rule target_stimulus_rate: 'frequent', catalog 'rare'
- Cross-modal oddball distractor task (dataset label Oddball):   facet trial_structure: ['interleaved_trials'], catalog ['fixed_time_trials']
- Peak interval-timing task (dataset label IntervalTiming): not_in_vocabulary name 'target_interval' is not a name the vocabulary has for the part setting
- Peak interval-timing task (dataset label IntervalTiming): 2 answers are still `assumed`
- Peak interval-timing task (dataset label IntervalTiming): 1 answers use the nearest value
- Eyes-open rest (dataset label Rest): 2 answers are still `assumed`
- Eyes-open rest (dataset label Rest): 2 answers are `stated` only by a dataset file, not by the paper
- Eyes-open rest (dataset label Rest): 0 differences from the base form of hedtsk_rest
