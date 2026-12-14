# Vered et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Vered, D., Katzir, Z., Grosbard, I. D., Thaler, A., &amp; Maidan, I. (2026). Electroencephalography-Based Clustering Reveals Robust Neurophysiological Subtypes in Parkinson’s Disease. Movement Disorders, 41(8), 2107-2116.

**Paper:** DOI [10.1002/mds.70348](https://doi.org/10.1002/mds.70348); [full text read](https://doi.org/10.1002/mds.70348)

**Datasets:** NEMAR [on007526](https://nemar.org/dataset/on007526); OpenNeuro [ds007526](https://doi.org/10.18112/openneuro.ds007526.v1.0.0)

**Model file:** `data/paper_models/vered_2026_electroencephalographybased_clustering_reveals.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Online supporting information of the paper: Table S1 (mapping of electrodes to regions), the clustering analysis section and Tables S2-S11, Figures S1-S8. Analysis and results rather than the procedure of the recordings; not available to the coder.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset on007526 (OpenNeuro ds007526): participants, inclusion and exclusion criteria, the two recording conditions, clinical measures and EEG system.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of NEMAR dataset on007526: 144 rows (116 PD, 28 HC) with group, MDS-UPDRS, MoCA, age, sex, disease duration, LEDD, PIGD and TD scores and Color Trails time.

**Tasks modeled:** Seated resting state with eyes open (dataset label rest), Treadmill walking (dataset label walk)

## Session structure

**assessment protocol.** Each participant went through clinical and cognitive assessments (MDS-UPDRS, MoCA, Color Trails Test), two 1-minute over-ground walks along a 20-m corridor (normal, and while counting backwards by sevens), and two 4-minute EEG recordings: seated rest with eyes open and walking on a treadmill. Patients were tested in their ON medication state. The paper does not say in what order the parts came or whether they were on one day.

**Order of the parts:** not stated. Methods, Data Collection: "All participants underwent a comprehensive assessment protocol." Methods, Data Collection: "Motor function was evaluated using two walking over-ground tasks, 1 min of normal walking and 1 min of walking while performing serial-7 subtractions (dual-task), along a 20-m corridor." Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill." The paper lists the assessments and the two EEG conditions but gives no order or timing for them; the dataset README does not either.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | clinical rating (MDS-UPDRS) and cognitive screening (MoCA) | not modeled here | Not modeled. The MoCA is a clinician-administered screening test, not a questionnaire. |
| 2 | Color Trails Test, parts 1 and 2 | not modeled here; catalog task [Trail Making Task](../tasks/hedtsk_trail_making.md) | Not modeled; the Color Trails Test is the catalog variant hedvar_trail_making__color_trails. CTT1 and CTT2 are compared across the EEG clusters (Results, Clinical Profiles), but the test was not recorded with EEG and is outside the scope of this model. |
| 3 | over-ground walking, 1 min normal and 1 min while doing serial-7 subtractions (dual task), along a 20-m corridor | not modeled here | Not modeled and not recorded with EEG; gait speed and the number of subtractions are used to describe the clusters. The subtraction alone is the catalog variant hedvar_mental_arithmetic__serial_subtraction. |
| 4 | seated rest with eyes open, EEG | modeled below: **Seated resting state with eyes open (dataset label rest)** | 4 min. |
| 5 | treadmill walking, EEG | modeled below: **Treadmill walking (dataset label walk)** | 4 min. |

## Seated resting state with eyes open (dataset label rest)

The participant sits with eyes open for about 4 minutes while EEG is recorded.

**In the study:** One of the two EEG conditions, recorded from all participants (the dataset holds 144 rest recordings).

**In the dataset:** [on007526](https://nemar.org/dataexplorer/detail?dataset_id=on007526) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated rest with the eyes open for 4 minutes, within the 3 to 10 minutes of the base form; eye state is one of the catalog manipulations and only one state was recorded.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 1: "Sitting" (source: dataset readme)<br>The participant sits with the eyes open for 4 minutes while EEG is recorded, with nothing presented and nothing to answer; that is the instructed resting state of Hold a state. The paper does not give the instruction, but a resting-state recording is one in which the participant is asked to sit and rest, and the recording was made in the laboratory, not on a ward, so it is not Be observed. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; the paper mentions no reward or payment. |
| Phases | none | none | inferred | A single 4-minute recording with no parts. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Each condition is given as 4 min of one activity with nothing presented, so there are no trial boundaries. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | stated | Methods, Participants: "We enrolled 116 PD patients and 30 healthy controls (HC)"<br>Methods, Participants: "(1) aged between 40 and 90 years; (2) a Hoehn and Yahr stage of 2 or less"<br>Methods, Participants: "Healthy controls were required to be aged between 40 and 90 years of age, community-dwelling, and functionally independent."<br>Table 1<br>Participants were 40 to 90 years old (Table 1 gives mean ages of about 61 for the controls and 66 for the patients), so both adults and older adults were tested; 116 of them were patients with Parkinson's disease, tested in their ON medication state. |

### Settings and material

**Material:** None: the participant sits with eyes open and nothing is presented.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 | min | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 1: "Duration: ~4 minutes" (source: dataset readme) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits with eyes open for about 4 minutes while EEG is recorded. | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 1: "Eyes open" (source: dataset readme) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Group: Parkinson's disease (in the ON medication state), healthy controls | stated | Abstract: "EEG recordings were obtained from 116 PD patients and 30 healthy controls during resting state and treadmill walking."<br>Methods, Participants: "Patients were assessed during their ‘ON’ medication state, approximately 1 hr after their last dose of dopaminergic medication, to minimize variability and ensure comparable conditions during EEG acquisition."<br>Group is a property of the participant, not a condition of the task; the analysis clusters the patients on their EEG. |

| Measurement | Basis | Evidence |
|---|---|---|
| Relative EEG power in the theta, alpha, beta and gamma bands, and the aperiodic exponent of the power spectrum, in 13 scalp regions | stated | Methods, Feature Engineering: "Spectral features included relative power in canonical frequency bands (theta, alpha, beta, gamma), along with parametrizations of the aperiodic component of the power spectrum, estimated using the FOOOF algorithm." |
| Signal complexity: permutation entropy and Lempel-Ziv complexity | stated | Methods, Feature Engineering: "signal complexity was assessed using permutation entropy (PermEn)" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | catalog |  |

### Participants and recording

**Participants:** n = 146. 116 Parkinson's disease patients (Hoehn and Yahr stage 2 or less, MoCA 21 or higher, tested ON medication) and 30 healthy controls, all aged 40 to 90. The dataset has 144 participants (28 controls) and 144 rest recordings.

**Recorded:** EEG (64 channels)

### Notes

The paper does not give the instruction for the rest recording, whether a fixation mark was shown, whether rest came before or after walking, or whether the two recordings were on the same day. The dataset files differ from the paper in several places: README.md line 14 gives 28 healthy controls where the paper gives 30, and participants.tsv has 28 HC rows; README.md line 18 gives Hoehn and Yahr stage 3 or less as an inclusion criterion where the paper gives 2 or less; participants.tsv line 76 (sub-075, PD) gives age 39 where the paper requires 40 to 90.

## Treadmill walking (dataset label walk)

The participant walks on a treadmill for about 4 minutes at a comfortable speed, holding the handrails, while EEG is recorded.

**In the study:** The second of the two EEG conditions (the dataset holds 133 walking recordings against 144 rest recordings).

**In the dataset:** [on007526](https://nemar.org/dataexplorer/detail?dataset_id=on007526) `walk`

### Relation to the catalog

**New task.** The catalog has no walking or locomotion task. Its Make a movement tasks (hedtsk_rhythmic_movement, hedtsk_visuomotor_adaptation, hedtsk_motor_sequence_learning) are hand movements, and walking appears only as an imagined movement in a variant of Motor Imagery (hedvar_motor_imagery__imagined_walking_with_exoskeleton). Proposed new task: steady walking (on a treadmill or over ground) while brain activity is recorded.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Introduction: "Moreover, EEG can be recorded during naturalistic tasks such as walking, providing insight into the neural dynamics underlying both motor and cognitive impairments."<br>Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme)<br>The participant walks, and the brain activity that goes with the walking is what is measured and compared with rest; nothing is presented, and no response, target or score is involved. That is Make a movement, whose boundary names the brain activity that goes with the movement as a measure. Keep control was weighed, since walking on a moving belt means keeping pace and balance, but nothing is arranged to push the walker off course, the handrails are held, and the study measures neither how well gait is kept nor a reaction to a disturbance; the gait measures of the study come from separate over-ground walks without EEG. Hold a state was weighed and rejected because the participant moves throughout. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-locomotion">locomotion</a> | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>The participant walks for about 4 minutes. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-externally-paced">externally paced</a> | inferred | Methods, EEG Acquisition and Preprocessing: "4 min of walking on a treadmill"<br>Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme)<br>The treadmill belt sets the rate of walking throughout; the dataset README gives the speed only as comfortable, and neither source says when or by whom it was set. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> (default) | inferred | The same walking throughout. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is won or lost; the paper mentions no reward or payment. |
| Phases | none | inferred | A single 4-minute recording with no parts. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stationary-movement-device">stationary movement device</a> | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme)<br>A treadmill is a stationary movement device. The handrails are part of it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Each condition is given as 4 min of one activity with nothing presented, so there are no trial boundaries. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "We enrolled 116 PD patients and 30 healthy controls (HC)"<br>Methods, Participants: "(1) aged between 40 and 90 years; (2) a Hoehn and Yahr stage of 2 or less"<br>Methods, Participants: "Healthy controls were required to be aged between 40 and 90 years of age, community-dwelling, and functionally independent."<br>Table 1<br>Participants were 40 to 90 years old (Table 1 gives mean ages of about 61 for the controls and 66 for the patients), so both adults and older adults were tested; 116 of them were patients with Parkinson's disease, tested in their ON medication state. |

### Settings and material

**Material:** None presented: the participant walks on a motorized treadmill, holding its handrails.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 | min | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 2: "Duration: ~4 minutes" (source: dataset readme) |
| <a href="../tasks/vocabulary.html#setting-travel-speed">travel speed</a> | comfortable speed (not given as a number) | - | stated | Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme)<br>Only the dataset README gives the speed, and only as comfortable; who chose it and whether it was the speed of the over-ground walk is not said. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant stands on a treadmill and holds its handrails. | stated | Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme) |
| 2 | The participant walks at a comfortable speed for about 4 minutes while EEG is recorded. | stated | Methods, EEG Acquisition and Preprocessing: "EEG data were acquired from 64 scalp electrodes positioned according to the international 10–20 system, during two distinct conditions: 4 min of seated restingstate with eyes open and 4 min of walking on a treadmill."<br>Experimental Design, item 2: "Walking on a treadmill at a comfortable speed while holding the handrails." (source: dataset readme) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Group: Parkinson's disease (in the ON medication state), healthy controls | stated | Abstract: "EEG recordings were obtained from 116 PD patients and 30 healthy controls during resting state and treadmill walking."<br>Methods, Participants: "Patients were assessed during their ‘ON’ medication state, approximately 1 hr after their last dose of dopaminergic medication, to minimize variability and ensure comparable conditions during EEG acquisition."<br>Group is a property of the participant, not a condition of the task. |
| Behavioral state: walking compared with seated rest (the other modeled task) | stated | Methods, Feature Importance: "This analysis was conducted separately for the sitting and walking conditions"<br>Discussion: "each characterized by unique neurophysiological profiles across two behavioral states, resting and walking" |

| Measurement | Basis | Evidence |
|---|---|---|
| Relative EEG power in the theta, alpha, beta and gamma bands, and the aperiodic exponent of the power spectrum, in 13 scalp regions | stated | Methods, Feature Engineering: "Spectral features included relative power in canonical frequency bands (theta, alpha, beta, gamma), along with parametrizations of the aperiodic component of the power spectrum, estimated using the FOOOF algorithm."<br>Results, Neurophysiological Profiles: "During walking, differences were observed only in relative power: both PD-0 and PD-2 exhibited higher beta power compared with HC, whereas PD-1 showed lower beta power" |
| Signal complexity: permutation entropy and Lempel-Ziv complexity | stated | Methods, Feature Engineering: "signal complexity was assessed using permutation entropy (PermEn)" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Proprioception](../processes/motor_preparation_timing_and_execution.md#hed-proprioception) | coder | Walking is guided by the sense of the position and movement of the legs; the authors name no process for the walking condition beyond motor-related beta activity. |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | coder | Discussion: "reflecting both cognitiverelated slowing and motor-related beta-band alterations"<br>The authors attribute the beta differences during walking to motor activity; the nearest process in the list is the overt production of movement, though it is defined for a selected response. |

### Participants and recording

**Participants:** n = 146. 116 Parkinson's disease patients (Hoehn and Yahr stage 2 or less, MoCA 21 or higher, able to walk independently for at least 5 minutes, tested ON medication) and 30 healthy controls, all aged 40 to 90. The dataset has 144 participants (28 controls) and 133 walking recordings.

**Recorded:** EEG (64 channels)

### Game model limits

The rule answers say that the participant walks at a rate set by the treadmill. They do not say whether anything supports or disturbs the walking: here the handrails are held, which is only in the procedure.

### Notes

The paper says only that the walking was 4 minutes on a treadmill; the comfortable speed and the holding of the handrails are in the dataset README alone (README.md line 42). Not stated in either source: the speed in m/s and who set it, any instruction about gaze or talking, whether the walking came before or after the rest recording, and why 11 participants have no walking recording (README.md line 41 gives 133 walking recordings, line 36 gives 144 rest recordings). The dataset files differ from the paper: README.md line 14 gives 28 healthy controls where the paper gives 30 (participants.tsv has 28 HC rows); README.md line 18 gives Hoehn and Yahr stage 3 or less where the paper gives 2 or less; participants.tsv line 76 (sub-075, PD) gives age 39 where the paper requires 40 to 90; and the paper says all 146 participants completed the EEG assessments while the dataset has 133 walking recordings.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Seated resting state with eyes open (dataset label rest): 1 answers are still `assumed`
- Seated resting state with eyes open (dataset label rest): 0 differences from the base form of hedtsk_rest
- Treadmill walking (dataset label walk): 1 answers are still `assumed`
