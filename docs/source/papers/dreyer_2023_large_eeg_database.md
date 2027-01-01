# Dreyer et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Dreyer, P., Roc, A., Pillette, L., Rimbert, S., &amp; Lotte, F. (2023). A large EEG database with users’ profile information for motor imagery brain-computer interface research. Scientific Data, 10, 580.

**Paper:** DOI [10.1038/s41597-023-02445-z](https://doi.org/10.1038/s41597-023-02445-z); [full text read](https://doi.org/10.1038/s41597-023-02445-z)

**Datasets:** NEMAR [nm000250](https://nemar.org/dataexplorer/detail?dataset_id=nm000250); Zenodo [10.5281/zenodo.8089820](https://doi.org/10.5281/zenodo.8089820)

**Model file:** `data/paper_models/dreyer_2023_large_eeg_database.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000250 (a MOABB conversion of the Zenodo deposit).
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset nm000250.

**Tasks modeled:** Eyes-open and eyes-closed resting baselines, Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery)

## Session structure

**at home, before the lab session.** A couple of days before the session, two questionnaires on a computer at home: the 16PF5 personality questionnaire and the Index of Learning Styles.

**Order of the parts:** not stated. Methods, Protocol: "A couple of days before the BCI session, participants were asked to complete at home two of the six questionnaires collected in the experiment" The paper does not say in which order the two questionnaires were done.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | 16PF5 personality questionnaire (185 items, 35-50 min) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Online. |
| 2 | Index of Learning Styles (44 two-choice items) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Online. |

**BCI session.** One session of about 2 hours, in a dimly lit room in front of a computer screen.

**Order of the parts:** fixed. Methods, Protocol: "Each participant attended one single session that lasted around 2 hours." Methods, Protocol: "followed by 3 questionnaires (see questionnaires section) (around 20 min): a mental rotation test on paper24, then a demographic information questionnaire on the computer" Methods, Protocol: "This was followed by the installation of the EEG cap (around 20 min)." Methods, Protocol: "The experimenter showed the participant the different signals appearing on the screen" Data Records, OV-Scenarios: "Using this scenario, the experimenters checked the quality of the EEG signal and asked the participants to close their eyes to observe activity in the alpha band." Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)." Methods, Protocol: "The demonstration was followed by the MI-BCI session itself, which lasted around 60 min, including breaks between the runs." Methods, Protocol: "At the end of the session, participants filled-in the post-experiment NeXT questionnaire25 (around 5 min). Then, the cap was removed and participants were debriefed (around 8 min)." The paper describes the steps of the session in one order for all participants.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Informed consent | not modeled here | - |
| 2 | Mental rotation test of Vandenberg and Kuse, on paper | not modeled here; catalog task [Mental Rotation Task](../tasks/hedtsk_mental_rotation.md) | Two parts of at most 180 s each; the three questionnaires take about 20 min together. |
| 3 | Demographic questionnaire, on the computer | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 4 | Pre-experiment NeXT questionnaire on state, stimulants and sleep, on the computer | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 5 | Fitting of the EEG cap | not modeled here | About 20 min. |
| 6 | Signal check: the experimenter shows the signals on screen; the participant closes the eyes, clenches the teeth and blinks to see their effect | not modeled here | From the description of the monitoring scenario. |
| 7 | Eyes-open and eyes-closed rest | modeled below: **Eyes-open and eyes-closed resting baselines** | 3 min each, eyes open first. |
| 8 | Instructions and a demonstration BCI run | not modeled here | - |
| 9 | Six motor imagery runs: two calibration runs, then four feedback runs | modeled below: **Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery)** | About 60 min with breaks. |
| 10 | Post-experiment NeXT questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | About 5 min. |
| 11 | Cap removal and debriefing | not modeled here | About 8 min. |

## Eyes-open and eyes-closed resting baselines

The participant sits in front of the screen, relaxes and keeps still for 3 min with the eyes open, then for 3 min with the eyes closed.

**In the study:** Two baseline recordings made after the cap was fitted and before the BCI instructions, in the same single session.

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Two 3-min rest blocks, eyes open with a fixation cross and then eyes closed, as the catalog's base form with its eye-state manipulation. The instruction is to relax, not to hold gaze, so it is not the Fixate Task. The differences the checker finds come only from naming the screen and from the two eye states being run as separate blocks.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)."<br>Methods, Protocol: "During this task participants were instructed to relax and not to move."<br>The participant is told to relax and not to move while the recording runs; nothing calls for a response. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)."<br>Each eye state is one unbroken stretch of rest, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Nothing is won or lost; the participant rests as instructed. |
| Phases | none | none | inferred | Two rest blocks; no learning, calibration or test phase. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, EEG data acquisition: "Participants sat comfortably in a chair in front of a computer screen"<br>Data Records, OV-Scenarios: "displays a fixation cross for a given duration (3 min in our experiment)"<br>The baseline scenario shows a fixation cross on the computer screen. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | open (not compared) | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)."<br>Each eye state is one unbroken 3-min block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "60 participants (Dataset A; 29 women; age 19–59, M = 29, SD = 9.32)"<br>Methods, Participants: "Recruitment was limited to volunteer participants aged 18–60 years old, with no history of neurological or psychiatric disorders, normal vision (or corrected) and naive MI-BCI user"<br>Healthy volunteers aged 19 to 59. |

### Settings and material

**Material:** A fixation cross on the screen during the baselines (the paper does not say whether it stays on during the eyes-closed block).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 (eyes open), 3 (eyes closed) | min | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)."<br>Data Records, OV-Scenarios: "displays a fixation cross for a given duration (3 min in our experiment)" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The experimenter reads the written instruction to relax and not move. | stated | Methods, Protocol: "During this task participants were instructed to relax and not to move."<br>Methods, Protocol: "All the instructions were written down and read orally by the experimenter to the participant so that all the participants started with the same standardized information" |
| 2 | The participant rests for 3 min with the eyes open while a fixation cross is shown on the screen. | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)."<br>Data Records, OV-Scenarios: "displays a fixation cross for a given duration (3 min in our experiment)" |
| 3 | The participant then rests for 3 min with the eyes closed. | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, then closed (fixed order) | stated | Methods, Protocol: "Then, two EEG baselines (resting state) were recorded with successively opened and closed-eyes (3 min for each condition)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG (with EMG and EOG) during each eye state; the paper reports no analysis of it | stated | Data Records, Signals: "eight raw EEG recordings in GDF format (General Data Format for Biomedical Signals)37 with the open and closed eyes (OE/CE) EEG baseline, the first two acquisition runs and the four online training runs." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |

### Participants and recording

**Participants:** n = 87. 87 healthy volunteers who had never used a motor imagery BCI: Dataset A, 60 (29 women, age 19-59, mean 29); Dataset B, 21 (8 women, age 19-37, mean 29); Dataset C, 6 (4 women, age 20-26, mean 22). Eight experimenters ran the sessions.

**Recorded:** EEG (27 channels), EMG (2 channels, both wrists), EOG (3 channels, one eye)

### Game model limits

Hold state has no rule answers, so the model does not say that the eyes are open for one block and closed for the other; that is said in the procedure and the manipulations.

### Notes

The fixation cross comes from the paper's description of the baseline scenario, which displays a fixation cross for the 3 min; the paper does not say whether the cross stays on during the eyes-closed block. The paper does not analyse the baselines. The paper's data record has the two baselines as separate recordings; NEMAR dataset nm000250 has only the label imagery and holds only the six task runs: its file listing has events files with the acquisition labels R1acquisition, R2acquisition, R3online, R4online, R5online and R6online, six per subject (four for sub-59, who left before runs 5 and 6), and no file with an eyes-open, eyes-closed, baseline or rest label; its README gives 6 runs per session (line 16) of 420 s each (lines 96-97). The eyes-open and eyes-closed baselines of the Zenodo deposit were not converted. The resting_state in the README task list (line 54) is a generated field and names no recording. The entry is therefore linked to no dataset label.

## Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery)

On each trial a red arrow points left or right and the participant imagines moving that hand without moving. A blue bar on the side of the cued hand then grows with how sure the decoder is that the cued hand is being imagined, and the participant tries to make it as long as possible; in the first two runs the bar is a replay from another participant.

**In the study:** The BCI part of the single session, common to the two experiments the database gathers (Datasets A, B and C): two calibration runs with sham feedback, then four user-training runs with real online feedback.

**In the dataset:** [nm000250](https://nemar.org/dataexplorer/detail?dataset_id=nm000250) `imagery`

### Relation to the catalog

**Variant "With Neurofeedback" of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** Cued left- or right-hand imagery in fixed 8-s trials with a bar that grows with the decoder output, after two calibration runs: the With Neurofeedback variant (Graz protocol). The differences the checker finds are small additions: a warning sound before the arrow, the bar as a shape, left and right mixed within runs, and a sham bar built from another participant's data in the calibration runs.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-performing-action">Imagine performing action</a> | Imagine performing action | stated | Methods, Protocol: "instructions were provided regarding the course of the session and the mental tasks to perform, i.e., imagine right or left hand movements."<br>Methods, Protocol: "encourage users to perform kinesthetic imagination"<br>Methods, Protocol: "explained the importance of not generating any muscular activity during the MI task"<br>The participant imagines a hand movement on a cue and must not move; nothing outward is produced and the decoder output only drives the bar, which is Imagine performing action. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> (default) | moving | stated | Methods, Protocol: "instructions were provided regarding the course of the session and the mental tasks to perform, i.e., imagine right or left hand movements."<br>Methods, Protocol: "leave them free to choose their mental imagery strategy"<br>The imagined action is a movement of the left or the right hand; the kind of hand movement is left to the participant. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Run procedure: "During each run, participants performed 40 trials (20 per MI-task, presented in a random order) each trial lasting 8 s."<br>Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)."<br>Each cued imagery period is one trial of 8 s, from the green cross to the black screen. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | No payment or reward for performance is mentioned. The instruction to make the bar as long as possible is a goal shown through feedback, not an outcome that is won or lost; the trial-wise accuracy was shown only to the experimenters. |
| Phases | <a href="../tasks/vocabulary.html#phase-calibration">calibration</a>, <a href="../tasks/vocabulary.html#phase-closed-loop-use">closed loop use</a> | calibration, closed loop use | stated | Methods, Protocol: "divided into two steps: (1) data acquisition, to train the system and (2) user-training, with real-time BCI feedback"<br>Methods, Protocol: "The first two runs were used as calibration to provide the system with examples of EEG patterns associated with each of the MI tasks."<br>Fig. 4 caption: "The classifier was trained after Run 2, on the data collected during the two first runs. Then the user training began with real online feedback."<br>Runs 1 and 2 record data on which the frequency band, the spatial filters and the classifier are trained, with a sham bar that does not follow the participant's signal: calibration. Runs 3 to 6 show a bar driven by the classifier as the EEG is recorded: closed_loop_use. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)."<br>Methods, Run procedure: "From t = 4.25 s, the visual feedback was continuously provided (blue bar varying in length)." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | symbols (differs) | inferred | Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)."<br>Methods, Run procedure: "The arrow pointed towards the task to be performed."<br>Methods, Protocol: "The latter was continuously provided, under the form a blue bar varying in length."<br>The red arrow that says which hand to imagine is a symbol. The acoustic signal that announces the arrow is taken as a simple tone; the paper does not describe the sound further. The feedback bar is a simple shape. The green cross that opens each trial is a fixation mark and is not listed. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a> | open (not compared) | inferred | Methods, Protocol: "However, the bar length was random for these two runs of data acquisition (based on previously recorded BCI training data from a different participant)."<br>Methods, Protocol: "the sham feedback was a blue bar of varying length appearing on the side associated with the task that the participant performed"<br>Methods, Protocol: "Participants were instructed to try to find the best strategy so that the system would show the longest possible feedback bar."<br>In the two calibration runs the bar the participant sees is built from another participant's recorded BCI data, not from the participant's own signal, and it appears on the side of the cued hand as if it were their result. The paper does not say whether participants were told that these runs had sham feedback; the value is inferred from the sham being shown as the same blue bar while the participant tries to lengthen it. It holds for runs 1 and 2 only. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a> | computer screen, brain computer interface | stated | Methods, EEG data acquisition: "Participants sat comfortably in a chair in front of a computer screen"<br>Methods, Protocol: "The length of this blue bar varied according to the BCI classifier output during online BCI use, and reflected the BCI confidence in the recognized MI task"<br>Cues and bar are on a computer screen; the participant's EEG, decoded by the classifier, sets the length of the bar. The device that played the acoustic signal is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Methods, Run procedure: "During each run, participants performed 40 trials (20 per MI-task, presented in a random order) each trial lasting 8 s."<br>Methods, Run procedure: "Then the screen turned black again after 8 seconds until the next trial begin, starting randomly between 1.5 to 3.5 seconds later."<br>Every trial lasts 8 s whatever the participant does, and left and right trials are mixed in random order within each run. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | continuous feedback | stated | Methods, Run procedure: "The feedback lasted for 3.75 s and was updated at 16 Hz, using a 1 s sliding window."<br>Methods, Protocol: "Only positive feedback was provided, i.e., the feedback was provided only when the recognized task matched the instructed task."<br>The bar is updated 16 times a second during the 3.75 s feedback period of each trial. It is shown only when the classifier output agrees with the cued hand. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "60 participants (Dataset A; 29 women; age 19–59, M = 29, SD = 9.32)"<br>Methods, Participants: "Recruitment was limited to volunteer participants aged 18–60 years old, with no history of neurological or psychiatric disorders, normal vision (or corrected) and naive MI-BCI user"<br>Healthy volunteers aged 19 to 59 who had never used a motor imagery BCI. |

### Settings and material

**Material:** A green fixation cross, a warning sound, a red arrow pointing left or right, and a blue bar of varying length on the side of the cued hand.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 1/16 (16 Hz), each update from a 1 s sliding window | s | stated | Methods, Run procedure: "The feedback lasted for 3.75 s and was updated at 16 Hz, using a 1 s sliding window." |
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 | hands (left, right) | stated | Methods, Protocol: "instructions were provided regarding the course of the session and the mental tasks to perform, i.e., imagine right or left hand movements." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 per run (20 per hand); 6 runs, 240 in all (80 calibration, 160 feedback) | trials | stated | Methods, Run procedure: "During each run, participants performed 40 trials (20 per MI-task, presented in a random order) each trial lasting 8 s."<br>Methods, Protocol: "Participants had to complete six runs (7-minutes each) during which they had to learn to perform the two MI-BCI tasks (imagine right or left hand movements)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 7 | min per run | stated | Methods, Protocol: "Participants had to complete six runs (7-minutes each) during which they had to learn to perform the two MI-BCI tasks (imagine right or left hand movements)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 60 min for the six runs with breaks; about 2 h for the whole session | min; h | stated | Methods, Protocol: "The demonstration was followed by the MI-BCI session itself, which lasted around 60 min, including breaks between the runs."<br>Methods, Protocol: "Each participant attended one single session that lasted around 2 hours." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the runs, the experimenter reads the instructions: imagine moving the right or the left hand as the arrow says, by the feel of the movement and with any strategy the participant likes, without any muscle activity, and try to make the feedback bar as long as possible. A demonstration run shows the cues and the bar. | stated | Methods, Protocol: "instructions were provided regarding the course of the session and the mental tasks to perform, i.e., imagine right or left hand movements."<br>Methods, Protocol: "encourage users to perform kinesthetic imagination"<br>Methods, Protocol: "leave them free to choose their mental imagery strategy"<br>Methods, Protocol: "explained the importance of not generating any muscular activity during the MI task"<br>Methods, Protocol: "Participants were instructed to try to find the best strategy so that the system would show the longest possible feedback bar."<br>Methods, Protocol: "Participants had a demonstration of a BCI run to familiarize themselves with the interface" |
| 2 | A green cross appears on the screen. | stated | Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)." |
| 3 | Two seconds later a sound announces the cue. | stated | Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)." |
| 4 | One second after the sound a red arrow points left or right for 1.25 s; the participant imagines moving that hand. | stated | Methods, Run procedure: "First a green cross appeared (t = 0 s) on the screen, then an acoustic signal (t = 2 s) announced the appearance of a red arrow (t = 3 s)."<br>Methods, Run procedure: "The arrow pointed towards the task to be performed."<br>Methods, Run procedure: "and remained displayed for 1.25 s" |
| 5 | From 4.25 s to 8 s a blue bar on the side of the cued hand changes in length with the decoder's confidence that the cued hand is being imagined, updated 16 times a second; it is shown only when the decoder agrees with the cue. In runs 1 and 2 the bar length comes from another participant's recorded data. | stated | Methods, Run procedure: "From t = 4.25 s, the visual feedback was continuously provided (blue bar varying in length)."<br>Methods, Run procedure: "The feedback lasted for 3.75 s and was updated at 16 Hz, using a 1 s sliding window."<br>Methods, Protocol: "Only positive feedback was provided, i.e., the feedback was provided only when the recognized task matched the instructed task."<br>Methods, Protocol: "However, the bar length was random for these two runs of data acquisition (based on previously recorded BCI training data from a different participant)." |
| 6 | The screen goes black for 1.5 to 3.5 s before the next trial. | stated | Methods, Run procedure: "Then the screen turned black again after 8 seconds until the next trial begin, starting randomly between 1.5 to 3.5 seconds later." |
| 7 | Each run has 40 trials, 20 per hand in random order, and lasts 7 min. After runs 1 and 2 the frequency band, spatial filters and classifier are trained on their data; runs 3 to 6 show the real decoder output. There are breaks between runs. | stated | Methods, Run procedure: "During each run, participants performed 40 trials (20 per MI-task, presented in a random order) each trial lasting 8 s."<br>Methods, Protocol: "Participants had to complete six runs (7-minutes each) during which they had to learn to perform the two MI-BCI tasks (imagine right or left hand movements)."<br>Fig. 4 caption: "The classifier was trained after Run 2, on the data collected during the two first runs. Then the user training began with real online feedback."<br>Methods, Protocol: "The demonstration was followed by the MI-BCI session itself, which lasted around 60 min, including breaks between the runs." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand to imagine: left, right (20 trials each per run, random order) | stated | Methods, Run procedure: "During each run, participants performed 40 trials (20 per MI-task, presented in a random order) each trial lasting 8 s."<br>Methods, Run procedure: "The arrow pointed towards the task to be performed." |
| Feedback: sham bar from another participant's data (runs 1-2), real decoder output (runs 3-6) | stated | Methods, Protocol: "Therefore, equivalent sham feedback was provided for the two calibration runs to limit bias and EEG changes due to differences in visual processing between runs."<br>Methods, Protocol: "However, the bar length was random for these two runs of data acquisition (based on previously recorded BCI training data from a different participant)."<br>Fig. 4 caption: "The classifier was trained after Run 2, on the data collected during the two first runs. Then the user training began with real online feedback." |
| Experimenter gender and participant gender, between participants (Dataset A only): 3 women and 3 men experimenters, each with 5 women and 5 men participants | stated | Methods, Participants: "In Dataset A, the design of the research question implied a particular balance in the gender of the participants and experimenters."<br>Methods, Participants: "As a results, 3 women and 3 men experimenters each ran the experiment with 5 women and 5 men participants." |
| Frequency band selection for the decoder, between participants: the Blankertz heuristic (Dataset A) or the Benaroch variant, constrained to a band wider than 3.5 Hz with a mean below 16 Hz (Datasets B and C) | stated | Methods, BCI performance metrics and signal processing: "a variant of it proposed by Benaroch et al. (Algorithm 2 in that paper)11 for Dataset B and C."<br>Methods, BCI performance metrics and signal processing: "For the variant algorithm, we added constraints11 to the algorithm by imposing a Most Discriminant Frequency Band (MDFB) width greater than 3.5 Hz and a MDFB mean below 16 Hz"<br>The paper gives the split by dataset. Participants C83 and C85 of Dataset C ran the Dataset A study (Pillette et al.) and were recorded with the Dataset A software, so they may have had the Blankertz heuristic, but the paper assigns the variant to all of Dataset C; the per-participant .cfg files of the Zenodo deposit would settle it. |

| Measurement | Basis | Evidence |
|---|---|---|
| Online trial-wise accuracy (TAcc) per feedback run: share of trials whose summed LDA output over the feedback period has the sign of the cued hand | stated | Methods, Performances: "The metric used for quantifying BCI performances is the online Trial-wise Accuracy (TAcc)"<br>Methods, Performances: "Only experimenters were seeing online this metric." |
| EEG event-related spectral perturbation (ERD/ERS) in 8-30 Hz for left and right hand imagery, in the calibration and training phases | stated | Technical Validation, ERSP analysis: "We thus computed topographic event-related spectral perturbation (ERSP)"<br>Technical Validation, ERSP analysis: "we computed the average topographic maps and ERSP analysis for each class (left hand and right hand MI) over the remaining 80 subjects." |
| EMG of both wrists and EOG of one eye, recorded with the EEG | stated | Methods, EEG data acquisition: "The electromyographic (EMG) signals of both hands were recorded using two active electrodes located 2.5 cm below the skinfold on each wrist."<br>Methods, EEG data acquisition: "The electrooculography (EOG) signals of one eye was recorded using three active electrodes." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | catalog |  |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | coder | Methods, Protocol: "Participants were instructed to try to find the best strategy so that the system would show the longest possible feedback bar."<br>Methods, Protocol: "leave them free to choose their mental imagery strategy"<br>Participants are free to choose and are told to search for the imagery strategy that lengthens the bar, so choosing and adjusting a strategy is part of the task. |

### Participants and recording

**Participants:** n = 87. 87 healthy volunteers who had never used a motor imagery BCI: Dataset A, 60 (29 women, age 19-59, mean 29); Dataset B, 21 (8 women, age 19-37, mean 29); Dataset C, 6 (4 women, age 20-26, mean 22). Eight experimenters ran the sessions.

**Recorded:** EEG (27 channels), EMG (2 channels, both wrists), EOG (3 channels, one eye)

### Game model limits

Imagine performing action has a single rule, so the model does not say that the cued hand changes at random from trial to trial, that the bar appears only when the decoder agrees with the cue, or that the first two runs show a replay built from another participant's data; these are said only in the procedure, the phases and the deception facet.

### Notes

Not stated in the paper: what the acoustic signal sounds like and how it is played, whether participants were told that the calibration runs showed sham feedback (the deception value rests on this being withheld), how long the breaks between runs were, and any payment. Instructions are said to be in an instructions file of the Zenodo deposit, which was not read. Participant A59 did only runs 1-4. The trial-wise accuracy was seen online only by the experimenters. Dataset files that differ from the paper: the README (line 44) gives every participant as right-handed and participants.tsv (lines 2-88) gives every participant age 29.0 and hand R, where the paper gives age ranges of 19-59 and records self-reported laterality with codes for right, left and ambidextrous without saying all were right-handed; the README (line 17) lists session IDs calibration and online_training, where the paper describes one session; the README (line 36) lists a gsr auxiliary channel, which the paper does not mention; the README (line 104) gives a 5-35 Hz bandpass filter, where the paper filters each participant's EEG in a participant-specific band selected within 5-35 Hz. Timing: stimulus duration 1.25 s (red arrow cue); stimulus duration 3.75 s (feedback bar period, t = 4.25 to 8 s); onset to onset 1 s (acoustic signal to arrow); 1.25 (arrow to feedback bar); between trials 4.5-6.5 s (a black screen of 1.5-3.5, random, then a green cross for 2 and an acoustic signal 1 before the arrow).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Eyes-open and eyes-closed resting baselines: 0 differences from the base form of hedtsk_rest
- Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery): 3 differences from hedvar_motor_imagery__with_neurofeedback
- Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery):   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery):   facet stimulus_type: ['shapes', 'symbols', 'tones'], catalog ['symbols']
- Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
