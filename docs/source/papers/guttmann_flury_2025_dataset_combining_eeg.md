# Guttmann-Flury et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Guttmann-Flury, E., Sheng, X., &amp; Zhu, X. (2025). Dataset combining EEG, eye-tracking, and high-speed video for ocular activity analysis across BCI paradigms. Scientific Data, 12, 587.

**Paper:** DOI [10.1038/s41597-025-04861-9](https://doi.org/10.1038/s41597-025-04861-9); [full text read](https://doi.org/10.1038/s41597-025-04861-9)

**Datasets:** NEMAR [nm000227](https://nemar.org/dataexplorer/detail?dataset_id=nm000227); NEMAR [nm000136](https://nemar.org/dataexplorer/detail?dataset_id=nm000136); NEMAR [nm000235](https://nemar.org/dataexplorer/detail?dataset_id=nm000235); Synapse [syn64005218](https://doi.org/10.7303/syn64005218)

**Model file:** `data/paper_models/guttmann_flury_2025_dataset_combining_eeg.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **readme me** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000227 (Eye-BCI Motor Execution, a MOABB conversion).
- **readme mi** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000235 (Eye-BCI multimodal MI/ME, a MOABB conversion).
- **readme p300** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000136 (GuttmannFlury2025-P300, a MOABB conversion).
- **participants me** (dataset file; full text, 2026-12-09): participants.tsv of NEMAR dataset nm000227 (the same rows as in nm000235).
- **participants p300** (dataset file; full text, 2026-12-09): participants.tsv of NEMAR dataset nm000136.

**Tasks modeled:** Motor imagery of hand grasping (MI), Motor execution of hand grasping (ME), Steady-state visual evoked potentials (SSVEP), P300 speller with four-letter and five-letter words (P3004L, P3005L)

## Session structure

**recording session.** Each of 63 sessions (one to three per participant) holds all five tasks, about 45 min of recording in all, in a random order drawn at the start of the session. A brief questionnaire on the participant's condition opens the session (in the first session also demographic and physiological questions; photographs for facial landmarks were also taken, when is not stated); scheduled breaks between tasks, during which the participant may move freely, include reports of alertness, errors and distractions.

**Order of the parts:** mixed. Methods, Multimodal Acquisition: "A session commenced by randomly determining the sequence of paradigms." Methods, Multimodal Acquisition: "Participants responded to a brief questionnaire aimed at gauging their overall condition, including factors like sleepiness, coffee consumption, and hunger." Methods, Paradigms: "Sessions were on average 45 minutes long, excluding breaks and questionnaires, and included all five tasks randomly ordered." Methods, Participants: "During the initial session, participants completed a questionnaire covering demographic, physiological, and psychophysiological state assessments" Methods, Multimodal Acquisition: "During these intermissions, participants provided feedback on their alertness level, potential errors, and any external distractions encountered." Methods, Multimodal acquisition: "Participants are afforded breaks between paradigms to relax and may move freely during these intervals." The order of the five tasks is drawn at random for each session, while the questionnaire is placed first; that the questionnaire precedes the tasks is inferred from the order in which the paper describes the session.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | questionnaire on sleepiness, coffee, hunger and other state factors (demographics in the first session) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Opens the session. |
| 2 | motor imagery | modeled below: **Motor imagery of hand grasping (MI)** | 40 trials, at most 14 min; random place in the session. |
| 3 | motor execution | modeled below: **Motor execution of hand grasping (ME)** | 40 trials, at most 14 min; random place in the session. |
| 4 | SSVEP | modeled below: **Steady-state visual evoked potentials (SSVEP)** | 40 trials, at most 14 min; random place in the session. |
| 5 | P300 speller, four-letter words (P3004L) | modeled below: **P300 speller with four-letter and five-letter words (P3004L, P3005L)** | 40 letters; random place in the session. |
| 6 | P300 speller, five-letter words (P3005L) | modeled below: **P300 speller with four-letter and five-letter words (P3004L, P3005L)** | 50 letters; random place in the session; the two P300 parts take 24 min together. |
| 7 | breaks between tasks with reports of alertness, errors and distractions | not modeled here | Between tasks; not recorded. |

## Motor imagery of hand grasping (MI)

A red rectangle appears to the left or the right of a fixation cross for 4 s, and the participant imagines grasping with all fingers of the hand on that side three times, at about one grasp per second, without moving.

**In the study:** One of five tasks run in random order in each of 63 recording sessions; the executed version (ME) uses the same screens and cues.

**In the dataset:** [nm000235](https://nemar.org/dataexplorer/detail?dataset_id=nm000235) `imagery`

### Relation to the catalog

**Base form of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** Cued left- or right-hand grasp imagery in fixed-time trials with no feedback, the base form. The differences the checker finds are in the facets only: the cue here is a red rectangle beside the cross rather than an arrow (shapes, not symbols), the screen is named, and left and right trials are mixed in the run.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-performing-action">Imagine performing action</a> | Imagine performing action | stated | Methods, Paradigm #1: Motor Imagery: "Participants are directed to engage in kinesthetic motor imagery by imagining grasping with either their left or right hand, involving all fingers."<br>Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>On a cue the participant imagines a movement without making it, and the measure is the recording made meanwhile (ERD/ERS and classification of left against right). Nothing is produced and nothing is reported, which is Imagine performing action. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> (default) | moving | stated | Methods, Paradigm #1: Motor Imagery: "Participants are directed to engage in kinesthetic motor imagery by imagining grasping with either their left or right hand, involving all fingers."<br>The imagined action is a grasp with the whole hand. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Paradigm #1: Motor Imagery: "Each trial begins with a white fixation cross displayed at the screen’s center for 2 seconds."<br>Methods, Paradigm #1: Motor Imagery: "Following the task, the trial concludes with the disappearance of the fixation cross and red rectangle cue, transitioning into a random relaxation period lasting 1-1.5 seconds."<br>Each cue is one trial, from its fixation cross to the rest period that follows it. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no payment, reward or score in any task; nothing is won or lost. |
| Phases | none | none | inferred | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Each task is one run of fixed trials; there is no calibration or closed-loop phase, as the decoding is done afterwards. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>The fixation cross and the cue are shown on the monitor. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | symbols (differs) | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>The cue that says which hand to use is a red rectangle beside the fixation cross, a simple shape. The fixation cross is left out. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>The cues are on a 23-inch monitor. No response is collected; the eye tracker built into the monitor records gaze for the study of eye movements, not as part of the task, so it is not listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Trial durations are fixed by the program. The side of the cue is random from trial to trial, so left and right trials are mixed within the run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "enrolled 31 healthy volunteers (11 women, 20 men; mean age 29"<br>Table 1<br>Table 1 lists ages from 20 to 57, so both young adults and adults were tested; all were healthy volunteers. |

### Settings and material

**Material:** A white fixation cross at the center of the screen and a red rectangle shown on its left or its right to say which hand to imagine grasping with.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-movement-rate">movement rate</a> | about 1 | Hz (three grasps per trial, at the participant's own pace) | stated | Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz." |
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 | hands (left, right) | stated | Methods, Paradigm #1: Motor Imagery: "Participants are directed to engage in kinesthetic motor imagery by imagining grasping with either their left or right hand, involving all fingers." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 per session (20 left, 20 right) | trials | stated | Methods, Paradigm #1: Motor Imagery: "The 40 trials are evenly split between 20 Left Motor Imagery (MI) and 20 Right MI tasks."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | at most 14 | min | stated | Methods, Paradigms: "Each task was limited to 14 minutes to manage the high-speed camera storage and reduce user fatigue." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 min of tasks per session, excluding breaks and questionnaires; 1 to 3 sessions per participant | min; sessions | stated | Methods, Paradigms: "Sessions were on average 45 minutes long, excluding breaks and questionnaires, and included all five tasks randomly ordered."<br>Methods, Participants: "A total of 63 sessions were recorded, with 14 participants completing one, 2 attending two, and 15 completing three." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about 80 cm from the monitor with the head on a chin rest. A welcome message and then the instructions of the task are shown. | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>Methods, Multimodal acquisition: "To minimize head movements, participants are instructed to maintain their head on a chin rest while engaging in a BCI task."<br>Methods, Paradigms: "A greeting message appeared on screen, during which a 300 trigger code was sent along with a Welcome cue."<br>Methods, Paradigms: "Then instructions specific to the task were displayed" |
| 2 | A white fixation cross is shown at the center of the screen for 2 s. | stated | Methods, Paradigm #1: Motor Imagery: "Each trial begins with a white fixation cross displayed at the screen’s center for 2 seconds." |
| 3 | A red rectangle appears at random on the left or the right of the cross for 4 s; the participant imagines making a grasp with all fingers of the hand on that side three times, at their own rhythm of about one per second, without moving (kinesthetic imagery). | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>Methods, Paradigm #1: Motor Imagery: "Participants are directed to engage in kinesthetic motor imagery by imagining grasping with either their left or right hand, involving all fingers." |
| 4 | The cross and the rectangle disappear and a relaxation period of 1-1.5 s, random in length, follows before the next trial. | stated | Methods, Paradigm #1: Motor Imagery: "Following the task, the trial concludes with the disappearance of the fixation cross and red rectangle cue, transitioning into a random relaxation period lasting 1-1.5 seconds."<br>Methods, Paradigm #1: Motor Imagery: "This intertrial interval allows for relaxation while preventing subject adaptation." |
| 5 | After 40 trials a thank-you message ends the task. | stated | Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials."<br>Methods, Paradigms: "Then instructions specific to the task were displayed, until a thank-you message app at the end, during which a 300 trigger code was sent along with a Goodbye cue." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand: left, right (20 trials each, in random order) | stated | Methods, Paradigm #1: Motor Imagery: "The 40 trials are evenly split between 20 Left Motor Imagery (MI) and 20 Right MI tasks."<br>Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERD/ERS by frequency band over motor-cortex electrodes, left against right hand, and beta-band SNR topographies with source localization | stated | Technical Validation, SNR plots and data quality validation: "basic analyses of Event-Related Desynchronization/ Synchronization (ERD/ERS) for Motor Execution (ME) and Motor Imagery (MI) tasks are presented."<br>Fig. 9 caption: "average ERDS with their corresponding confidence intervals on motor cortex-related electrodes, and (C) mean ERDS as a function of frequency band"<br>Fig. 8 caption: "Segmented SNR topographies in the beta band (12.5-30 Hz) for both Left and Right MI" |
| Accuracy of classifying left against right imagery from the EEG, after three blink-correction methods | stated | Technical Validation, Accuracy: "For the two-class Motor Imagery (MI) paradigm, the ABCD method achieves a classification accuracy of 94%, as presented in Table 4" |
| Pupil size of each eye, left-hand against right-hand trials | stated | Technical Validation, SNR plots and data quality validation: "specifically focusing on the pupil sizes of PupilLeft and PupilRight for target and non-target letters in the P300 speller paradigm and left versus right hand during ME and MI tasks." |
| Blinks: peak potential on FP1, blink frequency, share of trials with a blink and blink width, from EEG, EOG, eyelid EMG and high-speed video | stated | Table 3: "Blink potential distribution parameters per subject."<br>Technical Validation, Blinks: "Blinks are also detected from EEG signals, using several criteria from amplitude to propagation"<br>The blink measures are given per subject over all tasks, not per task. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | catalog |  |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |

### Participants and recording

**Participants:** n = 31. 31 healthy volunteers (11 women, 20 men; mean age 29 +/- 7, range 20 to 57 in Table 1), left- and right-handed; 14 did one session, 2 did two and 15 did three, 63 sessions in all. Handedness and familiarity with BCI did not affect eligibility.

**Recorded:** EEG (62 electrodes of a 65-channel Quik-cap, SynAmps2, 1000 Hz), Vertical EOG (bipolar, above and below the left eye), EMG of two eyelid muscles of the right eye, Eye tracking (Tobii TX300, 300 Hz: gaze, pupil size), High-speed video of the left eye (Phantom Miro M310, 150 fps)

### Notes

Not stated in the paper: the wording of the instructions, any practice, payment, and whether participants were told to avoid moving their eyes other than to the task. Whether muscle activity was checked during imagery is not said; no EMG of the hands was recorded. The NEMAR datasets are MOABB conversions. All three READMEs (nm000227, nm000235 README.md line 13; nm000136 README.md line 14) give 3 sessions per subject, where the paper has 14 participants with one session, 2 with two and 15 with three. They give the age as mean 28.3, min 20, max 57 (nm000227, nm000235 README.md line 36; nm000136 README.md line 37), where the paper text gives mean 29 +/- 7 (the range 20-57 agrees with Table 1), and participants.tsv (lines 2-32 of each dataset) lists 28.3 as the age of every participant, where Table 1 gives each age. They give eeg=64 channels (nm000227, nm000235 README.md line 22; nm000136 README.md line 23), where the paper has 62 EEG electrodes and the README's own channel list names 62. nm000235 README.md line 3 calls the dataset MI/ME, but line 84 says its 2520 trials are 'MI only'. README.md lines 78-79 give a cue duration of 2.0 s and an imagery duration of 4.0 s, where the paper has a 2-s fixation cross before the 4-s cue during which the imagery is done. Timing: stimulus duration 4 s (red rectangle cue; the grasps are imagined while it is shown); between trials 3-3.5 s (a random 1-1.5 s relaxation period, then the 2-s fixation cross that opens the next trial).

## Motor execution of hand grasping (ME)

A red rectangle appears to the left or the right of a fixation cross for 4 s, and the participant grasps with all fingers of the hand on that side three times, at about one grasp per second.

**In the study:** One of five tasks run in random order in each of 63 recording sessions; the same screens, cues and timing as the motor imagery task, with the grasps really made.

**In the dataset:** [nm000227](https://nemar.org/dataexplorer/detail?dataset_id=nm000227) `imagery`

### Relation to the catalog

**New variant of [Rhythmic Movement Task](../tasks/hedtsk_rhythmic_movement.md).** The catalog has no task of cued, executed hand movements for decoding; Finger Tapping is the nearest Make movement task. Here the whole hand grasps three times in a 4-s window, the hand is chosen by a visual cue on each trial, and the measure is ERD/ERS, not tapping rate or timing. The task is the executed twin of the Motor Imagery base form (hedtsk_motor_imagery), which lists 'the same movement really made' as a comparison condition.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-make-movement">Make movement</a> | Make movement | stated | Methods, Paradigm #2: Motor Execution: "The sole distinction lies in participants physically executing the hand grasping movements during ME tasks."<br>Technical Validation, SNR plots and data quality validation: "basic analyses of Event-Related Desynchronization/ Synchronization (ERD/ERS) for Motor Execution (ME) and Motor Imagery (MI) tasks are presented."<br>The participant really makes the cued hand movement, and the measure is the brain activity that goes with it (ERD/ERS, pupil size); the movement does not express a choice. That is Make movement. It is not Imagine performing action because the grasps are executed. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-make-movement-movement-repeated-movement">repeated movement</a> (default) | repeated movement | stated | Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>Methods, Paradigm #2: Motor Execution: "The sole distinction lies in participants physically executing the hand grasping movements during ME tasks."<br>A whole-hand grasp made three times in a row is the same simple movement repeated. |
| Rule: *What sets the timing of the movement?* | **<a href="../tasks/vocabulary.html#rule-make-movement-pacing-cued-start">cued start</a>** | self paced (differs) | stated | Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>The cue starts each run of three grasps; the participant makes them at about one a second with no beat to follow. |
| Rule: *What decides which movement or target?* | **<a href="../tasks/vocabulary.html#rule-make-movement-selection-cued">cued</a>** | fixed (differs) | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Methods, Paradigm #2: Motor Execution: "Trigger codes and cues remain consistent across both tasks."<br>The side on which the rectangle appears says which hand to use on each trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Paradigm #1: Motor Imagery: "Each trial begins with a white fixation cross displayed at the screen’s center for 2 seconds."<br>Methods, Paradigm #1: Motor Imagery: "Following the task, the trial concludes with the disappearance of the fixation cross and red rectangle cue, transitioning into a random relaxation period lasting 1-1.5 seconds."<br>Each cue is one trial, from its fixation cross to the rest period that follows it. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a>** | instructed emphasis (differs) | assumed | The paper mentions no payment, reward or score in any task; nothing is won or lost. |
| Phases | none | none | inferred | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Each task is one run of fixed trials; there is no calibration or closed-loop phase, as the decoding is done afterwards. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>The fixation cross and the cue are shown on the monitor. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | open (not compared) | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Methods, Paradigm #2: Motor Execution: "Trigger codes and cues remain consistent across both tasks."<br>The cue that says which hand to use is a red rectangle beside the fixation cross, a simple shape. The fixation cross is left out. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons (differs) | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>The cues are on a 23-inch monitor. No response is collected; the eye tracker built into the monitor records gaze for the study of eye movements, not as part of the task, so it is not listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | blocked trials (differs) | stated | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Trial durations are fixed by the program. The side of the cue is random from trial to trial, so left and right trials are mixed within the run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "enrolled 31 healthy volunteers (11 women, 20 men; mean age 29"<br>Table 1<br>Table 1 lists ages from 20 to 57, so both young adults and adults were tested; all were healthy volunteers. |

### Settings and material

**Material:** A white fixation cross at the center of the screen and a red rectangle shown on its left or its right to say which hand to grasp with.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-movement-rate">movement rate</a> | about 1 | Hz (three grasps per trial, at the participant's own pace) | stated | Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>Methods, Paradigm #2: Motor Execution: "The motor execution (ME) experimental paradigm mirrors the one for motor imagery (MI), as depicted in Fig. 2." |
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 | hands (left, right) | stated | Methods, Paradigm #1: Motor Imagery: "Participants are directed to engage in kinesthetic motor imagery by imagining grasping with either their left or right hand, involving all fingers."<br>Methods, Paradigm #2: Motor Execution: "The motor execution (ME) experimental paradigm mirrors the one for motor imagery (MI), as depicted in Fig. 2." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 per session (20 left, 20 right) | trials | stated | Methods, Paradigm #1: Motor Imagery: "The 40 trials are evenly split between 20 Left Motor Imagery (MI) and 20 Right MI tasks."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials."<br>Methods, Paradigm #2: Motor Execution: "The motor execution (ME) experimental paradigm mirrors the one for motor imagery (MI), as depicted in Fig. 2." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | at most 14 | min | stated | Methods, Paradigms: "Each task was limited to 14 minutes to manage the high-speed camera storage and reduce user fatigue." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 min of tasks per session, excluding breaks and questionnaires; 1 to 3 sessions per participant | min; sessions | stated | Methods, Paradigms: "Sessions were on average 45 minutes long, excluding breaks and questionnaires, and included all five tasks randomly ordered."<br>Methods, Participants: "A total of 63 sessions were recorded, with 14 participants completing one, 2 attending two, and 15 completing three." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about 80 cm from the monitor with the head on a chin rest. A welcome message and then the instructions of the task are shown. | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>Methods, Multimodal acquisition: "To minimize head movements, participants are instructed to maintain their head on a chin rest while engaging in a BCI task."<br>Methods, Paradigms: "A greeting message appeared on screen, during which a 300 trigger code was sent along with a Welcome cue."<br>Methods, Paradigms: "Then instructions specific to the task were displayed" |
| 2 | A white fixation cross is shown at the center of the screen for 2 s. | stated | Methods, Paradigm #1: Motor Imagery: "Each trial begins with a white fixation cross displayed at the screen’s center for 2 seconds." |
| 3 | A red rectangle appears at random on the left or the right of the cross for 4 s; the participant makes a grasp with all fingers of the hand on that side three times, at their own rhythm of about one per second. | stated | Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Methods, Paradigm #1: Motor Imagery: "Upon cue onset, participants initiate the mental task, imagining grasping the corresponding hand three times at a self-paced rhythm of approximately 1 Hz."<br>Methods, Paradigm #2: Motor Execution: "The sole distinction lies in participants physically executing the hand grasping movements during ME tasks."<br>The paper describes the ME trial only as the MI trial with the grasps really made. |
| 4 | The cross and the rectangle disappear and a relaxation period of 1-1.5 s, random in length, follows before the next trial. | stated | Methods, Paradigm #1: Motor Imagery: "Following the task, the trial concludes with the disappearance of the fixation cross and red rectangle cue, transitioning into a random relaxation period lasting 1-1.5 seconds."<br>Methods, Paradigm #1: Motor Imagery: "This intertrial interval allows for relaxation while preventing subject adaptation." |
| 5 | After 40 trials a thank-you message ends the task. | stated | Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials."<br>Methods, Paradigms: "Then instructions specific to the task were displayed, until a thank-you message app at the end, during which a 300 trigger code was sent along with a Goodbye cue." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand: left, right (20 trials each, in random order) | stated | Methods, Paradigm #1: Motor Imagery: "The 40 trials are evenly split between 20 Left Motor Imagery (MI) and 20 Right MI tasks."<br>Methods, Paradigm #1: Motor Imagery: "Subsequently, a red rectangle cue randomly appears on either side of the cross for 4 seconds."<br>Methods, Paradigm #2: Motor Execution: "Trigger codes and cues remain consistent across both tasks."<br>The counts are given for MI; the paper says the ME paradigm mirrors it. |

| Measurement | Basis | Evidence |
|---|---|---|
| ERD/ERS by frequency band over motor-cortex electrodes, left against right hand | stated | Technical Validation, SNR plots and data quality validation: "basic analyses of Event-Related Desynchronization/ Synchronization (ERD/ERS) for Motor Execution (ME) and Motor Imagery (MI) tasks are presented."<br>Fig. 9 caption: "Time-frequency decomposition of Left and Right Event-Related Desynchronization/Synchronization (ERDS) for hand grasping Motor Execution (ME), (B) average ERDS with their corresponding confidence intervals on motor cortex-related electrodes" |
| Accuracy of classifying left against right grasps from the EEG | inferred | Technical Validation, Accuracy: "Comparable accuracies were observed across additional paradigms, though these are beyond the scope of the current paper."<br>The paper says only that accuracies comparable to those of MI were found for the other paradigms, without giving them; that left and right grasps were the classes is taken from the MI analysis. |
| Pupil size of each eye, left-hand against right-hand trials | stated | Technical Validation, SNR plots and data quality validation: "specifically focusing on the pupil sizes of PupilLeft and PupilRight for target and non-target letters in the P300 speller paradigm and left versus right hand during ME and MI tasks." |
| Blinks: peak potential on FP1, blink frequency, share of trials with a blink and blink width, from EEG, EOG, eyelid EMG and high-speed video | stated | Table 3: "Blink potential distribution parameters per subject."<br>Technical Validation, Blinks: "Blinks are also detected from EEG signals, using several criteria from amplitude to propagation"<br>The blink measures are given per subject over all tasks, not per task. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | catalog |  |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | catalog |  |
| [Motor timing](../processes/motor_preparation_timing_and_execution.md#hed-motor-timing) | catalog |  |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Each trial calls for planning a grasp with the hand the cue names. |

### Participants and recording

**Participants:** n = 31. 31 healthy volunteers (11 women, 20 men; mean age 29 +/- 7, range 20 to 57 in Table 1), left- and right-handed; 14 did one session, 2 did two and 15 did three, 63 sessions in all. Handedness and familiarity with BCI did not affect eligibility.

**Recorded:** EEG (62 electrodes of a 65-channel Quik-cap, SynAmps2, 1000 Hz), Vertical EOG (bipolar, above and below the left eye), EMG of two eyelid muscles of the right eye, Eye tracking (Tobii TX300, 300 Hz: gaze, pupil size), High-speed video of the left eye (Phantom Miro M310, 150 fps)

### Game model limits

The rule answers say that a simple movement is repeated, that a cue starts it and that a cue picks it. They do not say what the cue picks (the left or the right hand) or that the movement is a grasp made three times at about one a second; those are in the procedure and the settings.

### Notes

Not stated in the paper: the wording of the instructions, any practice, payment, and whether participants were told to avoid moving their eyes other than to the task. The paper describes ME only as the MI paradigm with the grasps made; it does not say whether the grasp force or the movement was recorded or checked (no hand EMG or motion capture), and the first trial of one session (S04, session 1) is missing. The NEMAR datasets are MOABB conversions. All three READMEs (nm000227, nm000235 README.md line 13; nm000136 README.md line 14) give 3 sessions per subject, where the paper has 14 participants with one session, 2 with two and 15 with three. They give the age as mean 28.3, min 20, max 57 (nm000227, nm000235 README.md line 36; nm000136 README.md line 37), where the paper text gives mean 29 +/- 7 (the range 20-57 agrees with Table 1), and participants.tsv (lines 2-32 of each dataset) lists 28.3 as the age of every participant, where Table 1 gives each age. They give eeg=64 channels (nm000227, nm000235 README.md line 22; nm000136 README.md line 23), where the paper has 62 EEG electrodes and the README's own channel list names 62. The ME dataset nm000227 labels itself as imagery: README.md lines 10 and 42 'Paradigm: imagery', line 76 'Detected paradigm: motor_imagery', line 84 'MI only, default', and its HED annotations (lines 59-71) tag left_hand and right_hand with Imagine and Move, where the paper says the grasps are physically executed. README.md lines 78-79 give a cue duration of 2.0 s and an imagery duration of 4.0 s, where the paper has a 2-s fixation cross before the 4-s cue. Timing: stimulus duration 4 s (red rectangle cue; the grasps are made while it is shown); between trials 3-3.5 s (a random 1-1.5 s relaxation period, then the 2-s fixation cross that opens the next trial).

## Steady-state visual evoked potentials (SSVEP)

Four black-and-white checkerboards, one in each quadrant of the screen, flicker at 10, 11, 12 and 13 Hz. A red arrow shows which one to look at, and after a short black screen the participant fixates that checkerboard for 4.5 s.

**In the study:** One of five tasks run in random order in each of 63 recording sessions.

### Relation to the catalog

**New task.** The catalog has no steady-state visual evoked potential task in which the participant looks at one of several flickering targets.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>On each trial an arrow says where to look and the participant applies the instructed rule (fixate the checkerboard the arrow points to); the response is a shift of gaze, as in the catalog's Anti-Saccade Task, which is also Respond based on rules. The arrow calls for a response, so Hold state does not fit. The same reading was used for the SSVEP task of Lee et al. (2019). Experience passively with attention to one of several sources is also defensible: four checkerboards flicker at once, the participant is told to look at one, and this paper reports no decoding accuracy for the task. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>The other three checkerboards flicker at other rates but call for no different response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>The red arrow is the stimulus the rule is applied to: it says where to look, and looking there is the response. Nothing comes before it as a cue. The SSVEP task of Lee et al. (2019) is coded the same way. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>The checkerboard to fixate is in view; nothing is compared with an item held in memory. Where the arrow pointed must be kept over the 0.5-s black screen, which is not a comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Every trial has a checkerboard to fixate. The gaze shift is an overt response, read through the EEG. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-localize">localize</a> | inferred | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>The participant shows where the cued checkerboard is by looking at it, which the catalog codes as localize for gaze to a place. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | inferred | Methods, Paradigms: "Then instructions specific to the task were displayed"<br>Task instructions are shown before the run. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Paradigm #3: SSVEP: "The 40 trials are randomly arranged, with an equal distribution across each target frequency."<br>The rule is the same on every trial; only the cued checkerboard changes. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Each trial has its own cue, fixation period and rest. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | stated | Methods, Paradigm #3: SSVEP: "The 40 trials are randomly arranged, with an equal distribution across each target frequency."<br>Every trial has a target; the four frequencies are equally often the target. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>One of four places is looked at on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 4 | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The answer is given by looking at the checkerboard the arrow points to. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no payment, reward or score in any task; nothing is won or lost. |
| Phases | none | inferred | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Each task is one run of fixed trials; there is no calibration or closed-loop phase, as the decoding is done afterwards. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | stated | Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval."<br>The checkerboards flicker at set rates to drive a steady-state response; the cue is a red arrow. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>Methods, Multimodal acquisition: "The monitor employed is a component of the Tobii TX300 Eye-Tracker (Tobii Technology AB, Stockholm, Sweden)"<br>The stimuli are on the monitor of the Tobii TX300. The eye tracker records gaze for the study of eye movements; the task does not use it to collect the response, which is read from the EEG, so it is not listed. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Methods, Paradigm #3: SSVEP: "The 40 trials are randomly arranged, with an equal distribution across each target frequency."<br>Trial durations are fixed; the four targets are mixed at random within the run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "enrolled 31 healthy volunteers (11 women, 20 men; mean age 29"<br>Table 1<br>Table 1 lists ages from 20 to 57, so both young adults and adults were tested; all were healthy volunteers. |

### Settings and material

**Material:** Four black-and-white checkerboards, one in each quadrant of the monitor, flickering at 10, 13, 12 and 11 Hz, and a red arrow that points to the one to fixate.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 10, 13, 12 and 11 (one per quadrant) | Hz | stated | Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 per session (10 per target frequency) | trials | stated | Methods, Paradigm #3: SSVEP: "The 40 trials are randomly arranged, with an equal distribution across each target frequency."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | at most 14 | min | stated | Methods, Paradigms: "Each task was limited to 14 minutes to manage the high-speed camera storage and reduce user fatigue." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 min of tasks per session, excluding breaks and questionnaires; 1 to 3 sessions per participant | min; sessions | stated | Methods, Paradigms: "Sessions were on average 45 minutes long, excluding breaks and questionnaires, and included all five tasks randomly ordered."<br>Methods, Participants: "A total of 63 sessions were recorded, with 14 participants completing one, 2 attending two, and 15 completing three." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about 80 cm from the monitor with the head on a chin rest. A welcome message and then the instructions of the task are shown. | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>Methods, Multimodal acquisition: "To minimize head movements, participants are instructed to maintain their head on a chin rest while engaging in a BCI task."<br>Methods, Paradigms: "A greeting message appeared on screen, during which a 300 trigger code was sent along with a Welcome cue."<br>Methods, Paradigms: "Then instructions specific to the task were displayed" |
| 2 | A red arrow is shown for 2 s; it points to the checkerboard to look at. | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval." |
| 3 | The screen is black for 0.5 s. | stated | Methods, Paradigm #3: SSVEP: "Each trial begins with a 2-second presentation of a red arrow indicating the gaze direction, followed by a brief 0.5-second black screen interval." |
| 4 | The participant fixates the cued flickering checkerboard for 4.5 s. | stated | Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>The paper does not say in so many words that all four checkerboards flicker during the fixation period, or whether they are shown during the arrow; each is said to flicker at its fixed rate. |
| 5 | A black screen of 1-1.5 s, random in length, follows before the next trial; after 40 trials a thank-you message ends the task. | stated | Methods, Paradigm #3: SSVEP: "Participants then fixate on the target stimulus for 4.5 seconds before a random rest period of 1-1.5 seconds with a black screen."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target checkerboard: 10, 11, 12 or 13 Hz, each in its own quadrant (10 trials each, in random order) | stated | Methods, Paradigm #3: SSVEP: "The stimuli consist of four black-and-white checkerboards positioned in each quadrant of the monitor, each flickering at a fixed frequency (10 Hz, 13 Hz, 12 Hz, and 11 Hz, respectively)."<br>Methods, Paradigm #3: SSVEP: "The 40 trials are randomly arranged, with an equal distribution across each target frequency." |

| Measurement | Basis | Evidence |
|---|---|---|
| SSVEP response in the temporal, spectral and spatial domains, at each stimulation frequency | stated | Technical Validation, SNR plots and data quality validation: "Figure 10 further showcases the Steady-State Visual Evoked Potentials (SSVEP) across temporal, spectral, and spatial domains" |
| Accuracy of classifying the target from the EEG | inferred | Technical Validation, Accuracy: "Comparable accuracies were observed across additional paradigms, though these are beyond the scope of the current paper."<br>The paper says only that accuracies comparable to those of MI were found for the other paradigms, without giving them. |
| Blinks: peak potential on FP1, blink frequency, share of trials with a blink and blink width, from EEG, EOG, eyelid EMG and high-speed video | stated | Table 3: "Blink potential distribution parameters per subject."<br>Technical Validation, Blinks: "Blinks are also detected from EEG signals, using several criteria from amplitude to propagation"<br>The blink measures are given per subject over all tasks, not per task. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The measure is the visual cortex response driven by the flicker. |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | coder | Attention is directed to the cued quadrant. |
| [Saccade](../processes/motor_preparation_timing_and_execution.md#hed-saccade) | coder | The arrow calls for a shift of gaze to the target. |

### Participants and recording

**Participants:** n = 31. 31 healthy volunteers (11 women, 20 men; mean age 29 +/- 7, range 20 to 57 in Table 1), left- and right-handed; 14 did one session, 2 did two and 15 did three, 63 sessions in all. Handedness and familiarity with BCI did not affect eligibility.

**Recorded:** EEG (62 electrodes of a 65-channel Quik-cap, SynAmps2, 1000 Hz), Vertical EOG (bipolar, above and below the left eye), EMG of two eyelid muscles of the right eye, Eye tracking (Tobii TX300, 300 Hz: gaze, pupil size), High-speed video of the left eye (Phantom Miro M310, 150 fps)

### Game model limits

The response is a shift of gaze to the cued checkerboard, which the model can say only as localizing it; that the point of looking is to drive a steady-state brain response, which is then decoded, is said by the stimulus type and the measurements, not by the rules.

### Notes

Not stated in the paper: the wording of the instructions, any practice, payment, and whether participants were told to avoid moving their eyes other than to the task. The paper does not say whether all four checkerboards flicker during the fixation period or are on screen during the arrow, the size of the checkerboards, or the checker size; the frequencies are given per quadrant without naming which quadrant is first. No NEMAR dataset of this paradigm was read, so no dataset discrepancy was checked for it. Timing: stimulus duration 2 s (red arrow cue); between stimuli 0.5 s (black screen between the arrow and the fixation period); stimulus duration 4.5 s (fixation of the target checkerboard); between trials 1-1.5 s (random rest with a black screen).

## P300 speller with four-letter and five-letter words (P3004L, P3005L)

A matrix of 36 gray letters, digits and a hyphen is on the screen. For each letter of a word, a green ellipse marks the target letter for 1 s; then groups of six symbols turn white in turn, and the participant silently counts the three times the target letter lights up.

**In the study:** Two of the five tasks run in random order in each of 63 recording sessions: P3004L (10 four-letter words) and P3005L (10 five-letter words), which differ only in the words. One entry covers both.

**In the dataset:** [nm000136](https://nemar.org/dataexplorer/detail?dataset_id=nm000136) `p300`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual P300 speller is an oddball in which the rare target is the highlight of a letter the participant chose to attend, counted silently, in a rapid stream over a 6 by 6 matrix; the checkerboard grouping replaces rows and columns. The paper links it to the visual oddball itself. The Lee et al. (2019) ERP speller is modeled the same way.

The model differs from the base form on 7 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>Methods, Paradigm #4: P3004L: "In the conventional visual oddball paradigm, the identification of the P3b component is used to deduce the intended stimulus."<br>Each flash of a group of symbols is a stimulus to which the participant applies the instructed rule: does it include the target letter, and if so count it. The answer depends only on the flash and the rule. The target letter is decoded from the response to each flash and scored against the true target, so Experience passively does not fit; nothing is imagined, so Imagine performing action does not either. The same reading was used for the ERP speller of Lee et al. (2019). |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods, Paradigm #4: P3004L: "However, the checkerboard paradigm (CBP) has demonstrated notable performance improvements over the RCP by eliminating adjacent letters in vertical or horizontal orientation"<br>Non-target flashes call for no count, not for a different response. The checkerboard grouping is used so that neighbours of the target in its row or column do not flash with it, which works against a competitor. |
| Rule: *Does a cue come before the target?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-location-cue">location cue</a>** | none (differs) | stated | Methods, Paradigm #4: P3004L: "To indicate the target letter, a green ellipse briefly encircles it at the start of each trial."<br>Methods, Paradigm #4: P3004L: "At the trial’s outset, the current word appears in white in the upper-left quadrant of the screen, with the target letter clearly indicated by a green ellipse for 1 second."<br>Before the flashes, a green ellipse encircles the target letter for 1 s, saying where the target flashes will appear. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Paradigm #4: P3004L: "Subjects are tasked with spelling words by focusing on the color change of each letter, initially gray against a dark background."<br>The participant focuses on the target letter in the matrix, so each flash is judged against something in view, not against an item held in memory. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-covert-response">covert response</a>** | withhold on some (differs) | inferred | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>The participant counts the target flashes silently and does nothing on the others. No overt response is made on any flash and the count is not reported; the target is read from the EEG. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-count">count</a>** | detect (differs) | stated | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>The participant counts the highlights of the target letter. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Paradigm #4: P3004L: "Participants are instructed to spell 10 four-letter words: HOME, WITH, WHAT, GOOD, YOUR, FROM, MUCH, THEM, 6-17, and 2345."<br>Methods, Paradigms: "Then instructions specific to the task were displayed" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Paradigm #4: P3004L: "These words are presented randomly, totaling 40 letters for spelling."<br>The target letter changes from trial to trial, but the rule (count the highlights of the current target) stays the same. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-rapid-stream">rapid stream</a>** | discrete trials (differs) | inferred | Methods, Paradigm #4: P3004L: "Following a brief black screen interval, a 3-complete sequence (3CS) of flashing letters unfolds, lasting 4 seconds."<br>Methods, Paradigm #4: P3004L: "Typically, each image reveals six symbols, and six such images form a sequence."<br>Methods, Paradigm #4: P3004L: "A sequence is constructed using the following Algorithm 1, which generates six valid images."<br>Three sequences of six images each, 18 highlights in all, unfold in 4 s, about one every 0.22 s, at changing groups of places across the matrix: faster than one response per item. The value covers a stream at one place or several. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | inferred | Methods, Paradigm #4: P3004L: "Typically, each image reveals six symbols, and six such images form a sequence."<br>Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>Each sequence has six images and each symbol is in one of them, so the target lights up in one image of six (about 17%), three times in the 18 images of a trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-number">number</a>** | categories (differs) | stated | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>The total of a silent count, with no fixed set of values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | **<a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a>** | answer each item (differs) | inferred | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>Methods, Paradigm #4: P3004L: "Following a brief black screen interval, a 3-complete sequence (3CS) of flashing letters unfolds, lasting 4 seconds."<br>No single flash is answered; the count is complete after the flashes of a letter. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | A silent count of the flashes of the target letter; the paper does not say whether the count was reported. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no payment, reward or score in any task; nothing is won or lost. |
| Phases | none | none | inferred | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Each task is one run of fixed trials; there is no calibration or closed-loop phase, as the decoding is done afterwards. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Paradigm #4: P3004L: "In our experiment, we employed the traditional white/gray flicker matrix containing the 26 letters of the Latin alphabet followed by Arabic numerals from 1 to 9 and the hyphen-minus symbol." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | open (not compared) | stated | Methods, Paradigm #4: P3004L: "In our experiment, we employed the traditional white/gray flicker matrix containing the 26 letters of the Latin alphabet followed by Arabic numerals from 1 to 9 and the hyphen-minus symbol."<br>Methods, Paradigm #4: P3004L: "At the trial’s outset, the current word appears in white in the upper-left quadrant of the screen, with the target letter clearly indicated by a green ellipse for 1 second."<br>Methods, Paradigm #4: P3004L: "Participants are instructed to spell 10 four-letter words: HOME, WITH, WHAT, GOOD, YOUR, FROM, MUCH, THEM, 6-17, and 2345."<br>The matrix holds the 26 letters, the digits 1 to 9 and a hyphen; the word being spelled is shown in the upper-left quadrant; the cue that marks the target is a green ellipse. Some of the 'words' are strings of digits and a hyphen (6-17, 2345, JUN88, 13-59). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>The matrix is on the monitor. No response is collected; the eye tracker records gaze for the study of eye movements, not as part of the task. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, Paradigms: "Trial durations were fixed, but Welcome and Goodbye recording times varied based on when the experimenter launched and stopped the Python code."<br>Methods, Paradigms: "The P300 speller task was split into two parts, one for four-letter words (P3004L) and the other for five-letter words (P3005L), totaling 24 minutes."<br>Trial durations are fixed. Four-letter and five-letter words are run in separate parts (P3004L and P3005L), each in its own random place in the session. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "enrolled 31 healthy volunteers (11 women, 20 men; mean age 29"<br>Table 1<br>Table 1 lists ages from 20 to 57, so both young adults and adults were tested; all were healthy volunteers. |

### Settings and material

**Material:** A matrix of the 26 Latin letters, the digits 1 to 9 and a hyphen, gray on a dark background, whose symbols turn white in checkerboard groups of six; the word being spelled in the upper-left quadrant; a green ellipse around the target letter.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | about 4.5 | images per s (18 images in 4 s) | inferred | Methods, Paradigm #4: P3004L: "Following a brief black screen interval, a 3-complete sequence (3CS) of flashing letters unfolds, lasting 4 seconds."<br>Methods, Paradigm #4: P3004L: "Typically, each image reveals six symbols, and six such images form a sequence."<br>Methods, Paradigm #4: P3004L: "A trial usually consists of three consecutive sequences."<br>Methods, Paradigm #4: P3004L: "Once all 36 symbols have been divided into six groups, this algorithm is repeated 120 times."<br>Methods, Paradigm #4: P3004L: "A sequence is constructed using the following Algorithm 1, which generates six valid images."<br>Three sequences of six images (stated for this speller) in 4 s. The paper gives no flash or gap duration. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 36 | symbols in the matrix (26 letters, 9 digits, a hyphen) | stated | Methods, Paradigm #4: P3004L: "In our experiment, we employed the traditional white/gray flicker matrix containing the 26 letters of the Latin alphabet followed by Arabic numerals from 1 to 9 and the hyphen-minus symbol." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 1 of 6 | images per sequence contain the target | inferred | Methods, Paradigm #4: P3004L: "Typically, each image reveals six symbols, and six such images form a sequence."<br>Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>Methods, Paradigm #4: P3004L: "A sequence is constructed using the following Algorithm 1, which generates six valid images."<br>Each symbol is in one of the six images of a sequence. |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 3 | sequences per letter (the target lights up three times) | stated | Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter."<br>Methods, Paradigm #4: P3004L: "Following a brief black screen interval, a 3-complete sequence (3CS) of flashing letters unfolds, lasting 4 seconds." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 120 | checkerboard sequences, from which three are drawn at random per letter | stated | Methods, Paradigm #4: P3004L: "sequences are randomly selected from 120 sequences generated using the CBP principle." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 letters (10 four-letter words) in P3004L; 50 letters (10 five-letter words) in P3005L; per session | letters | stated | Methods, Paradigm #4: P3004L: "These words are presented randomly, totaling 40 letters for spelling."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 24 for P3004L and P3005L together | min | stated | Methods, Paradigms: "The P300 speller task was split into two parts, one for four-letter words (P3004L) and the other for five-letter words (P3005L), totaling 24 minutes." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 min of tasks per session, excluding breaks and questionnaires; 1 to 3 sessions per participant | min; sessions | stated | Methods, Paradigms: "Sessions were on average 45 minutes long, excluding breaks and questionnaires, and included all five tasks randomly ordered."<br>Methods, Participants: "A total of 63 sessions were recorded, with 14 participants completing one, 2 attending two, and 15 completing three." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about 80 cm from the monitor with the head on a chin rest. A welcome message and then the instructions of the task are shown. | stated | Methods, Multimodal acquisition: "Three devices concurrently capture data from participants seated approximately 80 cm away from a 23-inch TFT monitor (refer to Fig. 3)."<br>Methods, Multimodal acquisition: "To minimize head movements, participants are instructed to maintain their head on a chin rest while engaging in a BCI task."<br>Methods, Paradigms: "A greeting message appeared on screen, during which a 300 trigger code was sent along with a Welcome cue."<br>Methods, Paradigms: "Then instructions specific to the task were displayed" |
| 2 | The current word appears in white in the upper-left quadrant, and a green ellipse encircles the target letter in the matrix for 1 s. | stated | Methods, Paradigm #4: P3004L: "At the trial’s outset, the current word appears in white in the upper-left quadrant of the screen, with the target letter clearly indicated by a green ellipse for 1 second." |
| 3 | After a brief black screen, groups of six symbols turn from gray to white in turn, three complete sequences in 4 s; the ellipse is gone, and the participant focuses on the target letter and silently counts its three highlights. | stated | Methods, Paradigm #4: P3004L: "Following a brief black screen interval, a 3-complete sequence (3CS) of flashing letters unfolds, lasting 4 seconds."<br>Methods, Paradigm #4: P3004L: "Once the highlighting of letters begins, the green ellipse disappears."<br>Methods, Paradigm #4: P3004L: "Each letter then transitions to white three times, and participants mentally count up to three with each highlighted letter." |
| 4 | The next letter of the word follows; the words are in random order, 10 per part (40 letters in P3004L, 50 in P3005L), and a thank-you message ends each part. | stated | Methods, Paradigm #4: P3004L: "These words are presented randomly, totaling 40 letters for spelling."<br>Methods, Paradigm #5: P3005L: "The experimental setup for P3005L mirrors that of P3004L (refer to Fig. 2), with the sole alteration being the transition from four-letter to five-letter words."<br>Methods, Paradigms: "The P3005L paradigm consisted of 50 trials, while the other tasks had 40 trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Flash: includes the target letter, does not include it | inferred | Technical Validation, SNR plots and data quality validation: "In addition, Event-Related Potentials (ERP) waveforms for target and non-target letters within the P300 speller paradigm are provided."<br>The paper compares responses to target and non-target letters; the share of target flashes is fixed by the design. |
| Word length: four letters (P3004L), five letters (P3005L), in separate parts | stated | Methods, Paradigm #5: P3005L: "The experimental setup for P3005L mirrors that of P3004L (refer to Fig. 2), with the sole alteration being the transition from four-letter to five-letter words."<br>Methods, Paradigm #4: P3004L: "Participants are instructed to spell 10 four-letter words: HOME, WITH, WHAT, GOOD, YOUR, FROM, MUCH, THEM, 6-17, and 2345."<br>Methods, Paradigm #5: P3005L: "The chosen words for this task include ABOUT, BLACK, ENJOY, PRIZE, EQUAL, FALSE, HEAVY, EXACT, JUN88, and 13-59." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERP waveforms (P300) for target and non-target letters | stated | Technical Validation, SNR plots and data quality validation: "In addition, Event-Related Potentials (ERP) waveforms for target and non-target letters within the P300 speller paradigm are provided." |
| Pupil size of each eye for target and non-target letters | stated | Technical Validation, SNR plots and data quality validation: "specifically focusing on the pupil sizes of PupilLeft and PupilRight for target and non-target letters in the P300 speller paradigm and left versus right hand during ME and MI tasks." |
| Accuracy of classifying the target from the EEG | inferred | Technical Validation, Accuracy: "Comparable accuracies were observed across additional paradigms, though these are beyond the scope of the current paper."<br>The paper says only that accuracies comparable to those of MI were found for the other paradigms, without giving them. |
| Blinks: peak potential on FP1, blink frequency, share of trials with a blink and blink width, from EEG, EOG, eyelid EMG and high-speed video | stated | Table 3: "Blink potential distribution parameters per subject."<br>Technical Validation, Blinks: "Blinks are also detected from EEG signals, using several criteria from amplitude to propagation"<br>The blink measures are given per subject over all tasks, not per task. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The stimuli are visual; the catalog links this process to the visual oddball variant. |

### Participants and recording

**Participants:** n = 31. 31 healthy volunteers (11 women, 20 men; mean age 29 +/- 7, range 20 to 57 in Table 1), left- and right-handed; 14 did one session, 2 did two and 15 did three, 63 sessions in all. Handedness and familiarity with BCI did not affect eligibility.

**Recorded:** EEG (62 electrodes of a 65-channel Quik-cap, SynAmps2, 1000 Hz), Vertical EOG (bipolar, above and below the left eye), EMG of two eyelid muscles of the right eye, Eye tracking (Tobii TX300, 300 Hz: gaze, pupil size), High-speed video of the left eye (Phantom Miro M310, 150 fps)

### Game model limits

One entry covers the four-letter and five-letter parts, which the paper runs as two tasks.

### Notes

Not stated in the paper: the wording of the instructions, any practice, payment, and whether participants were told to avoid moving their eyes other than to the task. The paper does not give the duration of one highlight or of the gap between highlights, the length of the black screen before the flashes, or the time between letters. Whether the count was ever reported is not said. The NEMAR datasets are MOABB conversions. All three READMEs (nm000227, nm000235 README.md line 13; nm000136 README.md line 14) give 3 sessions per subject, where the paper has 14 participants with one session, 2 with two and 15 with three. They give the age as mean 28.3, min 20, max 57 (nm000227, nm000235 README.md line 36; nm000136 README.md line 37), where the paper text gives mean 29 +/- 7 (the range 20-57 agrees with Table 1), and participants.tsv (lines 2-32 of each dataset) lists 28.3 as the age of every participant, where Table 1 gives each age. They give eeg=64 channels (nm000227, nm000235 README.md line 22; nm000136 README.md line 23), where the paper has 62 EEG electrodes and the README's own channel list names 62. nm000136 README.md line 46 describes a 'row/column speller with 4L and 5L grid sizes' and line 48 'Stimulus type: row-column flash', where the paper uses the checkerboard paradigm with six-symbol groups and 4L and 5L are four- and five-letter words in one 36-symbol matrix. Lines 76-77 give 2520 trials ('P300-4L default'), only the P3004L part of the 5670 P300 trials of the paper. nm000136 participants.tsv lines 2-32 list every participant as F, right-handed and 1.7 m tall (sub-5 and sub-9 n/a), where the paper has 11 women and 20 men and Table 1 gives heights of 158 to 186 cm. Timing: stimulus duration 1 s (word and green ellipse around the target letter); stimulus duration 4 s (the three sequences of highlights for one letter).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Motor imagery of hand grasping (MI): 1 answers are still `assumed`
- Motor imagery of hand grasping (MI): 2 differences from the base form of hedtsk_motor_imagery
- Motor imagery of hand grasping (MI):   facet stimulus_type: ['shapes'], catalog ['symbols']
- Motor imagery of hand grasping (MI):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Motor execution of hand grasping (ME): 1 answers are still `assumed`
- Motor execution of hand grasping (ME): 5 differences from the base form of hedtsk_rhythmic_movement
- Motor execution of hand grasping (ME):   rule pacing: 'cued_start', catalog 'self_paced'
- Motor execution of hand grasping (ME):   rule selection: 'cued', catalog 'fixed'
- Motor execution of hand grasping (ME):   motivator incentive: ['instructions_only'], catalog ['instructed_emphasis']
- Motor execution of hand grasping (ME):   facet task_io_device: ['computer_screen'], catalog ['keys_or_buttons']
- Motor execution of hand grasping (ME):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['blocked_trials']
- Steady-state visual evoked potentials (SSVEP): 1 answers are still `assumed`
- P300 speller with four-letter and five-letter words (P3004L, P3005L): 1 answers are still `assumed`
- P300 speller with four-letter and five-letter words (P3004L, P3005L): 7 differences from the base form of hedtsk_oddball
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   rule cue: 'location_cue', catalog 'none'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   rule response_demand: 'covert_response', catalog 'withhold_on_some'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   rule rule_asks: 'count', catalog 'detect'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   rule temporal_structure: 'rapid_stream', catalog 'discrete_trials'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   game_answer form: 'number', catalog 'categories'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   game_answer when: 'answer_later', catalog 'answer_each_item'
- P300 speller with four-letter and five-letter words (P3004L, P3005L):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
