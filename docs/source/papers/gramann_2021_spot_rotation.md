# Gramann et al. (2021)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Gramann, K., Hohlefeld, F. U., Gehrke, L., &amp; Klug, M. (2021). Human cortical dynamics during full-body heading changes. Scientific Reports, 11, 18186.

**Paper:** DOI [10.1038/s41598-021-97749-8](https://doi.org/10.1038/s41598-021-97749-8); PMID [34521939](https://pubmed.ncbi.nlm.nih.gov/34521939/); [full text read](https://pmc.ncbi.nlm.nih.gov/articles/PMC8440696/)

**Datasets:** NEMAR [on004460](https://nemar.org/dataexplorer/detail?dataset_id=on004460); OpenNeuro [ds004460](https://openneuro.org/datasets/ds004460)

**Model file:** `data/paper_models/gramann_2021_spot_rotation.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the paper, which the Methods cite for the cosine velocity profiles of the sphere and for the signed heading error.

## Session structure

**pre-test.** Before the experiment each participant took the online spatial reference frame proclivity test, which classed them as using an egocentric, an allocentric or a mixed reference frame.

**Order of the parts:** fixed. Methods, Participants: "the online version of the spatial reference frame proclivity test (­RFPT44, 45) was administered prior to the experiment."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | spatial reference frame proclivity test (RFPT), online | not modeled here | Not modeled; the paper does not describe its content (refs 44, 45). Participants had to use one reference frame in at least 80% of their responses; result 9 egocentric, 9 allocentric, 2 mixed. The grouping was used to counterbalance the order of the rotation conditions. |

**recording session.** Two rotation conditions, joystick at a monitor and physical rotation in a head-mounted display, in an order balanced across participants. Each condition has a three-minute standing baseline, three practice trials, then 140 trials in five blocks of 28 with self-paced breaks. The full motion capture system is worn throughout.

**Order of the parts:** mixed. Methods, Experimental design and task: "The condition order was balanced across participants." Methods, Experimental design and task: "Each movement condition was preceded by recording a three-minute baseline" Methods, Experimental design and task: "participants practiced the experiment in three learning trials with instructions presented on screen" Methods, Experimental design and task: "The experimental trials in each condition were randomized and split into five blocks of 28 trials each."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | baseline before the first condition: stand still and look straight ahead, 3 minutes | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Methods: 'the participants were instructed to stand still and to look straight ahead'. Within a condition the order baseline, practice, task is fixed. |
| 2 | practice: three learning trials with instructions on screen, in the first condition | not modeled here | - |
| 3 | spot-rotation task in the first condition (joystick or physical rotation), 140 trials in five blocks of 28 | modeled below: **Spot-rotation heading reproduction task (dataset label Rotation)** | Which condition comes first is balanced across participants. |
| 4 | baseline before the second condition: stand still and look straight ahead, 3 minutes | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | - |
| 5 | practice: three learning trials with instructions on screen, in the second condition | not modeled here | Stated: 'In each rotation condition, participants practiced the experiment in three learning trials'. |
| 6 | spot-rotation task in the second condition, 140 trials in five blocks of 28 | modeled below: **Spot-rotation heading reproduction task (dataset label Rotation)** | - |

## Spot-rotation heading reproduction task (dataset label Rotation)

In a virtual world with only a green and black floor, the participant faces a red pole and presses a button. A red sphere appears and moves around them; they turn to keep it in the middle of their view. When it stops and turns blue, they turn back to the direction they started from and press the button.

**In the study:** The only task of the study, done twice: once turning the body on the spot while wearing a head-mounted display (physR), and once turning the view with a joystick while standing in front of a monitor (joyR).

**In the dataset:** [on004460](https://nemar.org/dataexplorer/detail?dataset_id=on004460) `Rotation`

### Relation to the catalog

**New task.** The nearest catalog entry is the variant 'Path Integration Tasks' (hedvar_virtual_morris_water_maze__path_integration_tasks) of hedtsk_virtual_morris_water_maze: 'return to or point to the start using self-motion alone'. This task returns to a start heading, not a start place, with the landmark taken away (the floor is turned at random), but it has no path and no goal location, and its parent is a find_way task. hedtsk_mental_rotation is not a match: nothing is rotated in the mind.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | inferred | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>Methods, Experimental design and task: "they confirmed their heading with a button press and the red pole reappeared for reorientation"<br>A heading is taken in, held over the turn, and reproduced. Not find_way: there is no movement through space, only a turn on the spot, and the measure is the end heading, not the path. Not make_movement: the turn is scored only as the expression of the remembered heading. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | inferred | Each trial has one start heading and one return to it. |
| Rule: *What fills the interval?* | no value fits | inferred | Methods, Experimental design and task: "Participants were asked to rotate on the spot and to follow the sphere, keeping it in the center of their visual field"<br>Following the sphere is a job of its own, but it is not unrelated to the study: the turn away from the start is what must be undone. The definition of `distraction` is an unrelated job, so no value fits. See not_in_vocabulary. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | stated | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading" |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | inferred | Methods, Experimental design and task: "The sphere stopped unpredictably at varying eccentricity between 30° and 150°"<br>The heading is held over one outward turn of 30 to 150 degrees. The duration of the turn is not given in the text read (the velocity profiles are in the Supplement). |
| Rule: *What is studied?* | no value fits | inferred | Methods, Experimental design and task: "rotate back to the initial heading"<br>The material is one heading, the direction faced at the start. `items` means single items such as words or pictures, which a heading is not, and no other value fits. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | inferred | Methods, Experimental design and task: "instructions presented on screen"<br>There is one heading per trial and it is always tested. The wording of the instructions is not given. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | inferred | Methods, Experimental design and task: "A trial started with the onset of a red pole, which participants had to face and align with."<br>Facing the pole is how the heading is taken in; there is no other job. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-cued-recall">cued recall</a> (default) (nearest value) | inferred | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>The blue sphere is the cue and the participant turns back to the start heading. The answer is a turn scored by its angular error, not a recalled item; `cued_recall` is the nearest value. See not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Experimental design and task: "A trial started with the onset of a red pole, which participants had to face and align with."<br>Methods, Experimental design and task: "The experiment was self-paced and participants advanced the experiment by starting and ending each trial"<br>Each turn away and back is one trial, which the participant starts and ends with a button press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>Methods, Behavioral data analysis - heading error: "the absolute heading error was defined by taking the absolute difference between the participant’s initial start orientation (yaw; Euler angles) and the participant’s orientation after completing the backward rotation"<br>The participant turns to the remembered heading; any angle can be given, and the answer is scored by the angle it is off. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>Methods, Experimental design and task: "they confirmed their heading with a button press and the red pole reappeared for reorientation"<br>The heading is reproduced after the outward turn. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Experimental design and task: "instructions presented on screen"<br>Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>Three practice trials with instructions on the screen come first. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Participants: "received 10€/h or course credit for compensation"<br>No reward for performance is mentioned in the text read. The payment is for taking part, not a motivator. |
| Phases | none | inferred | Practice, then the main trials; no learning or test phase in the vocabulary's sense. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-vestibular">vestibular</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive</a> | stated | Methods, Experimental design and task: "thus enabling them to use motor and kinesthetic information (i.e., vestibular input and proprioception) in addition to the visual flow"<br>Methods, Experimental design and task: "They followed the sphere by tilting the joystick and were thus only able to use visual flow information"<br>Both conditions are visual. In the physical-rotation condition the participant turns their own body, and the design makes the vestibular and proprioceptive input from that turn the information to be used, so both are given though the motion is self-produced. In the joystick condition only the visual flow is available. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | inferred | Methods, Experimental design and task: "an infinite floor granulated in green and black"<br>A red pole and a red (then blue) sphere over the floor: simple geometric forms, rendered in a virtual world, which shapes covers. That the world is rendered is said by experimental_environment. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a> | stated | Methods, Experimental design and task: "in front of a standard TV monitor (1.5 m viewing distance, HD resolution, 60 Hz refresh rate, 40″ diagonal size)"<br>Methods, Experimental design and task: "a head mounted display (HTC Vive; 2 × 1080 × 1200 resolution, 90 Hz refresh rate"<br>Methods, Experimental design and task: "participants carried the full motion capture system at all times"<br>Methods, Experimental design and task: "starting and ending each trial with a button press using the index finger of the dominant hand"<br>joyR: joystick and monitor. physR: head-mounted display; head tracking also stops the task when the participant leaves the centre. Both: motion capture. The device the button press is made on is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Methods, Experimental design and task: "The experiment was self-paced and participants advanced the experiment by starting and ending each trial"<br>Methods, Experimental design and task: "The experimental trials in each condition were randomized"<br>The two rotation conditions are run separately (blocked); within a condition the trials are randomized, mixing speed and stopping angle (interleaved). |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | Methods, Experimental design and task: "Participants performed a spatial orientation task in a sparse virtual environment (WorldViz Vizard, Santa Barbara, USA)"<br>A head-mounted display in physR; in joyR the same world is shown on a monitor. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "with a mean age of 30.25 years (SD = 7.68, ranging from ages 20 to 46)" |

### Settings and material

**Material:** A sparse virtual world with an endless green and black floor; a red pole marks the start, and a red sphere at eye level 30 m away moves around the participant and turns blue when it stops.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 140 per condition, in five blocks of 28, after 3 practice trials; the 140 include 16 filler trials (67 and 112 degrees) not used in the heading-error analysis | trials | stated | Methods, Experimental design and task: "the main experiment started, including 140 experimental trials per rotation condition"<br>Methods, Experimental design and task: "split into five blocks of 28 trials each"<br>Methods, Experimental design and task: "eccentricities of 67° and 112° (2 × 8 trials) were used"<br>Methods, Behavioral data analysis - heading error: "Furthermore, filler trials were also excluded."<br>The paper does not say exactly how the 140 split across speed, direction and eccentricity. |
| <a href="../tasks/vocabulary.html#setting-viewpoint-angle">viewpoint angle</a> | 30-60, 75-105, 120-150 in 3-degree steps (clusters around 45, 90, 135), plus filler trials at 67 and 112 | degrees of outward rotation | stated | Methods, Experimental design and task: "The eccentricities of the sphere’s end positions were clustered from − 15° to + 15° around the mean eccentric end positions of 45°, 90°, and 135° in steps of 3°"<br>Methods, Experimental design and task: "In addition, eccentricities of 67° and 112° (2 × 8 trials) were used to achieve a near continuous distribution of end positions" |
| <a href="../tasks/vocabulary.html#setting-stimulus-speed">stimulus speed</a> | slow or fast | velocity profile of the sphere | stated | Methods, Experimental design and task: "this movement was either slow or fast (randomized), depending on two different velocity profiles" |

### Combined games

- respond based on rules, inserted. The outward turn: keep the moving sphere in the centre of the view (continuous tracking), inside each trial between taking in the heading and reproducing it. It is not scored as a task of its own in what was read.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A red pole appears; the participant turns to face it and presses a button. | stated | Methods, Experimental design and task: "A trial started with the onset of a red pole, which participants had to face and align with."<br>Methods, Experimental design and task: "starting and ending each trial with a button press using the index finger of the dominant hand" |
| 2 | The pole is replaced by a red sphere at eye level, which moves left or right around the participant at a fixed distance, slowly or fast. | stated | Methods, Experimental design and task: "Once the button was pressed the pole disappeared and was immediately replaced by a red sphere floating at eye level."<br>Methods, Experimental design and task: "The sphere moved either clockwise or anticlockwise around the participant; this movement was either slow or fast (randomized)" |
| 3 | The participant turns on the spot (physR: with the whole body; joyR: by tilting a joystick) to keep the sphere in the centre of the view. | stated | Methods, Experimental design and task: "Participants were asked to rotate on the spot and to follow the sphere, keeping it in the center of their visual field"<br>Methods, Experimental design and task: "They followed the sphere by tilting the joystick and were thus only able to use visual flow information to complete the task." |
| 4 | The sphere stops after 30 to 150 degrees and turns blue. | stated | Methods, Experimental design and task: "The sphere stopped unpredictably at varying eccentricity between 30° and 150° and turned blue" |
| 5 | The participant turns back to the heading they started from and presses the button. | stated | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading"<br>Methods, Experimental design and task: "they confirmed their heading with a button press and the red pole reappeared for reorientation" |
| 6 | The red pole reappears for the next trial. The floor fades out, turns by a random amount and fades back in after each turn, so it cannot serve as a landmark. | stated | Methods, Experimental design and task: "the red pole reappeared for reorientation"<br>Methods, Experimental design and task: "it was faded out, turned randomly, and faded back in after each outward"<br>The paper gives the reason as keeping the floor from serving as an external landmark. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Rotation mode: physical rotation in a head-mounted display (physR), joystick rotation at a monitor (joyR) | stated | Methods, Experimental design and task: "In the physical rotation condition participants were situated in a 3D virtual reality environment using a head mounted display"<br>Methods, Experimental design and task: "The condition order was balanced across participants." |
| Eccentricity (stopping angle): 45, 90, 135 degree clusters (+-15 in 3-degree steps) | stated | Methods, Experimental design and task: "The eccentricities of the sphere’s end positions were clustered from − 15° to + 15° around the mean eccentric end positions of 45°, 90°, and 135° in steps of 3°" |
| Sphere speed: slow, fast | stated | Methods, Experimental design and task: "this movement was either slow or fast (randomized), depending on two different velocity profiles" |
| Rotation direction: clockwise, anticlockwise | stated | Methods, Experimental design and task: "The sphere moved either clockwise or anticlockwise around the participant"<br>Methods, Behavioral data analysis - heading error: "“direction” (clockwise, anti-clockwise)" |

| Measurement | Basis | Evidence |
|---|---|---|
| Absolute heading error: the difference between the start heading and the heading after the backward turn, in degrees | stated | Methods, Behavioral data analysis - heading error: "the absolute heading error was defined by taking the absolute difference between the participant’s initial start orientation (yaw; Euler angles) and the participant’s orientation after completing the backward rotation" |
| EEG cortical dynamics during outward and backward rotation | stated | Methods, EEG recording: "129 electrodes were placed on the scalp, and 28 electrodes were placed around the neck"<br>The EEG is the main data of the paper; the analyses are of cortical dynamics during the outward and backward rotation. |
| Head rotation (yaw) and its velocity, from head motion capture (joystick-driven view rotation in joyR); used to mark movement onset and offset and to bin trials by velocity | stated | Methods, Motion capture data processing: "For movement detection the absolute velocity of head orientation (yaw) was used" |
| Signed heading error (over- or underestimation of the start heading), reported in the Supplement | stated | Methods, Behavioral data analysis - heading error: "for the signed heading error cf. Supplements"<br>Only the pointer to the Supplement was read; the Supplement itself was not. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | coder | The start heading is held and updated over the turn. |
| [Proprioception](../processes/motor_preparation_timing_and_execution.md#hed-proprioception) | authors | Methods, Experimental design and task: "thus enabling them to use motor and kinesthetic information (i.e., vestibular input and proprioception) in addition to the visual flow for completing the task."<br>Abstract: "heading computation based on visual, vestibular, and proprioceptive input"<br>Proprioception is named by the authors as an input in the physical rotation condition only. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, Experimental design and task: "were thus only able to use visual flow information"<br>Visual flow is the only information in joyR. |

### Participants and recording

**Participants:** n = 20. Twenty healthy adults (11 females), mean age 30.25 years (SD 7.68, range 20 to 46), 18 right-handed. One dropped out after the first block because of motion sickness; 19 were analysed. A spatial reference frame proclivity test before the experiment classed 9 as egocentric, 9 as allocentric and 2 as mixed; this grouping was used to counterbalance which rotation condition came first, not as a factor of the analysis. The dataset participants.tsv lists ages 21 to 34, which does not match the paper's range.

**Recorded:** EEG (157 channels: 129 scalp, 28 around the neck; 1000 Hz), Motion capture (PhaseSpace, 19 LEDs on feet, hips, shoulders and headset, 90 Hz; HTC Vive head tracking, 90 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `heading` | The material kept is the player's own facing direction in space, a single orientation, not an item, pair, sequence or item in context. | Methods, Experimental design and task: "turned blue, which indicated that participants had to rotate back to the initial heading" |
| rule test_form | `reproduction` | The player reproduces the kept quantity by acting it out (here turning back to a heading), and the answer is scored by its continuous error, not as right or wrong. | Methods, Behavioral data analysis - heading error: "the absolute difference between the participant’s initial start orientation (yaw; Euler angles)"<br>The orientation after the backward rotation is compared with the start orientation. |
| rule interval_filler | `self_motion` | The interval is filled by a movement of the player away from the kept position or heading, which must be tracked to undo it at test. Neither unfilled nor an unrelated distraction. | Methods, Experimental design and task: "Participants were asked to rotate on the spot and to follow the sphere, keeping it in the center of their visual field" |

### Game model limits

What is kept in mind is the direction the participant faces at the start, which is not an item, and the model has no value for it (a proposed value, heading). The participant answers by turning back to that direction, scored by its angular error, not by recalling an item (a proposed value, reproduction). Following the moving sphere is not an unrelated job, because the turn it causes is what must be undone, and the model has no value for it either (a proposed value, self_motion).

### Notes

The two conditions are one task with different senses and devices. physR: visual and vestibular (plus proprioception), head-mounted display, whole-body turning, task halts and a yellow sphere guides the participant back if they leave the centre. joyR: visual only, joystick and a 40-inch TV monitor at 1.5 m, standing and told to move as little as possible. The facet lists hold the union; vestibular and immersive_display belong to physR, joystick and computer_screen to joyR; motion capture is worn in both. The game type is a judgment: the task fits study_then_be_tested's boundary (a heading kept and tested seconds later), but four rule answers are nearest values (studied_material, test_form, interval_filler, and study_job only loosely), so a dedicated spatial-updating or path-integration game type may be the better fix. The authors frame the task as heading computation and translating between reference frames ('computing heading direction and translating between distinct spatial reference frames', Abstract); the process list has no heading, spatial updating or path integration process. Not stated in the paper: feedback on accuracy, the wording of the instructions, any emphasis on speed or accuracy, the device used for the button press, the duration of each turn, the session length. The sphere moving clockwise or anticlockwise is stated in the Methods ('The sphere moved either clockwise or anticlockwise around the participant'), and direction is a factor of the heading-error ANOVA.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Spot-rotation heading reproduction task (dataset label Rotation): 2 answers are still `assumed`
- Spot-rotation heading reproduction task (dataset label Rotation): 1 answers use the nearest value
- Spot-rotation heading reproduction task (dataset label Rotation): 2 answers have no value that fits
