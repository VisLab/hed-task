# Cao et al. (2019)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Cao, Z., Chuang, C.-H., King, J.-K., &amp; Lin, C.-T. (2019). Multi-channel EEG recordings during a sustained-attention driving task. Scientific Data, 6, 19.

**Paper:** DOI [10.1038/s41597-019-0027-4](https://doi.org/10.1038/s41597-019-0027-4); PMID [30952963](https://pubmed.ncbi.nlm.nih.gov/30952963/); [full text read](https://pmc.ncbi.nlm.nih.gov/articles/PMC6472414/)

**Datasets:** NEMAR [nm000275](https://nemar.org/dataexplorer/detail?dataset_id=nm000275)

**Model file:** `data/paper_models/cao_2019_sustained_attention_driving.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-02): README.md of dataset nm000275 (NEMAR); whole file read.
- **dataset events sidecar** (dataset file; full text, 2026-12-02): task-driving_events.json of dataset nm000275 (NEMAR): trial_type levels with HED; whole file read.
- **dataset metadata** (dataset file; fragments, 2026-12-02): The metadata record of dataset nm000275 (NEMAR): title, description, methods description, keywords; first 3000 characters read.

## Session structure

**driving session.** A pre-test at the start of the experiment checks that the instructions are understood and that the simulator causes no nausea; then the participant drives for up to 90 minutes without a break. Each participant did one to five such sessions, on the same or different days.

**Order of the parts:** fixed. Methods, Participants: "At the beginning of the experiment, a pre-test session was conducted to ensure the participants understood the instructions and to confirm that none were affected by simulator-induced nausea." Technical Validation, Behavioural validation: "At the beginning of the experiment, each subject wore a suitable cap for recording the electrophysiological data and was given 5 to 10 minutes to read the experimental instructions and complete the participant information sheet (questionnaire)." Methods, Experimental paradigm: "The driving task continued for 90 minutes without breaks." Table 2 Table 2 gives one to five sessions per subject, 62 in all.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | cap fitting; reading the instructions and filling in the participant information sheet | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 5 to 10 minutes (Technical Validation, Behavioural validation). A participant information sheet; whether it is a questionnaire in the catalog's sense is the coder's call. The paper does not say whether this is the same step as the pre-test of Methods, Participants. |
| 2 | pre-test: instructions and a check for simulator sickness | not modeled here | The paper says 'at the beginning of the experiment'; it does not say whether the pre-test was repeated before later sessions. |
| 3 | lane-keeping drive with lane-departure events | modeled below: **Lane-departure driving task (dataset label driving)** | Designed for 90 minutes; the dataset README gives recorded durations of about 41-118 minutes. |

## Lane-departure driving task (dataset label driving)

The participant sits in a real car frame on a motion platform and drives at a constant 100 km/h along an empty, straight, night-time highway shown on screens all around, keeping the car in the centre of the lane. Every 5 to 10 s the car is made to drift to the left or the right, and the participant steers it back to the lane centre as quickly as possible; the time from the start of the drift to the start of steering is the measure of drowsiness.

**In the study:** The only task of the study, run in 62 sessions by 27 participants (one to five sessions each).

**In the dataset:** [nm000275](https://nemar.org/dataexplorer/detail?dataset_id=nm000275) `driving`

### Relation to the catalog

**New task.** No catalog task has the game type Keep control, so no task is named and no differences are computed. The nearest catalog task in what it measures is the Psychomotor Vigilance Task: both take the reaction time to an unannounced event at random 2-10 s intervals as an index of alertness. It is not a variant of that task: the driver keeps a car on the lane centre all the time, the event is a disturbance of that state, the response is a corrective steer whose direction depends on the drift, and the drive lasts 90 minutes in a motion simulator with no feedback. The inclusion test of the Psychomotor Vigilance Task (press a button on seeing a counter, 10 minutes) is not met.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-keep-control">Keep control</a> | inferred | Methods, Experimental paradigm: "Each participant was instructed to quickly compensate for this perturbation by steering the wheel (response onset) to cause the car move back to the original cruising lane (response offset)."<br>Methods, Experimental paradigm: "Of note, the next trial occurred within a 5–10 second interval after finishing the current trial, during which the subject had to maneuverer the car back to the centre line of the third car lane."<br>The driver keeps a simulated car in its lane for the whole session, and at unpredictable times the car is made to drift and the driver steers it back. There are no trials apart from the drifts, and the measure is how fast control is recovered. That is Keep control. It is not Respond under a rule, which would model only the reaction to each drift and leave out the lane keeping between drifts. |
| Rule: *What does the player keep under control?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-thing-vehicle">vehicle</a> (default) | inferred | Methods, Experimental paradigm: "participants only reacted to the lane-perturbation event by turning the steering wheel and did not have to control the accelerator or brake pedals in this experiment."<br>What is controlled is a simulated car, steered with a wheel. |
| Rule: *How many things, or quantities of one thing, does the player control at once?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-dimensions-one">one</a> (default) | stated | Methods, Experimental paradigm: "participants only reacted to the lane-perturbation event by turning the steering wheel and did not have to control the accelerator or brake pedals in this experiment."<br>The participant only steers; the simulator holds the speed and the pedals are not used. |
| Rule: *What makes keeping control hard?* | <a href="../tasks/vocabulary.html#rule-keep-control-challenge-disturbances">disturbances</a> | inferred | Methods, Experimental paradigm: "Each participant was instructed to quickly compensate for this perturbation by steering the wheel (response onset) to cause the car move back to the original cruising lane (response offset)."<br>The car is pushed out of its lane at random intervals and the driver corrects; nothing else in the scene has to be dealt with. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Experimental paradigm: "The paradigm was designed to quantitatively measure the subject’s reaction time to perturbations during a continuous driving task."<br>Data Records, EEG signals: "The 33rd signal was used to describe the position of the simulated vehicle."<br>Methods, Experimental paradigm: "The simulation was designed to mimic non-ideal road surface that caused the car to drift with equal probability to the right or left of the third lane."<br>Methods, Experimental paradigm: "after finishing the current trial"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The car's lateral position is recorded throughout, so the recording is continuous. Interleaved: the two drift directions are mixed at random within the one drive. Not `fixed_time_trials`: the next drift comes 5-10 s after the current trial finishes, so the pace depends on the driver. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Experimental paradigm: "instructed to quickly compensate"<br>Methods, Participants: "The monetary compensation for one experimental session was approximately USD $20."<br>'Quickly' alone does not put speed before accuracy, so not `instructed_emphasis`. Payment for taking part is not a motivator. |
| Phases | none | inferred | Methods, Experimental paradigm: "The driving task continued for 90 minutes without breaks."<br>One unbroken drive. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-vestibular">vestibular</a> | inferred | Methods, Virtual-reality driving environment: "A VR driving environment with a dynamic driving simulator mounted on a six-degree-of-freedom Stewart motion platform ..."<br>Background &amp; Summary: "to study EEG dynamics in response to kinaesthetic stimuli during driving, we used a VR-based driving simulator with a motion platform to produce a somatic sensation similar to real-world situations"<br>Six projected scenes. The Background &amp; Summary passage is the only one that ties the motion platform to the stimulus in this dataset, and it may hold for only some sessions. Vestibular (felt as balance or body motion, in the vocabulary) is inferred from the motion platform; the paper does not say that the platform moved with the drift. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-imposed-movement">imposed movement</a> | inferred | Methods, Virtual-reality driving environment: "Six interactive highway driving scenes synchronised over local area networks were projected onto the screens"<br>Methods, Experimental paradigm: "The experimental paradigm simulated night-time driving on a four-lane highway, and the subject was asked to keep the car cruising in the centre of the lane."<br>Methods, Virtual-reality driving environment: "A VR driving environment with a dynamic driving simulator mounted on a six-degree-of-freedom Stewart motion platform ..."<br>A rendered highway seen from the driver's seat, which is stated. imposed_movement is inferred from the motion platform under the vehicle frame, on the same footing as vestibular under stimulus_modality: the paper does not say that the platform moved with the drift. One answer carries one basis, so the answer as a whole is inferred. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-vehicle-controls">vehicle controls</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-body-moving-device">body moving device</a> | stated | Methods, Experimental paradigm: "participants only reacted to the lane-perturbation event by turning the steering wheel and did not have to control the accelerator or brake pedals in this experiment."<br>Methods, Virtual-reality driving environment: "Six interactive highway driving scenes synchronised over local area networks were projected onto the screens at viewing angles of 0°, 42°, 84°, 180°, 276° and 318° to provide a nearly complete 360° visual field."<br>Methods, Virtual-reality driving environment: "A VR driving environment with a dynamic driving simulator mounted on a six-degree-of-freedom Stewart motion platform ..."<br>The response device is a steering wheel, which vehicle_controls covers. The display is six projected screens around a real vehicle frame, giving a view of nearly 360 degrees: an immersive_display. The frame stands on a six-degree-of-freedom motion platform, a body_moving_device; how far its motion was part of this dataset is discussed under stimulus_modality. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Experimental paradigm: "The paradigm was designed to quantitatively measure the subject’s reaction time to perturbations during a continuous driving task."<br>Data Records, EEG signals: "The 33rd signal was used to describe the position of the simulated vehicle."<br>Methods, Experimental paradigm: "The simulation was designed to mimic non-ideal road surface that caused the car to drift with equal probability to the right or left of the third lane."<br>Methods, Experimental paradigm: "after finishing the current trial"<br>The car's lateral position is recorded throughout, so the recording is continuous. Interleaved: the two drift directions are mixed at random within the one drive. Not `fixed_time_trials`: the next drift comes 5-10 s after the current trial finishes, so the pace depends on the driver. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | Methods, Virtual-reality driving environment: "A VR driving environment with a dynamic driving simulator mounted on a six-degree-of-freedom Stewart motion platform ..."<br>Projection screens all around, not a headset. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Participants: "Twenty-seven voluntary participants (age: 22–28 years) who were students or staff of the National Chiao Tung University ..." |

### Settings and material

**Material:** A computer-rendered, monotonous night-time straight four-lane divided highway with no other traffic, projected on six screens around a real vehicle frame on a six-degree-of-freedom motion platform; the car drifts left or right at random.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 90 | minutes without breaks | stated | Methods, Experimental paradigm: "The driving task continued for 90 minutes without breaks." |
| <a href="../tasks/vocabulary.html#setting-disturbance-interval">disturbance interval</a> | 5-10 | s from the end of one trial to the next drift | stated | Methods, Experimental paradigm: "Of note, the next trial occurred within a 5–10 second interval after finishing the current trial, during which the subject had to maneuverer the car back to the centre line of the third car lane." |
| <a href="../tasks/vocabulary.html#setting-travel-speed">travel speed</a> | 100 | km/h | stated | Methods, Virtual-reality driving environment: "The refresh rate of the scenario frame was set to emulate cruising at a speed of 100 km/hr." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | about 440 | trials per session (computed from Table 2: 81576 events / 3 per trial / 62 sessions) | inferred | Data Records, EEG signals: "the types of events ... were classified as deviation onset (mark: 251 or 252), response onset (mark 253) or response offset (mark 254)."<br>Table 2<br>Computed, not stated: Table 2 gives 81576 events in total (deviation onset, response onset and response offset, three per trial) over 62 sessions. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a real car frame on a motion platform, facing six projection screens that show a night-time highway with no other traffic. | stated | Methods, Virtual-reality driving environment: "A real vehicle frame (Make: Ford; Model: Probe) (Fig. 1c)"<br>Methods, Virtual-reality driving environment: "Six interactive highway driving scenes synchronised over local area networks were projected onto the screens"<br>Methods, Virtual-reality driving environment: "the experimental scenario involved a visually monotonous and unexciting night-time drive on a straight four-lane divided highway without other traffic." |
| 2 | The car cruises at a constant 100 km/h; the participant keeps it in the centre of the third lane using only the steering wheel. | stated | Methods, Virtual-reality driving environment: "The refresh rate of the scenario frame was set to emulate cruising at a speed of 100 km/hr."<br>Methods, Experimental paradigm: "the subject was asked to keep the car cruising in the centre of the lane."<br>Methods, Experimental paradigm: "participants only reacted to the lane-perturbation event by turning the steering wheel and did not have to control the accelerator or brake pedals in this experiment." |
| 3 | At a random moment the car begins to drift to the left or the right (deviation onset). | stated | Methods, Experimental paradigm: "lane-departure events were randomly induced to make the car drift from the original cruising lane towards the left or right sides (deviation onset)." |
| 4 | The participant steers to bring the car back (response onset) until it is back in the original lane (response offset). | stated | Methods, Experimental paradigm: "Each participant was instructed to quickly compensate for this perturbation by steering the wheel (response onset) to cause the car move back to the original cruising lane (response offset)." |
| 5 | 5 to 10 s after the car is back, the next drift begins; meanwhile the participant keeps the car on the lane centre. | stated | Methods, Experimental paradigm: "Of note, the next trial occurred within a 5–10 second interval after finishing the current trial, during which the subject had to maneuverer the car back to the centre line of the third car lane." |
| 6 | The drive goes on for 90 minutes without a break, with no alert if the participant falls asleep. | stated | Methods, Experimental paradigm: "The driving task continued for 90 minutes without breaks."<br>Methods, Experimental paradigm: "If the participant fell asleep during the experiment, no feedback was provided to alert him/her." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Drift direction: left, right | stated | Methods, Experimental paradigm: "The simulation was designed to mimic non-ideal road surface that caused the car to drift with equal probability to the right or left of the third lane." |
| Time on task: over a 90-minute drive without breaks (not a designed factor, but the source of the drowsiness the study measures) | inferred | Methods, Experimental paradigm: "The driving task continued for 90 minutes without breaks."<br>Technical Validation, Behavioural validation: "The RTs reflecting the participant’s promptness to respond to regular traffic events are considered an instantaneous measure of the level of fatigue and drowsiness."<br>Time on task is not described as a designed factor; it follows from the 90-minute drive and from the use of the reaction time as an index of fatigue and drowsiness. |

| Measurement | Basis | Evidence |
|---|---|---|
| Reaction time from deviation onset to response onset, as an index of fatigue and drowsiness | stated | Data Records, EEG signals: "Of note, the time period between deviation onset and response onset was defined as reaction time (RT)."<br>Technical Validation, Behavioural validation: "The RTs reflecting the participant’s promptness to respond to regular traffic events are considered an instantaneous measure of the level of fatigue and drowsiness." |
| Vehicle lateral position (recorded channel) | stated | Data Records, EEG signals: "The 33rd signal was used to describe the position of the simulated vehicle." |
| EEG | stated | Data Records, Data recording and storage: "Recorded EEG signals were collected using a wired EEG cap with 32 Ag/AgCl electrodes, including 30 EEG electrodes and 2 reference electrodes (opposite lateral mastoids)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Title: "Multi-channel EEG recordings during a sustained-attention driving task" |
| [Alerting](../processes/selective_and_sustained_attention.md#hed-alerting) | coder | Technical Validation, Behavioural validation: "The RTs reflecting the participant's promptness to respond to regular traffic events are considered an instantaneous measure of the level of fatigue and drowsiness." |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | coder | The measure is the latency of the steering response. |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Keeping the car on the lane centre and steering it back after a drift. |

### Participants and recording

**Participants:** n = 27. Twenty-seven voluntary participants (age: 22–28 years), students or staff of the National Chiao Tung University, each doing one or more sessions on the same or different days; 'In total, 62 EEG data sets were collected from these participants' (Methods, Participants; one to five sessions each, Table 2). A driver's licence was required; normal sleep for a week before and no alcohol, caffeine or strenuous exercise the day before. About USD $20 per session.

**Recorded:** EEG (32 channels: 30 scalp, 2 mastoid references; 500 Hz), Vehicle lateral position (simulator channel, recorded with the EEG), Facial video from a dashboard camera, used for live monitoring (not in the shared data)

### Game model limits

The study is built around time on task and the drowsiness it brings, and the model has no place for what a task is designed to do to the participant over time; it appears only as a manipulation and as the length of the session. The rule answers say that a vehicle is kept on course against disturbances, but not that each drift is a separately timed event whose response time is the measure.

### Notes

First coded from a fetch tool that gives short verbatim sentences and summaries; the full text was then read from the PDF on 2026-12-03 and the quotations checked against it. Not stated in the full paper: whether the motion platform moved with the drift (vestibular is inferred), the drift's speed or size (the only scale given is the lane width of 60 units), the exact instruction wording beyond 'quickly compensate', and whether the pre-test was repeated before later sessions. Every file name in Table 3 ends in 'm' or 'n' (for example s01_051017m.set and s01_060227n.set); the paper never explains the suffix, and it may mark a session-level condition such as motion platform on versus off (Background &amp; Summary mentions kinaesthetic stimuli from the motion platform) - a guess, not stated. Time on task and the drowsiness it induces are what the study is built around, yet the model has no place for what a game is designed to do to the player over time; it appears here only as a manipulation line and the session_duration setting. The experimenter's trial (one drift) is not something the driver experiences as a trial: the driver drives continuously. The dataset README adds an undocumented trigger 255 in two subjects. Re-coded on 2026-12-04 when the game type Keep control was added: the game type was respond_to_rule as the nearest value, and its rule answers and the gap rows for the game type and for those rules were removed.

