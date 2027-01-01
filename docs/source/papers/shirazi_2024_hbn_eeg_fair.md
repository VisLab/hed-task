# Shirazi et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Shirazi, S. Y., Franco, A., Scopel Hoffmann, M., Esper, N. B., Truong, D., Delorme, A., Milham, M. P., &amp; Makeig, S. (2024). HBN-EEG: The FAIR implementation of the Healthy Brain Network (HBN) electroencephalography dataset. bioRxiv.

**Paper:** DOI [10.1101/2024.10.03.615261](https://doi.org/10.1101/2024.10.03.615261); [full text read](https://doi.org/10.1101/2024.10.03.615261)

**Datasets:** NEMAR [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103); NEMAR [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505); NEMAR [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506); NEMAR [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507); NEMAR [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508); NEMAR [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509); NEMAR [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510); NEMAR [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511); NEMAR [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512); NEMAR [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514); NEMAR [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515); NEMAR [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516); OpenNeuro [ds005505](https://openneuro.org/datasets/ds005505); OpenNeuro [ds005506](https://openneuro.org/datasets/ds005506); OpenNeuro [ds005507](https://openneuro.org/datasets/ds005507); OpenNeuro [ds005508](https://openneuro.org/datasets/ds005508); OpenNeuro [ds005509](https://openneuro.org/datasets/ds005509); OpenNeuro [ds005510](https://openneuro.org/datasets/ds005510); OpenNeuro [ds005511](https://openneuro.org/datasets/ds005511); OpenNeuro [ds005512](https://openneuro.org/datasets/ds005512); OpenNeuro [ds005514](https://openneuro.org/datasets/ds005514); OpenNeuro [ds005515](https://openneuro.org/datasets/ds005515); OpenNeuro [ds005516](https://openneuro.org/datasets/ds005516)

**Model file:** `data/paper_models/shirazi_2024_hbn_eeg_fair.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The bioRxiv preprint (posted 2024-10-05); full text extracted from the PDF.
- **langer 2017** (other; full text, 2026-12-09): Langer, N., et al. (2017). A resource for assessing information processing in the developing brain using EEG and eye tracking. Scientific Data, 4, 170040. DOI 10.1038/sdata.2017.40. The paper Shirazi 2024 cites for the task designs; full text extracted from the PDF. Its sample (126 participants aged 6-44) is not the HBN-EEG sample.
- **alexander 2017** (other; not read): Alexander, L. M., et al. (2017). An open resource for transdiagnostic research in pediatric mental health and learning disorders. Scientific Data, 4, 170181. Cited by Shirazi 2024 for HBN as a whole; not available, not read.
- **supplement** (supplement; not read): Supplementary materials S1-S6 of the preprint (bifactor loadings and the HED annotations of each task); not available, not read.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of the twelve datasets: on005505 read whole; the others compared with it line by line (they differ only in the release number and DOI badge; nm000103 has a different opening section).
- **dataset metadata** (dataset file; fragments, 2026-12-09): .nemar/metadata.json of the twelve datasets: title and description only.
- **dataset sidecar restingstate** (dataset file; full text, 2026-12-09): task-RestingState_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; in on005515 and on005516 a placeholder with no levels.
- **dataset sidecar surroundsupp** (dataset file; full text, 2026-12-09): task-surroundSupp_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; in on005515 and on005516 a placeholder with no levels.
- **dataset sidecar movies** (dataset file; full text, 2026-12-09): task-DespicableMe_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; in on005515 and on005516 a placeholder with no levels; the other three film sidecars differ from it only in event codes.
- **dataset sidecar ccd** (dataset file; full text, 2026-12-09): task-contrastChangeDetection_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; in on005515 and on005516 a placeholder with no levels.
- **dataset sidecar seqlearning** (dataset file; full text, 2026-12-09): task-seqLearning8target_events.json and task-seqLearning6target_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; absent from on005515 and on005516.
- **dataset sidecar symbolsearch** (dataset file; full text, 2026-12-09): task-symbolSearch_events.json of on005505, read whole; byte-identical in nm000103 and on005506 to on005514; in on005515 and on005516 a placeholder with no levels.

**Tasks modeled:** Resting State (dataset label RestingState), Surround Suppression (dataset label surroundSupp), Movie Watching (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent), Contrast Change Detection (dataset label contrastChangeDetection), Sequence Learning (dataset labels seqLearning6target, seqLearning8target), Symbol Search (dataset label symbolSearch)

## Session structure

**HBN-EEG session.** About 60 minutes of 128-channel EEG with concurrent eye tracking, seated in a dark room with the head on a chin rest, facing a computer screen; three passive tasks then three active tasks answered with a mouse. The order of the parts is Langer 2017's numbering of the paradigms, which Shirazi 2024's account follows.

**Order of the parts:** fixed. Background &amp; Summary: "collection session of the HBN project included ~60-minute high-density EEG" Methods, Data acquisition overview: "The order of the EEG and eye tracking paradigms was the same for all participants." (source: langer 2017) Movie Watching: "The final passive tasks involved watching movies." Symbol Search: "The final task in the interactive battery of experiments involves an emulation" Langer 2017 says the order was the same for everyone; Shirazi 2024 calls movie watching the last passive task and symbol search the last active task, which agrees with Langer's numbering. Neither says outright that the numbering is the order.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | resting state | modeled below: **Resting State (dataset label RestingState)** | About 5 min (Langer 2017). |
| 2 | surround suppression | modeled below: **Surround Suppression (dataset label surroundSupp)** | Two runs of about 3.6 min. |
| 3 | movie watching | modeled below: **Movie Watching (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent)** | Four films, four dataset labels; order not stated. |
| 4 | contrast change detection | modeled below: **Contrast Change Detection (dataset label contrastChangeDetection)** | Three blocks (Langer 2017). |
| 5 | sequence learning | modeled below: **Sequence Learning (dataset labels seqLearning6target, seqLearning8target)** | One version by age; training block first (Langer 2017). |
| 6 | symbol search | modeled below: **Symbol Search (dataset label symbolSearch)** | Training block first (Langer 2017). |

## Resting State (dataset label RestingState)

The participant sits with the head on a chin rest facing a screen with a cross in the middle. A recorded female voice says when to open and when to close the eyes; with the eyes open the participant looks at the cross. Eyes open (20 s) and eyes closed (40 s) alternate five times.

**In the study:** Passive task of the HBN-EEG session.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `RestingState`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `RestingState`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `RestingState`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `RestingState`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `RestingState`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `RestingState`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `RestingState`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `RestingState`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `RestingState`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `RestingState`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `RestingState`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `RestingState`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest with the eye state switched by a spoken prompt in short blocks (20 s open, 40 s closed, five cycles) instead of one block of minutes; with the eyes open the participant fixates a central cross.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Resting State: "A pre-recorded voice instructed them to hold their eyes closed or open and"<br>Resting State: "fixate on the central cross during `eyes open'."<br>Background &amp; Summary: "passive tasks (involving no motor responses) included Resting"<br>The participant keeps an instructed eye state and gaze while the recording runs; the voice prompts say only which state to hold and call for no response, which is Hold state. An eyes-open block with a fixation cross is rest, not a separate fixation game. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s" (source: langer 2017)<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes closed for 40 s" (source: langer 2017)<br>The rest runs on through the recording, and a change between eyes open and eyes closed does not mark a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Neither Shirazi 2024 nor Langer 2017 describes any reward or loss tied to performance in this task; the participant does it because asked. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Resting State: "fixation cross at the center of the screen. A pre-recorded voice instructed them to hold their eyes closed or open and"<br>A cross on the screen and spoken prompts. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | open (not compared) | stated | Resting State: "the pre-recorded instruction was delivered using a female voice as a complete"<br>Resting State: "Loudspeaker, ((Human-agent, Female), (Speak, (Sentence, Label/Now-open-your-eyes))))"<br>The spoken sentences that say when to open and close the eyes are cues (spoken text). The fixation cross is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | open (not compared) | stated | Resting State: "looking forward to the computer screen with a"<br>Resting State: "Loudspeaker, ((Human-agent, Female), (Speak, (Sentence, Label/Now-open-your-eyes))))"<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings"<br>The paper's own example HED annotation of the voice prompt names a loudspeaker. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | open (not compared) | stated | Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s" (source: langer 2017)<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes closed for 40 s" (source: langer 2017)<br>Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times, alternating between eyes opened and eyes closed" (source: langer 2017)<br>From Langer 2017: one continuous recording divided into alternating eyes-open and eyes-closed blocks. Shirazi 2024 gives no block lengths. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** A fixation cross at the center of the screen and a recorded female voice asking the participant to open or close the eyes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (eyes open), 40 (eyes closed) | s | stated | Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s" (source: langer 2017)<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes closed for 40 s" (source: langer 2017)<br>From Langer 2017; Shirazi 2024 does not give block lengths. |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 5 | open-closed cycles | stated | Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times" (source: langer 2017)<br>From Langer 2017. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark room with the head on a chin rest, facing the screen with a cross at its center. | stated | Background &amp; Summary: "Participants were seated in a dark room, resting their head on a"<br>Background &amp; Summary: "chin rest, viewing a computer screen."<br>Resting State: "In the Resting State task, participants rested their heads on a chin rest, looking forward to the computer screen with a" |
| 2 | A recorded female voice says 'Now open your eyes'; the participant rests with the eyes open, looking at the cross, for 20 s. | stated | Resting State: "fixate on the central cross during `eyes open'."<br>Resting State: "Loudspeaker, ((Human-agent, Female), (Speak, (Sentence, Label/Now-open-your-eyes))))"<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s" (source: langer 2017) |
| 3 | The voice says 'Now close your eyes'; the participant rests with the eyes closed for 40 s. | stated | Paradigm #1, Stimuli &amp; Experimental Design: "now close your eyes' (rest with eyes closed for 40 s)" (source: langer 2017) |
| 4 | The open-closed cycle is repeated five times. | stated | Paradigm #1, Stimuli &amp; Experimental Design: "this procedure was repeated 5 times" (source: langer 2017) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open (20 s), closed (40 s) | stated | Resting State: "A pre-recorded voice instructed them to hold their eyes closed or open and"<br>Paradigm #1, Stimuli &amp; Experimental Design: "rest with eyes open for 20 s" (source: langer 2017) |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (spectra, connectivity, microstates) | stated | Paradigm #1, Output Measures: "One can examine the data in the frequency domain using classical power spectral analysis" (source: langer 2017) |
| Timing of the eye-state prompts as event markers | stated | Resting State: "The timeline of the event marker for the task is shown in Figure 4." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### Game model limits

Hold state has no rule answers, so the model does not say that eyes open and eyes closed alternate on a spoken prompt in 20 s and 40 s blocks; that is only in the procedure and the settings.

### Notes

Block lengths and the number of cycles are from Langer 2017; Shirazi 2024 says only that a voice instructed eyes open or closed and fixation during eyes open. Dataset file: task-RestingState_events.json line 18 describes instructed_toCloseEyes as 'A voice prompt instructed subject to open their eyes' (a copy error; its HED on line 23 says close); the definition on line 38 gives a black cross on a white background, which neither paper states.

## Surround Suppression (dataset label surroundSupp)

The participant keeps the eyes on a central spot while four small grating disks around it flash on and off for a few seconds at a time, with or without a patterned background. Nothing is asked about the disks.

**In the study:** Passive task of the HBN-EEG session.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `surroundSupp`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `surroundSupp`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `surroundSupp`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `surroundSupp`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `surroundSupp`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `surroundSupp`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `surroundSupp`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `surroundSupp`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `surroundSupp`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `surroundSupp`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `surroundSupp`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `surroundSupp`

### Relation to the catalog

**New task.** No catalog task presents flickering gratings for a steady-state response with only a fixation instruction.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Surround Suppression: "Participants observed a modified Surround Suppression stimulus sequence"<br>Background &amp; Summary: "passive tasks (involving no motor responses) included Resting"<br>The flashing disks are shown and the EEG response to them is the measure; the paper counts the task among the passive tasks with no motor response, and no judgment about the disks is asked. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | inferred | Paradigm #2, Participant Instructions: "Just maintain fixation on the central spot at all times." (source: langer 2017)<br>The only instruction given (Langer 2017) is to keep fixation; nothing is said about the disks. Shirazi 2024 says only that participants observed the sequence. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Paradigm #2, Stimuli &amp; Experimental Design: "Each trial began with the presentation of the fixation spot for 500 ms, after which the foreground and surround stimuli were simultaneously presented for 2,400 ms." (source: langer 2017)<br>Paradigm #2, Stimuli &amp; Experimental Design: "After an inter-trial interval of 500 ms, the following trial was initiated." (source: langer 2017)<br>Each showing of the grating disks is one trial with its own fixation period, and an interval separates it from the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Neither Shirazi 2024 nor Langer 2017 describes any reward or loss tied to performance in this task; the participant does it because asked. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Surround Suppression: "Four flashing peripheral ... disks in the foreground were presented with a contrasting background" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | stated | Surround Suppression: "Four flashing peripheral ... disks in the foreground were presented with a contrasting background"<br>Paradigm #2, Stimuli &amp; Experimental Design: "four circular 'foreground' stimuli (vertical grating, radius 2°) were flickered on-and-off at 25 Hz, embedded in a static (non-flickering) full-screen 'surround'" (source: langer 2017)<br>The foreground disks are gratings flickering at a set rate to drive a steady-state response (flickering_pattern); the static grating surround is an abstract pattern. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Background &amp; Summary: "chin rest, viewing a computer screen."<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings" |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Paradigm #2, Stimuli &amp; Experimental Design: "foreground and surround stimuli were simultaneously presented for 2,400 ms" (source: langer 2017)<br>Paradigm #2, Stimuli &amp; Experimental Design: "Across trials, we randomly varied foreground contrast" (source: langer 2017)<br>Paradigm #2, Stimuli &amp; Experimental Design: "Each trial began with the presentation of the fixation spot for 500 ms, after which the foreground and surround stimuli were simultaneously presented for 2,400 ms." (source: langer 2017)<br>From Langer 2017: timed trials with the conditions mixed at random. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** Four peripheral vertical-grating disks around a central fixation spot, flickering at 25 Hz, shown on a gray background or within a static full-screen grating surround parallel or orthogonal to them.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 3.6 (two runs) | min | stated | Surround Suppression: "in two runs, each ~3.6 minutes long" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 2 runs of 64 | trials | stated | Paradigm #2, Stimuli &amp; Experimental Design: "The entire task was recorded in two blocks, each consisting of 64 trials" (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 25 | Hz flicker | stated | Paradigm #2, Stimuli &amp; Experimental Design: "flickered on-and-off at 25 Hz" (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 0, 30, 60 or 100 | % foreground contrast | stated | Paradigm #2, Stimuli &amp; Experimental Design: "we randomly varied foreground contrast (0%, 30%, 60% or 100%)" (source: langer 2017)<br>foreground_contrast, Levels: ""0.33": "1/3 contrast"" (source: dataset sidecar surroundsupp)<br>From Langer 2017; the dataset sidecar gives 0, 1/3, 2/3 and 1 instead. |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 5 | degrees of visual angle | stated | Paradigm #2, Stimuli &amp; Experimental Design: "at an eccentricity of 5°" (source: langer 2017)<br>From Langer 2017. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant keeps the eyes on a central spot throughout. | stated | Paradigm #2, Participant Instructions: "Just maintain fixation on the central spot at all times." (source: langer 2017) |
| 2 | Each trial opens with the fixation spot alone for 500 ms. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "Each trial began with the presentation of the fixation spot for 500 ms" (source: langer 2017) |
| 3 | Four grating disks around the spot flash at 25 Hz for 2.4 s at one of four contrasts, with no background or with a parallel or orthogonal grating background. | stated | Surround Suppression: "Four flashing peripheral ... disks in the foreground were presented with a contrasting background"<br>Paradigm #2, Stimuli &amp; Experimental Design: "Across trials, we randomly varied foreground contrast (0%, 30%, 60% or 100%), surround contrast (0% or 100%) and surround orientation" (source: langer 2017) |
| 4 | 500 ms pass before the next trial; trials run in two runs of about 3.6 min. | stated | Paradigm #2, Stimuli &amp; Experimental Design: "After an inter-trial interval of 500 ms, the following trial was initiated." (source: langer 2017)<br>Surround Suppression: "in two runs, each ~3.6 minutes long" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Foreground contrast: 0, 30, 60, 100 % | stated | Paradigm #2, Stimuli &amp; Experimental Design: "we randomly varied foreground contrast (0%, 30%, 60% or 100%)" (source: langer 2017)<br>From Langer 2017; the dataset sidecar gives 0, 1/3, 2/3, 1. |
| Background: absent, present | stated | Paradigm #2, Stimuli &amp; Experimental Design: "surround contrast (0% or 100%)" (source: langer 2017)<br>background, Levels: ""0": "Background is not present"" (source: dataset sidecar surroundsupp) |
| Background orientation: parallel, orthogonal to the foreground | stated | Paradigm #2, Stimuli &amp; Experimental Design: "surround orientation (parallel or orthogonal to the foreground" (source: langer 2017) |

| Measurement | Basis | Evidence |
|---|---|---|
| Steady-state visual evoked potential (SSVEP) amplitude at 25 Hz | stated | Paradigm #2, Output Measures: "The flickering foreground elicits a steady-state visual evoked potential (SSVEP)" (source: langer 2017) |
| Surround suppression: reduction of the SSVEP by the background | stated | Paradigm #2, Output Measures: "Surround suppression is measured as a relative reduction in amplitude of the SSVEP due to surround contrast." (source: langer 2017) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Paradigm #2, Task Overview: "The surround suppression paradigm enables measurement of basic sensory excitation by visual stimuli" (source: langer 2017)<br>The task measures how strongly visual cortex responds to the flicker and how much the background suppresses that response. |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### Notes

Shirazi 2024 gives only the four flashing disks, the contrasting background and the two runs of about 3.6 min; timing, contrasts, flicker rate and the fixation instruction are from Langer 2017. Dataset file task-surroundSupp_events.json lines 53-56 give foreground contrasts 0, 1/3, 2/3 and 1 (and its HED keys on lines 60-61 are 0.3 and 0.6), where Langer 2017 gives 0, 30, 60 and 100 %. Its stimulus_cond levels (lines 68-70) are three conditions - parallel opposite-phase, parallel in-phase and orthogonal background - which do not match Langer's surround contrast by orientation design. Timing: stimulus duration 2400 ms; between trials 1000 ms (an interval of 500, then the fixation spot alone for 500).

## Movie Watching (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent)

The participant watches four short films with sound: Despicable Me, Diary of a Wimpy Kid, Fun with Fractals and The Present. Nothing is asked about them.

**In the study:** Passive task of the HBN-EEG session; four short films, one game.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `DespicableMe`, [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `DiaryOfAWimpyKid`, [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `FunwithFractals`, [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `ThePresent`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `DespicableMe`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `DiaryOfAWimpyKid`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `FunwithFractals`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `ThePresent`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `DespicableMe`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `DiaryOfAWimpyKid`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `FunwithFractals`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `ThePresent`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `DespicableMe`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `DiaryOfAWimpyKid`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `FunwithFractals`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `ThePresent`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `DespicableMe`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `DiaryOfAWimpyKid`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `FunwithFractals`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `ThePresent`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `DespicableMe`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `DiaryOfAWimpyKid`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `FunwithFractals`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `ThePresent`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `DespicableMe`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `DiaryOfAWimpyKid`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `FunwithFractals`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `ThePresent`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `DespicableMe`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `DiaryOfAWimpyKid`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `FunwithFractals`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `ThePresent`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `DespicableMe`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `DiaryOfAWimpyKid`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `FunwithFractals`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `ThePresent`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `DespicableMe`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `DiaryOfAWimpyKid`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `FunwithFractals`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `ThePresent`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `DespicableMe`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `DiaryOfAWimpyKid`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `FunwithFractals`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `ThePresent`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `DespicableMe`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `DiaryOfAWimpyKid`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `FunwithFractals`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `ThePresent`

### Relation to the catalog

**New task.** No catalog task is free viewing of film clips with no judgment and no report. The four dataset labels are one game; the film is material, not a rule.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Movie Watching: "Participants were asked to watch four short movies with different"<br>Background &amp; Summary: "passive tasks (involving no motor responses) included Resting"<br>The participant watches the films and makes no response or judgment, which is Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | stated | Movie Watching: "Participants were asked to watch four short movies with different"<br>Paradigm #3, Participant Instructions: "Now you can watch video clips. Enjoy!" (source: langer 2017) |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Movie Watching: "The recorded event markers for each movie presentation include only the start and stop times."<br>Each film plays through without a break, and only its start and its end are marked. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Neither Shirazi 2024 nor Langer 2017 describes any reward or loss tied to performance in this task; the participant does it because asked. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Table 1: "higher-level audio-visual stimulation (movies)" (source: langer 2017)<br>hed_def, play_video_def: "(Auditory-presentation, Loudspeaker)" (source: dataset sidecar movies) |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a> | stated | Movie Watching: "themes and aims (1) `Despicable Me', (2) `Diary of a Wimpy Kid', (3) `Fun with Fractals', and (4) `The Present'" |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | inferred | Paradigm #3, list of clips: "In this animation, a new adoptive father reads his three children a bedtime story." (source: langer 2017)<br>Paradigm #3, list of clips: "This comedic movie trailer is a hyperbolic depiction of a child's experience of middle school. It contains several character vignettes." (source: langer 2017)<br>Movie Watching: "the animated drama `The Present.'"<br>Three of the four films show people as characters (Langer 2017 describes two; Shirazi 2024 calls The Present an animated drama). Fun with Fractals shows geometry. Not stated by either source as a design property. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | hed_def, play_video_def: "(Definition/play-video,((Visual-presentation, Computer-screen, (Movie, Temporal-rate/24 Hz)), (Auditory-presentation, Loudspeaker)))" (source: dataset sidecar movies)<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings"<br>The loudspeaker is stated only by the dataset sidecar's HED; neither paper says how the sound was played. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** Four short films with sound: an excerpt of Despicable Me, the Diary of a Wimpy Kid trailer, the educational video Fun with Fractals, and the animated short The Present.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4:40 (Fun with Fractals), 2:00 (Diary of a Wimpy Kid), 2:50 (Despicable Me); The Present not given | min:s per film | inferred | Paradigm #3, list of clips: "Length: 4:40" (source: langer 2017)<br>Paradigm #3, list of clips: "Length: 2:00" (source: langer 2017)<br>Paradigm #3, list of clips: "Length: 2:50" (source: langer 2017)<br>From Langer 2017, which lists a different fourth clip; neither source gives the length of The Present. Langer 2017's clip lengths are assumed to hold for the three films the two papers share. Langer's listed lengths (with its fourth clip at 1:40) add up to 11:10, not the 12:50 it gives as the total, and 1:40 is under its stated minimum of 2 min, so the clip lengths are uncertain. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to watch the films. | stated | Movie Watching: "Participants were asked to watch four short movies with different"<br>Paradigm #3, Participant Instructions: "Now you can watch video clips. Enjoy!" (source: langer 2017) |
| 2 | Four films play, each recorded as its own run with a start and a stop marker. | stated | Movie Watching: "The recorded event markers for each movie presentation include only the start and stop times." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Film: Despicable Me, Diary of a Wimpy Kid, Fun with Fractals, The Present | stated | Movie Watching: "themes and aims (1) `Despicable Me', (2) `Diary of a Wimpy Kid', (3) `Fun with Fractals', and (4) `The Present'" |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG during each film, anchored to its start and stop markers | stated | Movie Watching: "The recorded event markers for each movie presentation include only the start and stop times." |
| Inter-subject correlation of the EEG | stated | Paradigm #3, Output Measures: "Naturalistic audiovisual stimuli have been shown to elicit highly reliable" (source: langer 2017)<br>Langer 2017 proposes it as an output measure. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Table 1: "higher-level audio-visual stimulation (movies)" (source: langer 2017) |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Table 1: "higher-level audio-visual stimulation (movies)" (source: langer 2017) |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | The films contain speech; inferred, not said by the authors. |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### Notes

Shirazi 2024 lists the four films as Despicable Me, Diary of a Wimpy Kid, Fun with Fractals and The Present, which agree with the dataset labels; Langer 2017 lists an arithmetic lesson video in place of The Present. The film order and the length of The Present are not stated. Shirazi says the rationale and links for the films are in the datasets' top-level _eeg.json files, which were not read.

## Contrast Change Detection (dataset label contrastChangeDetection)

Two overlaid flickering striped disks, one tilted left and one tilted right, are always on the screen. Now and then one of them slowly gets stronger while the other fades; the participant clicks the left or right mouse button for the one that got stronger, as soon as they can tell, and sees a smiley or a sad face.

**In the study:** Active task of the HBN-EEG session.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `contrastChangeDetection`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `contrastChangeDetection`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `contrastChangeDetection`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `contrastChangeDetection`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `contrastChangeDetection`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `contrastChangeDetection`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `contrastChangeDetection`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `contrastChangeDetection`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `contrastChangeDetection`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `contrastChangeDetection`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `contrastChangeDetection`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `contrastChangeDetection`

### Relation to the catalog

**New task.** Not hedtsk_change_detection, which is a study-then-test memory game; here a gradual change in a display that is always on is reported at once, with no memory component.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>Contrast Change Detection: "soon as they could identify the disk."<br>Each change of contrast calls for a response under an instructed rule (which grating got stronger), and the answer depends only on what the display is doing now. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | The other grating fades as the target strengthens; it does not call for the other response at the same time. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | stated | Contrast Change Detection: "After a randomly selected time, one of the two flickering grated disks on the screen would change"<br>Nothing announces a change; it comes after a random time. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | The response depends on which grating is getting stronger now. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | stated | Contrast Change Detection: "Based on their responses, feedback (a smiley face or sad face) was presented."<br>Paradigm #4, Stimuli &amp; Experimental Design: "a smiley (correct click) or sad face (incorrect click or no click)" (source: langer 2017)<br>Every change calls for a click; a missed change is scored like a wrong click. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) (nearest value) | inferred | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>The response says which grating got stronger; the change must first be noticed in a display that is always on, so the job is detection and classification in one response. See not_in_vocabulary. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | The same left-right rule holds in every block. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | stated | Paradigm #4, Stimuli &amp; Experimental Design: "subjects continuously viewed an annular pattern" (source: langer 2017)<br>Paradigm #4, Task Overview: "the change detection task which is performed continuously in long, uninterrupted blocks with infrequent and unpredictable target onsets" (source: langer 2017)<br>From Langer 2017: the flickering display runs without a break and nothing marks a trial start; the changes are events inside it. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | stated | Paradigm #4, Task Overview: "with infrequent and unpredictable target onsets" (source: langer 2017)<br>Langer 2017 calls the target onsets infrequent; a change is under way about a third of the time. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>value, Levels: ""right_buttonPress": "The right mouse button was pressed"" (source: dataset sidecar ccd)<br>The left or the right button for the pattern that got stronger. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>value, Levels: ""right_buttonPress": "The right mouse button was pressed"" (source: dataset sidecar ccd) |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>value, Levels: ""right_buttonPress": "The right mouse button was pressed"" (source: dataset sidecar ccd)<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>Contrast Change Detection: "soon as they could identify the disk."<br>The participants were asked for the answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Neither Shirazi 2024 nor Langer 2017 describes any reward or loss tied to performance in this task; the participant does it because asked. The smiley and sad faces are feedback, recorded under the feedback facet. |
| Phases | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Contrast Change Detection: "In this task, two co-centric flickering grated disks"<br>Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played" (source: langer 2017)<br>The auditory warning is from Langer 2017 only. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Contrast Change Detection: "In this task, two co-centric flickering grated disks"<br>Contrast Change Detection: "feedback (a smiley face or sad face) was presented."<br>Paradigm #4, Stimuli &amp; Experimental Design: "You just missed three targets in a row. Please focus again." (source: langer 2017)<br>Gratings phase-reversing at set rates (flickering_pattern), drawn smiley and sad faces as feedback (pictures, not human faces), and a spoken warning sentence (text; Langer 2017 only). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Background &amp; Summary: "participant mouse click responses) included Sequence Learning, Contrast Change Detection, and Symbol Search."<br>Background &amp; Summary: "Participants were given a computer mouse with specific instructions for each active task to provide the response using"<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings"<br>value, Levels: ""left_buttonPress": "The left mouse button was pressed"" (source: dataset sidecar ccd)<br>The device that played the warning voice is not stated. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>, <a href="../tasks/vocabulary.html#facet-feedback-limit-warning">limit warning</a> | stated | Contrast Change Detection: "Based on their responses, feedback (a smiley face or sad face) was presented."<br>Paradigm #4, Stimuli &amp; Experimental Design: "If a subject missed three consecutive targets, a short voice recording was played" (source: langer 2017)<br>The smiley and sad faces are trial_feedback. The voice that comes only after three misses in a row, stated by Langer 2017 only, is a limit_warning. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** Two overlaid gratings tilted left and right in a disk around a central dot, flickering at 20 and 25 Hz from a 50% contrast baseline; green smiley and red sad faces as feedback; a recorded warning voice.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 3 blocks of 24 (12 per target type) | targets | stated | Paradigm #4, Stimuli &amp; Experimental Design: "Twelve of each of these two target types were presented in each 3.1-minute block" (source: langer 2017)<br>Paradigm #4, Stimuli &amp; Experimental Design: "each subject completed 3 blocks of this task" (source: langer 2017)<br>value, Levels: ""contrastChangeB3_start": "Start of contrast change detection block (run) 3"" (source: dataset sidecar ccd)<br>From Langer 2017; the sidecar has three block-start markers. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3.1 | min | stated | Paradigm #4, Stimuli &amp; Experimental Design: "each 3.1-minute block" (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 20 and 25 | Hz phase reversal | stated | Paradigm #4, Stimuli &amp; Experimental Design: "continuously phase-reversed at distinct rates of 20 and 25 Hz" (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 50 baseline; 50 to 100 (target), 50 to 0 (other) | % contrast | stated | Paradigm #4, Stimuli &amp; Experimental Design: "both gratings had an equal contrast of 50%" (source: langer 2017)<br>Paradigm #4, Stimuli &amp; Experimental Design: "one grating gradually increased to 100% and the other simultaneously decreased to 0%" (source: langer 2017)<br>From Langer 2017. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant looks at a central dot inside two overlaid flickering gratings, one tilted left and one tilted right, both at 50% contrast. | stated | Contrast Change Detection: "In this task, two co-centric flickering grated disks (one with left-leaning gratings and one with right-leaning gratings)"<br>Paradigm #4, Participant Instructions: "Fixate on the central dot." (source: langer 2017) |
| 2 | After a random 2.8, 4.4 or 6 s, one grating rises to full contrast over 1.6 s while the other fades, then both return to 50% over 0.8 s. | stated | Contrast Change Detection: "After a randomly selected time, one of the two flickering grated disks on the screen would change"<br>Paradigm #4, Stimuli &amp; Experimental Design: "The changes in contrast from 50 to 100% occurred linearly over 1,600 ms" (source: langer 2017) |
| 3 | As soon as they can tell, the participant clicks the left mouse button if the left-tilted grating got stronger, the right button if the right-tilted one did. | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>value, Levels: ""right_buttonPress": "The right mouse button was pressed"" (source: dataset sidecar ccd) |
| 4 | A smiley face (correct) or a sad face (wrong click or no click) is shown for 400 ms. | stated | Contrast Change Detection: "Based on their responses, feedback (a smiley face or sad face) was presented."<br>Paradigm #4, Stimuli &amp; Experimental Design: "a smiley (correct click) or sad face (incorrect click or no click)" (source: langer 2017) |
| 5 | After three missed changes in a row a voice says: 'You just missed three targets in a row. Please focus again.' | stated | Paradigm #4, Stimuli &amp; Experimental Design: "You just missed three targets in a row. Please focus again." (source: langer 2017)<br>From Langer 2017 only. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target: left-tilted grating gets stronger, right-tilted grating gets stronger | stated | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as"<br>value, Levels: ""left_target": "The left-side leaning target was presented"" (source: dataset sidecar ccd) |
| Inter-target interval: 2.8, 4.4, 6 s | stated | Paradigm #4, Stimuli &amp; Experimental Design: "an inter-target interval of 2.8, 4.4 or 6 s" (source: langer 2017) |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy (correct, wrong-side and missed changes) | inferred | Contrast Change Detection: "imported participant responses from the behavioral recordings"<br>The responses are in the event files and the feedback separates correct from wrong or missing clicks; neither paper names a behavioral score. |
| Response time | inferred | Contrast Change Detection: "soon as they could identify the disk."<br>Speed is asked for and the button presses carry onsets; no score is named. |
| SSVEP at 20 and 25 Hz and decision-related EEG signals | stated | Paradigm #4, Output Measures: "By design, the principal components of activity on this task are the SSVEP over occipital scalp sites" (source: langer 2017) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual decision making](../processes/perceptual_decision_making_evidence_accumulation.md#hed-perceptual-decision-making) | coder | Table 1: "Probes basic elements of sensorimotor translations" (source: langer 2017) |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Unpredictable targets in a continuous display over 3-minute blocks. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Left or right click by the side of the change. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder |  |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule rule_asks | `detect_and_classify` | The player must notice when a target event happens in an ongoing display and say which of several kinds it was, in one response. Defined by detection and classification fused in a single answer; a continuous random-dot display whose coherent motion starts unannounced and is reported by direction would also fall here. No candidate in data/vocabulary_candidates.json matches. | Contrast Change Detection: "Participants were asked to identify the left-leaning or right-leaning grated disks with dominant contrast as" |

### Game model limits

The participant must notice a change in a display that is always on and say which of two gratings got stronger in one response; the model can only say classify, the nearest value (proposed rule_asks value detect_and_classify).

### Notes

Shirazi 2024 gives the display, the left-right identification, the speed instruction and the smiley or sad face; block counts, timing, contrasts, flicker rates and the voice warning are from Langer 2017. Shirazi does not say whether there was practice. Dataset file task-contrastChangeDetection_events.json lines 52-53 say the smiley is green and the sad face red, which neither paper states; line 64 gives the disk radius as 6 degrees, agreeing with Langer's outer radius. Timing: between trials 2.8, 4.4 or 6 s (inter-target interval); stimulus duration 2400 ms (1600 ramp up + 800 return) (contrast change); stimulus duration 400 ms (feedback face).

## Sequence Learning (dataset labels seqLearning6target, seqLearning8target)

Circles at eight places on a ring (six for children under 8) flash one at a time in a sequence of 10 (7). After each showing the participant clicks the places in the same order with the mouse. The same sequence is shown and reproduced five times.

**In the study:** Active task of the HBN-EEG session; two versions by age, one game.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `seqLearning6target`, [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `seqLearning8target`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `seqLearning6target`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `seqLearning8target`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `seqLearning6target`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `seqLearning8target`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `seqLearning6target`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `seqLearning8target`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `seqLearning6target`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `seqLearning8target`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `seqLearning6target`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `seqLearning8target`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `seqLearning6target`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `seqLearning8target`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `seqLearning6target`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `seqLearning8target`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `seqLearning6target`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `seqLearning8target`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `seqLearning6target`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `seqLearning8target`

### Relation to the catalog

**New variant of [Memory Span Task](../tasks/hedtsk_memory_span.md).** A computerized Corsi-like spatial sequence, but one supra-span sequence is shown a fixed five times with recall after each, and learning across repetitions is the measure. Close to hedvar_memory_span__supra_span_corsi, which repeats to criterion and scores attempts; here the number of repetitions is fixed.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Sequence Learning: "sequence was repeated five times, and after each repetition, participants were asked to repeat the sequence using a"<br>A sequence of places is shown and then reproduced from memory, which is Study, then be tested. |
| Rule: *How many study-test rounds?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-repeated-lists">repeated lists</a>** | one (differs) | stated | Sequence Learning: "sequence was repeated five times, and after each repetition, participants were asked to repeat the sequence using a" |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | assumed | Neither source says what comes between the end of the sequence and the response; nothing is described. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Sequence Learning: "sequence was repeated five times, and after each repetition, participants were asked to repeat the sequence using a" |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | inferred | Reproduction follows each presentation directly. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-sequence-order">sequence order</a> | sequence order | stated | Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and" |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | stated | Paradigm #5, Participant Instructions: "Try to remember the sequence of the flashing dots." (source: langer 2017) |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | The sequence is watched; nothing else is done. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-serial-recall">serial recall</a> | serial recall | stated | Sequence Learning: "participants were asked to repeat the sequence using a"<br>Sequence Learning: "computer mouse. The participant's response sequence was recorded for each repetition" |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Sequence Learning: "participants were asked to repeat the sequence using a"<br>Sequence Learning: "sequence was repeated five times"<br>Each showing of the sequence, with the participant's reproduction of it, is one trial, done five times. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-categories">categories</a>** | free response (differs) | stated | Sequence Learning: "participants were asked to repeat the sequence using a"<br>Sequence Learning: "computer mouse. The participant's response sequence was recorded for each repetition"<br>Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and"<br>The places are marked on the screen, and the participant clicks them in order. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Sequence Learning: "sequence was repeated five times, and after each repetition, participants were asked to repeat the sequence using a"<br>Each showing is followed by its reproduction. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Sequence Learning: "sequence was repeated five times, and after each repetition, participants were asked to repeat the sequence using a"<br>The participants were asked to repeat the sequence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The answer is a series of picks, given in order. There are eight places, or six for participants under 8. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Neither Shirazi 2024 nor Langer 2017 describes any reward or loss tied to performance in this task; the participant does it because asked. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Sequence Learning: "flashed circles among 8 (or 6) possible and" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | numbers (differs) | stated | Sequence Learning: "flashed circles among 8 (or 6) possible and" |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>** | examiner (differs) | stated | Sequence Learning: "computer mouse. The participant's response sequence was recorded for each repetition"<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings" |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | self paced trials (differs) | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Stimuli were presented (and gradually faded out) for 200 ms, with an inter-stimulus interval of 1,300 ms." (source: langer 2017)<br>Paradigm #5, Stimuli &amp; Experimental Design: "There was no restriction on the time provided to report the recalled sequence" (source: langer 2017)<br>Paradigm #5, Stimuli &amp; Experimental Design: "Stimuli were presented (and gradually faded out) for 200 ms" (source: langer 2017)<br>Paradigm #5, Stimuli &amp; Experimental Design: "with an inter-stimulus interval of 1,300 ms" (source: langer 2017)<br>From Langer 2017: presentation is timed, reproduction is at the participant's pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** Circles at 8 (or 6) equidistant places on an invisible ring around a central fixation dot, flashed one at a time in a fixed sequence of 10 (or 7).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 10 (7 for participants under 8) | flashes | stated | Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and"<br>Shirazi 2024; Langer 2017 gives 8 flashes for participants 8 and under. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 8 (6 for participants under 8) | possible places | stated | Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and"<br>target_count, Levels: ""6": "The sequence has 6 targets"" (source: dataset sidecar seqlearning) |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 5 | presentations of the same sequence | stated | Sequence Learning: "sequence was repeated five times" |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 5 | cm | stated | Paradigm #5, Stimuli &amp; Experimental Design: "on a radius of 5 cm eccentricity" (source: langer 2017)<br>From Langer 2017. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A training block of five flashes is given, with feedback. | stated | Paradigm #5, Stimuli &amp; Experimental Design: "Before the main task recording, a training block was administered, consisting of 5 stimuli on the same 8 locations" (source: langer 2017)<br>From Langer 2017. |
| 2 | The participant looks at a central dot while circles flash one at a time at 8 places (6 for participants under 8), 10 flashes (7), each 200 ms with 1.3 s between. | stated | Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and"<br>Paradigm #5, Stimuli &amp; Experimental Design: "Stimuli were presented (and gradually faded out) for 200 ms, with an inter-stimulus interval of 1,300 ms." (source: langer 2017) |
| 3 | After the sequence the participant clicks the places in the same order with the mouse, with no time limit. | stated | Sequence Learning: "participants were asked to repeat the sequence using a"<br>Paradigm #5, Stimuli &amp; Experimental Design: "There was no restriction on the time provided to report the recalled sequence" (source: langer 2017) |
| 4 | The same sequence is shown and reproduced five times in all, with no feedback. | stated | Sequence Learning: "sequence was repeated five times"<br>Paradigm #5, Stimuli &amp; Experimental Design: "no feedback was provided throughout the task" (source: langer 2017) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Repetition of the same sequence: 1 to 5 | stated | Sequence Learning: "sequence was repeated five times"<br>value, Levels: ""learningBlock_5": "Start of the fifth block of sequence learning"" (source: dataset sidecar seqlearning) |
| Version by age: 10 flashes over 8 places, 7 flashes over 6 places (under 8 years) | stated | Sequence Learning: "Participants were shown a sequence of 10 (or 7 if &lt;8 years old) flashed circles among 8 (or 6) possible and"<br>Sequence Learning: "this task into two tasks: a six-target task, and an eight-target task." |

| Measurement | Basis | Evidence |
|---|---|---|
| Reproduced sequence on each repetition, scored against the correct sequence (learning curve) | stated | Sequence Learning: "computer mouse. The participant's response sequence was recorded for each repetition"<br>correct_answer: "The correct sequence (correct sequence is the same for all blocks)" (source: dataset sidecar seqlearning) |
| EEG during sequence presentation across repetitions | stated | Paradigm #5, Output Measures: "we analyzed behavioral recall performance as well as these neural correlates over the successive blocks of sequence observation" (source: langer 2017) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | catalog |  |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | coder | Table 1: "Assesses successive visuo-spatial sequence learning" (source: langer 2017) |
| [Recall](../processes/long_term_memory.md#hed-recall) | coder | Serial reproduction after each presentation. |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### Notes

Shirazi 2024 gives 10 flashes over 8 places, or 7 over 6 for participants under 8; Langer 2017 gives 8 flashes over 6 places for participants 8 and under. Shirazi wins here. The response timestamps were not recorded, so only the reproduced sequences are available. Timing, training and the absence of feedback are from Langer 2017. Dataset file task-seqLearning8target_events.json lines 24-39 describe each dot as 'turned black', while its HED definitions (lines 117-124) and Langer 2017 give filled white circles; line 103 describes target_count as 'The number of target circles in the sequence', but 6 and 8 are the numbers of possible places, not the sequence lengths. Timing: stimulus duration 200 ms; between stimuli 1300 ms.

## Symbol Search (dataset label symbolSearch)

Each row on the screen has two target symbols and five search symbols. For each row the participant clicks yes or no with the mouse for whether either target is among the search symbols, 15 rows to a page, doing as many rows as possible in two minutes.

**In the study:** Active task of the HBN-EEG session; a computerized WISC-IV subtest.

**In the dataset:** [nm000103](https://nemar.org/dataexplorer/detail?dataset_id=nm000103) `symbolSearch`, [on005505](https://nemar.org/dataexplorer/detail?dataset_id=on005505) `symbolSearch`, [on005506](https://nemar.org/dataexplorer/detail?dataset_id=on005506) `symbolSearch`, [on005507](https://nemar.org/dataexplorer/detail?dataset_id=on005507) `symbolSearch`, [on005508](https://nemar.org/dataexplorer/detail?dataset_id=on005508) `symbolSearch`, [on005509](https://nemar.org/dataexplorer/detail?dataset_id=on005509) `symbolSearch`, [on005510](https://nemar.org/dataexplorer/detail?dataset_id=on005510) `symbolSearch`, [on005511](https://nemar.org/dataexplorer/detail?dataset_id=on005511) `symbolSearch`, [on005512](https://nemar.org/dataexplorer/detail?dataset_id=on005512) `symbolSearch`, [on005514](https://nemar.org/dataexplorer/detail?dataset_id=on005514) `symbolSearch`, [on005515](https://nemar.org/dataexplorer/detail?dataset_id=on005515) `symbolSearch`, [on005516](https://nemar.org/dataexplorer/detail?dataset_id=on005516) `symbolSearch`

### Relation to the catalog

**New variant of [Visual Search Task](../tasks/hedtsk_visual_search.md).** A visual search (is a target among the items, yes or no) with the targets shown beside each row and a timed page format. hedtsk_symbol_substitution shares the purpose (processing speed) but its job is to write a paired symbol, which does not happen here.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>For each row the participant says whether a target symbol is among the search symbols under an instructed rule, and the answer depends only on the row in front of them. |
| Rule: *What competes with the correct response?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default)** | neighbouring items (differs) | inferred | The search symbols resemble the targets but do not call for a different response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | The targets are in the same row; no cue precedes them. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>The targets stay on the screen in the same row, so the reference is visible. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | stated | Symbol Search: "to the next set of sequences once they responded to all 15 rows."<br>Every row is answered. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Say whether a target is there; compare also fits. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | One rule throughout. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Symbol Search: "The test was presented to the participants in 15-row sequences"<br>The rows of a page are on the screen together, but each is answered on its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Symbol Search: "to the next set of sequences once they responded to all 15 rows."<br>Each row is a stimulus to be judged and is answered yes or no by its category, so every row counts as the target stimulus, as for Stroop or flanker in the rule's note. The proportion of rows that contain a matching symbol is not stated in either paper. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | inferred | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Paradigm #6, Participant Instructions: "If you accidently press the wrong button you can make a correction by simply clicking on the other response." (source: langer 2017)<br>Yes or no for each row. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Paradigm #6, Participant Instructions: "If you accidently press the wrong button you can make a correction by simply clicking on the other response." (source: langer 2017) |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Paradigm #6, Participant Instructions: "If you accidently press the wrong button you can make a correction by simply clicking on the other response." (source: langer 2017)<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>The participants were asked for the answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructed-emphasis">instructed emphasis</a>** | instructions only (differs) | inferred | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to solve as many rows, or trials, as possible within two minutes." (source: langer 2017)<br>From Langer 2017: speed is put first within a time limit. No reward is described. |
| Phases | none | none | inferred | One kind of block throughout; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Symbol Search: "on the computer screen, in which participants" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> (nearest value)** | shapes, letters (differs) | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Paradigm #6: "High scores require rapid and accurate processing of visual symbols that have no a priori meaning" (source: langer 2017)<br>Paradigm #6, Stimuli &amp; Experimental Design: "The visual geometric stimuli consisted of black symbols with a size of 1 cm width and 1 cm height" (source: langer 2017)<br>WISC-style geometric figures with no meaning (Langer 2017); the papers call them symbols, but the value symbols means signs that carry meaning, and no value names meaningless sign-like figures. abstract_patterns or shapes would also be defensible. See not_in_vocabulary. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>** | keys or buttons, computer screen (differs) | stated | Symbol Search: "only the times participants pressed the mouse button to respond were recorded."<br>Background &amp; Summary: "high-density EEG (128 channels; GSN200, Magnetism-EGI,"<br>Background &amp; Summary: "and concurrent eye-tracking recordings" |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials, interleaved trials (differs) | inferred | Symbol Search: "to the next set of sequences once they responded to all 15 rows."<br>The participant moves from row to row and page to page at their own pace within the time limit. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Background &amp; Summary: "children and adolescents (5-21 years)"<br>Background &amp; Summary: "were 35% female, with a median age of 10.38 years"<br>The HBN participants are aged 5 to 21: children, adolescents and, at 18 to 21, young adults. The sample is a community sample studied for psychopathology dimensions, not a group defined by a diagnosis, so patients is not listed. |

### Settings and material

**Material:** Pages of 15 rows, each with two target symbols, five search symbols and yes and no boxes, emulating the WISC-IV Symbol Search subtest.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min (time limit) | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Participants were instructed to solve as many rows, or trials, as possible within two minutes." (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5 | search symbols per row | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the" |
| <a href="../tasks/vocabulary.html#setting-number-of-targets">number of targets</a> | 2 | target symbols per row | stated | Paradigm #6, Stimuli &amp; Experimental Design: "Each row contained two target symbols and five search symbols" (source: langer 2017)<br>From Langer 2017. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 15 rows per page; at most 4 pages (60 rows) | rows | stated | Symbol Search: "The test was presented to the participants in 15-row sequences"<br>Paradigm #6, Stimuli &amp; Experimental Design: "There were 4 pages (a maximum of 60 trials) in total." (source: langer 2017) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A training block of 4 rows is done, with feedback. | stated | Paradigm #6, Stimuli &amp; Experimental Design: "participants performed a training block with 4 trials, for which they received feedback" (source: langer 2017)<br>From Langer 2017. |
| 2 | A page of 15 rows appears; each row has two target symbols and five search symbols. | stated | Symbol Search: "The test was presented to the participants in 15-row sequences"<br>Paradigm #6, Stimuli &amp; Experimental Design: "Each row contained two target symbols and five search symbols" (source: langer 2017) |
| 3 | For each row the participant clicks yes if either target symbol is among the search symbols, otherwise no; a click can be corrected. | stated | Symbol Search: "were asked to confirm if either of the target symbols in each row were present in the five search symbols present in the"<br>Paradigm #6, Participant Instructions: "If you accidently press the wrong button you can make a correction by simply clicking on the other response." (source: langer 2017) |
| 4 | After all 15 rows the participant goes on to the next page; the task stops after two minutes. | stated | Symbol Search: "to the next set of sequences once they responded to all 15 rows."<br>Paradigm #6, Participant Instructions: "You have 2 min to solve as many trials as possible." (source: langer 2017) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target present in the row, target absent | stated | correct_answer, Levels: ""0": "Symbol was not present in the search query"" (source: dataset sidecar symbolsearch)<br>correct_answer, Levels: ""1": "Symbol was present in the search query"" (source: dataset sidecar symbolsearch)<br>Stated by the dataset sidecar; the papers do not give the proportion. |

| Measurement | Basis | Evidence |
|---|---|---|
| Answers (yes or no) and their times, scored against the correct answer | stated | Symbol Search: "only the times participants pressed the mouse button to respond were recorded."<br>user_answer: "content of user's response" (source: dataset sidecar symbolsearch) |
| Number of rows answered correctly in two minutes | inferred | Paradigm #6, Task Overview: "the standard application of the task provides only one overall behavioral score (number relatively correct)" (source: langer 2017)<br>The standard score of the subtest; neither paper says it was computed for this version. |
| Gaze measures (dwell time per symbol, saccades, pupil size) | stated | Paradigm #6, Output Measures: "time spent looking at each symbol, the number of saccade steps" (source: langer 2017)<br>Langer 2017; the eye-tracking data are not yet in the datasets. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Table 1: "measuring processing speed capacity in a visual search task" (source: langer 2017) |
| [Pattern recognition](../processes/face_and_object_perception.md#hed-pattern-recognition) | coder | Matching abstract symbols. |

### Participants and recording

**Participants:** n = 2639. The first nine HBN-EEG releases: 2639 participants (2634 with at least one data run marked available), 35% female, median age 10.38 years, mainly right-handed; HBN as a whole recruits children and adolescents aged 5-21 in the New York City area. The twelve NEMAR datasets linked here also include Releases 10 and 11 (on005515, on005516) and the not-for-commercial-use release (nm000103), which the paper describes but does not count in the 2639.

**Recorded:** EEG (128-channel, EGI GSN 200 net; data runs resampled to 500 Hz where needed), Eye tracking (table-top eye tracker; not yet released in the datasets)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet stimulus_type | `meaningless_figures` | Small sign-like figures drawn to carry no meaning, used as items to compare, match or code: the figures of WISC Symbol Search or the glyphs of Digit Symbol Substitution. They differ from symbols, which are signs with a meaning (arrows, plus signs), from shapes, which are named geometric forms, and from abstract_patterns, which are textures and gratings rather than discrete figures. | Paradigm #6: "High scores require rapid and accurate processing of visual symbols that have no a priori meaning" (source: langer 2017) |

### Game model limits

The figures to be matched are small geometric signs with no meaning; the model can only say symbols, the nearest value, which means signs that carry meaning (proposed stimulus_type value meaningless_figures).

### Notes

Shirazi 2024 gives the row format, the 15-row pages and the mouse responses; the two-minute limit, the training block, the four pages and the correction option are from Langer 2017. The proportion of target-present rows is not stated. The processing-speed construct has no process id.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting State (dataset label RestingState): 1 answers are still `assumed`
- Resting State (dataset label RestingState): 0 differences from the base form of hedtsk_rest
- Surround Suppression (dataset label surroundSupp): 1 answers are still `assumed`
- Movie Watching (dataset labels DespicableMe, DiaryOfAWimpyKid, FunwithFractals, ThePresent): 1 answers are still `assumed`
- Contrast Change Detection (dataset label contrastChangeDetection): 1 answers are still `assumed`
- Contrast Change Detection (dataset label contrastChangeDetection): 1 answers use the nearest value
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target): answer 1: options is empty; the form 'categories' has a number of them
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target): 2 answers are still `assumed`
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target): 6 differences from the base form of hedtsk_memory_span
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   rule cycles: 'repeated_lists', catalog 'one'
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   game_answer form: 'categories', catalog 'free_response'
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   facet stimulus_modality: ['visual'], catalog ['auditory']
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   facet stimulus_type: ['shapes'], catalog ['numbers']
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   facet task_io_device: ['computer_screen', 'eye_tracker', 'mouse'], catalog ['examiner']
- Sequence Learning (dataset labels seqLearning6target, seqLearning8target):   facet trial_structure: ['fixed_time_trials', 'self_paced_trials'], catalog ['self_paced_trials']
- Symbol Search (dataset label symbolSearch): 1 answers use the nearest value
- Symbol Search (dataset label symbolSearch): 5 differences from the base form of hedtsk_visual_search
- Symbol Search (dataset label symbolSearch):   rule competitor: 'none', catalog 'neighbouring_items'
- Symbol Search (dataset label symbolSearch):   motivator incentive: ['instructed_emphasis'], catalog ['instructions_only']
- Symbol Search (dataset label symbolSearch):   facet stimulus_type: ['symbols'], catalog ['letters', 'shapes']
- Symbol Search (dataset label symbolSearch):   facet task_io_device: ['computer_screen', 'eye_tracker', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Symbol Search (dataset label symbolSearch):   facet trial_structure: ['self_paced_trials'], catalog ['fixed_time_trials', 'interleaved_trials']
