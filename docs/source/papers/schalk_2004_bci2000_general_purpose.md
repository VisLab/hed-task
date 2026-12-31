# Schalk et al. (2004)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Schalk, G., McFarland, D. J., Hinterberger, T., Birbaumer, N., &amp; Wolpaw, J. R. (2004). BCI2000: A general-purpose brain-computer interface (BCI) system. IEEE Transactions on Biomedical Engineering, 51(6), 1034-1043.

**Paper:** DOI [10.1109/TBME.2004.827072](https://doi.org/10.1109/TBME.2004.827072)

**Datasets:** NEMAR [on004362](https://nemar.org/dataexplorer/detail?dataset_id=on004362); OpenNeuro [ds004362](https://openneuro.org/datasets/ds004362)

**Model file:** `data/paper_models/schalk_2004_bci2000_general_purpose.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF. It describes the BCI2000 system and its applications, not the experiment of the dataset.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on004362 (OpenNeuro ds004362), the EEG Motor Movement/Imagery Dataset, read whole.
- **dataset sidecar** (dataset file; full text, 2026-12-09): task-motion_events.json of dataset on004362: the levels of the value column, with HED.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of dataset on004362: Gender, Age and Handedness of 109 participants.

**Tasks modeled:** Executed fist or feet movement, Tasks 1 and 3 (dataset label motion), Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion), Baseline runs, eyes open and eyes closed (dataset label motion)

## Session structure

**recording session.** One session of 14 runs: two one-minute baseline runs, then the four tasks in turn (executed fist, imagined fist, executed fists or feet, imagined fists or feet), the cycle of four repeated three times.

**Order of the parts:** fixed. Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme) Experiment Protocol, summary of runs: "1. Baseline, eyes open ... 2. Baseline, eyes closed ... 3. Task 1 (open and close left or right fist) ... 4. Task 2 (imagine opening and closing left or right fist) ... 5. Task 3 (open and close both fists or both feet) ... 6. Task 4 (imagine opening and closing both fists or both feet)" (source: dataset readme) The README lists the runs in one order for every subject. That they were all in one sitting is an inference; the README does not say.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Run 1, baseline with eyes open | modeled below: **Baseline runs, eyes open and eyes closed (dataset label motion)** | 1 min |
| 2 | Run 2, baseline with eyes closed | modeled below: **Baseline runs, eyes open and eyes closed (dataset label motion)** | 1 min |
| 3 | Task 1, open and close the left or right fist | modeled below: **Executed fist or feet movement, Tasks 1 and 3 (dataset label motion)** | Runs 3, 7 and 11; 2 min each |
| 4 | Task 2, imagine opening and closing the left or right fist | modeled below: **Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion)** | Runs 4, 8 and 12; 2 min each |
| 5 | Task 3, open and close both fists or both feet | modeled below: **Executed fist or feet movement, Tasks 1 and 3 (dataset label motion)** | Runs 5, 9 and 13; 2 min each |
| 6 | Task 4, imagine opening and closing both fists or both feet | modeled below: **Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion)** | Runs 6, 10 and 14; 2 min each |

## Executed fist or feet movement, Tasks 1 and 3 (dataset label motion)

A target appears at the left or right edge of the screen, and the participant opens and closes the fist on that side until it disappears, then relaxes. In other runs the target appears at the top or bottom, and the participant opens and closes both fists (top) or both feet (bottom).

**In the study:** The EEG Motor Movement/Imagery Dataset recorded with BCI2000 (dataset on004362): six of the 14 runs, three of Task 1 and three of Task 3. The paper describes a BCI2000 application that matches these recordings but not this experiment.

**In the dataset:** [on004362](https://nemar.org/dataexplorer/detail?dataset_id=on004362) `motion`

### Relation to the catalog

**New variant of [Rhythmic Movement Task](../tasks/hedtsk_rhythmic_movement.md).** The catalog has no task of cued, executed limb movements recorded for their brain activity; Finger Tapping is the nearest Make a movement task, as in the Guttmann-Flury (2025) model. Here a screen target picks the fist, both fists or both feet, the hand is opened and closed until the target goes, and the measure is the EEG, not tapping rate or timing. It is the executed twin of the imagery runs.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | Make a movement | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Section III-B3, User Application Module: "an application for evaluating prospective users [37]"<br>References, [37]: "Mu and beta rhythm topographies during motor imagery and actual movements"<br>The participant really makes the movement on a cue and the EEG that goes with it is what is recorded; the movement does not express a choice. The paper says only that the user evaluation application asks for specific movements or imagery on a target; the movements themselves are from the README. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-repeated-movement">repeated movement</a> (default) | repeated movement | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Opening and closing a fist, or the feet, over and over until the target goes is the same simple movement repeated. |
| Rule: *What sets the timing of the movement?* | **<a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a>** | self paced (differs) | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The target's appearance starts the movement and its disappearance ends it; nothing sets the rate of opening and closing, so the participant moves at their own speed. The README does not say whether a rate was instructed. |
| Rule: *What decides which movement or target?* | **<a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a>** | fixed (differs) | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The side of the target picks the fist (left or right), or its place picks both fists or both feet (top or bottom). |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Each target is one trial: the participant moves until it disappears and then relaxes. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a>** | instructed emphasis (differs) | assumed | Neither the paper nor the dataset files mention payment, a reward, a score or an emphasis on speed; nothing is won or lost. |
| Phases | none | none | inferred | No practice, calibration or other phase is described in either source. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The cue is a target on the screen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | open (not compared) | assumed | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The README calls the cue a target at one edge of the screen and does not say what it looks like; a target drawn at the edge of a BCI2000 screen is taken to be a simple shape. The paper does not describe it either. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons (differs) | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Section III-B3, User Application Module: "In most present-day BCIs, the user application is presented visually on a computer screen"<br>The target appears on the screen. No response device is used: the movement itself, or its imagery, is what is recorded. The recording is not turned into anything the participant sees, so brain_computer_interface is not listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | blocked trials (differs) | inferred | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>The movement lasts until the target disappears, so the program sets the time of each trial. Within a run the two targets (left or right; top or bottom) are mixed, and each kind of run (fists left or right; both fists or both feet) is a run of its own. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Age column (source: dataset participants)<br>Experiment Protocol: "This data set consists of over 1500 one- and two-minute EEG recordings, obtained from 109 volunteers, as described below." (source: dataset readme)<br>The Age column of participants.tsv runs from 19 to 67 years for the 95 participants with a numeric age, so all three adult groups were tested. The README calls them volunteers and names no diagnosis. |

### Settings and material

**Material:** A target at the left, right, top or bottom edge of the screen that says which fist, both fists or both feet to open and close.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 per run (left or right fist in Task 1 and Task 2; both fists or both feet in Task 3 and Task 4) | targets | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min per run | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme) |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 26 | min of recording (2 x 1 min baseline + 12 x 2 min task runs), pauses between runs not stated | inferred | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>The README gives 14 runs: two of one minute and twelve of two minutes, which add to 26 minutes of recording. It does not say how long the pauses between runs were, so the whole session was longer by an unknown amount. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A target appears at the left or right edge of the screen (Task 1) or at the top or bottom (Task 3). | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| 2 | The participant opens and closes the fist on the target's side (Task 1), or both fists for a top target and both feet for a bottom target (Task 3), until the target disappears. | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>value, Levels: ""TASK1T1": "onset of the real motion of opening and closing the left fist when target appears on left side of screen"" (source: dataset sidecar) |
| 3 | The participant relaxes until the next target. | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Event codes: "corresponds to rest" (source: dataset readme)<br>value, Levels: ""TASK1T0": "Task 1 rest "" (source: dataset sidecar) |
| 4 | Nothing on the screen reflects the recorded EEG. | inferred | Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Section III-B3, User Application Module: "No feedback based on these features is provided to the user."<br>The paper says the user evaluation application, which asks for movements or imagery on a target, gives no feedback; the README does not mention feedback. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand moved: left fist, right fist (Task 1) | stated | Experiment Protocol, Task 1: "A target appears on either the left or the right side of the screen. The subject opens and closes the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme) |
| Limbs moved: both fists, both feet (Task 3) | stated | Experiment Protocol, Task 3: "A target appears on either the top or the bottom of the screen. The subject opens and closes either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| Run type: one fist at a time (Task 1), both fists or both feet (Task 3) | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>Experiment Protocol, summary of runs: "1. Baseline, eyes open ... 2. Baseline, eyes closed ... 3. Task 1 (open and close left or right fist) ... 4. Task 2 (imagine opening and closing left or right fist) ... 5. Task 3 (open and close both fists or both feet) ... 6. Task 4 (imagine opening and closing both fists or both feet)" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG during movement and rest, from which the signal features of the movement are evaluated | stated | Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Experiment Protocol: "Subjects performed different motor/imagery tasks while 64-channel EEG were recorded using the BCI2000 system" (source: dataset readme) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | catalog |  |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | catalog |  |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Section IV-B1, Sensorimotor Rhythms and Cursor Control: "these sensorimotor rhythms show amplitude increases and decreases that are related to sensory input and/or movement or movement imagery"<br>Each cue calls for a choice of limb and the start of its movement; the paper ties sensorimotor rhythms to movement. |

### Participants and recording

**Participants:** n = 109. 109 volunteers (dataset README). participants.tsv: 59 female, 42 male, 8 not given; 88 right-handed, 11 left-handed, 10 not given; ages 19 to 67 for the 95 with a numeric age. The paper does not describe these participants.

**Recorded:** EEG (64 channels, international 10-10 system, BCI2000)

### Game model limits

The rule answers say a simple movement is repeated, started and picked by a cue. They do not say that the cue picks a limb rather than a target to reach, or that both feet or both fists move together in Task 3; those are in the procedure.

### Notes

Every answer about what the participant did rests on the dataset README and events sidecar alone: the paper does not describe this experiment. The paper is the source only for the general description of its user evaluation application (movements or imagery on a target, no feedback) and for the EEG being evaluated, and that this dataset was made with that application is an inference. Not stated anywhere read: how long a target stays on, how long the rest between targets lasts, how many targets a run holds, whether the opening and closing has an instructed rate, whether the participant fixates, and the instructions' wording. The target's form is assumed. Dataset files that differ from the paper or from each other: the README (Acknowledgements) names NIH/NIBIB grants EB006356 and EB00856, while the paper's first-page footnote names grants HD30146 and EB00856 and German funders, which suggests the dataset was recorded under later funding than the paper (a guess); participants.tsv row sub-044 has n/a for Gender and M in the Age column.

## Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion)

A target appears at the left or right edge of the screen, and the participant imagines opening and closing the fist on that side until it disappears, then relaxes. In other runs the target appears at the top or bottom, and the participant imagines opening and closing both fists (top) or both feet (bottom).

**In the study:** The EEG Motor Movement/Imagery Dataset recorded with BCI2000 (dataset on004362): six of the 14 runs, three of Task 2 and three of Task 4. The paper describes a BCI2000 application that matches these recordings but not this experiment.

**In the dataset:** [on004362](https://nemar.org/dataexplorer/detail?dataset_id=on004362) `motion`

### Relation to the catalog

**Base form of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** Cued imagery of opening and closing a hand with no feedback is the base form; the Task 4 runs add imagery of both feet and of both fists, and several body parts are cued across the runs, which is the version Other Body Parts. The cue is a target at a screen edge rather than an arrow, and the imagery runs alternate with runs where the same movements are really made (the comparison condition the catalog names). The differences the checker finds are in the facets only: the target is taken as a shape, not a symbol; the screen is named; and the two targets are mixed within a run while the kinds of run are blocked.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-action">Imagine performing an action</a> | Imagine performing an action | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Section III-B3, User Application Module: "an application for evaluating prospective users [37]"<br>References, [37]: "Mu and beta rhythm topographies during motor imagery and actual movements"<br>The participant imagines a movement on a cue without making it, and the EEG during the imagery is what is recorded. The paper says only that the user evaluation application asks for movements or movement imagery on a target; the imagined movements are from the README. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-action-imagined-action-moving">moving</a> (default) | moving | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>value, Levels: ""TASK2T1": "onset of the imagined motion of opening and closing the left fist when target appears on left side of screen"" (source: dataset sidecar)<br>The imagined action is opening and closing a fist, both fists or both feet. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Each target is one trial: the participant imagines the movement until it disappears and then relaxes. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Neither the paper nor the dataset files mention payment, a reward, a score or an emphasis on speed; nothing is won or lost. |
| Phases | none | none | inferred | No practice, calibration or other phase is described in either source. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The cue is a target on the screen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | symbols (differs) | assumed | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>The README calls the cue a target at one edge of the screen and does not say what it looks like; a target drawn at the edge of a BCI2000 screen is taken to be a simple shape. The paper does not describe it either. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Section III-B3, User Application Module: "In most present-day BCIs, the user application is presented visually on a computer screen"<br>The target appears on the screen. No response device is used: the movement itself, or its imagery, is what is recorded. The recording is not turned into anything the participant sees, so brain_computer_interface is not listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>The movement lasts until the target disappears, so the program sets the time of each trial. Within a run the two targets (left or right; top or bottom) are mixed, and each kind of run (fists left or right; both fists or both feet) is a run of its own. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Age column (source: dataset participants)<br>Experiment Protocol: "This data set consists of over 1500 one- and two-minute EEG recordings, obtained from 109 volunteers, as described below." (source: dataset readme)<br>The Age column of participants.tsv runs from 19 to 67 years for the 95 participants with a numeric age, so all three adult groups were tested. The README calls them volunteers and names no diagnosis. |

### Settings and material

**Material:** A target at the left, right, top or bottom edge of the screen that says which fist, both fists or both feet to open and close.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 per run (left or right fist in Task 1 and Task 2; both fists or both feet in Task 3 and Task 4) | targets | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min per run | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme) |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 26 | min of recording (2 x 1 min baseline + 12 x 2 min task runs), pauses between runs not stated | inferred | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>The README gives 14 runs: two of one minute and twelve of two minutes, which add to 26 minutes of recording. It does not say how long the pauses between runs were, so the whole session was longer by an unknown amount. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A target appears at the left or right edge of the screen (Task 2) or at the top or bottom (Task 4). | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| 2 | The participant imagines opening and closing the fist on the target's side (Task 2), or both fists for a top target and both feet for a bottom target (Task 4), until the target disappears. | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme)<br>value, Levels: ""TASK2T1": "onset of the imagined motion of opening and closing the left fist when target appears on left side of screen"" (source: dataset sidecar) |
| 3 | The participant relaxes until the next target. | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme)<br>Event codes: "corresponds to rest" (source: dataset readme)<br>value, Levels: ""TASK2T0": "Task 2 rest"" (source: dataset sidecar)<br>value, Levels: ""TASK4T0": "Task 4 rest"" (source: dataset sidecar) |
| 4 | Nothing on the screen reflects the recorded EEG. | inferred | Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Section III-B3, User Application Module: "No feedback based on these features is provided to the user."<br>The paper says the user evaluation application, which asks for movements or imagery on a target, gives no feedback; the README does not mention feedback. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand imagined: left fist, right fist (Task 2) | stated | Experiment Protocol, Task 2: "A target appears on either the left or the right side of the screen. The subject imagines opening and closing the corresponding fist until the target disappears. Then the subject relaxes." (source: dataset readme) |
| Limbs imagined: both fists, both feet (Task 4) | stated | Experiment Protocol, Task 4: "A target appears on either the top or the bottom of the screen. The subject imagines opening and closing either both fists (if the target is on top) or both feet (if the target is on the bottom) until the target disappears. Then the subject relaxes." (source: dataset readme) |
| Run type: one fist at a time (Task 2), both fists or both feet (Task 4) | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>Experiment Protocol, summary of runs: "1. Baseline, eyes open ... 2. Baseline, eyes closed ... 3. Task 1 (open and close left or right fist) ... 4. Task 2 (imagine opening and closing left or right fist) ... 5. Task 3 (open and close both fists or both feet) ... 6. Task 4 (imagine opening and closing both fists or both feet)" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG during imagery and rest, from which the signal features of the imagery are evaluated | stated | Section III-B3, User Application Module: "In the user evaluation application, the user is instructed to perform specific movements or movement imagery when a specific target appears on the screen and the signal features associated with this movement or imagery are evaluated."<br>Experiment Protocol: "Subjects performed different motor/imagery tasks while 64-channel EEG were recorded using the BCI2000 system" (source: dataset readme) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | catalog |  |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |

### Participants and recording

**Participants:** n = 109. 109 volunteers (dataset README). participants.tsv: 59 female, 42 male, 8 not given; 88 right-handed, 11 left-handed, 10 not given; ages 19 to 67 for the 95 with a numeric age. The paper does not describe these participants.

**Recorded:** EEG (64 channels, international 10-10 system, BCI2000)

### Notes

Every answer about what the participant did rests on the dataset README and events sidecar alone: the paper does not describe this experiment. The paper is the source only for the general description of its user evaluation application (movements or imagery on a target, no feedback), and that this dataset was made with that application is an inference. Not stated anywhere read: how long a target stays on, how long the rest between targets lasts, how many targets a run holds, whether imagery was to be kinesthetic or visual, whether muscle activity was checked for movement, whether the participant fixates, and the instructions' wording. The target's form is assumed. Dataset files that differ from the paper or from each other: the README (Acknowledgements) names NIH/NIBIB grants EB006356 and EB00856, while the paper's first-page footnote names grants HD30146 and EB00856 and German funders; participants.tsv row sub-044 has n/a for Gender and M in the Age column.

## Baseline runs, eyes open and eyes closed (dataset label motion)

The participant sits for one minute with eyes open and then one minute with eyes closed while the EEG is recorded, with nothing to do.

**In the study:** The first two of the 14 runs of the EEG Motor Movement/Imagery Dataset (dataset on004362): one minute with eyes open, then one minute with eyes closed. The paper does not mention them.

**In the dataset:** [on004362](https://nemar.org/dataexplorer/detail?dataset_id=on004362) `motion`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-open and eyes-closed baselines at the start of the session. Each is one minute, shorter than the three to ten minutes the catalog names as typical.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>value, Levels: ""BASE1T0": "baseline (eyes open)", "BASE2T0": "baseline (eyes closed)"" (source: dataset sidecar)<br>Each baseline run has a set eye state and no target or task, so the participant holds an instructed state while the recording runs. The instruction itself is not given; that eyes were to be open in one run and closed in the other implies one was given. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>Each baseline is one unbroken minute of rest, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Neither the paper nor the dataset files mention payment, a reward, a score or an emphasis on speed; nothing is won or lost. |
| Phases | none | none | inferred | Nothing beyond the two runs is described. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Age column (source: dataset participants)<br>Experiment Protocol: "This data set consists of over 1500 one- and two-minute EEG recordings, obtained from 109 volunteers, as described below." (source: dataset readme)<br>The Age column of participants.tsv runs from 19 to 67 years for the 95 participants with a numeric age, so all three adult groups were tested. The README calls them volunteers and names no diagnosis. |

### Settings and material

**Material:** None: the participant rests with eyes open, then with eyes closed.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 | min per run (one eyes-open, one eyes-closed run) | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant rests with eyes open for one minute. | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>value, Levels: ""BASE1T0": "baseline (eyes open)", "BASE2T0": "baseline (eyes closed)"" (source: dataset sidecar) |
| 2 | The participant rests with eyes closed for one minute. | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>value, Levels: ""BASE1T0": "baseline (eyes open)", "BASE2T0": "baseline (eyes closed)"" (source: dataset sidecar) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, closed | stated | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>value, Levels: ""BASE1T0": "baseline (eyes open)", "BASE2T0": "baseline (eyes closed)"" (source: dataset sidecar) |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG at rest, as a baseline for the movement runs | inferred | Experiment Protocol: "Each subject performed 14 experimental runs: two one-minute baseline runs (one with eyes open, one with eyes closed), and three two-minute runs of each of the four following tasks:" (source: dataset readme)<br>Experiment Protocol: "Subjects performed different motor/imagery tasks while 64-channel EEG were recorded using the BCI2000 system" (source: dataset readme)<br>The README calls the runs baseline runs; it does not say how they were analysed. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 109. 109 volunteers (dataset README). participants.tsv: 59 female, 42 male, 8 not given; 88 right-handed, 11 left-handed, 10 not given; ages 19 to 67 for the 95 with a numeric age. The paper does not describe these participants.

**Recorded:** EEG (64 channels, international 10-10 system, BCI2000)

### Notes

The paper does not mention the baseline runs; this entry is modeled from the dataset README and events sidecar alone, and every answer rests on them. Not stated: the instruction given, whether a fixation mark was shown in the eyes-open run, and whether the participant sat or lay. Dataset files that differ from the paper or from each other: the README names NIH/NIBIB grants EB006356 and EB00856, the paper's footnote HD30146 and EB00856; the events sidecar tags both baseline codes with Participant-response although nothing is done in them; participants.tsv row sub-044 has M in the Age column.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion): 2 answers are still `assumed`
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion): 6 answers are `stated` only by a dataset file, not by the paper
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion): 5 differences from the base form of hedtsk_rhythmic_movement
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion):   rule pacing: 'cued_start', catalog 'self_paced'
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion):   rule selection: 'cued', catalog 'fixed'
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion):   motivator incentive: ['instructions_only'], catalog ['instructed_emphasis']
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion):   facet task_io_device: ['computer_screen'], catalog ['keys_or_buttons']
- Executed fist or feet movement, Tasks 1 and 3 (dataset label motion):   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['blocked_trials']
- Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion): 2 answers are still `assumed`
- Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion): 4 answers are `stated` only by a dataset file, not by the paper
- Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion): 2 differences from the base form of hedtsk_motor_imagery
- Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion):   facet stimulus_type: ['shapes'], catalog ['symbols']
- Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion):   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Baseline runs, eyes open and eyes closed (dataset label motion): 1 answers are still `assumed`
- Baseline runs, eyes open and eyes closed (dataset label motion): 1 answers are `stated` only by a dataset file, not by the paper
- Baseline runs, eyes open and eyes closed (dataset label motion): 0 differences from the base form of hedtsk_rest
