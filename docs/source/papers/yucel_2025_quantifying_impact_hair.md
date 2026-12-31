# Yücel et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Yücel, M. A., Anderson, J. E., Rogers, D., Hajirahimi, P., Farzam, P., Gao, Y., Kaplan, R. I., Braun, E. J., Mukadam, N., Duwadi, S., Carlton, L., Beeler, D., Butler, L. K., Carpenter, E., Girnis, J., Wilson, J., Tripathi, V., Zhang, Y., Sorger, B., von Lühmann, A., Somers, D. C., Cronin-Golomb, A., Kiran, S., Ellis, T. D., &amp; Boas, D. A. (2025). Quantifying the impact of hair and skin characteristics on fNIRS signal quality for enhanced inclusivity. Nature Human Behaviour, 9(12), 2651-2668.

**Paper:** DOI [10.1038/s41562-025-02274-7](https://doi.org/10.1038/s41562-025-02274-7); [full text read](https://doi.org/10.1038/s41562-025-02274-7)

**Datasets:** NEMAR [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377); OpenNeuro [ds006377](https://openneuro.org/datasets/ds006377)

**Model file:** `data/paper_models/yucel_2025_quantifying_impact_hair.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF, including Methods and the Extended Data table captions.
- **participants tsv** (dataset file; fragments, 2026-12-09): participants.tsv and participants.json of dataset on006377 (OpenNeuro ds006377): the Age and Gender columns.
- **dataset description** (dataset file; full text, 2026-12-09): dataset_description.json and README.md of dataset on006377 (OpenNeuro ds006377): name, authors and the citation of the paper; the README holds only the NEMAR provenance note. The mirror holds no task-*_events.json files.
- **nemar task table** (other; fragments, 2026-12-09): The rows of dataset on006377 in the hed-task NEMAR task-label table, used for the six task labels only.

**Tasks modeled:** Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH), Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH)

## Session structure

**fNIRS session.** One session with two experimenters. The cap is fitted quickly and rest run 1 (3 min) is recorded; the cap and hair are then adjusted thoroughly for up to 20 min, the room lights are changed and a shower cap is put on (the paper describes these light changes after proper capping and does not say whether they were also made before rest run 1), and rest run 2 (3 min) is recorded; one 6-min ball-squeezing run follows. Skin pigmentation, skin type, head size and hair (trichoscopy photographs) were also measured; the paper does not say at what point in the session.

**Order of the parts:** fixed. Methods, Experimental paradigms: "Participants completed the following tasks: two runs of 3-min resting state and one run of a 6-min ball-squeezing task." Methods, Experimental paradigms: "The first resting-state data were collected after fast capping, and the second resting-state data were collected after proper capping." Methods, fNIRS measurements, Cap placement: "Before the second resting run, the experimenters were instructed to make thorough adjustments of the cap and hair to improve signal quality (proper capping), which was guided by the continuous monitoring feature in Aurora." The two rest runs are ordered by design: one after fast capping, the other after proper capping. The paper does not state where the ball-squeezing run falls; it is placed last from the numbering of the dataset labels (001 to 004 rest, 009 and 010 ball), which is an inference. The time of the skin and hair measurements is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Fast capping (under 1 min) | not modeled here | Done by the experimenters. |
| 2 | Rest run 1 | modeled below: **Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH)** | 3 min, after fast capping; labels 001RestingLH and 002RestingRH. |
| 3 | Proper capping (up to 20 min) and light adjustments | not modeled here | Done by the experimenters. The light adjustments are described after proper capping; whether they also preceded rest run 1 is not stated. |
| 4 | Rest run 2 | modeled below: **Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH)** | 3 min, after proper capping; labels 003RestingLH and 004RestingRH. |
| 5 | Ball-squeezing run | modeled below: **Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH)** | 6 min; position after the rest runs inferred from the label numbers. |
| 6 | Skin and hair measurements (melanometer, Fitzpatrick rating, trichoscopy photographs, head measurements) | not modeled here | Point in the session not stated. |

## Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH)

The participant sits still for 3 minutes, keeping as still and mentally idle as possible, while fNIRS is recorded. This is done twice: once after the cap has only been put on quickly and once after the experimenters have adjusted the cap and moved hair from under the optodes.

**In the study:** Two 3-min rest runs at the start of the single fNIRS session: run 1 after a brief (under 1 min) fitting of the cap (fast capping), run 2 after up to 20 min of thorough cap and hair adjustment (proper capping).

**In the dataset:** [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `001RestingLH`, [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `002RestingRH`, [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `003RestingLH`, [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `004RestingRH`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Two 3-min rest blocks, the participant still and mentally idle, nothing presented: the base form of the Rest Task. Eye state is not stated. The runs serve to measure fNIRS signal quality, not brain activity at rest; that is a use of the recording, not a change to the task.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Methods, Experimental paradigms: "During the resting-state measurement, participants were instructed to remain as still and mentally idle as possible."<br>The participant is told to keep still and mentally idle; nothing is presented and nothing is reported, so the whole job is to hold an instructed state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | Methods, Experimental paradigms: "Participants completed the following tasks: two runs of 3-min resting state and one run of a 6-min ball-squeezing task."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no reward or payment tied to the rest runs; the participant rests because asked to. |
| Phases | none | none | inferred | Each run is one unbroken rest period. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Methods, Study population: "We recruited 115 participants (63 female, 51 male, 1 not reported; mean age = 26.4 years, s.d. = 10.3 years)"<br>Fig. 3 (age bins)<br>column Age (source: participants tsv)<br>The paper gives a mean age of 26.4 years (s.d. 10.3), and the age bins of Fig. 3 run from 18 to 74 years. The Age column of participants.tsv runs from 18 to 74, with 12 participants aged 31 to 59 and 4 aged 60 or over, so all three adult groups were tested. Participants reported no neurological or psychiatric disorder, so patients does not apply. |

### Settings and material

**Material:** Nothing is presented; the participant sits wearing the fNIRS cap, with overhead lights off, floor lamps on and an opaque shower cap over the fNIRS cap (certainly for run 2; for run 1 not stated).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 | min per run | stated | Methods, Experimental paradigms: "Participants completed the following tasks: two runs of 3-min resting state and one run of a 6-min ball-squeezing task." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The experimenters put on the cap and spend under a minute moving optodes to get a first contact with the scalp (fast capping). | stated | Methods, fNIRS measurements, Cap placement: "Before the first resting run, a brief (&lt;1 min) initial optode" |
| 2 | The participant sits still and mentally idle for 3 minutes while fNIRS is recorded (rest run 1). | stated | Methods, Experimental paradigms: "Participants completed the following tasks: two runs of 3-min resting state and one run of a 6-min ball-squeezing task."<br>Methods, Experimental paradigms: "During the resting-state measurement, participants were instructed to remain as still and mentally idle as possible."<br>Methods, Experimental paradigms: "The first resting-state data were collected after fast capping, and the second resting-state data were collected after proper capping." |
| 3 | The experimenters adjust the cap and push hair from under the optodes, applying gel where needed, for up to 20 minutes until every channel shows good signal quality (proper capping); room lights are then changed and a shower cap is put over the fNIRS cap. | stated | Methods, fNIRS measurements, Cap placement: "Before the second resting run, the experimenters were instructed to make thorough adjustments of the cap and hair to improve signal quality (proper capping), which was guided by the continuous monitoring feature in Aurora."<br>Methods, fNIRS measurements, Cap placement: "Proper capping was considered complete when all source"<br>Methods, fNIRS measurements, Cap placement: "These adjustments involved turning off overhead lights (pulse-width modulated light-emitting diodes), turning on floor lamps (incandescent bulbs) and placing an opaque shower cap over the fNIRS cap to block additional light sources, such as light from the computer monitor."<br>The paper places the light adjustments after optimal signal quality was reached; whether they were made before run 1 as well is not stated. |
| 4 | The participant again sits still and mentally idle for 3 minutes while fNIRS is recorded (rest run 2). | stated | Methods, Experimental paradigms: "The first resting-state data were collected after fast capping, and the second resting-state data were collected after proper capping."<br>Methods, Experimental paradigms: "During the resting-state measurement, participants were instructed to remain as still and mentally idle as possible." |

| Manipulation | Basis | Evidence |
|---|---|---|
| How well the cap was fitted before the run: fast capping (under 1 min) before run 1, proper capping (up to 20 min) before run 2. This is a manipulation of the recording, not of what the participant does. | stated | Methods, fNIRS measurements, Cap placement: "The rationale behind collecting resting-state data both after fast capping and proper capping was to enable a direct comparison of signal improvements resulting from thorough capping adjustments."<br>Results, Optode-scalp coupling through intensive hair adjustment: "Our study included two resting-state runs in order to evaluate the improvement obtained with thorough hair adjustment." |

| Measurement | Basis | Evidence |
|---|---|---|
| fNIRS signal quality of each channel: the scalp coupling index (SCI) and the signal mean, corrected and uncorrected, by region (forehead, side, back of the head). | stated | Methods, Experimental paradigms: "For signal quality assessments, we used the second resting-state data (the one after proper capping)."<br>Extended Data Table 5 |
| Relation of the signal-quality measures of run 2 to hair and skin characteristics, head size, sex and age, by correlation and multiple linear regression. | stated | Methods, Multiple linear regression analysis: "Multiple linear regression analysis was conducted to examine the relationship between participant-level factors and the signal quality metrics during the second resting-state run" |
| Change in signal quality from run 1 to run 2. | stated | Methods, Experimental paradigms: "To evaluate the signal improvement due to capping, we used the resting-state data after fast capping and the resting data after proper capping." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog | Linked to the Rest Task in the catalog. The paper makes no claim about cognitive processes during rest. |

### Participants and recording

**Participants:** n = 115. 115 participants (63 female, 51 male, 1 not reported; mean age 26.4 years, s.d. 10.3), with no self-reported neurological trauma or neurological or psychiatric disorder; of Asian (45), European or Caucasian (37) and African (27) descent, more than one race (3), not reported (2) and other (1). participants.tsv of the dataset lists 63 F and 52 M, ages 18 to 74.

**Recorded:** fNIRS, continuous wave, two NIRSport2 systems (one per hemisphere), 760 and 850 nm, 10.2 Hz; long (about 30 mm) and short (about 8 mm) channels over forehead, side and back of the head; only the right-hemisphere system analysed in the paper

### Notes

The paper does not say whether the eyes were open or closed, whether anything was on the screen during rest, or where the participant was looking. What the dataset labels mean is inferred, not stated: the mirror of on006377 holds no task files, so the labels are taken from hed-task data/datasets.json. LH and RH are read as left and right hemisphere: the paper says the data were taken with two NIRSport2 systems, one hemisphere with avalanche photodiode detectors and the other (right) with silicon photodiode detectors, and that the left-hemisphere data are in the shared dataset; each system seems to have written its own recording of each run. The leading numbers are read as the order of the recordings: 001/002 the first rest run (after fast capping), 003/004 the second (after proper capping), 009/010 the ball-squeezing run. Nothing read says what 005 to 008 were or why they are absent. Discrepancy with a dataset file: participants.tsv (column Gender) lists 63 F and 52 M for 115 participants, while the paper (Methods, Study population) gives 63 female, 51 male and 1 not reported.

## Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH)

The participant sits in front of a screen holding a rubber ball in each hand. A written word, with a sound, tells which hand to use; the participant squeezes the ball in that hand at their own pace for 5 seconds until told to stop, then rests for 5 to 15 seconds. Left and right trials come in random order, 15 of each.

**In the study:** One 6-min run, after the two rest runs, in the single fNIRS session.

**In the dataset:** [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `009BallLH`, [on006377](https://nemar.org/dataexplorer/detail?dataset_id=on006377) `010BallRH`

### Relation to the catalog

**New variant of [Rhythmic Movement Task](../tasks/hedtsk_rhythmic_movement.md).** The nearest catalog task is the Finger Tapping Task, the simple repeated motor task used to map motor cortex, which the paper calls a widely used motor task in fNIRS. Here the whole hand squeezes a rubber ball instead of a finger tapping a key, a word cue names the hand on each trial, and left and right trials are interleaved in fixed-time trials rather than blocks. The hand-grasping execution task of hed-task data/paper_models/guttmann_flury_2025_dataset_combining_eeg.json is matched the same way.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | Make a movement | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "This is a widely used motor task in fNIRS research, typically eliciting an increase in oxyhemoglobin concentration (HbO2) and a decrease in deoxyhemoglobin concentration (HbR) in the motor cortex region corresponding to the hand"<br>The squeezing is the point of the task: it is made so that the brain response that goes with it can be measured. It does not express a choice or a judgment, so it is Make a movement. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-repeated-movement">repeated movement</a> (default) | repeated movement | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "They continued the squeezing motion until instructed to stop."<br>The same squeeze of a ball is made over and over through each 5-s period. |
| Rule: *What sets the timing of the movement?* | **<a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a>** | self paced (differs) | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "They continued the squeezing motion until instructed to stop."<br>A cue on the screen starts each run of squeezes and an instruction stops it; within it the participant squeezes at a self-selected frequency. |
| Rule: *What decides which movement or target?* | **<a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a>** | fixed (differs) | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order."<br>The cue of each trial names the hand, left or right, in random order. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Experimental paradigms: "Each stimulus lasted 5 s, with rest intervals varying randomly between 5 and 15 s."<br>Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order."<br>Each cued squeezing period is one trial of 5 s, with a rest before the next. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a>** | instructed emphasis (differs) | assumed | No reward, payment tied to performance, or speed instruction is mentioned; the participant squeezes because asked to. |
| Phases | none | none | inferred | The run is one series of cued squeezing periods and rests, with no separate part described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>The cues are written words on the screen with an accompanying audio signal. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-real-objects">real objects</a> | open (not compared) | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "participants sat in front of a computer screen, holding a rubber ball in each hand."<br>The cue that says which hand to use is a written word; the rubber balls are real objects held and squeezed. The paper does not say what the audio signal was (a spoken word or a tone), so no type is given for it. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons (differs) | stated | Methods, Experimental paradigms: "participants sat in front of a computer screen, holding a rubber ball in each hand."<br>Methods, Experimental paradigms: "The stimulus presentation was created using PsychoPy software"<br>The cues are shown on a computer screen. The balls are plain rubber balls that measure nothing, so they are not a grip force device; they are listed under stimulus_type. The device that played the audio signal is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | blocked trials (differs) | stated | Methods, Experimental paradigms: "Each stimulus lasted 5 s, with rest intervals varying randomly between 5 and 15 s."<br>Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order."<br>The program sets each 5-s squeezing period and the random 5-15 s rest, and left- and right-hand trials are mixed in a fully random order within the one run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Methods, Study population: "We recruited 115 participants (63 female, 51 male, 1 not reported; mean age = 26.4 years, s.d. = 10.3 years)"<br>Fig. 3 (age bins)<br>column Age (source: participants tsv)<br>The paper gives a mean age of 26.4 years (s.d. 10.3), and the age bins of Fig. 3 run from 18 to 74 years. The Age column of participants.tsv runs from 18 to 74, with 12 participants aged 31 to 59 and 4 aged 60 or over, so all three adult groups were tested. Participants reported no neurological or psychiatric disorder, so patients does not apply. |

### Settings and material

**Material:** A rubber ball in each hand, and written-word cues with an audio signal on a computer screen, run in PsychoPy.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 30 (15 left hand, 15 right hand) | trials per run | stated | Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order." |
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 2 | hands (left, right) | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal." |
| <a href="../tasks/vocabulary.html#setting-movement-rate">movement rate</a> | self-selected | squeezes per second, not given | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6 | min (one run) | stated | Methods, Experimental paradigms: "Participants completed the following tasks: two runs of 3-min resting state and one run of a 6-min ball-squeezing task." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in front of a computer screen holding a rubber ball in each hand. | stated | Methods, Experimental paradigms: "participants sat in front of a computer screen, holding a rubber ball in each hand." |
| 2 | A written word with an audio signal tells the participant to squeeze the ball in the left or the right hand. | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal." |
| 3 | The participant squeezes that ball repeatedly at a self-selected rate for 5 s, until told to stop. | stated | Methods, Experimental paradigms: "At the start of the task, participants squeezed a ball in either their left or right hand at a self-selected frequency in response to visual cues presented on the screen, which included written words with accompanying audio signal."<br>Methods, Experimental paradigms: "They continued the squeezing motion until instructed to stop."<br>Methods, Experimental paradigms: "Each stimulus lasted 5 s, with rest intervals varying randomly between 5 and 15 s." |
| 4 | The participant rests for a random 5 to 15 s before the next cue; 15 left-hand and 15 right-hand trials come in fully random order in one 6-min run. | stated | Methods, Experimental paradigms: "Each stimulus lasted 5 s, with rest intervals varying randomly between 5 and 15 s."<br>Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Hand: left or right, randomized trial by trial. | stated | Methods, Experimental paradigms: "Each run consisted of 15 trials for both the left-hand and right-hand ball-squeezing conditions, presented in a fully randomized order." |

| Measurement | Basis | Evidence |
|---|---|---|
| Haemodynamic response (HbO2 and HbR) at motor cortex channels, estimated by a general linear model with short-separation regression. | stated | Methods, General linear model: "The haemodynamic response function (HRF) was estimated by a general linear model that uses ordinary least squares estimation." |
| t statistic of the HbO2 beta, and the change in HbO2, related to hair and skin characteristics, head size, sex and age by multiple linear regression. | stated | Methods, General linear model: "The t statistics for the beta value for the HbO2 fit were also obtained"<br>Extended Data Table 4<br>Methods, Experimental paradigms: "The ball-squeezing task was included to assess the effect of participant-level factors on actual haemoglobin changes and the resulting statistical outcomes." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | catalog | Linked to the Finger Tapping Task in the catalog; the squeezing is a hand movement of the same kind. |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | catalog | Methods, Experimental paradigms: "This is a widely used motor task in fNIRS research, typically eliciting an increase in oxyhemoglobin concentration (HbO2) and a decrease in deoxyhemoglobin concentration (HbR) in the motor cortex region corresponding to the hand"<br>Linked to the Finger Tapping Task in the catalog. The paper expects the squeezing to raise HbO2 in the motor cortex region of the hand, which fits the execution of the cued movement. |

### Participants and recording

**Participants:** n = 115. 115 participants (63 female, 51 male, 1 not reported; mean age 26.4 years, s.d. 10.3), with no self-reported neurological trauma or neurological or psychiatric disorder; of Asian (45), European or Caucasian (37) and African (27) descent, more than one race (3), not reported (2) and other (1). participants.tsv of the dataset lists 63 F and 52 M, ages 18 to 74.

**Recorded:** fNIRS, continuous wave, two NIRSport2 systems (one per hemisphere), 760 and 850 nm, 10.2 Hz; long (about 30 mm) and short (about 8 mm) channels over forehead, side and back of the head; only the right-hemisphere system analysed in the paper

### Notes

The paper does not say what the audio signal with each cue was, how it was played, how the stop instruction was given (an end of the cue or a separate signal), or what was on the screen during rest. The squeezing rate and force were not measured. The paper's numbers do not quite agree: 30 trials of 5 s with rests of 5-15 s take about 7.5 min at a mean rest of 10 s, against the 6-min run of Methods, Experimental paradigms; the values are recorded as stated. The ball run is placed after the two rest runs from the numbering of the dataset labels only; the paper lists the rest runs first but does not state the order. What the dataset labels mean is inferred, not stated: the mirror of on006377 holds no task files, so the labels are taken from hed-task data/datasets.json. LH and RH are read as left and right hemisphere: the paper says the data were taken with two NIRSport2 systems, one hemisphere with avalanche photodiode detectors and the other (right) with silicon photodiode detectors, and that the left-hemisphere data are in the shared dataset; each system seems to have written its own recording of each run. The leading numbers are read as the order of the recordings: 001/002 the first rest run (after fast capping), 003/004 the second (after proper capping), 009/010 the ball-squeezing run. Nothing read says what 005 to 008 were or why they are absent. Discrepancy with a dataset file: participants.tsv (column Gender) lists 63 F and 52 M for 115 participants, while the paper (Methods, Study population) gives 63 female, 51 male and 1 not reported. Timing: stimulus duration 5 s (cue period during which the ball is squeezed); between trials 5-15 s, random (rest between squeezing periods).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH): 1 answers are still `assumed`
- Resting state, runs 1 and 2 (dataset labels 001RestingLH, 002RestingRH, 003RestingLH, 004RestingRH): 0 differences from the base form of hedtsk_rest
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH): 1 answers are still `assumed`
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH): 5 differences from the base form of hedtsk_rhythmic_movement
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH):   rule pacing: 'cued_start', catalog 'self_paced'
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH):   rule selection: 'cued', catalog 'fixed'
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH):   motivator incentive: ['instructions_only'], catalog ['instructed_emphasis']
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH):   facet task_io_device: ['computer_screen'], catalog ['keys_or_buttons']
- Left- and right-hand ball-squeezing task (dataset labels 009BallLH, 010BallRH):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['blocked_trials']
