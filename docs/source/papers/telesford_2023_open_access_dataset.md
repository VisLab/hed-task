# Telesford et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Telesford, Q. K., Gonzalez-Moreira, E., Xu, T., Tian, Y., Colcombe, S. J., Cloud, J., Russ, B. E., Falchier, A., Nentwich, M., Madsen, J., Parra, L. C., Schroeder, C. E., Milham, M. P., &amp; Franco, A. R. (2023). An open-access dataset of naturalistic viewing using simultaneous EEG-fMRI. Scientific Data, 10, 554.

**Paper:** DOI [10.1038/s41597-023-02458-8](https://doi.org/10.1038/s41597-023-02458-8); [full text read](https://doi.org/10.1038/s41597-023-02458-8)

**Datasets:** NEMAR [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254)

**Model file:** `data/paper_models/telesford_2023_open_access_dataset.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published paper; full text extracted from the PDF, and Table 1 and Table 2 seen in the PDF. It refers to no supplement.

**Tasks modeled:** Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker), Rest with eyes open on a fixation cross (dataset label rest), Inscapes viewing (dataset label inscapes), Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5), PEER eye gaze calibration (dataset label peer)

## Session structure

**Day 1.** About three hours with the preparation: one checkerboard run outside the scanner, one in the scanner while it is off, then simultaneous EEG and fMRI.

**Order of the parts:** fixed. Table 1 Methods, Participants and procedures: "Participants attended two sessions between 2 and 354 days between scans" Methods, Task data/stimuli description: "structural data was collected during the middle of the scan (see Table 1 for details)" Methods, EEG acquisition: "The entire procedure of data collection takes approximately three hours." Methods, Eye tracking acquisition: "The eye tracker was calibrated using a 9-point grid before recordings in the MRI scanner. Participants were asked to direct their gaze at dots presented on the grid." Methods, Participants and procedures: "also provided demographic information and behavioral data, including information on their last month of sleep (Pittsburgh Sleep Study)23, the amount of sleep they had the previous night, and their caffeine intake before the scan session." Data Records, Data organization: "questionnaires regarding sleep patterns, caffeine intake, and thoughts and feeling during the experiment" Table 1 lists one sequence of runs for the day and the text points to the table for the place of the structural scan, so the order is read as the same for everyone. The paper does not say so in words.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | EEG cap placed | not modeled here | About 45 minutes. |
| 2 | Flickering checkerboard outside the scanner | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s, EEG only. |
| 3 | 3D scan of the head for the electrode positions | not modeled here | - |
| 4 | Eye tracker calibration: the participant looks at dots on a nine-point grid | not modeled here | Before the recordings in the scanner; its place relative to the scanner-off run is not stated. Setting up of the equipment, so it has no entry. |
| 5 | Flickering checkerboard in the scanner while it is off | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s, EEG only. |
| 6 | Flickering checkerboard during EEG and fMRI | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s. |
| 7 | Rest | modeled below: **Rest with eyes open on a fixation cross (dataset label rest)** | 600 s. |
| 8 | Inscapes | modeled below: **Inscapes viewing (dataset label inscapes)** | 600 s. |
| 9 | The Present, first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 258 s. |
| 10 | PEER calibration | modeled below: **PEER eye gaze calibration (dataset label peer)** | 90 s. |
| 11 | Monkey 1, first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 12 | Despicable Me (English), first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 600 s. |
| 13 | Structural MRI scan (MPRAGE) | not modeled here | 600 s. |
| 14 | The Present, second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 258 s. |
| 15 | Monkey 1, second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 16 | Despicable Me (English), second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 600 s. |
| 17 | Questionnaires: sleep over the last month (Pittsburgh), sleep the night before, caffeine intake | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Their place in the session is not stated, nor whether they were given on both days. The Data organization section also names a questionnaire on thoughts and feelings during the experiment, with no further account. |

**Day 2.** The same as Day 1 with three other videos, 2 to 354 days later (median 11 days).

**Order of the parts:** fixed. Table 1 Methods, Participants and procedures: "Participants attended two sessions between 2 and 354 days between scans" Methods, Task data/stimuli description: "structural data was collected during the middle of the scan (see Table 1 for details)" Methods, EEG acquisition: "The entire procedure of data collection takes approximately three hours." Methods, Eye tracking acquisition: "The eye tracker was calibrated using a 9-point grid before recordings in the MRI scanner. Participants were asked to direct their gaze at dots presented on the grid." Methods, Participants and procedures: "also provided demographic information and behavioral data, including information on their last month of sleep (Pittsburgh Sleep Study)23, the amount of sleep they had the previous night, and their caffeine intake before the scan session." Data Records, Data organization: "questionnaires regarding sleep patterns, caffeine intake, and thoughts and feeling during the experiment" Table 1 lists one sequence of runs for the day and the text points to the table for the place of the structural scan, so the order is read as the same for everyone. The paper does not say so in words.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | EEG cap placed | not modeled here | About 45 minutes. |
| 2 | Flickering checkerboard outside the scanner | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s, EEG only. |
| 3 | 3D scan of the head for the electrode positions | not modeled here | - |
| 4 | Eye tracker calibration: the participant looks at dots on a nine-point grid | not modeled here | Before the recordings in the scanner; its place relative to the scanner-off run is not stated. Setting up of the equipment, so it has no entry. |
| 5 | Flickering checkerboard in the scanner while it is off | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s, EEG only. |
| 6 | Flickering checkerboard during EEG and fMRI | modeled below: **Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)** | 200 s. |
| 7 | Rest | modeled below: **Rest with eyes open on a fixation cross (dataset label rest)** | 600 s. |
| 8 | Inscapes | modeled below: **Inscapes viewing (dataset label inscapes)** | 600 s. |
| 9 | Monkey 2, first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 10 | PEER calibration | modeled below: **PEER eye gaze calibration (dataset label peer)** | 90 s. |
| 11 | Despicable Me (Hungarian), first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 600 s. |
| 12 | Monkey 5, first showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 13 | Structural MRI scan (MPRAGE) | not modeled here | 600 s. |
| 14 | Monkey 2, second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 15 | Despicable Me (Hungarian), second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 600 s. |
| 16 | Monkey 5, second showing | modeled below: **Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)** | 300 s. |
| 17 | Questionnaires: sleep over the last month (Pittsburgh), sleep the night before, caffeine intake | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Their place in the session is not stated, nor whether they were given on both days. The Data organization section also names a questionnaire on thoughts and feelings during the experiment, with no further account. |

## Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker)

The participant looks at a round checkerboard that flickers for 20 seconds, after 20 seconds of rest, five times in a run. Nothing is asked about it. The same run is done outside the scanner, in the scanner while it is off, and during scanning.

**In the study:** The visual task of the study: three runs in each of the two sessions, one in each recording setting.

**In the dataset:** [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `checkerout`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `checkeroff`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `checker`

### Relation to the catalog

**New task.** The catalog has no task in which a flickering pattern is only watched to drive the visual cortex.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>Methods, Checkerboard stimulus: "A high-contrast flickering checkerboard was used to stimulate the primary visual cortical regions."<br>The checkerboard is shown to drive the visual cortex and the brain response is the measure. The paper describes no judgment, response or report. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper gives no instruction for this task. Being told only to look at the screen would be attend; being told nothing about the checkerboard would be none. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>Each 20-s period of flicker is one trial, with 20 s of rest before it. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no reward or loss tied to the run and no payment. The other value would be nothing_asked, for a person who receives stimulation with no task; what the participants were told would settle it. |
| Phases | none | inferred | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>The same 40-second cycle is repeated through the run. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a> | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>A checkerboard that flickers at a set rate. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Methods, EEG acquisition: "participants completed a single run of the flickering checkerboard experiment in the “Outside” scan condition viewing a 19-inch LCD monitor."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The screen is rear projected at the end of the MRI scanner at 1300 mm to the mirror mounted on the head coil."<br>Methods, Eye tracking acquisition: "For recordings collected inside the scanner, eye position and pupil dilation were recorded using an infrared-based eye tracker"<br>A monitor outside the scanner and a projection seen through a mirror inside it are both computer_screen. The eye tracker was used only for the recordings inside the scanner. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>Flicker and rest each last a set time, whatever the participant does. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and procedures: "Simultaneous EEG-fMRI was collected in twenty-two adults (ages 23–51"<br>Methods, Participants and procedures: "Participants enrolled in this study have no history of psychiatric or neurological illnesses."<br>Ages 23 to 51 cover both groups; the participants were healthy. |

### Settings and material

**Material:** A high-contrast radial checkerboard flickering at 12 Hz.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 12 | Hz | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 5 | 20-second trials per run | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 200 | s per run | stated | Table 1<br>Table 1 gives 200 s for every checkerboard run, which is five times 20 s of rest and 20 s of flicker. |

### Combined games

- Rest Task, interleaved. A 20-second rest period comes before each 20 seconds of flicker; the rest periods are the condition the flicker is compared with. What was on the screen during rest is not stated.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant rests for 20 seconds. | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| 2 | A radial checkerboard flickers at 12 Hz for 20 seconds. | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| 3 | Rest and flicker alternate five times. | stated | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions." |
| 4 | The participant makes no response. | inferred | Methods, Checkerboard stimulus: "Participants were shown a flickering radial checkerboard at a frequency of 12 Hz in 20-second trials following a 20-second rest period across five repetitions."<br>No response, judgment or report is described for this task. |
| 5 | The run is done three times in a session: outside the scanner after the cap is placed, inside the scanner while it is off, and inside the scanner during EEG and fMRI. | stated | Methods, Checkerboard stimulus: "The checkerboard stimulus was presented outside the scanner after cap placement, inside the scanner with the scanner off, and inside the scanner during a simultaneous EEG and fMRI."<br>Table 1 |

| Manipulation | Basis | Evidence |
|---|---|---|
| Block: flickering checkerboard, rest | stated | Methods, Statistical analysis: "Multiple permutation testing was performed on the flickering checkerboard task to identify differences between the two task conditions: the rest and flickering checkerboard blocks." |
| Recording setting: outside the scanner, inside the scanner with the scanner off, inside the scanner during scanning | stated | Methods, Checkerboard stimulus: "The checkerboard stimulus was presented outside the scanner after cap placement, inside the scanner with the scanner off, and inside the scanner during a simultaneous EEG and fMRI."<br>Methods, Checkerboard stimulus: "These three recordings were collected to measure the impact of the MRI scanning sequence on the recorded EEG." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG power at the flicker frequency and its harmonic (12 and 24 Hz) at the Oz electrode, against rest | stated | Technical Validation, EEG data validation and quality: "Comparing the checkerboard versus rest condition, the checkerboard shows peaks at 12 Hz and 24 Hz, representing the driving frequency of the checkerboard and its harmonic, respectively." |
| BOLD activity in the group, mapped with the EEG signal from Oz or with the block design as the regressor | stated | Fig. 8 caption: "Checkerboard task group activation map either using the (A) group average EEG signal from Oz as a regressor or (B) a block design to generate the hemodynamic response function." |
| Correlation of the fMRI time series of brain regions within and between participants and scans | stated | Technical Validation, fMRI data quality: "For the checkerboard experiment, we looked at the correlation between ROIs within and between subjects and across scans" |
| Quality of the EEG: share of good channels, of good trials, and of independent components that come from the brain | stated | Methods, Data quality control: "This approach yields three metrics related to data quality: (i) percent of “good” channels; (ii) percent of “good” trials; and (iii) number of independent components (ICs) related to brain source activity." |
| Head motion during the fMRI run (median framewise displacement) | stated | Technical Validation, fMRI data quality: "To assess the quality of fMRI data, median framewise displacement (FD) was measured for all scans." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, Checkerboard stimulus: "A high-contrast flickering checkerboard was used to stimulate the primary visual cortical regions."<br>The authors name the brain regions driven, not a process. |

### Participants and recording

**Participants:** n = 22. Twenty-two healthy adults (ages 23-51 years; mean age 36.8; 50% male) recruited from the Rockland County, NY community, with no history of psychiatric or neurological illnesses.

**Recorded:** EEG (64-channel MR-compatible BrainCap MR: 61 cortical channels, two EOG, one ECG; 5 kHz) in all three settings, fMRI (BOLD, 3 T Siemens TIM Trio, 12-channel head coil, TR 2100 ms) in the scanner-on setting only, Eye tracking (EyeLink 1000 Plus, left eye; eye position and pupil dilation) inside the scanner, Respiration (BIOPAC MP150 belt) inside the scanner

### Game model limits

The model has no answer for the recording setting, which the study varies on purpose: whether the participant sits outside the scanner, lies in it while it is off, or lies in it during scanning stands only under the manipulations. The rest periods are carried as a second game, although the paper treats them as the baseline of one task.

### Notes

Timing: 20-second trials of flicker, each following a 20-second rest period. Not stated: any instruction, whether there was a fixation mark, what was shown during rest, and the size of the checkerboard.

## Rest with eyes open on a fixation cross (dataset label rest)

The participant lies in the scanner and rests for ten minutes with the eyes open while a white cross is shown on a black screen.

**In the study:** Resting state: one run in each of the two sessions, during simultaneous EEG and fMRI.

**In the dataset:** [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** A ten-minute resting-state recording with the eyes open and a fixation cross on the screen: the Resting-State Recording of the catalog. It is not the Fixation Cross Block, because the instruction is to rest and not to keep looking at the cross, and the run is not a baseline for other blocks.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Methods, Rest: "The participant is presented with a white fixation cross in the center of a black screen and instructed to rest with eyes open."<br>The participant is told to rest with the eyes open and nothing is asked; the cross gives nothing to process. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Rest: "Participants had one rest scan per session, and each scan had a duration of 10 minutes."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no reward or loss tied to the run and no payment. |
| Phases | none | none | inferred | Methods, Rest: "Participants had one rest scan per session, and each scan had a duration of 10 minutes."<br>One unbroken run. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Rest: "The participant is presented with a white fixation cross in the center of a black screen and instructed to rest with eyes open."<br>Only the fixation cross is shown. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | open (not compared) | stated | Methods, Rest: "The participant is presented with a white fixation cross in the center of a black screen and instructed to rest with eyes open."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The screen is rear projected at the end of the MRI scanner at 1300 mm to the mirror mounted on the head coil."<br>Methods, Eye tracking acquisition: "For recordings collected inside the scanner, eye position and pupil dilation were recorded using an infrared-based eye tracker" |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants and procedures: "Simultaneous EEG-fMRI was collected in twenty-two adults (ages 23–51"<br>Methods, Participants and procedures: "Participants enrolled in this study have no history of psychiatric or neurological illnesses."<br>Ages 23 to 51 cover both groups; the participants were healthy. |

### Settings and material

**Material:** A white fixation cross in the center of a black screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per run | stated | Methods, Rest: "Participants had one rest scan per session, and each scan had a duration of 10 minutes."<br>Table 1 |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A white cross is shown in the center of a black screen. | stated | Methods, Rest: "The participant is presented with a white fixation cross in the center of a black screen and instructed to rest with eyes open." |
| 2 | The participant rests with the eyes open for ten minutes. | stated | Methods, Rest: "The participant is presented with a white fixation cross in the center of a black screen and instructed to rest with eyes open."<br>Methods, Rest: "Participants had one rest scan per session, and each scan had a duration of 10 minutes." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first, second (different days) | stated | Methods, Rest: "Participants had one rest scan per session, and each scan had a duration of 10 minutes."<br>Methods, Participants and procedures: "Participants attended two sessions between 2 and 354 days between scans" |

| Measurement | Basis | Evidence |
|---|---|---|
| Quality of the EEG: share of good channels, of good trials, and of independent components that come from the brain | stated | Methods, Data quality control: "This approach yields three metrics related to data quality: (i) percent of “good” channels; (ii) percent of “good” trials; and (iii) number of independent components (ICs) related to brain source activity." |
| Head motion during the fMRI run (median framewise displacement) | stated | Technical Validation, fMRI data quality: "To assess the quality of fMRI data, median framewise displacement (FD) was measured for all scans." |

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

**Participants:** n = 22. Twenty-two healthy adults (ages 23-51 years; mean age 36.8; 50% male) recruited from the Rockland County, NY community, with no history of psychiatric or neurological illnesses.

**Recorded:** EEG (64-channel MR-compatible BrainCap MR: 61 cortical channels, two EOG, one ECG; 5 kHz), fMRI (BOLD, 3 T Siemens TIM Trio, 12-channel head coil, TR 2100 ms), Eye tracking (EyeLink 1000 Plus, left eye; eye position and pupil dilation), Respiration (BIOPAC MP150 belt)

### Notes

The paper does not say whether the participants were told to look at the cross or to stay awake.

## Inscapes viewing (dataset label inscapes)

The participant lies in the scanner and watches a ten-minute computer animation of abstract shapes that change slowly. Nothing is asked about it.

**In the study:** One run in each of the two sessions, during simultaneous EEG and fMRI.

**In the dataset:** [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `inscapes`

### Relation to the catalog

**New task.** No catalog task is free viewing of a video with no judgment and no report. The Rest Task is the nearest in purpose, but there nothing is presented.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long."<br>The animation is shown and watched; the paper describes no judgment, response or report. Something is presented throughout, so it is not Hold state. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper gives no instruction for this run. Being told to watch would be attend; being told nothing about the animation would be none. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long."<br>The animation moves without a break for the whole run, and nothing in it marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no reward or loss tied to the run and no payment. The other value would be nothing_asked, for a person who receives stimulation with no task; what the participants were told would settle it. |
| Phases | none | inferred | Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long."<br>One unbroken animation. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>The paper describes only what is seen and does not mention sound. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>An animation is video; what it shows is abstract rendered shapes. If the shapes are not simple geometric forms, abstract_patterns would take the place of shapes; the animation itself would settle it. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The videos are shown on a projector screen with a size of 440 × 330 mm with a 1024 × 768 resolution."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The screen is rear projected at the end of the MRI scanner at 1300 mm to the mirror mounted on the head coil."<br>Methods, Eye tracking acquisition: "For recordings collected inside the scanner, eye position and pupil dilation were recorded using an infrared-based eye tracker" |
| Facet: Designed for | <a href="../tasks/vocabulary.html#facet-designed-for-children">children</a> | inferred | Methods, Inscapes: "The video was originally developed as a 7-minute video for children to watch during brain scans as a means to provide stimulation to keep them engaged while minimizing some cognitive processing that may be engaged"<br>Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long."<br>The paper says the original 7-minute video was developed for children to watch during scans. The form shown here was lengthened and was given to adults; the paper gives no group for the longer form, so the value is carried over from the original video. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and procedures: "Simultaneous EEG-fMRI was collected in twenty-two adults (ages 23–51"<br>Methods, Participants and procedures: "Participants enrolled in this study have no history of psychiatric or neurological illnesses."<br>Ages 23 to 51 cover both groups; the participants were healthy. |

### Settings and material

**Material:** Inscapes, a computer animation of abstract 3D shapes in slow continuous transitions, in an extended ten-minute version.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per run | stated | Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long."<br>Table 1 |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A computer animation of abstract shapes that change slowly plays for ten minutes. | stated | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>Methods, Inscapes: "Participants were presented with an extended version of Inscapes that was 10 minutes long." |
| 2 | The participant watches and makes no response. | inferred | Methods, Inscapes: "Similar to the rest scan, the Inscapes video was viewed once per scan session."<br>The video is said to be viewed, and no response is described. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first, second (different days) | stated | Methods, Inscapes: "Similar to the rest scan, the Inscapes video was viewed once per scan session."<br>Methods, Participants and procedures: "Participants attended two sessions between 2 and 354 days between scans" |

| Measurement | Basis | Evidence |
|---|---|---|
| Quality of the EEG: share of good channels, of good trials, and of independent components that come from the brain | stated | Methods, Data quality control: "This approach yields three metrics related to data quality: (i) percent of “good” channels; (ii) percent of “good” trials; and (iii) number of independent components (ICs) related to brain source activity." |
| Head motion during the fMRI run (median framewise displacement) | stated | Technical Validation, fMRI data quality: "To assess the quality of fMRI data, median framewise displacement (FD) was measured for all scans." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, Inscapes: "Inscapes is a computer-generated animation featuring abstract 3D shapes and moves in slow continuous transitions."<br>The participant takes in a moving display; the authors name no process. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Methods, Inscapes: "The video was originally developed as a 7-minute video for children to watch during brain scans as a means to provide stimulation to keep them engaged while minimizing some cognitive processing that may be engaged"<br>The video is meant to keep the viewer engaged. |

### Participants and recording

**Participants:** n = 22. Twenty-two healthy adults (ages 23-51 years; mean age 36.8; 50% male) recruited from the Rockland County, NY community, with no history of psychiatric or neurological illnesses.

**Recorded:** EEG (64-channel MR-compatible BrainCap MR: 61 cortical channels, two EOG, one ECG; 5 kHz), fMRI (BOLD, 3 T Siemens TIM Trio, 12-channel head coil, TR 2100 ms), Eye tracking (EyeLink 1000 Plus, left eye; eye position and pupil dilation), Respiration (BIOPAC MP150 belt)

### Game model limits

The model gives this run the same game as the movies. It does not say that the animation is made to hold the viewer while asking for as little processing as possible, which places it between rest and a film.

### Notes

Not stated: any instruction, and whether the animation had sound.

## Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5)

The participant lies in the scanner and watches videos of four to ten minutes: the film The Present, two clips of the film Despicable Me, and three monkey videos. Each video is shown twice in a session. Nothing is asked about them.

**In the study:** Naturalistic stimuli: three videos in each of the two sessions, each played twice, during simultaneous EEG and fMRI.

**In the dataset:** [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `tp`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `dme`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `dmh`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `monkey1`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `monkey2`, [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `monkey5`

### Relation to the catalog

**New task.** No catalog task is free viewing of film clips with no judgment and no report. The six dataset labels are one game; the video is material, not a rule.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>Background &amp; Summary: "most of the tasks performed by the participants are naturalistic viewing tasks"<br>The videos are viewed; the paper describes no judgment, response, report or question about their content. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper says the participants viewed the videos but gives no instruction. Being told to watch would be attend; being told nothing about the videos would be none. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Naturalistic stimuli (Movies): "Videos varied between 258 s and 600 s."<br>Each video plays through without a break, and nothing in it marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no reward or loss tied to the run and no payment. The other value would be nothing_asked, for a person who receives stimulation with no task; what the participants were told would settle it. |
| Phases | none | inferred | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>Each run is one video; the second showing repeats the first and tests nothing. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | inferred | Methods, Naturalistic stimuli (Movies): "Naturalistic stimuli included “The Present” [4m18s] (uploaded to YouTube 7 Feb 2016)30, two 10-minute clips from “Despicable Me” [clips taken from Russian Blu-Ray with exact times 1:02:09-1:12:09 (English) and 0:12:12-0:22:12 (Hungarian)]31, and three 5-minute monkey videos"<br>The two clips of Despicable Me are told apart by language, which implies that they were heard. The paper never mentions sound, so whether the other videos had any is not known. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a> | stated | Methods, Naturalistic stimuli (Movies): "Naturalistic stimuli included “The Present” [4m18s] (uploaded to YouTube 7 Feb 2016)30, two 10-minute clips from “Despicable Me” [clips taken from Russian Blu-Ray with exact times 1:02:09-1:12:09 (English) and 0:12:12-0:22:12 (Hungarian)]31, and three 5-minute monkey videos" |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | assumed | The paper does not describe what the videos show. The two films are taken to show people as characters, which is general knowledge of the films; the monkey videos show animals. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The videos are shown on a projector screen with a size of 440 × 330 mm with a 1024 × 768 resolution."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The screen is rear projected at the end of the MRI scanner at 1300 mm to the mirror mounted on the head coil."<br>Methods, Eye tracking acquisition: "For recordings collected inside the scanner, eye position and pupil dilation were recorded using an infrared-based eye tracker"<br>How any sound reached the participant is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and procedures: "Simultaneous EEG-fMRI was collected in twenty-two adults (ages 23–51"<br>Methods, Participants and procedures: "Participants enrolled in this study have no history of psychiatric or neurological illnesses."<br>Ages 23 to 51 cover both groups; the participants were healthy. |

### Settings and material

**Material:** The Present (4 min 18 s), two 10-minute clips of Despicable Me (one English, one Hungarian), and videos 1, 2 and 5 of a database of monkey videos (5 minutes each).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 258 (The Present), 300 (each monkey video), 600 (each clip of Despicable Me) | s per run | stated | Table 1<br>Methods, Naturalistic stimuli (Movies): "Videos varied between 258 s and 600 s." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 6 | videos, three in each session | inferred | Methods, Naturalistic stimuli (Movies): "Naturalistic stimuli included “The Present” [4m18s] (uploaded to YouTube 7 Feb 2016)30, two 10-minute clips from “Despicable Me” [clips taken from Russian Blu-Ray with exact times 1:02:09-1:12:09 (English) and 0:12:12-0:22:12 (Hungarian)]31, and three 5-minute monkey videos"<br>Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>One short film, two clips and three monkey videos. |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 | showings of each video, in one session | stated | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>Table 1 |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A video plays on the screen. | stated | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The videos are shown on a projector screen with a size of 440 × 330 mm with a 1024 × 768 resolution." |
| 2 | The participant watches and makes no response. | inferred | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>The videos are said to be viewed, and no response or question is described. |
| 3 | The three videos of the session are shown once, the structural scan is made, and the three are shown again. | stated | Table 1 |

| Manipulation | Basis | Evidence |
|---|---|---|
| Video: The Present, Despicable Me (English), Despicable Me (Hungarian), Monkey 1, Monkey 2, Monkey 5 | stated | Methods, Naturalistic stimuli (Movies): "Naturalistic stimuli included “The Present” [4m18s] (uploaded to YouTube 7 Feb 2016)30, two 10-minute clips from “Despicable Me” [clips taken from Russian Blu-Ray with exact times 1:02:09-1:12:09 (English) and 0:12:12-0:22:12 (Hungarian)]31, and three 5-minute monkey videos"<br>Methods, Naturalistic stimuli (Movies): "for this study, Monkey 1, Monkey 2, and Monkey 5 represent the first, second, and fifth videos in the database, respectively." |
| Showing: first, second | stated | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>Table 1 |

| Measurement | Basis | Evidence |
|---|---|---|
| Quality of the EEG: share of good channels, of good trials, and of independent components that come from the brain | stated | Methods, Data quality control: "This approach yields three metrics related to data quality: (i) percent of “good” channels; (ii) percent of “good” trials; and (iii) number of independent components (ICs) related to brain source activity." |
| Head motion during the fMRI run (median framewise displacement) | stated | Technical Validation, fMRI data quality: "To assess the quality of fMRI data, median framewise displacement (FD) was measured for all scans." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, Naturalistic stimuli (Movies): "Participants viewed three movies twice in one scan session."<br>The participant takes in a moving picture; the authors name no process. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Background &amp; Summary: "movies have been found to have high intersubject correlation and reliability16,17, hold subjects’ attention"<br>The authors say of movies in general that they hold attention. |
| [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing) | coder | Background &amp; Summary: "Naturalistic stimuli also contain narrative structure and provide context that reflects real-life experiences"<br>Following a story applies to the two films; whether it applies to the monkey videos is not said. |

### Participants and recording

**Participants:** n = 22. Twenty-two healthy adults (ages 23-51 years; mean age 36.8; 50% male) recruited from the Rockland County, NY community, with no history of psychiatric or neurological illnesses.

**Recorded:** EEG (64-channel MR-compatible BrainCap MR: 61 cortical channels, two EOG, one ECG; 5 kHz), fMRI (BOLD, 3 T Siemens TIM Trio, 12-channel head coil, TR 2100 ms), Eye tracking (EyeLink 1000 Plus, left eye; eye position and pupil dilation), Respiration (BIOPAC MP150 belt)

### Game model limits

The model has one game for all six videos. That some tell a story and others show animals, that the two clips of one film differ in language, and that every video is seen a second time in the same session stand only under the settings, the material and the manipulations.

### Notes

Not stated: any instruction, whether and how sound was played, whether the language named for a clip is that of the sound track or of subtitles, and whether the participants understood Hungarian or had seen the films before.

## PEER eye gaze calibration (dataset label peer)

Dots appear at set places on the screen and the participant looks at them. The scan is used to work out from the brain images where the eyes point.

**In the study:** Eye gaze calibration scan: one run in each of the two sessions, between the first showings of the videos.

**In the dataset:** [nm000254](https://nemar.org/dataexplorer/detail?dataset_id=nm000254) `peer`

### Relation to the catalog

**New task.** No catalog task is a calibration of gaze. The nearest form is Prosaccade (Control Condition) of the Anti-Saccade Task, which has the same answer to every rule; but that form is a baseline for looks away from a target, and this run makes no such comparison.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Each dot calls for a look at it, and a look that a cue calls for is a response under the instructed rule (provisional, 2026-12-23). The other candidate is Make movement, with an aimed movement to a cued target, because nothing has to be worked out. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Only the dot is described. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The dot is itself the target; nothing is said to come before it. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The place to look at is in view. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Every dot is to be looked at. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-localize">localize</a> | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The look goes to the place where the dot is. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>One instruction holds for the whole run. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Each dot has its own place and its own time. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Every dot calls for a look. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The look goes to one of a set of fixed places. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The participant looks at each dot while it is shown. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The answer is given by looking at the dot; the number of places is not stated. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no reward or loss tied to the run and no payment. |
| Phases | <a href="../tasks/vocabulary.html#phase-calibration">calibration</a> (nearest value) | inferred | Methods, Predictive eye estimation regression (PEER) calibration: "Predictive eye estimation regression (PEER) is an imaging-based calibration scan used to estimate the direction of eye gaze"<br>Methods, Predictive eye estimation regression (PEER) calibration: "The PEER method estimates eye gaze from the collected scan using support vector regression (SVR)."<br>The run is played to set up a method that estimates gaze from the scan. The definition speaks of a phase that sets up a decoder for the phase that follows; here the whole run is the calibration, no later phase of the same task follows, and the estimate serves the other runs. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>A single dot as a target is a simple form, not a field of dots. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>Methods, Simultaneous EEG-fMRI recording in the MRI scanner: "The screen is rear projected at the end of the MRI scanner at 1300 mm to the mirror mounted on the head coil."<br>Methods, Eye tracking acquisition: "For recordings collected inside the scanner, eye position and pupil dilation were recorded using an infrared-based eye tracker"<br>Methods, Predictive eye estimation regression (PEER) calibration: "can be used as a complement to the optical eye tracking of the Eyelink 1000"<br>The gaze is recorded by the eye tracker and is also estimated from the fMRI scan. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | assumed | The paper does not say what moves the run from one dot to the next; a set time is the usual form of a calibration scan. If the program waited for the gaze, the value would be self_paced_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and procedures: "Simultaneous EEG-fMRI was collected in twenty-two adults (ages 23–51"<br>Methods, Participants and procedures: "Participants enrolled in this study have no history of psychiatric or neurological illnesses."<br>Ages 23 to 51 cover both groups; the participants were healthy. |

### Settings and material

**Material:** Dots at predefined points on the screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 90 | s per run | stated | Table 1 |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A dot appears at one of a set of fixed places on the screen. | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |
| 2 | The participant looks at the dot. | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Place of the dot on the screen | stated | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen." |

| Measurement | Basis | Evidence |
|---|---|---|
| Direction of gaze at each fMRI volume, estimated from the scan by support vector regression | stated | Methods, Predictive eye estimation regression (PEER) calibration: "The PEER method estimates eye gaze from the collected scan using support vector regression (SVR)."<br>Methods, Predictive eye estimation regression (PEER) calibration: "The algorithm estimates the direction of eye gaze during each repetition (TR) in the fMRI time series." |
| Quality of the EEG: share of good channels, of good trials, and of independent components that come from the brain | stated | Methods, Data quality control: "This approach yields three metrics related to data quality: (i) percent of “good” channels; (ii) percent of “good” trials; and (iii) number of independent components (ICs) related to brain source activity."<br>Fig. 4 |
| Head motion during the fMRI run (median framewise displacement) | stated | Technical Validation, fMRI data quality: "To assess the quality of fMRI data, median framewise displacement (FD) was measured for all scans."<br>Fig. 5 |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Saccade](../processes/motor_preparation_timing_and_execution.md#hed-saccade) | coder | Methods, Predictive eye estimation regression (PEER) calibration: "Participants were told to direct their gaze at dots that appeared at predefined points on the screen."<br>The gaze is moved to each dot; the authors name no process. |

### Participants and recording

**Participants:** n = 22. Twenty-two healthy adults (ages 23-51 years; mean age 36.8; 50% male) recruited from the Rockland County, NY community, with no history of psychiatric or neurological illnesses.

**Recorded:** EEG (64-channel MR-compatible BrainCap MR: 61 cortical channels, two EOG, one ECG; 5 kHz), fMRI (BOLD, 3 T Siemens TIM Trio, 12-channel head coil, TR 2100 ms), Eye tracking (EyeLink 1000 Plus, left eye; eye position and pupil dilation), Respiration (BIOPAC MP150 belt)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| phases | `calibration_run` | A run whose only purpose is to set up a measuring method or a decoder that is then applied to other tasks of the session, not to a later phase of the same task. Widening the definition of the phase calibration would do as well. | Methods, Predictive eye estimation regression (PEER) calibration: "Predictive eye estimation regression (PEER) is an imaging-based calibration scan used to estimate the direction of eye gaze"<br>The phase calibration is defined by the phase that follows it, and this run has none. |

### Game model limits

The model has no plain way to say that the run is a calibration that serves the other runs: the phase calibration is only the nearest value. It also makes a simple look at a dot a judgment under a rule, although nothing has to be decided.

### Notes

Not stated: the number and the order of the places, how long each dot is shown, and whether the participant looks at a central point between dots. The nine-point grid the paper mentions belongs to the calibration of the EyeLink eye tracker, a separate step before the recordings in the scanner.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Flickering checkerboard outside the scanner, in the scanner while off, and during EEG-fMRI (dataset labels checkerout, checkeroff, checker): 3 answers are still `assumed`
- Rest with eyes open on a fixation cross (dataset label rest): 2 answers are still `assumed`
- Rest with eyes open on a fixation cross (dataset label rest): 0 differences from the base form of hedtsk_rest
- Inscapes viewing (dataset label inscapes): 3 answers are still `assumed`
- Naturalistic viewing of movies and monkey videos (dataset labels tp, dme, dmh, monkey1, monkey2, monkey5): 4 answers are still `assumed`
- PEER eye gaze calibration (dataset label peer): answer 1: options is empty; the form 'categories' has a number of them
- PEER eye gaze calibration (dataset label peer): 3 answers are still `assumed`
- PEER eye gaze calibration (dataset label peer): 1 answers use the nearest value
