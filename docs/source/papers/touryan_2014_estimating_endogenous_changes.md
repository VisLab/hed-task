# Touryan et al. (2014)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Touryan, J., Apker, G., Lance, B. J., Kerick, S. E., Ries, A. J., &amp; McDowell, K. (2014). Estimating endogenous changes in task performance from EEG. Frontiers in Neuroscience, 8, 155.

**Paper:** DOI [10.3389/fnins.2014.00155](https://doi.org/10.3389/fnins.2014.00155); [full text read](https://doi.org/10.3389/fnins.2014.00155)

**Datasets:** NEMAR [on004118](https://nemar.org/dataexplorer/detail?dataset_id=on004118); OpenNeuro [ds004118](https://openneuro.org/datasets/ds004118); NEMAR [on004120](https://nemar.org/dataexplorer/detail?dataset_id=on004120); OpenNeuro [ds004120](https://openneuro.org/datasets/ds004120)

**Model file:** `data/paper_models/touryan_2014_estimating_endogenous_changes.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Material, online at the publisher; the paper refers to it for the temporal separation of the cross-validation sets. Not downloaded.
- **dataset readme calibration** (dataset file; full text, 2026-12-04): README.md of dataset on004118 (BCIT Calibration Driving, OpenNeuro ds004118); whole file read.
- **dataset readme baseline** (dataset file; full text, 2026-12-04): README.md of dataset on004120 (BCIT Baseline Driving, OpenNeuro ds004120); whole file read.
- **dataset sidecar calibration** (dataset file; full text, 2026-12-04): task-Drive_events.json of dataset on004118: event codes and HED definitions; whole file read.
- **dataset sidecar baseline** (dataset file; full text, 2026-12-04): task-DriveWithSpeedChange_events.json of dataset on004120: event codes and HED definitions; whole file read.
- **dataset participants** (dataset file; fragments, 2026-12-04): participants.tsv of datasets on004118 and on004120: counts of rows by site only.

**Tasks modeled:** Calibration driving task (dataset BCIT Calibration Driving, label Drive), Driving task (dataset BCIT Baseline Driving, label DriveWithSpeedChange), RSVP image triage task

## Session structure

**single multi-hour session.** One session: biographical information and cognitive and personality assessments; the 15-minute calibration drive, always first; then the driving task and the RSVP task, in an order that alternated across participants, each in six 10-minute blocks with fatigue questionnaires after every block.

**Order of the parts:** mixed. Methods: "All individuals participated in a single multi-hour session containing three phases and received compensation of $20 per hour." Methods: "The study design involved 3 tasks (Figure 1): calibration, driving, and rapid serial visual presentation (RSVP)." Methods: "The calibration session was always performed first but the order of the driving and RSVP alternated for each participant." Methods, Subjective measures: "In addition to biographical information, various cognitive and personality metrics were obtained, via standard questionnaires or timed assessments at the beginning of the experiment." Methods, Subjective measures: "The TIFS and KSS were administered once after the calibration task, after each 10 min block in the driving and RSVP tasks, and once at the end of the experiment." Initial setup: "This was followed by a practice session, to acclimate the subject to the driving simulator." (source: dataset readme baseline) Calibration is fixed first; driving and RSVP are counterbalanced, so the order is mixed. The practice drive is given only by the dataset README. The paper is inconsistent on the VAS-F: Methods says it was given after each of the three tasks, Results says at the beginning and after the driving and RSVP tasks.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | biographical information; cognitive and personality questionnaires and timed assessments (not analysed) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At the beginning of the experiment. The timed assessments are not named. |
| 2 | practice drive | not modeled here | Only in the dataset READMEs: 10-15 min until steering and speed control were stable and no motion sickness was reported; before EEG setup. |
| 3 | VAS-F fatigue scale | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Per Results, given at the beginning; per Methods, given after calibration instead. |
| 4 | calibration drive | modeled below: **Calibration driving task (dataset BCIT Calibration Driving, label Drive)** | 15 minutes, always first. |
| 5 | TIFS and KSS fatigue questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After calibration. |
| 6 | driving task | modeled below: **Driving task (dataset BCIT Baseline Driving, label DriveWithSpeedChange)** | Second or third; 6 x 10 min with about 1 min breaks; TIFS and KSS after each block, VAS-F after the task. |
| 7 | RSVP task | modeled below: **RSVP image triage task** | Second or third (alternating with driving); familiarization with target exemplars first; 6 x 10 min; TIFS and KSS after each block, VAS-F after the task. |
| 8 | TIFS and KSS fatigue questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Once at the end of the experiment. |

## Calibration driving task (dataset BCIT Calibration Driving, label Drive)

The participant sits at a driving simulator with a steering wheel and pedals; the car drives itself at a constant speed along a straight, empty highway in the right-hand lane. At random times the car is pushed to the left or the right, harder and harder until the participant steers against it, and the participant steers it back to the centre of the lane.

**In the study:** The first task of the single session, always performed first; 15 minutes.

**In the dataset:** [on004118](https://nemar.org/dataexplorer/detail?dataset_id=on004118) `Drive`

### Relation to the catalog

**New task.** No catalog task has the game type Keep control. The task is close to the lane-departure driving task of Cao et al. 2019 (another paper model): car speed held by the simulator, lane perturbations at random intervals, steering corrections.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-keep-control">Keep control</a> | inferred | Methods, Calibration: "Participants were asked to maintain the vehicle position within the current cruising lane by correcting for any perturbation or drift."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>The participant steers all the time to keep a simulated car in its lane, and at unpredictable times the car is pushed off course and the participant corrects. The measure is how well the car is kept in the lane. That is Keep control. |
| Rule: *What does the player keep under control?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-thing-vehicle">vehicle</a> (default) | stated | Methods, Calibration: "that utilized steering wheel and foot pedal controls"<br>Methods, Calibration: "In this task the vehicle was moving down a straight highway at a constant speed (computer controlled) in the rightmost lane."<br>A simulated car steered with a wheel. |
| Rule: *How many things, or quantities of one thing, does the player control at once?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-dimensions-one">one</a> (default) | stated | Methods, Calibration: "In this task the vehicle was moving down a straight highway at a constant speed (computer controlled) in the rightmost lane."<br>The participant only steers; the computer holds the speed. |
| Rule: *What makes keeping control hard?* | <a href="../tasks/vocabulary.html#rule-keep-control-challenge-disturbances">disturbances</a> | stated | Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Calibration: "The simulated environment was minimal and included no traffic or scenery in order to induce boredom and task fatigue."<br>Lateral perturbations at random intervals push the car off course and the participant corrects. There is no traffic or scenery, so nothing else has to be dealt with. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods: "All individuals participated in a single multi-hour session containing three phases and received compensation of $20 per hour."<br>Nothing is won or lost in the task; the hourly payment is for taking part and is not a motivator. The rumble-strip noise is recorded under feedback. |
| Phases | none | inferred | The paper calls this task calibration, and the session's three tasks 'phases', but it is not the vocabulary's calibration phase: no decoder or system is set up from it for a phase that acts on the recorded signals, and the regression models in the paper are built from the driving task's own blocks. Within the task there is one 15-minute block with no parts. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Fig. 1 caption: "(B) Screenshot of driving simulator."<br>Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>The road is seen on a screen; the rumble-strip noise is heard. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a> | inferred | Methods, Calibration: "In this task the vehicle was moving down a straight highway at a constant speed (computer controlled) in the rightmost lane."<br>Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>A rendered highway seen from the driver's seat is a scene; rumble-strip noise is a machine-like sound. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-vehicle-controls">vehicle controls</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Calibration: "that utilized steering wheel and foot pedal controls"<br>Methods, Driving: "Current vehicle speed was indicated by a digital speedometer at the bottom of the screen."<br>The driver steers with a steering wheel, which vehicle_controls covers; the pedals were present but the speed was computer controlled, which the rule controlled_dimensions records. The kind of screen is not stated; the driving task's description mentions 'the screen', and computer_screen is inferred. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Methods, Calibration: "The calibration task consisted of a single 15 min block and was designed for the acquisition of EEG baseline activity."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Behavioral measures: "During the driving simulator task, various vehicle state measures were acquired at 100 Hz."<br>One unbroken 15-minute drive with the vehicle state logged throughout. There are no trials, so interleaved_trials does not apply; left and right perturbations are mixed at random within the drive, which is recorded under manipulations. |
| Facet: Feedback | no value fits | stated | Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>The paper calls the rumble-strip noise feedback, but it comes only when the car drifts far beyond the road edge; it is not trial, block or continuous feedback. See not_in_vocabulary. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | Methods, Calibration: "The simulated environment was minimal and included no traffic or scenery in order to induce boredom and task fatigue."<br>A simulated highway shown on a screen, which the participant is driven along and steers on. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods: "They ranged in age from 21 to 57"<br>Ages 21 to 57 span the young-adult and adult ranges; no version for a clinical group is described. |

### Settings and material

**Material:** A simulated straight highway with no traffic or scenery, seen from the driver's seat of a car that drives itself at a constant speed in the right-hand lane and is pushed left or right at random.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 15 | min, one block | stated | Methods, Calibration: "The calibration task consisted of a single 15 min block and was designed for the acquisition of EEG baseline activity." |
| <a href="../tasks/vocabulary.html#setting-disturbance-interval">disturbance interval</a> | at least 8 | s back in the lane before the next perturbation can start; the intervals are otherwise random | stated | Methods, Calibration: "The perturbations would only resume once the vehicle was back in the cruising lane for at least 8 s."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits at a driving simulator with a steering wheel and foot pedals; the car moves down a straight, empty highway at a constant, computer-controlled speed in the right-hand lane. | stated | Methods, Calibration: "that utilized steering wheel and foot pedal controls"<br>Methods, Calibration: "In this task the vehicle was moving down a straight highway at a constant speed (computer controlled) in the rightmost lane."<br>Methods, Calibration: "The simulated environment was minimal and included no traffic or scenery in order to induce boredom and task fatigue." |
| 2 | The participant keeps the car in the lane by correcting any drift or perturbation. | stated | Methods, Calibration: "Participants were asked to maintain the vehicle position within the current cruising lane by correcting for any perturbation or drift." |
| 3 | At a random moment the car is pushed to the left or the right, more and more strongly until the participant steers against it by more than 4 degrees; then the push stops and the participant brings the car back to the centre of the lane. | stated | Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Calibration: "The strength of the perturbation increased until a corrective steering adjustment ... was made at which point the perturbation ceased, allowing the participant to return the vehicle to the center of the rightmost lane."<br>hed_defs, course_correction: "Course correction has been detected because the vehicle has a heading error of more than 5.1566 degrees from the forward direction or the driver is steering away from the perturbation with a steering angle of more than 4 degrees." (source: dataset sidecar calibration) |
| 4 | The next perturbation can come only after the car has been back in the lane for at least 8 s. | stated | Methods, Calibration: "The perturbations would only resume once the vehicle was back in the cruising lane for at least 8 s." |
| 5 | If the car drifts far beyond the edge of the road, the participant hears rumble-strip noise. | stated | Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)." |
| 6 | The drive lasts one 15-minute block. | stated | Methods, Calibration: "The calibration task consisted of a single 15 min block and was designed for the acquisition of EEG baseline activity." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Perturbation direction: left, right | stated | Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG recorded as baseline activity | stated | Methods, Calibration: "The calibration task consisted of a single 15 min block and was designed for the acquisition of EEG baseline activity." |
| Vehicle state, logged at 100 Hz (stated for the driving simulator task; whether it was analysed for calibration is not said) | inferred | Methods, Behavioral measures: "During the driving simulator task, various vehicle state measures were acquired at 100 Hz."<br>The sentence speaks of the driving simulator task; the calibration task runs on the same simulator, but the paper reports no behavioural result for it. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Introduction: "These effects can be particularly pronounced for tasks that require sustained levels of attention"<br>Methods, Calibration: "The simulated environment was minimal and included no traffic or scenery in order to induce boredom and task fatigue."<br>The environment is kept minimal to induce boredom and fatigue, and the introduction ties such effects to tasks that need sustained attention. |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Keeping the car in the lane and correcting perturbations with the steering wheel. |

### Participants and recording

**Participants:** n = 25. Twenty-five participants recruited from the general population, aged 21 to 57 (mean 34.6), ten males; 21 right-handed, two left-handed, two ambidextrous; $20 per hour. The same participants did all three tasks.

**Recorded:** EEG (256 scalp electrodes, BioSemi Active Two, 1024 Hz), EOG (outer canthus, above and below the right eye)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet feedback | `limit_warning` | A signal given only when control crosses a limit, such as rumble-strip noise when a simulated vehicle leaves the road. It is not right-or-wrong after each trial, not a score after a run, and not a display updated all the time. | Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)." |

### Game model limits

The rumble-strip noise comes only when the car has drifted far beyond the edge of the road, which is not feedback on each trial, on a block or all the time, so the model gives no feedback value for it (proposed value of the facet feedback: limit_warning). The rule answers also do not say how strong the pushes are or how often they come, which is only in the settings.

### Notes

Not stated in the paper: the vehicle's speed, the size and rate of the perturbations (only 'random intervals' and the 8 s rule), the instruction wording, the display (one screen, its size), and whether calibration data entered any analysis; the abstract and results report no calibration result. The paper calls the session's three tasks 'phases'; none is the vocabulary's calibration phase. Challenge rule and settings against other driving studies: challenge is disturbances here, in the driving task, in Cao et al. 2019, and would be the same in the BCIT Speed Control and Traffic Complexity studies (on004122, on004123, which the paper does not cover). Steering-only and steering-and-speed control are told apart by the rule controlled_dimensions. The settings disturbance_interval, disturbance_size and travel_speed hold the rate and size of the perturbations and the vehicle speed. There is no setting for visual or traffic complexity, and challenge takes one value, so traffic to avoid on top of perturbations could not be coded as both disturbances and hazards_and_goals. So the challenge rule and the settings are not enough to tell this task from traffic-complexity driving studies; cruise against manual speed control is told by controlled_dimensions. Dataset files that differ from the paper: (1) on004120 README.md:58-59 says the Baseline Driving task was counterbalanced with a Guard Duty task (README.md:88-89 names Basic or Advanced Guard Duty); the paper says the driving task alternated with an RSVP image task. (2) on004120 README.md:69-71 gives Visual Complexity (high vs. low) and Perturbation Frequency (high vs. low) as independent variables for the Teledyne (T2) site, and task-DriveWithSpeedChange_events.json:16 and :73 define a 2 by 2 visual complexity x perturbation rate design; the paper describes a minimal environment with no traffic or scenery and no such factor. (3) task-DriveWithSpeedChange_events.json:24-25 has near-miss and collision events with obstacles; the paper says there was no traffic. (4) on004118 README.md:36-41 and on004120 README.md:37-41 say subjects were APG scientists and engineers or local college students; the paper says recruited from the general population, aged 21 to 57. (5) on004118 participants.tsv has 155 participants and on004120 participants.tsv 108 (three sites); the paper has 25. (6) on004118 README.md:26-27 says sites T1 and T2 used 64-channel EEG and only T3 256 channels, and dataset_description.json (Acknowledgments) says the experiments were performed at Teledyne (T2); the paper reports 256 electrodes. Which site the paper's 25 participants came from is not stated. (7) task-Drive_events.json:50 (on004118) defines a course correction as a heading error over 5.1566 degrees or a steering angle over 4 degrees; the paper says the perturbation stops at a corrective steering adjustment greater than 4 degrees. (8) The READMEs (on004118 README.md:49-51, on004120 README.md:49-53) describe a 10-15 minute practice drive before recording, which the paper does not mention; and both list reaction time to perturbations as a dependent variable (on004118 README.md:65, on004120 README.md:73), which the paper does not analyse.

## Driving task (dataset BCIT Baseline Driving, label DriveWithSpeedChange)

The same simulated drive as the calibration task, but the participant now also controls the speed with the accelerator and brake, keeping to speed-limit signs of 25 or 45 mph shown along the road and reading a digital speedometer, while steering the car back into the lane after each random push. Six 10-minute blocks with short breaks.

**In the study:** The second or third task of the session (order of driving and RSVP alternated across participants); 6 blocks of 10 minutes.

**In the dataset:** [on004120](https://nemar.org/dataexplorer/detail?dataset_id=on004120) `DriveWithSpeedChange`

### Relation to the catalog

**New task.** No catalog task has the game type Keep control. It differs from this paper's calibration task only in that the driver also controls speed, which the vocabulary cannot say (see not_in_vocabulary).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-keep-control">Keep control</a> | inferred | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Driving: "Participants were asked to maintain both the vehicle position and speed."<br>The participant steers and controls speed all the time to keep the car in its lane at the posted speed, and corrects the perturbations as they come. That is Keep control. |
| Rule: *What does the player keep under control?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-thing-vehicle">vehicle</a> (default) | stated | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>A simulated car with steering wheel, accelerator and brake. |
| Rule: *How many things, or quantities of one thing, does the player control at once?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-dimensions-several">several</a> | stated | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Driving: "Participants were asked to maintain both the vehicle position and speed."<br>The participant steers and also sets the speed with the accelerator and brake, keeping to the posted limit. |
| Rule: *What makes keeping control hard?* | <a href="../tasks/vocabulary.html#rule-keep-control-challenge-disturbances">disturbances</a> | inferred | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Driving: "Again, the simulated environment was minimal and included no traffic or scenery."<br>The task is the calibration task with speed control added, so the random lateral perturbations remain; there is no traffic or scenery. Keeping the posted speed is also a set value to hold (hold_steady), but the rule takes one value and the perturbations are what is arranged to push the car off course. That the participant also controls speed is said by the rule controlled_dimensions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods: "All individuals participated in a single multi-hour session containing three phases and received compensation of $20 per hour."<br>Nothing is won or lost in the task; the hourly payment is for taking part and is not a motivator. |
| Phases | none | inferred | Six blocks of the same drive, with no parts that differ. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | inferred | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>The road, signs and speedometer are seen; the rumble-strip noise of the calibration task is taken to apply, since the driving task is described as the calibration task with speed control added. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a> | inferred | Methods, Driving: "Current vehicle speed was indicated by a digital speedometer at the bottom of the screen."<br>Methods, Driving: "Speed limit signs were posted at regular intervals with values of either 25 or 45 miles per hour."<br>Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>A rendered highway (scenes); the digital speedometer and the values on the speed-limit signs (numbers); rumble-strip noise (nonvocal_sounds), inferred from the calibration task. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-vehicle-controls">vehicle controls</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Driving: "Current vehicle speed was indicated by a digital speedometer at the bottom of the screen."<br>Methods, Calibration: "that utilized steering wheel and foot pedal controls"<br>A steering wheel and accelerator and brake pedals are stated, which vehicle_controls covers; the paper says only 'the screen', so computer_screen is inferred. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Methods, Driving: "The driving task consisted of 6 blocks of 10 min each with breaks of approximately one minute between blocks."<br>Methods, Behavioral measures: "During the driving simulator task, various vehicle state measures were acquired at 100 Hz."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Each 10-minute block is an unbroken drive with the vehicle state logged throughout; there are no trials, so interleaved_trials does not apply; left and right perturbations and the two speed limits vary within the drive, which is recorded under manipulations. The blocks do not hold different conditions, so blocked_trials is not given. |
| Facet: Feedback | no value fits | inferred | Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)."<br>Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>The rumble-strip noise of the calibration task is taken to apply. The speedometer shows the controlled state, not how well the participant is doing against a target. See not_in_vocabulary. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | Methods, Driving: "Again, the simulated environment was minimal and included no traffic or scenery."<br>The same simulated highway, shown on a screen, which the participant drives along. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods: "They ranged in age from 21 to 57"<br>Ages 21 to 57 span the young-adult and adult ranges; no version for a clinical group is described. |

### Settings and material

**Material:** The calibration task's empty, straight simulated highway with random left or right perturbations, plus speed-limit signs of 25 or 45 mph at regular intervals and a digital speedometer at the bottom of the screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per block, 6 blocks, about 60 min of driving in all, breaks of about 1 min | stated | Methods, Driving: "The driving task consisted of 6 blocks of 10 min each with breaks of approximately one minute between blocks." |
| <a href="../tasks/vocabulary.html#setting-travel-speed">travel speed</a> | 25 or 45 | mph, posted speed limits the driver keeps to | stated | Methods, Driving: "Speed limit signs were posted at regular intervals with values of either 25 or 45 miles per hour."<br>Methods, Driving: "Participants were asked to maintain both the vehicle position and speed." |
| <a href="../tasks/vocabulary.html#setting-disturbance-interval">disturbance interval</a> | at least 8 | s back in the lane before the next perturbation (from the calibration task) | inferred | Methods, Calibration: "The perturbations would only resume once the vehicle was back in the cruising lane for at least 8 s."<br>Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Stated for the calibration task; the driving task is described as the same task with speed control added. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant drives the simulated car along the same straight, empty highway as in the calibration task, now controlling the speed with the accelerator and brake pedals as well as steering. | stated | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Driving: "Again, the simulated environment was minimal and included no traffic or scenery." |
| 2 | The participant keeps the car in the right-hand lane and at the posted speed: signs of 25 or 45 mph appear at regular intervals and a digital speedometer at the bottom of the screen shows the current speed. | stated | Methods, Driving: "Participants were asked to maintain both the vehicle position and speed."<br>Methods, Driving: "Speed limit signs were posted at regular intervals with values of either 25 or 45 miles per hour."<br>Methods, Driving: "Current vehicle speed was indicated by a digital speedometer at the bottom of the screen." |
| 3 | At random moments the car is pushed left or right and the participant steers it back to the lane centre; the next push comes only after at least 8 s back in the lane. | inferred | Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Calibration: "The perturbations would only resume once the vehicle was back in the cruising lane for at least 8 s."<br>The perturbations are described for the calibration task; the driving task is the same task with speed control added. |
| 4 | The drive is run in 6 blocks of 10 minutes with breaks of about a minute; the participant knows how many blocks there are, and fills in the fatigue questionnaires after each block. | stated | Methods, Driving: "The driving task consisted of 6 blocks of 10 min each with breaks of approximately one minute between blocks."<br>Results, Subjective measures: "In the beginning of the experiment, participants were informed how many blocks would be included in each task."<br>Methods, Subjective measures: "The TIFS and KSS were administered once after the calibration task, after each 10 min block in the driving and RSVP tasks, and once at the end of the experiment." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Perturbation direction: left, right | inferred | Methods, Calibration: "At random intervals a lateral perturbation to the right or left was applied to the vehicle, causing it to begin to veer off course."<br>Methods, Driving: "This task was similar to the calibration task except that participants were now given control over the vehicle speed via accelerator and brake pedals."<br>Stated for the calibration task. |
| Posted speed limit: 25 mph, 45 mph | stated | Methods, Driving: "Speed limit signs were posted at regular intervals with values of either 25 or 45 miles per hour." |
| Time on task: across six 10-minute blocks and within each block (not a designed factor, but what the study measures) | inferred | Abstract: "These findings illustrate the potential for modeling time-on-task decrements in performance from concurrent measures of neural activity."<br>Methods, Calibration: "The simulated environment was minimal and included no traffic or scenery in order to induce boredom and task fatigue."<br>Time on task is analysed as the source of fatigue; it is not a condition the experimenters set. |

| Measurement | Basis | Evidence |
|---|---|---|
| Absolute lane deviation (distance of the car from the lane centre), from the vehicle state logged at 100 Hz, smoothed with a 90 s mean filter | stated | Methods, Behavioral measures: "During the driving simulator task, various vehicle state measures were acquired at 100 Hz."<br>Methods, Behavioral measures: "Since the task objective was to maintain vehicle position within the rightmost lane, lane deviation"<br>Results, Behavioral measures: "For simplicity we used absolute lane deviation as a general proxy for driver performance and level of alertness" |
| EEG log power spectra, used to estimate lane deviation with regression models | stated | Abstract: "Specifically, we used EEG log power spectra and sequential forward floating selection (SFFS) to estimate endogenous changes in behavior in both a simulated driving task and a perceptual discrimination task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Introduction: "These effects can be particularly pronounced for tasks that require sustained levels of attention"<br>Introduction: "To accomplish this, we designed a study in which participants engaged in both a monotonous driving task and a prolonged rapid serial visual presentation (RSVP) task."<br>A monotonous drive chosen to produce time-on-task decrements, which the introduction ties to tasks that need sustained attention. |
| [Alerting](../processes/selective_and_sustained_attention.md#hed-alerting) | coder | Results, Behavioral measures: "For simplicity we used absolute lane deviation as a general proxy for driver performance and level of alertness"<br>Lane deviation is used as a proxy for the level of alertness. |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Steering and pedal control to hold lane and speed. |

### Participants and recording

**Participants:** n = 25. The same 25 participants as the calibration task (general population, aged 21 to 57, ten males). All 25 are included in the analysis; participant S25 has 5 driving blocks (the last was lost to a data acquisition malfunction, Fig. 8 caption).

**Recorded:** EEG (256 scalp electrodes, BioSemi Active Two, 1024 Hz; analysed as a 32-channel montage of neighbourhood averages), EOG (outer canthus, above and below the right eye), Vehicle state from the simulator, 100 Hz

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet feedback | `limit_warning` | A signal given only when control crosses a limit, such as rumble-strip noise when a simulated vehicle leaves the road. It is not right-or-wrong after each trial, not a score after a run, and not a display updated all the time. | Methods, Calibration: "If the vehicle drifted far beyond the edge of the simulated roadway, participants would receive audible feedback (i.e., rumble strip noise)." |

### Game model limits

The rumble-strip noise is taken over from the calibration task and comes only when the car has drifted far beyond the edge of the road, which is not feedback on each trial, on a block or all the time, so the model gives no feedback value for it (proposed value of the facet feedback: limit_warning). The speedometer shows the state that is controlled and not how well the participant does against a target.

### Notes

Inferred from 'similar to the calibration task': the perturbations, the 8 s rule and the rumble-strip noise, which are described only for calibration. Not stated: the instruction wording beyond maintaining position and speed, how the perturbations relate to speed, whether speed-keeping was measured (only lane deviation is analysed), and how the speed-limit changes were scheduled beyond 'regular intervals'. The paper found no significant increase in mean lane deviation across blocks but a steeper rise within later blocks. Challenge rule and settings against other driving studies: the only difference from the calibration task (speed control) is carried by the rule controlled_dimensions and the setting travel_speed. BCIT Speed Control (on004122, cruise vs. manual, stronger and more frequent perturbations) and Traffic Complexity (on004123, pedestrians and traffic, perturbation frequency) would code with the same game type and challenge value; perturbation frequency and strength would go under disturbance_interval and disturbance_size, and visual complexity has no setting. So the challenge rule alone does not tell these driving studies apart; controlled_dimensions and the settings do so in part. The README files of on004121, on004122 and on004123 name this paper but describe other tasks (Mind Wandering with audio, Speed Control A/B of 45 minutes, Traffic Complexity with pedestrians and traffic) that the paper does not cover. Dataset files that differ from the paper: (1) on004120 README.md:58-59 says the Baseline Driving task was counterbalanced with a Guard Duty task (README.md:88-89 names Basic or Advanced Guard Duty); the paper says the driving task alternated with an RSVP image task. (2) on004120 README.md:69-71 gives Visual Complexity (high vs. low) and Perturbation Frequency (high vs. low) as independent variables for the Teledyne (T2) site, and task-DriveWithSpeedChange_events.json:16 and :73 define a 2 by 2 visual complexity x perturbation rate design; the paper describes a minimal environment with no traffic or scenery and no such factor. (3) task-DriveWithSpeedChange_events.json:24-25 has near-miss and collision events with obstacles; the paper says there was no traffic. (4) on004118 README.md:36-41 and on004120 README.md:37-41 say subjects were APG scientists and engineers or local college students; the paper says recruited from the general population, aged 21 to 57. (5) on004118 participants.tsv has 155 participants and on004120 participants.tsv 108 (three sites); the paper has 25. (6) on004118 README.md:26-27 says sites T1 and T2 used 64-channel EEG and only T3 256 channels, and dataset_description.json (Acknowledgments) says the experiments were performed at Teledyne (T2); the paper reports 256 electrodes. Which site the paper's 25 participants came from is not stated. (7) task-Drive_events.json:50 (on004118) defines a course correction as a heading error over 5.1566 degrees or a steering angle over 4 degrees; the paper says the perturbation stops at a corrective steering adjustment greater than 4 degrees. (8) The READMEs (on004118 README.md:49-51, on004120 README.md:49-53) describe a 10-15 minute practice drive before recording, which the paper does not mention; and both list reaction time to perturbations as a dependent variable (on004118 README.md:65, on004120 README.md:73), which the paper does not analyse.

## RSVP image triage task

Colour photographs of indoor and outdoor scenes flash one after another at the same place, five per second, for 10 minutes at a time. Before each block the participant is told which kind of object to look for (stairs, containers, posters, chairs or doors) and presses a button only on seeing a scene that holds one; every 10 s a blank screen with the word 'blink' gives a chance to blink.

**In the study:** The second or third task of the session (order of driving and RSVP alternated across participants); 6 blocks of 10 minutes. Not in datasets on004118 or on004120.

### Relation to the catalog

**New variant of [Rapid Serial Visual Presentation Task](../tasks/hedtsk_rapid_serial_visual_presentation.md).** The nearest variants are Rapid Scene Categorization (scenes, detect a target category) and RSVP Image Triage (BCI) (no button press). This is image triage with a button press on every target, in long 10-minute blocks with a different target class and target probability in each block, run to produce time-on-task decrements. Not an attentional-blink stream: there is no second target.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class."<br>Each image is checked against an instructed rule (does it hold an object of the current target class) and a button is pressed when it does. The answer depends only on the image and the rule. |
| Rule: *What competes with the correct response?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default)** | neighbouring items (differs) | inferred | Methods, RSVP: "The images were presented at 5 Hz (200 ms per image)"<br>The paper does not treat the images around a target as competing with it, and there is one target at a time; the catalog codes RSVP as neighbouring_items for attentional-blink streams, where a first target competes with a second. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, RSVP: "Before each block participants were instructed as to the class of target objects for that block. The target classes for this experiment were: stair, container, poster, chair, and door."<br>The target class is given once before each block, not before each image; the 'blink' screen is not a cue for a target. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class."<br>Each image is judged against the target class, which is the rule itself, not against an earlier item. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class."<br>A press is called for on every target; the non-target images are the background stream at five per second, not no-go trials, and there is no signal to stop. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>** | identify (differs) | stated | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class."<br>Press when an object of the target class is there. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, RSVP: "Before each block participants were instructed as to the class of target objects for that block. The target classes for this experiment were: stair, container, poster, chair, and door." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, RSVP: "Before each block participants were instructed as to the class of target objects for that block. The target classes for this experiment were: stair, container, poster, chair, and door."<br>Within a block the target class stays the same. It changes between blocks with an instruction before each block; that change is recorded as a manipulation, not as switching on cue during play. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-rapid-stream">rapid stream</a> | rapid stream | stated | Methods, RSVP: "The images were presented at 5 Hz (200 ms per image)"<br>Five images per second at one place. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, RSVP: "In addition to target class, target probability varied across each block. Six target probability values (0.01, 0.03, 0.05, 0.07, 0.09, and 0.11), one for each block, were randomly assigned at the beginning of the task."<br>Target probability is 0.01 to 0.11 per block. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods: "All individuals participated in a single multi-hour session containing three phases and received compensation of $20 per hour."<br>Nothing is won or lost in the task; the hourly payment is for taking part. No emphasis on speed or accuracy is described. |
| Phases | none | none | inferred | Familiarization with target exemplars comes before the task and is placed in the session; the six blocks have no parts that differ in kind. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, RSVP: "This task consisted of a rapid presentation of color photographs" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | numbers, letters (differs) | stated | Methods, RSVP: "of indoor and outdoor scenes"<br>Methods, RSVP: "Every 10 s a blank screen with the word"<br>Photographs of indoor and outdoor scenes; the word 'blink' on a blank screen every 10 s. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class."<br>The paper says only 'a button'; a button box and a screen are inferred. The device is not named. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, RSVP: "The images were presented at 5 Hz (200 ms per image)"<br>Methods, RSVP: "In addition to target class, target probability varied across each block. Six target probability values (0.01, 0.03, 0.05, 0.07, 0.09, and 0.11), one for each block, were randomly assigned at the beginning of the task."<br>Images come at a fixed 200 ms pace; target class and target probability are each set per block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods: "They ranged in age from 21 to 57"<br>Ages 21 to 57 span the young-adult and adult ranges; no version for a clinical group is described. |

### Settings and material

**Material:** Colour photographs (512 x 662 pixels, about 9 degrees of visual angle) of indoor and outdoor scenes containing only inanimate objects, some with an object of the target class (stair, container, poster, chair, door); a blank screen with the word 'blink' every 10 s.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 5 | images per second | stated | Methods, RSVP: "The images were presented at 5 Hz (200 ms per image)" |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.01, 0.03, 0.05, 0.07, 0.09 or 0.11 | one value per block, randomly assigned | stated | Methods, RSVP: "In addition to target class, target probability varied across each block. Six target probability values (0.01, 0.03, 0.05, 0.07, 0.09, and 0.11), one for each block, were randomly assigned at the beginning of the task." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per block, 6 blocks | stated | Methods, RSVP: "The RSVP task consisted of 6 blocks of 10 min each (to mirror the driving task)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task, the participant is shown example images of each target class. | stated | Methods, RSVP: "Before the task began, participants were familiarized with exemplars from each target class." |
| 2 | Before each block, the participant is told which class of object is the target for that block. | stated | Methods, RSVP: "Before each block participants were instructed as to the class of target objects for that block. The target classes for this experiment were: stair, container, poster, chair, and door." |
| 3 | Scene photographs appear one after another at the same place, each for 200 ms (5 per second), for 10 minutes. | stated | Methods, RSVP: "This task consisted of a rapid presentation of color photographs"<br>Methods, RSVP: "The images were presented at 5 Hz (200 ms per image)"<br>Methods, RSVP: "The RSVP task consisted of 6 blocks of 10 min each (to mirror the driving task)." |
| 4 | The participant presses a button only on seeing an object of the current target class. | stated | Methods, RSVP: "During the RSVP, participants were instructed to press a button only when they saw an object from the current target class." |
| 5 | Every 10 s a blank screen with the word 'blink' gives the participant a chance to blink without missing an image. | stated | Methods, RSVP: "Every 10 s a blank screen with the word"<br>Methods, RSVP: "was presented to give participants a chance to blink without missing stimuli." |
| 6 | Six blocks are run, with the fatigue questionnaires after each block; the sixth block repeats the first block's target class. | stated | Methods, RSVP: "The RSVP task consisted of 6 blocks of 10 min each (to mirror the driving task)."<br>Methods, RSVP: "however, the last block (block six) always had the same target class as the first block."<br>Methods, Subjective measures: "The TIFS and KSS were administered once after the calibration task, after each 10 min block in the driving and RSVP tasks, and once at the end of the experiment." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target class: stair, container, poster, chair, door (one per block, random order; block 6 repeats block 1) | stated | Methods, RSVP: "Before each block participants were instructed as to the class of target objects for that block. The target classes for this experiment were: stair, container, poster, chair, and door."<br>Methods, RSVP: "The order of the target classes was randomly chosen for each participant"<br>Methods, RSVP: "however, the last block (block six) always had the same target class as the first block." |
| Target probability: 0.01, 0.03, 0.05, 0.07, 0.09, 0.11 (one per block, random) | stated | Methods, RSVP: "In addition to target class, target probability varied across each block. Six target probability values (0.01, 0.03, 0.05, 0.07, 0.09, and 0.11), one for each block, were randomly assigned at the beginning of the task." |
| Time on task: across and within six 10-minute blocks (not a designed factor, but what the study measures) | inferred | Introduction: "To accomplish this, we designed a study in which participants engaged in both a monotonous driving task and a prolonged rapid serial visual presentation (RSVP) task."<br>Time on task is analysed as the source of fatigue; it is not a condition the experimenters set. |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy (hit rate), normalized for the perceptual difficulty of each target image (per Methods; Results also says for target probability) | stated | Methods, Behavioral measures: "During the RSVP task, participants pressed a button only when they saw a target object. Accuracy, reaction time (RT) and press duration were determined from this button response."<br>Methods, Behavioral measures: "Specifically, average accuracy, RT, and duration were calculated for each target image across all participants (grand average)."<br>Methods, Behavioral measures: "Using the inverse of these slopes, we adjusted both RT and duration as a function of target probability, on a block-by-block basis."<br>Results, Behavioral measures: "To accomplish this we normalized the behavior (accuracy, RT, and duration) for perceptual difficulty and target probability."<br>The Methods adjust only RT and duration for target probability; the Results sentence says all three measures were normalized for both. The paper is inconsistent. |
| Response time from target onset, normalized for perceptual difficulty and adjusted for target probability | stated | Methods, Behavioral measures: "During the RSVP task, participants pressed a button only when they saw a target object. Accuracy, reaction time (RT) and press duration were determined from this button response."<br>Methods, Behavioral measures: "Using the inverse of these slopes, we adjusted both RT and duration as a function of target probability, on a block-by-block basis." |
| Button press duration, normalized for perceptual difficulty and adjusted for target probability | stated | Methods, Behavioral measures: "During the RSVP task, participants pressed a button only when they saw a target object. Accuracy, reaction time (RT) and press duration were determined from this button response."<br>Methods, Behavioral measures: "Using the inverse of these slopes, we adjusted both RT and duration as a function of target probability, on a block-by-block basis." |
| False alarm rate | stated | Methods, Behavioral measures: "this assignment process was only used to determine the false alarm rate." |
| EEG log power spectra, used to estimate the three behavioural measures | stated | Abstract: "Specifically, we used EEG log power spectra and sequential forward floating selection (SFFS) to estimate endogenous changes in behavior in both a simulated driving task and a perceptual discrimination task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Introduction: "These effects can be particularly pronounced for tasks that require sustained levels of attention"<br>Introduction: "To accomplish this, we designed a study in which participants engaged in both a monotonous driving task and a prolonged rapid serial visual presentation (RSVP) task."<br>A prolonged RSVP task chosen to produce time-on-task decrements. |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | catalog | Deciding whether a scene holds an object of the target class. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Abstract: "Specifically, we used EEG log power spectra and sequential forward floating selection (SFFS) to estimate endogenous changes in behavior in both a simulated driving task and a perceptual discrimination task."<br>The paper calls it a perceptual discrimination task. |

### Participants and recording

**Participants:** n = 25. The same 25 participants as the driving tasks (general population, aged 21 to 57, ten males).

**Recorded:** EEG (256 scalp electrodes, BioSemi Active Two, 1024 Hz; analysed as a 32-channel montage of neighbourhood averages), EOG (outer canthus, above and below the right eye), Button presses

### Notes

Not stated: the response device (only 'a button'), any feedback, any emphasis on speed or accuracy (the Discussion mentions a speed-accuracy tradeoff), the number of images per block, whether the 'blink' screen is counted as part of the 10 s, and how many target images each class had. Before the analyses, accuracy, RT and duration were normalized for the perceptual difficulty of each target image, and RT and duration were adjusted for target probability (per Methods; the Results say all three were normalized for both). This task is not in datasets on004118 or on004120; the on004120 README names a Guard Duty task as the task counterbalanced with driving (README.md:58-59), which differs from the paper. Timing: stimulus duration 200 ms per image.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Calibration driving task (dataset BCIT Calibration Driving, label Drive): 1 answers have no value that fits
- Driving task (dataset BCIT Baseline Driving, label DriveWithSpeedChange): 1 answers have no value that fits
- RSVP image triage task: 1 answers are still `assumed`
- RSVP image triage task: 4 differences from the base form of hedtsk_rapid_serial_visual_presentation
- RSVP image triage task:   rule competitor: 'none', catalog 'neighbouring_items'
- RSVP image triage task:   rule rule_asks: 'detect', catalog 'identify'
- RSVP image triage task:   facet stimulus_type: ['scenes', 'words'], catalog ['letters', 'numbers']
- RSVP image triage task:   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
