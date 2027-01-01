# Ortiz et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Ortiz, M., de la Ossa, L., Juan, J., Iáñez, E., Torricelli, D., Tornero, J., &amp; Azorín, J. M. (2023). An EEG database for the cognitive assessment of motor imagery during walking with a lower-limb exoskeleton. Scientific Data, 10, 343.

**Paper:** DOI [10.1038/s41597-023-02243-7](https://doi.org/10.1038/s41597-023-02243-7); [full text read](https://doi.org/10.1038/s41597-023-02243-7)

**Datasets:** NEMAR [nm000320](https://nemar.org/dataset/nm000320); figshare [10.6084/m9.figshare.21185362](https://doi.org/10.6084/m9.figshare.21185362)

**Model file:** `data/paper_models/ortiz_2023_eeg_database_cognitive.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published Data Descriptor; full text extracted from the PDF. Table 1 (page 6) is garbled in the extraction and was read again from a layout-preserving extraction of that page.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000320 (MOABB re-release of the flat-ground Experience scenario).
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv of NEMAR dataset nm000320.

**Tasks modeled:** Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery), Regressive count while walking in the exoskeleton (dataset event regressive_count)

## Session structure

**Experience session (flat ground).** The participant first sits for four minutes without the exoskeleton and then stands for four minutes wearing it; both are baseline recordings. Then come 16 trials in the exoskeleton, each with the same fixed sequence: relax with the exoskeleton still, motor imagery while the exoskeleton walks, regressive count while it keeps walking, relax while it stops. Some participants did the session twice, in two different weeks (W1 and W2).

**Order of the parts:** fixed. Methods, Experience protocol: "Four minutes trial while the subject is sat without wearing the exoskeleton." Methods, Experience protocol: "Four minutes trial while the subject remains standing up and wears the exoskeleton." Methods, Experience protocol: "Sixteen trials while the subject wears the exoskeleton and performs different mental tasks." Methods, Experience protocol: "The first two groups are provided as baseline trials (trials of four minutes), but are not used in the PIs calculation of our architecture." Table 1 caption: "The experimental sessions were carried out in two different weeks per protocol in the Eurobench complex (W1 and W2)." The order of the parts within a trial is the same in every trial (Fig. 3 and the list in the Experience protocol). That the two baselines come before the 16 trials is inferred from their condition numbers (cond_01, cond_02, cond_03) and from the order in which the paper lists them; the paper does not say so in words.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Sitting without the exoskeleton (baseline) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 4 minutes; not used in the paper's analysis. |
| 2 | Standing in the exoskeleton (baseline) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 4 minutes; not used in the paper's analysis. |
| 3 | Relax with the exoskeleton still | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 15 s (10 s analysed) at the start of each of the 16 trials. |
| 4 | Motor imagery while the exoskeleton walks | modeled below: **Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery)** | 24 s (20 s analysed) in each trial. |
| 5 | Regressive count while the exoskeleton walks | modeled below: **Regressive count while walking in the exoskeleton (dataset event regressive_count)** | 22 s (20 s analysed) in each trial. |
| 6 | Relax while the exoskeleton stops | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 14 s (10 s analysed) at the end of each trial; the trial is repeated 16 times. |

**Slopes session (ramp).** The participant walks in the exoskeleton up and then down a 5 m ramp, 16 times in all. Each up-and-down pair is done with one active mental task, motor imagery or regressive count; at each angle there is one pair with each task, and the angle goes from 1 to 4 degrees. Each ramp walk is preceded and followed by a relax period. Some participants did the session twice, in two different weeks.

**Order of the parts:** fixed. Methods, Slopes protocol: "the motion mental task (MI or regressive mental count) was carried out for each couple of ramp up/down trials. The slope began at 1 degree and it was increased one by one till 4 degrees after four consecutive trials (a couple of ramp up/down trials). This means that 16 trials were conducted in total (8 up/8 down)." Table 2 caption: "Being odd conditions for MI and even for regressive count. The up/down walking was marked by the run number, i.e trial number." Fig. 4 The angle rises from 1 to 4 degrees, so the order is fixed. That the motor imagery pair comes before the count pair at each angle is inferred from the condition numbers of Table 2 (odd for motor imagery, even for count); the paper does not say so in words. The relax periods before and after each ramp walk are shown only in Fig. 4.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Relax before the ramp | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 15 s (10 s analysed) per Fig. 4. |
| 2 | Motor imagery while walking up or down the ramp | modeled below: **Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery)** | One up-and-down pair at each of 1, 2, 3 and 4 degrees (8 trials); duration varies with the speed of the exoskeleton, which depends on the participant's height and weight. |
| 3 | Regressive count while walking up or down the ramp | modeled below: **Regressive count while walking in the exoskeleton (dataset event regressive_count)** | One up-and-down pair at each angle, after the motor imagery pair (8 trials). |
| 4 | Relax after the ramp | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 14 s (10 s analysed) per Fig. 4. |

## Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery)

The participant stands in a lower-limb exoskeleton with crutches. On the spoken command 'Imagine' the exoskeleton starts walking for them, and for about 20 seconds they concentrate on imagining, and feeling, the movement of their legs. Nothing is said or pressed; the EEG is recorded.

**In the study:** Both scenarios: Experience (flat ground, 16 trials) and Slopes (ramp of 1 to 4 degrees, 8 of 16 trials). It is one of three mental tasks of each trial, with relax and regressive count.

**In the dataset:** [nm000320](https://nemar.org/dataexplorer/detail?dataset_id=nm000320) `imagery`

### Relation to the catalog

**New variant of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** The Motor Imagery Task was added to the catalog on 2026-12-07 after this paper was modeled. The participant imagines walking while the exoskeleton moves the legs, which is the version hedvar_motor_imagery__imagined_walking_with_exoskeleton; the cue is spoken, and a silent count is the comparison task. The imagery alternates with rest, coded as rest combined interleaved, which the catalog form lacks, so new_variant.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-performing-action">Imagine performing action</a> | Imagine performing action | inferred | Methods, Protocols: "During relax, the subject was instructed to leave their mind blanked out, while during MI periods, the subject was focused on the kinesthetic imagery of the lower-limbs."<br>Methods, Equipment: "It was configured for 100% assisted walking. For additional stability, all the subjects were helped by crutches. Any risk of fall caused by unbalance loss was prevented by a member of the technical staff positioned behind."<br>Methods, Protocols: "Therefore, MI class in this investigation should be considered as a high focused gait mental task during the use of the exoskeleton instead of the traditional definition of it."<br>Data Records, Original data: "openloop: Exoskeleton mode of control"<br>One game, not a combined one. The participant's only job is the mental one: on a cue, imagine the leg movement; nothing outward is produced or scored, and the measure is the EEG recorded meanwhile. The walking is not a second game: the exoskeleton gives full assistance in open loop, so the participant does not drive the steps; balance is secured by crutches and a staff member; and nothing about the walking is measured as the participant's performance (the IMU and EMG of the Slopes scenario are not part of the data). Make movement does not fit, because the participant does not carry out the movement; Keep control (own_body) does not fit, because the paper describes no balance or gait job. The walking is therefore the condition under which the game is played. What the vocabulary cannot say is that the imagined movement is at the same moment being imposed on the limbs; that is recorded under the rule imagined_action. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> (default) (nearest value) | moving | stated | Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving and the subject focused on the kinesthetic imagination of the limbs movement."<br>Methods, Protocols: "It is important to remark that the protocols were not designed to assess traditional MI, as the mental task of imaging motor action without any real movement would require full static registers"<br>The participant imagines a movement, so moving is the nearest value. Its definition assumes the movement is imagined without happening; here the exoskeleton moves the legs through the imagined steps at the same time, and the authors say explicitly that this is not motor imagery in the usual sense but a focus on the gait under way. The proposed value is in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Experience protocol: "Sixteen trials while the subject wears the exoskeleton and performs different mental tasks."<br>Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving and the subject focused on the kinesthetic imagination of the limbs movement."<br>Each walk in the exoskeleton is one trial, and its imagery period has its own start and end. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or score is mentioned; the participant is given no feedback. |
| Phases | none | none | inferred | Technical Validation, MI index: "there is not a state-machine dual control classifier, as no real-time control decisions are needed in the current research, being the processing carried out in pseudo-online mode."<br>The recordings are only collected and classified afterwards. calibration does not apply because no phase follows in which a decoder acts on the signals, and closed_loop_use does not apply because nothing acts on the signals during the recording. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive</a>** | visual (differs) | stated | Methods, Experience protocol: "This provided 20 seconds of effective signal for analysis. Instructions were given by voice command"<br>Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving and the subject focused on the kinesthetic imagination of the limbs movement."<br>The cue is spoken. The exoskeleton moves the participant's legs, which is felt as the position and movement of the limbs (proprioceptive), and the participant is told to focus on that feeling. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-imposed-movement">imposed movement</a>** | symbols (differs) | stated | Methods, Experience protocol: "Instructions were given by voice command"<br>Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain)."<br>Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain). It was configured for 100% assisted walking."<br>The cue is the spoken word 'Imagine'. In the Slopes scenario the paper says only that staff marked the change of task; that it was also a voice command is assumed. The exoskeleton moves the participant's legs throughout the task: imposed_movement. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-body-moving-device">body moving device</a> | open (not compared) | stated | Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain)."<br>Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain). It was configured for 100% assisted walking."<br>No response device is used. The powered lower-limb exoskeleton that moves the participant's legs is a body_moving_device. The paper does not say whether the voice command came from a person or a loudspeaker. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> (nearest value) | fixed time trials | stated | Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving"<br>Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it."<br>In the Experience scenario every period has a fixed length. In the Slopes scenario the analysed period is labelled by staff between stepping onto the ramp and nearing its end, so its length depends on the exoskeleton's speed, which varies with the participant's height and weight; no value says that. See not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | inferred | Methods, Subjects: "Fourteen able-bodied subjects participated in the study (mean ± age, 28.7 ± 4.8)."<br>Only the mean and standard deviation of age are given; with a mean of 28.7 and a standard deviation of 4.8 the sample spans young adults and adults over 30. The task was not adapted for a clinical group. |

### Settings and material

**Material:** A spoken command; the participant's own legs moved by a fully assisting lower-limb exoskeleton, on flat ground or on a ramp of 1 to 4 degrees.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 24 (20 analysed) in Experience; variable in Slopes: the labelled stretch of about 3 m of the 5 m ramp (Fig. 4) | s | stated | Fig. 4<br>Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving and the subject focused on the kinesthetic imagination of the limbs movement. First two seconds covered the initial walking transition and two additional seconds were considered for neglecting any instructional evoked potential. This provided 20 seconds of effective signal for analysis."<br>Methods, Slopes protocol: "As the time to cover the ramps depends on the height and weight of the subject, event’s times for the active class (MI or regressive count) can be slightly different for each subject."<br>Used for the length of one motor imagery period. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 16 per Experience session (one motor imagery period in each); 8 of the 16 trials per Slopes session | trials | stated | Methods, Experience protocol: "Sixteen trials while the subject wears the exoskeleton and performs different mental tasks."<br>Technical Validation, MI index: "In the case of the Slopes scenario, seven files were used for training the model leaving one for testing as eight were the files with MI conducted task" |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | 100 | % assistance, same speed level | stated | Methods, Protocols: "Moving parts were recorded with the H3 exoskeleton at 100% assistance and the same speed level." |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | 0 (Experience); 1, 2, 3, 4 (Slopes), on a 5 m ramp | degrees | stated | Methods, Slopes protocol: "The slope began at 1 degree and it was increased one by one till 4 degrees after four consecutive trials"<br>Methods, Slopes protocol: "Due to the limited length of the ramp (5 m) some modifications were needed." |

### Combined games

- Rest Task, interleaved. Relax periods with the exoskeleton still or stopping (15 s and 14 s in Experience) come before and after the active tasks in every trial; they are the comparison class of the MI index. The regressive count, the other active task of each Experience trial, is modeled as its own entry.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Experience: standing in the exoskeleton with crutches, the participant relaxes for 15 s with the exoskeleton still, trying to leave the mind blank. | stated | Methods, Experience protocol: "15 seconds of relax task, with the exoskeleton static and the user trying to stay as relaxed as possible, leaving their mind blank out." |
| 2 | On the spoken command 'Imagine' the exoskeleton starts to walk, and for 24 s the participant concentrates on imagining the movement of the legs. | stated | Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving and the subject focused on the kinesthetic imagination of the limbs movement."<br>Fig. 6: "403: Prepare motor imagery task, exo starts moving" |
| 3 | A second spoken command starts 22 s of regressive count while the exoskeleton keeps walking (modeled as the other entry). | stated | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving." |
| 4 | The exoskeleton stops and the participant relaxes for 14 s. The trial is repeated 16 times. | stated | Methods, Experience protocol: "14 seconds of another relax task, with the exoskeleton stopped." |
| 5 | Slopes: after a relax period, the exoskeleton walks the participant up the 5 m ramp; staff mark the start of motor imagery once it is on the ramp and the end before it reaches the top. A relax period follows, and the same is done walking down. | stated | Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it."<br>Fig. 4<br>The relax periods before and after each ramp walk are shown in Fig. 4 only. |
| 6 | Slopes: one up-and-down pair is done with motor imagery and one with regressive count at each angle, from 1 to 4 degrees. | stated | Fig. 4 caption: "Each couple, as the one showed, was repeated for each active mental task (MI or regressive count) and four angles from 1" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Mental task: relax, motor imagery, regressive count | stated | Methods, Protocols: "In order to assess the mental engagement during the use of the exoskeleton three different mental tasks were collected: relax, MI and regressive count." |
| Exoskeleton: still (relax), walking (motor imagery and count) | stated | Methods, Experience protocol: "15 seconds of relax task, with the exoskeleton static"<br>Methods, Experience protocol: "24 seconds of MI task, with the exoskeleton moving"<br>Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving."<br>Methods, Experience protocol: "14 seconds of another relax task, with the exoskeleton stopped."<br>The exoskeleton state goes with the mental task, so relax versus motor imagery also contrasts standing with walking. Motor imagery versus count is the contrast in which both are walking. |
| Surface: flat ground (Experience), ramp (Slopes) | stated | Methods, Equipment: "two different protocols were developed to assess the cognitive engagement during the use of a lower-limb exoskeleton depending on the walking surface: flat terrain (Experience), inclined terrain (Slopes)."<br>Not all participants did both scenarios. |
| Slope angle: 1, 2, 3, 4 degrees; direction: up, down (Slopes only) | stated | Methods, Slopes protocol: "The slope began at 1 degree and it was increased one by one till 4 degrees after four consecutive trials (a couple of ramp up/down trials). This means that 16 trials were conducted in total (8 up/8 down)." |

| Measurement | Basis | Evidence |
|---|---|---|
| MI index: accuracy of classifying relax versus motor imagery from EEG (CSP features in four bands from 5 to 25 Hz, LDA, leave-one-trial-out cross-validation) | stated | Technical Validation, MI index: "The MI algorithm confronts two of the mental tasks conducted by the subjects during the experimental data collection: Relax and MI."<br>Technical Validation, MI index: "Signals were band-pass filtered on four bands to define alpha and beta rhythms."<br>Technical Validation: "Results are provided as the averaged accuracy of the leave-one-out cross validation for each subject."<br>The band limits are from Fig. 7. |
| Attention-to-gait index: accuracy of classifying motor imagery (high attention to gait) against relax and count from gamma-band EEG | stated | Technical Validation, Attention to gait index: "Ideally, Attention to gait index should be low during the relax and regressive count periods and high during the MI ones." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Proprioception](../processes/motor_preparation_timing_and_execution.md#hed-proprioception) | coder | Methods, Experience protocol: "the subject focused on the kinesthetic imagination of the limbs movement."<br>The participant attends to the felt movement of the legs, which the exoskeleton is moving. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Methods, Protocols: "the protocols were designed to collect the mental activity during gait while the subject was performing a high demanding mental task that assures them to be abstracted from the conscious walking in comparison to their mental activity during the MI focused gait."<br>The authors treat the motor imagery period as the high-attention-to-gait condition. |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Motor imagery is usually taken to engage the planning of the imagined movement; the paper does not say so. |

### Participants and recording

**Participants:** n = 14. Fourteen able-bodied subjects (5 female, 9 male; all right-footed), mean age 28.7 +/- 4.8 years, no known disease or movement impairment. Not all took part in both scenarios or in both weeks; Table 1 lists nine Mat codes under Experience and seven under Slopes, and the Results name S4, S5 and S6 as having done both. No data were uploaded for S8.

**Recorded:** EEG (27 channels, 200 Hz), EOG (4 channels), Heart rate, respiration and galvanic skin response (Experience) and leg IMU and EMG (Slopes) were recorded but are not in the database

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule imagined_action | `moving_while_moved` | The player imagines, and attends to the feel of, a movement that a device is moving their body through at the same time, such as the steps of a fully assisting exoskeleton. Differs from moving, where the movement is imagined without happening, and from Make movement, where the player makes it. | Methods, Protocols: "Therefore, MI class in this investigation should be considered as a high focused gait mental task during the use of the exoskeleton instead of the traditional definition of it." |
| facet trial_structure | `event_marked_periods` | Each analysed task period is labelled by an experimenter at events seen in the movement (here the exoskeleton stepping onto and nearing the end of a ramp), so its length follows the speed of the device that moves the participant. Neither fixed_time_trials nor self_paced_trials. | Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it." |

### Game model limits

The participant imagines and attends to the steps that the exoskeleton is making with the legs at the same moment, and the model can only say this as imagining a movement, whose value assumes that nothing happens (proposed value of the rule imagined_action: moving_while_moved). In the second scenario the analysed period is marked by staff at events on a ramp, so its length follows the speed of the exoskeleton, and the model gives fixed-time trials (proposed value of the facet trial_structure: event_marked_periods).

### Notes

Imagining and walking are modeled as one game: the exoskeleton walks for the participant at full assistance in open loop, and no walking job or walking measure is described, so the walking is the condition of the game, not a second game. Not stated: who gave the voice command (a person or a recording) and the exact wording beyond 'Imagine'; whether a cue was spoken in the Slopes scenario; whether the eyes were open or a gaze target used; practice; payment. The paper is inconsistent on the reference: Methods puts ground on the right and reference on the left ear lobe, the example .json in Fig. 6 the opposite. The Results give task code 758 both for motor imagery and for count on the way down the ramp. Table 1 is garbled in the extracted text; the counts of participants per scenario are from a layout-preserving extraction of page 6. Dataset nm000320 (flat-ground Experience scenario only) differs from the paper: README.md lines 13 and 38 give 10 subjects, where Table 1 lists nine Mat codes under Experience out of 14 participants; README.md line 14 gives 1 session per subject (line 18 gives session IDs 0 and 1), where some participants did Experience in two weeks; README.md lines 16 and 47 give a 9 s trial, where the paper's periods are 15, 24, 22 and 14 s with 10 or 20 s analysed; participants.tsv lines 2-11 give age 28.7 for every participant, which is the paper's group mean.

## Regressive count while walking in the exoskeleton (dataset event regressive_count)

While the exoskeleton walks for them, the participant hears a spoken command and silently counts backwards from a large number, such as 900, in steps of 5 to 10, for about 20 seconds. The answers are not said or checked; the EEG is recorded.

**In the study:** Both scenarios: Experience (flat ground, 16 trials, right after the motor imagery period of each trial) and Slopes (8 of 16 ramp trials). It is the distracting task against which attention to gait is assessed.

**In the dataset:** [nm000320](https://nemar.org/dataexplorer/detail?dataset_id=nm000320) `imagery`

### Relation to the catalog

**New task.** Recoded 2026-12-17 (provisional): the game is now solve_puzzle, as in hedtsk_mental_arithmetic, variant hedvar_mental_arithmetic__serial_subtraction (count down from a start in steps for a block of time), with the same answers to the rules attempts, problem_in_view and what_is_worked_out. Not named as a match because the catalog task has the participant give the result (what_is_produced one_answer) and here the count is silent and unscored, serving as a mental state during assisted walking; the vocabulary cannot code that difference, which is why the relation stays new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-puzzle">Solve puzzle</a> | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The participant is told, by voice, to subtract a small number again and again from a large one such as 900 for 22 seconds. Working out a sum or a count in the head is calculating, which the provisional ruling of 2026-12-17 gives to Solve puzzle and not to Imagine performing action. The earlier choice, imagine_performing_action with thinking, rested on the answer being neither reported nor scored; the paper says what the participant is asked to work out, and that is the result of operations on numbers. That no answer is given is the one thing the rules of Solve puzzle cannot say (see what_is_produced and the not_in_vocabulary row). |
| Rule: *What does the player produce?* | no value fits | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The participant works out a running subtraction but produces no answer: the count is silent and nothing in the paper says it was said, recorded or scored. No value of what_is_produced means a problem worked out without an answer given. |
| Rule: *Does the player get feedback on tries before the final answer?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-attempts-single-attempt">single attempt</a> (default) | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The participant just keeps subtracting; no feedback on tries is described. |
| Rule: *Does the problem stay in front of the player?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-problem-in-view-held-in-mind">held in mind</a> | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The start number and the step are given once, by voice command, and the running total has to be kept in mind; nothing is shown. |
| Rule: *What must the player find?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-what-is-worked-out-result-of-operations">result of operations</a> | stated | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The participant carries out a cumulative subtraction, the result of operations the participant already knows. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Experience protocol: "Sixteen trials while the subject wears the exoskeleton and performs different mental tasks."<br>Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject)."<br>Each walk in the exoskeleton is one trial, and its counting period has its own start and end. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The running result of the subtraction is the game's own answer, although the participant keeps the result to themselves. The form the count would have aloud; the count is silent and nothing in the paper says it was said, recorded or scored. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>Each subtraction gives a new result while the period runs; nothing is asked afterwards. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The participant is told to do the subtraction, which is the whole job. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The count is silent; no answer is given, recorded or scored. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward, payment or score is mentioned. |
| Phases | none | inferred | Technical Validation, MI index: "being the processing carried out in pseudo-online mode."<br>The recordings are only collected and classified afterwards; no calibration or closed-loop phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive</a> | stated | Methods, Experience protocol: "Instructions were also given by voice command."<br>Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving."<br>The cue is spoken. The exoskeleton moves the participant's legs in this task too, which is felt as the position and movement of the limbs (proprioceptive); the value is given whether or not the participant attends to the feeling. Here the count is meant to draw attention away from it. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-imposed-movement">imposed movement</a> | inferred | Methods, Experience protocol: "Instructions were also given by voice command."<br>Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain). It was configured for 100% assisted walking."<br>A voice command is spoken words; the paper does not give the wording, or say whether the starting number and step were spoken in each trial or set once. The exoskeleton moves the participant's legs throughout the task: imposed_movement. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-body-moving-device">body moving device</a> | stated | Methods, Protocols: "it does not require a screen which would be difficult to employ with the exoskeleton setup."<br>Methods, Equipment: "The exoskeleton used was a H3 (Technaid, Madrid, Spain). It was configured for 100% assisted walking."<br>No screen and no response device are used. The powered lower-limb exoskeleton that moves the participant's legs is a body_moving_device. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> (nearest value) | stated | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving."<br>Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it."<br>Fixed periods in the Experience scenario; in the Slopes scenario the analysed period is labelled by staff on the ramp, and its length follows the exoskeleton's speed, which varies with the participant's height and weight. See not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | inferred | Methods, Subjects: "Fourteen able-bodied subjects participated in the study (mean ± age, 28.7 ± 4.8)."<br>Only the mean and standard deviation of age are given; the sample spans young adults and adults over 30. |

### Settings and material

**Material:** A spoken command and a starting number with a step for counting down; the participant is walked by a fully assisting lower-limb exoskeleton on flat ground or a ramp.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 22 (20 analysed) in Experience; variable in Slopes: the labelled stretch of about 3 m of the 5 m ramp (Fig. 4) | s | stated | Fig. 4<br>Methods, Experience protocol: "The first two seconds considered the instructional evoked potential, leaving 20 seconds of time for analysis." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 16 per Experience session (one count period in each); 8 of the 16 trials per Slopes session | trials | stated | Methods, Slopes protocol: "This means that 16 trials were conducted in total (8 up/8 down)."<br>Table 2 caption: "Being odd conditions for MI and even for regressive count." |
| <a href="../tasks/vocabulary.html#setting-problem-size">problem size</a> | typically 5 to 10, from a start such as 900, adjusted for each participant | - | stated | Methods, Experience protocol: "The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject)."<br>The paper does not say how the step was adjusted. |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | 100 | % assistance, same speed level | stated | Methods, Protocols: "Moving parts were recorded with the H3 exoskeleton at 100% assistance and the same speed level." |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | 0 (Experience); 1, 2, 3, 4 (Slopes) | degrees | stated | Methods, Slopes protocol: "The slope began at 1 degree and it was increased one by one till 4 degrees after four consecutive trials" |

### Combined games

- Rest Task, interleaved. Relax periods with the exoskeleton still or stopping come before and after the active tasks in every trial. In Experience the count follows the motor imagery period, modeled as its own entry, within each trial.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Experience: right after the motor imagery period, with the exoskeleton still walking, a spoken command tells the participant to start counting. | stated | Fig. 6: "405: Prepare regressive substraction mental task, the exo is still moving"<br>Methods, Experience protocol: "Instructions were also given by voice command." |
| 2 | For 22 s the participant keeps subtracting a small number (typically 5 to 10) from a large one (such as 900), silently. | inferred | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject)."<br>That the count is silent is inferred: no spoken answer or recording of answers is described. |
| 3 | The exoskeleton stops and the participant relaxes for 14 s; the trial is repeated 16 times. | stated | Methods, Experience protocol: "14 seconds of another relax task, with the exoskeleton stopped." |
| 4 | Slopes: the participant counts while the exoskeleton walks up, and in the next trial down, the ramp, between relax periods; the period is marked by staff once the exoskeleton is on the ramp and before it ends. One up-and-down pair at each angle from 1 to 4 degrees. | stated | Methods, Slopes protocol: "the motion mental task (MI or regressive mental count) was carried out for each couple of ramp up/down trials."<br>Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Mental task: relax, motor imagery, regressive count | stated | Methods, Protocols: "In order to assess the mental engagement during the use of the exoskeleton three different mental tasks were collected: relax, MI and regressive count." |
| Surface: flat ground (Experience), ramp (Slopes) | stated | Methods, Equipment: "two different protocols were developed to assess the cognitive engagement during the use of a lower-limb exoskeleton depending on the walking surface: flat terrain (Experience), inclined terrain (Slopes)." |
| Slope angle: 1, 2, 3, 4 degrees; direction: up, down (Slopes only) | stated | Methods, Slopes protocol: "The slope began at 1 degree and it was increased one by one till 4 degrees after four consecutive trials (a couple of ramp up/down trials)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Attention-to-gait index: accuracy of classifying count (low attention to gait) against motor imagery from gamma-band EEG (CSP in six sub-bands from 30 to 90 Hz, cascade LDA) | stated | Technical Validation, Attention to gait index: "uses CSP23 in a similar way to the MI index to extract the standardized variance of the first and last four columns of six sub-bands of gamma band"<br>Technical Validation, Attention to gait index: "Ideally, Attention to gait index should be low during the relax and regressive count periods and high during the MI ones."<br>The band limits are from Fig. 7. The count is not used in the MI index. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | coder | Each subtraction replaces the running total held in mind. |
| [Mathematical reasoning](../processes/reasoning_and_problem_solving.md#hed-mathematical-reasoning) | coder | Repeated mental subtraction. |
| [Divided attention](../processes/selective_and_sustained_attention.md#hed-divided-attention) | coder | Methods, Protocols: "the protocols were designed to collect the mental activity during gait while the subject was performing a high demanding mental task that assures them to be abstracted from the conscious walking"<br>The coder's reading: the authors present the count as a distracting task that draws attention away from the gait under way, not as doing two tasks at once, and the participant has no walking job of their own. Divided attention is linked only in the sense that the count competes with the ongoing gait for attention; the authors' own framing (attention focused on the gait versus on a distractor) is closer to selective attention. |

### Participants and recording

**Participants:** n = 14. Same participants as the motor imagery entry: fourteen able-bodied subjects (5 female, 9 male; all right-footed), mean age 28.7 +/- 4.8 years; not all did both scenarios; no data uploaded for S8.

**Recorded:** EEG (27 channels, 200 Hz), EOG (4 channels)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet trial_structure | `event_marked_periods` | Each analysed task period is labelled by an experimenter at events seen in the movement (here the exoskeleton stepping onto and nearing the end of a ramp), so its length follows the speed of the device that moves the participant. | Methods, Slopes protocol: "The change to the active class was marked by visual inspection of the technical staff, after the exoskeleton stepped on the ramp/down and before finishing it." |
| rule what_is_produced | `none_given` | The player works the problem out but gives no answer, and nothing is scored; the working serves as a mental state held while something else is recorded. Another task in the class: silent counting or mental rehearsal during a recording. | Methods, Experience protocol: "22 seconds of a regressive mental count task, with the exoskeleton moving. The user had to perform a cumulative subtraction of a big number (e.g. 900) minus a smaller number (typically between 5 and 10, but it was adjusted for every subject). Instructions were also given by voice command."<br>The paper describes only the silent subtraction and records no answers. |

### Game model limits

The count is silent and is neither reported nor scored, so no value of the rule what_is_produced of Solve puzzle says what the participant produces; the answer is left empty and named under not_in_vocabulary. The walking of the exoskeleton is only a condition of the count, not a second game. In the second scenario the analysed period is marked by staff at events on a ramp, so its length follows the speed of the exoskeleton, and the model gives fixed-time trials (proposed value of the facet trial_structure: event_marked_periods).

### Notes

Not stated: whether the count was silent (inferred, since no answers are recorded or scored), how the step was adjusted for each participant, whether the starting number changed between trials, the wording of the command, and practice. The Results give task code 758 both for motor imagery and for count on the way down the ramp. Dataset nm000320 differs from the paper in the subject count, sessions per subject, trial length and per-participant ages; see the notes of the motor imagery entry (README.md lines 13-18, 38, 47; participants.tsv lines 2-11).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery): 1 answers are still `assumed`
- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery): 2 answers use the nearest value
- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery): 3 differences from the base form of hedtsk_motor_imagery
- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery):   facet stimulus_modality: ['auditory', 'proprioceptive'], catalog ['visual']
- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery):   facet stimulus_type: ['imposed_movement', 'words'], catalog ['symbols']
- Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery):   combined_with: [('hedtsk_rest', 'interleaved')], catalog []
- Regressive count while walking in the exoskeleton (dataset event regressive_count): 1 answers are still `assumed`
- Regressive count while walking in the exoskeleton (dataset event regressive_count): 1 answers use the nearest value
- Regressive count while walking in the exoskeleton (dataset event regressive_count): 1 answers have no value that fits
