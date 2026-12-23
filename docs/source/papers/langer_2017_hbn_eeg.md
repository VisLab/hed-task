# Langer et al. (2017)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Langer, N., Ho, E. J., Alexander, L. M., Xu, H. Y., Jozanovic, R. K., Henin, S., Petroni, A., Cohen, S., Marcelle, E. T., Parra, L. C., Milham, M. P., &amp; Kelly, S. P. (2017). A resource for assessing information processing in the developing brain using EEG and eye tracking. Scientific Data, 4, 170040.

**Paper:** DOI [10.1038/sdata.2017.40](https://doi.org/10.1038/sdata.2017.40); PMID [28398357](https://pubmed.ncbi.nlm.nih.gov/28398357/); [full text read](https://pmc.ncbi.nlm.nih.gov/articles/PMC5387929/)

**Datasets:** NEMAR [nm000153](https://nemar.org/dataexplorer/detail?dataset_id=nm000153)

**Model file:** `data/paper_models/langer_2017_hbn_eeg.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-02): README.md of the dataset on005505 (OpenNeuro ds005505, HBN-EEG Release 1), read whole.
- **dataset participants** (dataset file; fragments, 2026-12-02): participants.tsv of the dataset on005505: the header and the row count only.
- **dataset metadata** (dataset file; fragments, 2026-12-02): .nemar/metadata.json of the dataset on005505: the title and the description only.
- **dataset sidecar restingstate** (dataset file; full text, 2026-12-02): task-RestingState_events.json of the dataset on005505, read whole.
- **dataset sidecar despicableme** (dataset file; full text, 2026-12-02): task-DespicableMe_events.json of the dataset on005505, read whole.
- **dataset sidecars other** (dataset file; full text, 2026-12-02): The other eight task-*_events.json sidecars of the dataset on005505 (surroundSupp, DiaryOfAWimpyKid, FunwithFractals, ThePresent, contrastChangeDetection, seqLearning6target, seqLearning8target, symbolSearch), read whole.

**Tasks modeled:** Resting-state (dataset label RestingState), Surround suppression (dataset label surroundSupp), Naturalistic stimuli (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent), Contrast change detection (dataset label contrastChangeDetection), Sequence learning (dataset labels seqLearning6target, seqLearning8target), Symbol search (dataset label symbolSearch)

## Session structure

**EEG and eye-tracking session.** One session of about 3 hours in a dark, sound-attenuated room with a chin rest; the eye tracker is calibrated before each paradigm and there are two breaks. Instructions are on the screen; a research assistant answers questions over an intercom from the control room and checks compliance through a live video feed, and participants of about 12 or younger have a research assistant in the room as a proctor. Parts are listed in the paper's numbering of the paradigms, which the dataset README repeats; the paper says the order was the same for everyone but does not say that the numbering is that order.

**Order of the parts:** fixed. Methods, Data acquisition overview: "The order of the EEG and eye tracking paradigms was the same for all participants."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eye-tracker calibration (5-point grid), before each paradigm | not modeled here | Repeated before every paradigm. |
| 2 | resting state | modeled below: **Resting-state (dataset label RestingState)** | Paradigm #1. |
| 3 | surround suppression | modeled below: **Surround suppression (dataset label surroundSupp)** | Paradigm #2; two blocks. |
| 4 | video clips | modeled below: **Naturalistic stimuli (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent)** | Paradigm #3; four clips, four dataset labels. |
| 5 | contrast change detection | modeled below: **Contrast change detection (dataset label contrastChangeDetection)** | Paradigm #4; three blocks. |
| 6 | sequence learning | modeled below: **Sequence learning (dataset labels seqLearning6target, seqLearning8target)** | Paradigm #5; one version by age; training block first. |
| 7 | symbol search | modeled below: **Symbol search (dataset label symbolSearch)** | Paradigm #6; training block first. |
| 8 | two breaks, with snacks and juice | not modeled here | The paper does not say where in the order the breaks fell. |

**cognitive and questionnaire session.** About 2 hours of cognitive tests and parent and self-report questionnaires, on the same day after the EEG session or on another day. Cognitive tests are given by trained research assistants in a sound-shielded room; the Implicit Association Test is done at a computer in a room separate from the EEG laboratory. Not modeled.

**Order of the parts:** not stated. Methods, Participants and experiment overview: "participants were permitted to split their visit into two shorter sessions, lasting 3 h (EEG recording and eye tracking portion) and 2 h (cognitive and behavioral assessment portion) respectively." Methods, Participants and experiment overview: "For those who elected to participate in the single, full-length session, the EEG and eye tracking tasks always preceded the cognitive and behavioral testing."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Implicit Association Test (self-worth), 5 blocks in fixed order | not modeled here; catalog task [Implicit Association Task](../tasks/hedtsk_implicit_association.md) | Table 3: computerized 'categorization game', E or I keys; 'The five blocks were presented in the same order for all participants.' About 5 min; all participants. |
| 2 | Digit Span forward and backward (WISC-R) | not modeled here; catalog task [Memory Span Task](../tasks/hedtsk_memory_span.md) | Table 3: the examiner reads the sequences aloud; 'All participants completed this measure, regardless of age.' |
| 3 | WASI-II (Vocabulary, Similarities, Block Design, Matrix Reasoning) and WIAT-IIA (reading, math calculation, spelling) | not modeled here | Table 3: only participants not recently assessed at the Child Mind Medical Practice; about 30 and 45 min. |
| 4 | questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Self- and parent-report questionnaires of Table 3. Methods: 'Behavioral self-report measures were acquired via the online Self-Assessment Portal of the Collaborative Informatics and Neuroimaging Suite (COINS)', so they may not belong to the in-lab session at all. |

## Resting-state (dataset label RestingState)

The participant sits with the head on a chin rest and looks at a cross in the middle of the screen. A recorded voice says when to open the eyes (20 s) and when to close them (40 s); this alternates five times.

**In the study:** Paradigm #1 (Passive) of the EEG session.

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest with eye state alternated on a spoken request, in short blocks (20 s and 40 s) instead of one block of minutes. During eyes open the instruction is to fixate the cross, which the catalog would call the Fixate Task; eyes closed is two thirds of the time.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Paradigm #1, Participant Instructions: "Fixate on the central cross. Open or close your eyes when you hear the request for it."<br>Nothing calls for a response. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Data acquisition overview: "Participants were also offered snacks and juice during the breaks"<br>The paper is silent on reward for performance. It mentions only refreshments during the breaks, which are not tied to performance. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Paradigm #1, Stimuli &amp; Experimental Design: "Participants viewed a standard fixation cross in the center of the computer screen. The recorded voice of a female research assistant instructed them to ‘now open your eyes’ (rest with eyes open for 20 s) and ‘now close your eyes’ (rest with eyes closed for 40 s)" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | open (not compared) | stated | Paradigm #1, Stimuli &amp; Experimental Design: "Participants viewed a standard fixation cross in the center of the computer screen. The recorded voice of a female research assistant instructed them to ‘now open your eyes’ (rest with eyes open for 20 s) and ‘now close your eyes’"<br>The spoken phrases that say when to open and close the eyes (text, spoken) are cues. The fixation cross is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | open (not compared) | inferred | Methods, Data acquisition overview: "Participants were seated in a sound-attenuated and dark experiment room at a distance of 70 cm from a 17-inch CRT monitor"<br>Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>HED annotation: "Auditory-presentation, Loudspeaker" (source: dataset sidecar restingstate)<br>The loudspeaker comes from the HED annotation of the later dataset release; the paper does not say how the voice was played (speaker or headphones). |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | continuous recording (differs) | stated | Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s"<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes closed for 40 s"<br>Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times" |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>The paper's sample; the dataset release has 136 participants aged 5-21. |

### Settings and material

**Material:** A fixation cross at the center of the screen and a recorded voice asking the participant to open or close the eyes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (eyes open), 40 (eyes closed) | s | stated | Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s"<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes closed for 40 s" |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 5 | open-closed cycles | stated | Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times, alternating between eyes opened and eyes closed" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark room with the head on a chin rest and looks at a central cross. | stated | Methods, Data acquisition overview: "Participants were seated in a sound-attenuated and dark experiment room"<br>Methods, Data acquisition overview: "A stable head position was ensured via the chin rest."<br>Paradigm #1, Participant Instructions: "Fixate on the central cross." |
| 2 | A voice asks the participant to open the eyes; they rest with eyes open for 20 s. | stated | Paradigm #1, Stimuli &amp; Experimental Design: "The recorded voice of a female research assistant instructed them to ‘now open your eyes’ (rest with eyes open for 20 s)" |
| 3 | A voice asks the participant to close the eyes; they rest with eyes closed for 40 s. | stated | Paradigm #1, Stimuli &amp; Experimental Design: "‘now close your eyes’ (rest with eyes closed for 40 s)" |
| 4 | The open-closed cycle is repeated five times. | stated | Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times, alternating between eyes opened and eyes closed" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open (20 s), closed (40 s) | stated | Paradigm #1, Stimuli &amp; Experimental Design: "‘now open your eyes’ (rest with eyes open for 20 s) and ‘now close your eyes’ (rest with eyes closed for 40 s)" |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG spectra (the paper's main interest is eyes closed) | stated | Paradigm #1, Output Measures: "One can examine the data in the frequency domain using classical power spectral analysis"<br>Paradigm #1, Stimuli &amp; Experimental Design: "For purposes of analysis, we were mainly interested in the eyes-closed condition, due to the lower frequency of eye blinks." |
| Eye position and pupil size (eyes open) | inferred | Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>The eye tracker ran during every paradigm; with the eyes closed it records no gaze, so the usable record is from the eyes-open blocks. The paper names no eye measure for this paradigm. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### Game model limits

The game type Hold a state has no rule answers, so the model does not say that eyes open and eyes closed alternate on a spoken request, in short blocks of 20 s and 40 s, five times over; that is only in the procedure and the settings.

### Notes

The paper's Table 1 gives the aim as 'Measures endogenous brain activity during rest.' Not stated: whether gaze was required during eyes open beyond the instruction.

## Surround suppression (dataset label surroundSupp)

The participant keeps the eyes on a central spot while four small grating disks around it flicker on and off for a few seconds at a time, sometimes with a grating background around them. Nothing is asked about the disks.

**In the study:** Paradigm #2 (Passive) of the EEG session.

### Relation to the catalog

**New task.** No catalog task presents flickering gratings for a steady-state response with only a fixation instruction.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Paradigm #2, Participant Instructions: "Just maintain fixation on the central spot at all times."<br>The flickering disks are shown and the EEG response to them is the measure; no judgment about them is asked. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | inferred | Paradigm #2, Participant Instructions: "Just maintain fixation on the central spot at all times."<br>The only instruction is about fixation. Nothing is said about the disks. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Data acquisition overview: "Participants were also offered snacks and juice during the breaks"<br>The paper is silent on reward for performance. It mentions only refreshments during the breaks, which are not tied to performance. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Paradigm #2, Stimuli &amp; Experimental Design: "four circular ‘foreground’ stimuli (vertical grating, radius 2°) were flickered on-and-off at 25 Hz" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | stated | Paradigm #2, Stimuli &amp; Experimental Design: "four circular ‘foreground’ stimuli (vertical grating, radius 2°)" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Methods, Data acquisition overview: "at a distance of 70 cm from a 17-inch CRT monitor"<br>Paradigm #2, Stimuli &amp; Experimental Design: "Eye gaze was monitored continually using the eye tracker." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Paradigm #2, Stimuli &amp; Experimental Design: "foreground and surround stimuli were simultaneously presented for 2,400 ms"<br>Paradigm #2, Stimuli &amp; Experimental Design: "Across trials, we randomly varied foreground contrast (0%, 30%, 60% or 100%)"<br>Paradigm #2, Stimuli &amp; Experimental Design: "Each trial began with the presentation of the fixation spot for 500 ms, after which the foreground and surround stimuli were simultaneously presented for 2,400 ms." |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>The paper's sample; the dataset release has 136 participants aged 5-21. |

### Settings and material

**Material:** Four peripheral vertical-grating disks (radius 2 degrees) at 5 degrees eccentricity, at polar angles of 20 degrees above and 45 degrees below the horizontal meridian, flickering at 25 Hz with the upper disks in opposite phase to the lower, with or without a full-contrast grating surround that is parallel or orthogonal to them, around a central fixation spot.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 25 | Hz flicker | stated | Paradigm #2, Stimuli &amp; Experimental Design: "flickered on-and-off at 25 Hz" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 0, 30, 60 or 100 | % foreground contrast | stated | Paradigm #2, Stimuli &amp; Experimental Design: "we randomly varied foreground contrast (0%, 30%, 60% or 100%)"<br>The value is the paper's. The dataset sidecar gives 0, 1/3, 2/3 and 1. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 2 blocks of 64 | trials | stated | Paradigm #2, Stimuli &amp; Experimental Design: "The entire task was recorded in two blocks, each consisting of 64 trials and lasting ~3.6 min." |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 5 | degrees of visual angle | stated | Paradigm #2, Stimuli &amp; Experimental Design: "at polar angles of 20° above (upper) and 45° below (lower) the horizontal meridian at an eccentricity of 5°" |

### Combined games

- hold state, throughout. The only instruction is to keep fixation on the central spot.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation spot is shown at the center of the screen; the participant keeps the eyes on it. | stated | Paradigm #2, Participant Instructions: "Just maintain fixation on the central spot at all times." |
| 2 | Each trial starts with the fixation spot alone for 500 ms. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "Each trial began with the presentation of the fixation spot for 500 ms" |
| 3 | Four grating disks around it flicker at 25 Hz for 2.4 s, at one of four contrasts, with no surround or with a parallel or orthogonal grating surround. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "four circular ‘foreground’ stimuli (vertical grating, radius 2°) were flickered on-and-off at 25 Hz"<br>Paradigm #2, Stimuli &amp; Experimental Design: "after which the foreground and surround stimuli were simultaneously presented for 2,400 ms"<br>Paradigm #2, Stimuli &amp; Experimental Design: "Across trials, we randomly varied foreground contrast (0%, 30%, 60% or 100%), surround contrast (0% or 100%) and surround orientation (parallel or orthogonal to the foreground, i.e., vertical or horizontal)." |
| 4 | 500 ms pass before the next trial. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "After an inter-trial interval of 500 ms, the following trial was initiated." |
| 5 | Trials follow one another in two blocks of 64. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "The entire task was recorded in two blocks, each consisting of 64 trials" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Foreground contrast: 0, 30, 60, 100 % | stated | Paradigm #2, Stimuli &amp; Experimental Design: "Across trials, we randomly varied foreground contrast (0%, 30%, 60% or 100%)" |
| Surround contrast: 0, 100 % | stated | Paradigm #2, Stimuli &amp; Experimental Design: "surround contrast (0% or 100%)" |
| Surround orientation: parallel, orthogonal to the foreground | stated | Paradigm #2, Stimuli &amp; Experimental Design: "surround orientation (parallel or orthogonal to the foreground, i.e., vertical or horizontal)" |

| Measurement | Basis | Evidence |
|---|---|---|
| Steady-state visual evoked potential (SSVEP) amplitude at 25 Hz | stated | Paradigm #2, Output Measures: "The flickering foreground elicits a steady-state visual evoked potential (SSVEP) in the EEG over the posterior scalp at the fundamental frequency of stimulation" |
| Surround suppression of the SSVEP | stated | Paradigm #2, Output Measures: "Surround suppression is measured as a relative reduction in amplitude of the SSVEP due to surround contrast." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Paradigm #2, Task Overview: "thereby providing insight into relative levels of excitability and inhibition in the human cortex."<br>The paradigm measures how strongly visual cortex responds to the flicker and how much the surround suppresses that response. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog | From the combined Fixate Task. |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### Notes

The foreground contrasts in the paper (0, 30, 60, 100 %) and in the dataset sidecar (0, 1/3, 2/3, 1) differ slightly. The dataset sidecar distinguishes three stimulus conditions (parallel opposite-phase, parallel in-phase, orthogonal surround); the paper varies surround contrast and orientation, and gives opposite temporal phase for the upper versus lower disks as a fixed property of every trial ('we flickered the upper disks with opposite temporal phase relative to the lower disks in the foreground'), so the sidecar's in-phase condition is not in the paper. Timing: stimulus duration 2400 ms; between trials 1000 ms (an interval of 500, then the fixation spot alone for 500).

## Naturalistic stimuli (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent)

The participant watches four short video clips with sound, from television and film, after being told: 'Now you can watch video clips. Enjoy!'

**In the study:** Paradigm #3 (Passive) of the EEG session; four short clips, one game.

### Relation to the catalog

**New task.** No catalog task is free viewing of film clips with no judgment and no report. The four dataset labels are one game; the clip is material, not a rule.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Paradigm #3, Participant Instructions: "Now you can watch video clips. Enjoy!"<br>Table 1: "Measures neurophysiological activity during higher-level audio-visual stimulation (movies)."<br>The participant watches the video clips and nothing is asked about them, which is Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | stated | Paradigm #3, Participant Instructions: "Now you can watch video clips. Enjoy!" |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Data acquisition overview: "Participants were also offered snacks and juice during the breaks"<br>The paper is silent on reward for performance. It mentions only refreshments during the breaks, which are not tied to performance. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Table 1: "higher-level audio-visual stimulation (movies)" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a> | stated | Paradigm #3, Stimuli &amp; Experimental Design: "Participants viewed 4 short, age-appropriate video clips taken from television and movies."<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "Diary of a Wimpy Kid Trailer"<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "MIT K-12: ‘Fun with Fractals’" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | inferred | Methods, Data acquisition overview: "at a distance of 70 cm from a 17-inch CRT monitor"<br>Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>HED annotation: "Auditory-presentation, Loudspeaker" (source: dataset sidecar despicableme)<br>The loudspeaker comes from the HED annotation of the later dataset release; the paper does not say how the sound was played (speaker or headphones). |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Each clip plays through; there are no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>The paper's sample; the dataset release has 136 participants aged 5-21. |

### Settings and material

**Material:** Four age-appropriate clips with sound: in the paper an educational math clip, 'Fun with Fractals', the Diary of a Wimpy Kid trailer and a Despicable Me excerpt; in the dataset 'The Present' replaces the math clip.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1:40, 4:40, 2:00, 2:50 (stated total 12:50) | min:s per clip | stated | Paradigm #3, Stimuli &amp; Experimental Design: "Each clip was between 2 and 6 min in length, for a total of 12:50 min."<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "Length: 1:40"<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "Length: 4:40"<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "Length: 2:00"<br>Paradigm #3, Stimuli &amp; Experimental Design, list of clips: "Length: 2:50"<br>The four lengths given for the clips add to 11:10, not to the stated total of 12:50. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A screen says: 'Now you can watch video clips. Enjoy!' | stated | Paradigm #3, Participant Instructions: "Now you can watch video clips. Enjoy!"<br>Methods, Data acquisition overview: "Instructions for the tasks were presented on the computer screen" |
| 2 | Four clips play one after another. | inferred | Paradigm #3, Stimuli &amp; Experimental Design: "Participants viewed 4 short, age-appropriate video clips taken from television and movies. Each clip was between 2 and 6 min in length, for a total of 12:50 min."<br>The paper says four clips were viewed in this paradigm and gives a total length; it does not say how they followed one another or in what order. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Clip: four clips (the dataset gives each its own task label) | stated | Paradigm #3, Stimuli &amp; Experimental Design: "The following are a description of clips that we included in the Naturalistic Stimuli Paradigm."<br>The four task labels are the names of the dataset's tasks (DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent). |

| Measurement | Basis | Evidence |
|---|---|---|
| Inter-subject correlation of the EEG (correlated component analysis) | stated | Paradigm #3, Output Measures: "Here, the EEG data were analyzed using Correlated Component Analysis (CCA) in order to parse relative inter-subject correlations (ISC)." |
| Gaze position (eye tracking) | inferred | Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>The eye tracker ran during every paradigm; the paper names no gaze measure for this one. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Table 1: "higher-level audio-visual stimulation (movies)" |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Table 1: "higher-level audio-visual stimulation (movies)" |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | The clips contain speech; inferred, not said by the authors. |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### Notes

The clip sets differ: the paper lists 'How to Improve at Simple Arithmetic: Lessons in Math', 'Fun with Fractals', 'Diary of a Wimpy Kid Trailer' and 'Despicable Me'; the dataset has DespicableMe, DiaryOfAWimpyKid, FunwithFractals and ThePresent. The paper's clip lengths (1:40, 4:40, 2:00, 2:50) do not add to its stated total of 12:50, and its statement that 'Each clip was between 2 and 6 min in length' contradicts the 1:40 given for the arithmetic clip. The paper does not say whether the clip order was fixed. Parents could exclude clips beforehand; none did.

## Contrast change detection (dataset label contrastChangeDetection)

Two striped patterns, one tilted left and one tilted right, are laid over each other in a ring around a central dot and flicker continuously. Every few seconds one of them slowly gets stronger while the other fades; the participant clicks the left button when the left-tilted one gets stronger and the right button for the right-tilted one. A smiley or sad face follows each change, and a voice warns after three misses in a row.

**In the study:** Paradigm #4 (Active) of the EEG session.

### Relation to the catalog

**New task.** Not hedtsk_change_detection: that is a study-then-test memory game (sample array, delay, same-or-changed test array), while here a gradual change happens in a display the participant is watching and is reported at once, with no memory component. The nearest catalog procedure would be a continuous-display perceptual decision; none matches.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | stated | Paradigm #4, Participant Instructions: "Fixate on the central dot. Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger."<br>Each change of contrast calls for the button on the side of the pattern that got stronger, under an instructed rule, and the answer depends only on what the display is doing now, which is Respond under a rule. That the display runs without a break is said by the rule stream. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Paradigm #4, Stimuli &amp; Experimental Design: "one grating gradually increased to 100% and the other simultaneously decreased to 0%"<br>The other grating is overlaid and fades as the target grating strengthens. It does not call for the other response; nothing else competes. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Paradigm #4, Stimuli &amp; Experimental Design: "an inter-target interval of 2.8, 4.4 or 6 s"<br>No cue before a contrast change is described, and the inter-target interval varies. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | The response depends on which grating is getting stronger now. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | stated | Paradigm #4, Stimuli &amp; Experimental Design: "feedback was presented in the form of a smiley (correct click) or sad face (incorrect click or no click)"<br>Every change calls for a click; a missed change is scored like a wrong click. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) (nearest value) | inferred | Paradigm #4, Stimuli &amp; Experimental Design: "They were asked to make a left-hand button click for targets in which the left-tilted grating increased in contrast, and to make a right-hand click for right-tilted increases."<br>The response says which grating got stronger (left or right tilt). The change must first be noticed in a continuous display, so the job is detect and classify together; see not_in_vocabulary. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | The same left-right rule holds for all three blocks. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-continuous">continuous</a> | stated | Paradigm #4, Stimuli &amp; Experimental Design: "subjects continuously viewed an annular pattern"<br>Paradigm #4, Stimuli &amp; Experimental Design: "Beginning immediately at the end of each target, the 50% contrast baseline stimulus was presented for an inter-target interval of 2.8, 4.4 or 6 s. Also, immediately following target end, feedback was presented"<br>Paradigm #4, Task Overview: "the change detection task which is performed continuously in long, uninterrupted blocks with infrequent and unpredictable target onsets"<br>The flickering pattern is shown without a break and nothing marks the start of a trial; the contrast changes are events inside the stream, each with its own response and feedback, and are cut into epochs only in the analysis. The catalog codes the same shape as continuous (the gradual-onset continuous performance variant and the clock variant of sustained attention). |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | stated | Paradigm #4, Task Overview: "the change detection task which is performed continuously in long, uninterrupted blocks with infrequent and unpredictable target onsets"<br>The authors call the target onsets infrequent and unpredictable. A change lasts 2.4 s and the next begins 2.8, 4.4 or 6 s after it ends, with 24 changes in a block of about 3.1 min, so a change is under way about a third of the time. Every change calls for a response; there are no non-target changes. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger. Press the RIGHT button with RIGHT hand when the RIGHT-tilted pattern gets stronger."<br>Paradigm #4, Stimuli &amp; Experimental Design: "They were asked to make a left-hand button click for targets in which the left-tilted grating increased in contrast, and to make a right-hand click for right-tilted increases."<br>The left or the right button for the pattern that got stronger. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger. Press the RIGHT button with RIGHT hand when the RIGHT-tilted pattern gets stronger."<br>Paradigm #4, Stimuli &amp; Experimental Design: "They were asked to make a left-hand button click for targets in which the left-tilted grating increased in contrast, and to make a right-hand click for right-tilted increases." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger. Press the RIGHT button with RIGHT hand when the RIGHT-tilted pattern gets stronger."<br>Paradigm #4, Stimuli &amp; Experimental Design: "They were asked to make a left-hand button click for targets in which the left-tilted grating increased in contrast, and to make a right-hand click for right-tilted increases."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger. Press the RIGHT button with RIGHT hand when the RIGHT-tilted pattern gets stronger."<br>The instructions name the two buttons. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Data acquisition overview: "Participants were also offered snacks and juice during the breaks"<br>The paper is silent on reward for performance. It mentions only refreshments during the breaks, which are not tied to performance. The smiley and sad faces are feedback, recorded under the feedback facet. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Paradigm #4, Stimuli &amp; Experimental Design: "subjects continuously viewed an annular pattern (inner radius: 1°; outer radius 6°) composed of two overlaid gratings"<br>Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played"<br>Gratings on the screen and a recorded voice. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | inferred | Paradigm #4, Stimuli &amp; Experimental Design: "two overlaid gratings tilted 45° to the left and 45° to the right of vertical, which continuously phase-reversed at distinct rates of 20 and 25 Hz, respectively"<br>Paradigm #4, Stimuli &amp; Experimental Design: "in the form of a smiley (correct click) or sad face"<br>Paradigm #4, Stimuli &amp; Experimental Design: "You just missed three targets in a row. Please focus again."<br>Gratings, drawn smiley and sad faces as feedback, and a spoken sentence. A drawn smiley is taken as pictures; it is not a human face. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | inferred | Paradigm #4, Participant Instructions: "Press the mouse button to begin."<br>Methods, Data acquisition overview: "a 17-inch CRT monitor"<br>Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>The left and right buttons are taken to be those of the mouse named in the instructions. The device that played the voice is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | stated | Paradigm #4, Stimuli &amp; Experimental Design: "Twelve of each of these two target types were presented in each 3.1-minute block, in random order."<br>Paradigm #4, Stimuli &amp; Experimental Design: "the 50% contrast baseline stimulus was presented for an inter-target interval of 2.8, 4.4 or 6 s"<br>Paradigm #4, Task Overview: "the change detection task which is performed continuously in long, uninterrupted blocks with infrequent and unpredictable target onsets"<br>Paradigm #4, Stimuli &amp; Experimental Design: "subjects continuously viewed an annular pattern"<br>Paradigm #4, Stimuli &amp; Experimental Design: "The changes in contrast from 50 to 100% occurred linearly over 1,600 ms, with an immediate 800 ms linear return to 50%."<br>One unbroken stream in each block, with responses recorded throughout. The two kinds of change (left-tilted or right-tilted pattern getting stronger) come in mixed order within the stream. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> (nearest value) | stated | Paradigm #4, Stimuli &amp; Experimental Design: "feedback was presented in the form of a smiley (correct click) or sad face (incorrect click or no click)"<br>Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played, saying, ‘You just missed three targets in a row. Please focus again.’"<br>trial_feedback covers the smiley and sad faces. The voice after three misses is a further, streak-keyed warning that no feedback value names; see not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>The paper's sample; the dataset release has 136 participants aged 5-21. |

### Settings and material

**Material:** Two overlaid gratings tilted left and right in an annulus around a central fixation dot, flickering at 20 and 25 Hz from a 50% contrast baseline; smiley and sad faces as feedback; a recorded warning voice.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 3 blocks of 24 (12 per target type) | targets | stated | Paradigm #4, Stimuli &amp; Experimental Design: "Twelve of each of these two target types were presented in each 3.1-minute block"<br>Paradigm #4, Stimuli &amp; Experimental Design: "each subject completed 3 blocks of this task." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3.1 | min | stated | Paradigm #4, Stimuli &amp; Experimental Design: "each 3.1-minute block" |
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 20 and 25 | Hz phase reversal | stated | Paradigm #4, Stimuli &amp; Experimental Design: "continuously phase-reversed at distinct rates of 20 and 25 Hz, respectively" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 50 to 100 (target), 50 to 0 (other) | % contrast | stated | Paradigm #4, Stimuli &amp; Experimental Design: "At baseline (in between targets), both gratings had an equal contrast of 50%."<br>Paradigm #4, Stimuli &amp; Experimental Design: "one grating gradually increased to 100% and the other simultaneously decreased to 0%" |

### Combined games

- hold state, throughout. Participant Instructions: 'Fixate on the central dot.'

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant looks at a central dot surrounded by two overlaid flickering gratings at 50% contrast. | stated | Paradigm #4, Stimuli &amp; Experimental Design: "subjects continuously viewed an annular pattern (inner radius: 1°; outer radius 6°) composed of two overlaid gratings tilted 45° to the left and 45° to the right of vertical, which continuously phase-reversed at distinct rates of 20 and 25 Hz, respectively. At baseline (in between targets), both gratings had an equal contrast of 50%."<br>Paradigm #4, Participant Instructions: "Fixate on the central dot." |
| 2 | After 2.8, 4.4 or 6 s one grating rises to 100% contrast over 1.6 s while the other falls to 0%, then both return to 50% over 0.8 s. | stated | Paradigm #4, Stimuli &amp; Experimental Design: "contrast-change targets, where one grating gradually increased to 100% and the other simultaneously decreased to 0%"<br>Paradigm #4, Stimuli &amp; Experimental Design: "The changes in contrast from 50 to 100% occurred linearly over 1,600 ms, with an immediate 800 ms linear return to 50%. Beginning immediately at the end of each target, the 50% contrast baseline stimulus was presented for an inter-target interval of 2.8, 4.4 or 6 s." |
| 3 | The participant clicks the left button with the left hand if the left-tilted grating got stronger, the right button with the right hand if the right-tilted one did. | stated | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger. Press the RIGHT button with RIGHT hand when the RIGHT-tilted pattern gets stronger." |
| 4 | A smiley (correct click) or sad face (wrong click or no click) is shown for 400 ms at the start of the next interval. | stated | Paradigm #4, Stimuli &amp; Experimental Design: "immediately following target end, feedback was presented in the form of a smiley (correct click) or sad face (incorrect click or no click) for the first 400 ms of the inter-target interval." |
| 5 | After three missed targets in a row a voice says: 'You just missed three targets in a row. Please focus again.' | stated | Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played, saying, ‘You just missed three targets in a row. Please focus again.’" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target: left-tilted grating increases, right-tilted grating increases | stated | Paradigm #4, Stimuli &amp; Experimental Design: "Twelve of each of these two target types were presented in each 3.1-minute block, in random order." |
| Inter-target interval: 2.8, 4.4, 6 s | stated | Paradigm #4, Stimuli &amp; Experimental Design: "the 50% contrast baseline stimulus was presented for an inter-target interval of 2.8, 4.4 or 6 s" |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy (hits, wrong-side clicks, misses) | inferred | Paradigm #4, Output Measures: "Each of these signals has been shown to bear a systematic relationship with the timing and accuracy of the participant’s detection responses."<br>Paradigm #4, Stimuli &amp; Experimental Design: "a smiley (correct click) or sad face (incorrect click or no click)"<br>The paper names no behavioral score for this paradigm. Accuracy is what the EEG signals are related to, and the three outcomes are those the feedback tells apart. |
| Response time | inferred | Paradigm #4, Output Measures: "Each of these signals has been shown to bear a systematic relationship with the timing and accuracy of the participant’s detection responses."<br>Paradigm #4, Participant Instructions: "Work as quickly as you can without making mistakes."<br>The paper names no behavioral score for this paradigm; the timing of the responses is what the EEG signals are related to, and speed is asked for. |
| SSVEP at 20 and 25 Hz and the build-up of decision signals in the EEG | stated | Paradigm #4, Output Measures: "By design, the principal components of activity on this task are the SSVEP over occipital scalp sites, the event-related potential over centro-parietal scalp sites, and decreases in Mu (8–13 Hz) and Beta (16–30 Hz) spectral amplitude over left/right motor cortical areas (C3/C4), which reflect sensory evidence encoding, evidence accumulation and motor preparation, respectively" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual decision making](../processes/perceptual_decision_making_evidence_accumulation.md#hed-perceptual-decision-making) | coder | Table 1: "Probes basic elements of sensorimotor translations"<br>Methods, Participants and experiment overview: "domain-general cognitive processes related to attention, working memory, perception, and decision-making" |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Unpredictable targets in a continuous display over 3.1-minute blocks. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Left or right click by the side of the change. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder |  |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule rule_asks | `detect_and_classify` | The player must notice when a change happens in a continuous display and say which of two changes it was, in one response; neither detect nor classify alone says both. | Paradigm #4, Participant Instructions: "Press the LEFT button with LEFT hand when the LEFT-tilted pattern gets stronger." |
| facet feedback | `streak_warning` | A message given only after a run of errors or misses (here three misses in a row), separate from feedback on each trial. | Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played" |

### Game model limits

The participant must notice a change in a display that is always on and say which of two gratings got stronger, in one response; the model can only say this as classify, the nearest value (proposed value of the rule rule_asks: detect_and_classify). After three misses in a row a voice gives a warning, which no feedback value names; the model gives only the smiley and sad faces after each change (proposed value of the facet feedback: streak_warning).

### Notes

Not stated in the paper: practice or training for this paradigm, and the device that played the voice. The instruction also asks for speed and accuracy: 'Work as quickly as you can without making mistakes.' Timing: between trials 2.8, 4.4 or 6 s (inter-target interval); stimulus duration 2400 ms (1600 ramp + 800 return) (contrast change).

## Sequence learning (dataset labels seqLearning6target, seqLearning8target)

Circles at eight places around a central dot (six places for children aged 8 or under) flash one at a time in a sequence. After each showing the participant clicks the places in the same order with the mouse. The same sequence is shown and reproduced five times, with no feedback.

**In the study:** Paradigm #5 (Active) of the EEG session; two versions by age, one game.

### Relation to the catalog

**New variant of [Memory Span Task](../tasks/hedtsk_memory_span.md).** A computerized Corsi-like spatial sequence, but one supra-span sequence is shown a fixed five times with recall after each, and the learning across repetitions is the measure. Close to hedvar_memory_span__supra_span_corsi, which repeats to criterion and scores attempts; here the number of repetitions is fixed and there is no feedback. Length does not grow until failure as in the base form.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | stated | Paradigm #5, Participant Instructions: "Fixate on the yellow dot. Try to remember the sequence of the flashing dots."<br>Paradigm #5, Stimuli &amp; Experimental Design: "after viewing each presentation, the participant attempted to reproduce the sequence"<br>A sequence of places is shown and then reproduced from memory, five times over, which is Study, then be tested. |
| Rule: *How many study-test rounds?* | **<a href="../tasks/vocabulary.html#rule-study-then-test-cycles-repeated-lists">repeated lists</a>** | one (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "The same sequence was presented a total of 5 times"<br>Paradigm #5, Stimuli &amp; Experimental Design: "after viewing each presentation, the participant attempted to reproduce the sequence" |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | assumed | The paper is silent on what comes between the end of the sequence and the response; nothing is described. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | stated | Paradigm #5, Stimuli &amp; Experimental Design: "after viewing each presentation, the participant attempted to reproduce the sequence" |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | seconds | inferred | Reproduction follows each presentation directly. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a> | sequence order | stated | Paradigm #5, Participant Instructions: "Try to remember the sequence of the flashing dots." |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | remember all | stated | Paradigm #5, Participant Instructions: "Try to remember the sequence of the flashing dots." |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | inferred | The sequence is watched while fixating the yellow dot; nothing else is done. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-serial-recall">serial recall</a> | serial recall | stated | Paradigm #5, Stimuli &amp; Experimental Design: "the participant attempted to reproduce the sequence to the best of their ability by sequentially clicking the different locations using a computer mouse." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-categories">categories</a>** | free response (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "the participant attempted to reproduce the sequence to the best of their ability by sequentially clicking the different locations using a computer mouse."<br>Paradigm #5, Stimuli &amp; Experimental Design: "Participants were asked to view a sequence of 10 flashed-circle stimuli, which appeared among 8 possible, marked locations on the screen."<br>The places are marked on the screen, and the participant clicks them in order. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Paradigm #5, Stimuli &amp; Experimental Design: "after viewing each presentation, the participant attempted to reproduce the sequence"<br>Each showing is followed by its reproduction. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Paradigm #5, Participant Instructions: "After each round you have to give a response."<br>Paradigm #5, Participant Instructions: "If you do not know all the locations guess the others."<br>The instructions say that a response follows each showing. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The answer is a series of picks, given in order. There are eight places, or six for participants aged 8 or under. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Data acquisition overview: "Participants were also offered snacks and juice during the breaks"<br>The paper is silent on reward for performance. It mentions only refreshments during the breaks, which are not tied to performance. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "view a sequence of 10 flashed-circle stimuli" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | numbers (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Visual stimuli consisted of filled white circles with a diameter of 1 cm" |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>** | examiner (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "by sequentially clicking the different locations using a computer mouse."<br>Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>The screen is the one of the EEG session. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | self paced trials (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Stimuli were presented (and gradually faded out) for 200 ms, with an inter-stimulus interval of 1,300 ms."<br>Paradigm #5, Stimuli &amp; Experimental Design: "There was no restriction on the time provided to report the recalled sequence, and no feedback was provided throughout the task."<br>Paradigm #5, Stimuli &amp; Experimental Design: "with an inter-stimulus interval of 1,300 ms."<br>Presentation is timed; reproduction is at the participant's pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>Paradigm #5, Stimuli &amp; Experimental Design: "participants 8 years and below were shown a shorter sequence of 8 items displayed among 6 possible locations."<br>The paper's sample, with a shorter version for the youngest children. |

### Settings and material

**Material:** Circles at 8 (or 6) equidistant places on a ring around a yellow fixation dot, flashed one at a time in a fixed sequence of 10 (or 8); the possible places are marked by static circular outlines throughout.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 10 (8 for age 8 and under) | flashes | stated | Paradigm #5, Stimuli &amp; Experimental Design: "view a sequence of 10 flashed-circle stimuli"<br>Paradigm #5, Stimuli &amp; Experimental Design: "participants 8 years and below were shown a shorter sequence of 8 items displayed among 6 possible locations." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 8 (6 for age 8 and under) | locations | stated | Paradigm #5, Stimuli &amp; Experimental Design: "eight different equidistant spatial locations on a radius of 5 cm eccentricity"<br>Paradigm #5, Stimuli &amp; Experimental Design: "participants 8 years and below were shown a shorter sequence of 8 items displayed among 6 possible locations." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 5 | presentations of the same sequence | stated | Paradigm #5, Stimuli &amp; Experimental Design: "The same sequence was presented a total of 5 times" |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 5 | cm | stated | Paradigm #5, Stimuli &amp; Experimental Design: "on a radius of 5 cm eccentricity" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A training block of 5 flashes on the same 8 places is given, with feedback. | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Before the main task recording, a training block was administered, consisting of 5 stimuli on the same 8 locations, in order to familiarize the subjects with the tasks and to confirm their comprehension of them."<br>Paradigm #5, Stimuli &amp; Experimental Design: "provided for the training task only." |
| 2 | The participant looks at a central yellow dot while circles flash one at a time at 8 places (6 for age 8 and under), 10 flashes (8), each 200 ms with 1.3 s between. | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Participants were asked to view a sequence of 10 flashed-circle stimuli, which appeared among 8 possible, marked locations on the screen."<br>Paradigm #5, Stimuli &amp; Experimental Design: "Stimuli were presented (and gradually faded out) for 200 ms, with an inter-stimulus interval of 1,300 ms. Throughout the task, subjects were asked to hold eye fixation on a central fixation point (yellow dot)."<br>Paradigm #5, Stimuli &amp; Experimental Design: "participants 8 years and below were shown a shorter sequence of 8 items displayed among 6 possible locations." |
| 3 | After the sequence ends the participant clicks the places in the same order with the mouse, guessing any location not remembered, with no time limit. | stated | Paradigm #5, Stimuli &amp; Experimental Design: "after viewing each presentation, the participant attempted to reproduce the sequence to the best of their ability by sequentially clicking the different locations using a computer mouse."<br>Paradigm #5, Participant Instructions: "If you do not know all the locations guess the others."<br>Paradigm #5, Stimuli &amp; Experimental Design: "There was no restriction on the time provided to report the recalled sequence" |
| 4 | The same sequence is shown and reproduced five times in all, with no feedback. | stated | Paradigm #5, Stimuli &amp; Experimental Design: "The same sequence was presented a total of 5 times"<br>Paradigm #5, Stimuli &amp; Experimental Design: "no feedback was provided throughout the task" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Repetition of the same sequence: 1 to 5 | stated | Paradigm #5, Stimuli &amp; Experimental Design: "The same sequence was presented a total of 5 times"<br>Paradigm #5, Output Measures: "we analyzed behavioral recall performance as well as these neural correlates over the successive blocks of sequence observation" |
| Version by age: 10 flashes over 8 places, 8 flashes over 6 places (age 8 and under) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "In pilot testing, we observed a floor effect on this 10-item sequence version in children younger than 9 years old; therefore, in the present study, participants 8 years and below were shown a shorter sequence of 8 items displayed among 6 possible locations." |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of positions reproduced correctly on each repetition (the learning curve) | inferred | Paradigm #5, Output Measures: "we analyzed behavioral recall performance as well as these neural correlates over the successive blocks of sequence observation"<br>The paper analyzes recall performance block by block but does not define the score; the number of positions reproduced correctly is taken to be it. |
| EEG during sequence presentation across repetitions | stated | Paradigm #5, Output Measures: "we analyzed behavioral recall performance as well as these neural correlates over the successive blocks of sequence observation"<br>Paradigm #5, Output Measures: "In the sequence learning paradigm, as learning progresses, the location of the stimuli becomes increasingly less surprising, and therefore P300 amplitude decreases systematically." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | catalog |  |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | coder | Table 1: "Assesses successive visuo-spatial sequence learning" |
| [Recall](../processes/long_term_memory.md#hed-recall) | coder | Serial reproduction after each presentation. |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### Notes

The dataset labels (seqLearning6target, seqLearning8target) count places on the ring (the sidecars define 6 or 8 dot positions), although their target_count description says 'The number of target circles in the sequence'; the paper's sequence lengths are 8 and 10. The sidecar note that 'correct sequence is the same for all blocks' agrees with the paper. Not stated in the paper: the delay between the end of the sequence and the response, and whether a response could be corrected. Timing: stimulus duration 200 ms; between stimuli 1300 ms.

## Symbol search (dataset label symbolSearch)

Each row on the screen has two target symbols and five search symbols. For each row the participant decides whether either target appears among the search symbols and clicks a yes or no box with the mouse, doing as many rows as possible in two minutes.

**In the study:** Paradigm #6 (Active) of the EEG session; a computerized WISC-IV subtest.

### Relation to the catalog

**New variant of [Visual Search Task](../tasks/hedtsk_visual_search.md).** The procedure is a visual search (is a target among the items, yes or no), with the targets shown beside each row and the score taken as rows done in a time limit. hedtsk_symbol_substitution shares the purpose (processing speed) and the timed page format but its job is to write the symbol paired with a digit from a key (rule_asks generate), which does not happen here.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | stated | Paradigm #6, Participant Instructions: "The task is to figure out if either one of the two first symbols are presented again in the same line."<br>For each row the participant says whether a target symbol is among the search symbols, under an instructed rule, and the answer depends only on the row in front of them, which is Respond under a rule. |
| Rule: *What competes with the correct response?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default)** | neighbouring items (differs) | inferred | The search symbols resemble the targets but do not call for a different response; nothing else competes. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | The targets are in the same row; no cue precedes them. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Table 1: "which involves multiple perceptual decisions, short-term memory and motor response"<br>Paradigm #6, Task Overview: "(b) hold this information in short-term and/or working memory;"<br>The two targets stay on the screen in the same row, so the reference is visible. The authors describe holding them in short-term memory while scanning. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox)"<br>Every row is answered. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols."<br>Say whether a target is there; compare (a match to a reference) also fits. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Paradigm #6, Participant Instructions: "The task is to figure out if either one of the two first symbols are presented again in the same line." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | One rule throughout. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "15 trials were presented at a time on the screen."<br>Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row"<br>The rows of a page are on the screen together, but each is answered on its own, one at a time. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols."<br>Every row calls for a yes or no click. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols."<br>The yes or the no box of the row is clicked. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox)"<br>Paradigm #6, Participant Instructions: "The task is to figure out if either one of the two first symbols are presented again in the same line."<br>The instructions ask for the answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructed-emphasis">instructed emphasis</a>** | instructions only (differs) | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to solve as many rows, or trials, as possible within two minutes."<br>Speed is put first. No reward is described. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Paradigm #6, Stimuli &amp; Experimental Design: "The visual geometric stimuli consisted of black symbols with a size of 1 cm width and 1 cm height" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>** | shapes, letters (differs) | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Each row contained two target symbols and five search symbols" |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>** | keys or buttons, computer screen (differs) | stated | Paradigm #6, Stimuli &amp; Experimental Design: "by mouse-click (mark either the yes or no checkbox)"<br>Methods, Eye tracking acquisition: "During all of the EEG paradigms, eye position and pupil dilation were recorded with an infrared video-based eye tracker"<br>The screen is the one of the EEG session. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials, interleaved trials (differs) | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "15 trials were presented at a time on the screen."<br>Paradigm #6, Participant Instructions: "You have 2 min to solve as many trials as possible."<br>The participant moves from row to row at their own pace within the two minutes. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants and experiment overview: "126 individuals between the ages of 6 and 44 were invited to participate"<br>The paper's sample; the dataset release has 136 participants aged 5-21. |

### Settings and material

**Material:** Pages of 15 rows, each with two target symbols and five search symbols and a yes and a no checkbox, from the WISC-IV Symbol Search subtest.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min (time limit) | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to solve as many rows, or trials, as possible within two minutes." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5 | search symbols per row | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Each row contained two target symbols and five search symbols" |
| <a href="../tasks/vocabulary.html#setting-number-of-targets">number of targets</a> | 2 | target symbols per row | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Each row contained two target symbols and five search symbols" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 60 (4 pages of 15) | rows | stated | Paradigm #6, Stimuli &amp; Experimental Design: "There were 4 pages (a maximum of 60 trials) in total."<br>Paradigm #6, Stimuli &amp; Experimental Design: "No participant ever reached the end of the 60 trials." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A training block of 4 rows is done, with feedback. | stated | Paradigm #6, Stimuli &amp; Experimental Design: "participants performed a training block with 4 trials, for which they received feedback, to ensure their comprehension of the task." |
| 2 | A page of 15 rows appears; each row has two target symbols and five search symbols. | stated | Paradigm #6, Stimuli &amp; Experimental Design: "As on each page of the paper version, 15 trials were presented at a time on the screen. Each row contained two target symbols and five search symbols, arranged horizontally across the row." |
| 3 | For each row the participant clicks yes if either target symbol is among the search symbols, otherwise no. | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to indicate for each row, by mouse-click (mark either the yes or no checkbox), whether either of the target symbols matched with any of the five search symbols." |
| 4 | A response can be changed by clicking the other box. | stated | Paradigm #6, Participant Instructions: "If you accidently press the wrong button you can make a correction by simply clicking on the other response." |
| 5 | The participant clicks a 'next page' button to go on to a new page, up to 4 pages; the task stops after two minutes. | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Once a participant finished all 15 trials, they pressed the ‘next page’ button to advance onward. There were 4 pages (a maximum of 60 trials) in total."<br>Paradigm #6, Participant Instructions: "You have 2 min to solve as many trials as possible." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target present in the row, target absent | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "whether either of the target symbols matched with any of the five search symbols"<br>A yes or no answer on every row implies rows with and without a match; the paper does not give the proportion. |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of rows answered correctly in two minutes | inferred | Paradigm #6, Task Overview: "the standard application of the task provides only one overall behavioral score (number relatively correct)"<br>Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to solve as many rows, or trials, as possible within two minutes."<br>The paper names the standard score of the subtest but does not say it was computed for this version; it is taken to be the behavioral score here. |
| Errors | inferred | Paradigm #6, Task Overview: "the standard application of the task provides only one overall behavioral score (number relatively correct)"<br>The paper does not name errors as a measure; they follow from scoring the yes and no answers against the rows. |
| Gaze dwell time per symbol and per region of the screen | stated | Paradigm #6, Output Measures: "time spent looking at each symbol, the number of saccade steps, number of repetitions, pupil size, and the protracted gaze dwell times for each sub-region of the screen" |
| Number of saccade steps | stated | Paradigm #6, Output Measures: "the number of saccade steps" |
| Pupil size | stated | Paradigm #6, Output Measures: "These included, but were not limited to: time spent looking at each symbol, the number of saccade steps, number of repetitions, pupil size" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Table 1: "measuring processing speed capacity in a visual search task" |
| [Pattern recognition](../processes/face_and_object_perception.md#hed-pattern-recognition) | coder | Matching abstract symbols. |

### Participants and recording

**Participants:** n = 126. The paper's sample: 126 individuals aged 6 to 44, recruited from the Child Mind Medical Practice and the wider New York City-area community; 80.2% typically developing, '19.8% were diagnosed with one or more clinical disorders'; 54.8% male. This model describes the paper's sample. The dataset (HBN-EEG Release 1, on005505) is a different and later group: 136 participants aged 5-21 (README and participants.tsv).

**Recorded:** EEG (128-channel Geodesic Hydrocel, 500 Hz), Eye tracking (infrared video, 120 Hz; eye position and pupil size)

### Notes

The processing-speed construct (Table 1) has no process id; the nearest are listed. The proportion of target-present rows was not stated; in the WISC-IV form about half are. The dataset sidecar defines a page as 15 items of 7 symbols each, which agrees with the paper.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state (dataset label RestingState): 1 answers are still `assumed`
- Resting-state (dataset label RestingState): 1 differences from the base form of hedtsk_rest
- Resting-state (dataset label RestingState):   facet trial_structure: ['blocked_trials', 'continuous_recording'], catalog ['continuous_recording']
- Surround suppression (dataset label surroundSupp): 1 answers are still `assumed`
- Naturalistic stimuli (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent): 1 answers are still `assumed`
- Contrast change detection (dataset label contrastChangeDetection): 1 answers are still `assumed`
- Contrast change detection (dataset label contrastChangeDetection): 2 answers use the nearest value
- Sequence learning (dataset labels seqLearning6target, seqLearning8target): answer 1: options is empty; the form 'categories' has a number of them
- Sequence learning (dataset labels seqLearning6target, seqLearning8target): 2 answers are still `assumed`
- Sequence learning (dataset labels seqLearning6target, seqLearning8target): 6 differences from the base form of hedtsk_memory_span
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   rule cycles: 'repeated_lists', catalog 'one'
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   game_answer form: 'categories', catalog 'free_response'
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   facet stimulus_modality: ['visual'], catalog ['auditory']
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   facet stimulus_type: ['shapes'], catalog ['numbers']
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   facet task_io_device: ['computer_screen', 'eye_tracker', 'mouse'], catalog ['examiner']
- Sequence learning (dataset labels seqLearning6target, seqLearning8target):   facet trial_structure: ['fixed_time_trials', 'self_paced_trials'], catalog ['self_paced_trials']
- Symbol search (dataset label symbolSearch): 5 differences from the base form of hedtsk_visual_search
- Symbol search (dataset label symbolSearch):   rule competitor: 'none', catalog 'neighbouring_items'
- Symbol search (dataset label symbolSearch):   motivator incentive: ['instructed_emphasis'], catalog ['instructions_only']
- Symbol search (dataset label symbolSearch):   facet stimulus_type: ['symbols'], catalog ['letters', 'shapes']
- Symbol search (dataset label symbolSearch):   facet task_io_device: ['computer_screen', 'eye_tracker', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Symbol search (dataset label symbolSearch):   facet trial_structure: ['self_paced_trials'], catalog ['fixed_time_trials', 'interleaved_trials']
