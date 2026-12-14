# Babayan (2019)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Babayan, A., Erbey, M., Kumral, D., Reinelt, J. D., Reiter, A. M. F., Röbbig, J., Schaare, H. L., Uhlig, M., Anwander, A., Bazin, P.-L., Horstmann, A., Lampe, L., Nikulin, V. V., Okon-Singer, H., Preusser, S., Pampel, A., Rohr, C. S., Sacher, J., Thöne-Otto, A., ... Villringer, A. (2019). A mind-brain-body dataset of MRI, EEG, cognition, emotion, and peripheral physiology in young and old adults. Scientific Data, 6, 180308.

**Paper:** DOI [10.1038/sdata.2018.308](https://doi.org/10.1038/sdata.2018.308); [full text read](https://doi.org/10.1038/sdata.2018.308)

**Datasets:** NEMAR [nm000179](https://nemar.org/dataexplorer/detail?dataset_id=nm000179)

**Model file:** `data/paper_models/babayan_2019_mind_brain_body.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor (LEMON); full text extracted from the PDF.
- **supplement** (supplement; not read): The online supplementary information (Supplementary Table S1 on the participants shared with Mendes et al., Figures S1 and S2 on MRI coverage and questionnaire score densities). It holds no EEG methods and was not available.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000179 (a BIDS restructuring of the released LEMON resting EEG): overview, recording setup, task, known issues.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset nm000179: 215 rows, every age, sex, handedness, weight and height value n/a.
- **dataset summary** (other; full text, 2026-12-09): dataset_description.json and the NEMAR metadata summary of nm000179; the mirror holds no events file or task sidecar, and the task label resting comes from the NEMAR task table.

## Session structure

**Assessment day 1 (cognition and MRI).** About 4 hours: a battery of six cognitive tests, MRI scanning (with resting-state fMRI), blood pressure and anthropometric measurements, and a blood sample. Nothing of this day is in the EEG dataset and none of it is modeled.

**Order of the parts:** mixed. Methods, Procedure: "Participants completed two assessment days of approximately 4 hours duration each (Fig. 1)." Methods, Procedure: "The ﬁrst assessment day (day 1) included a cognitive test battery, MRI scanning, blood pressure and anthropometric measurements as well as acquisition of a blood sample." Methods, Psychological Assessment, Cognitive Test Battery: "On day 1, participants underwent cognitive testing session of six cognitive tests in a ﬁxed order (cf. Table 5)." Methods, Physiological data, MRI: "Before imaging started, participants ﬁlled out the ﬁrst MDBF questionnaire. Once imaging was completed, participants were asked to ﬁll out the New York Cognition Questionnaire (NYC-Q" The cognitive tests run in a fixed order and the MRI scans in a fixed order, and the mood questionnaire comes before and the NYC-Q after imaging; the order of the cognitive session relative to the MRI and the body measurements is given only in Fig. 1, which the extracted text does not hold, so the order of the day as a whole is mixed. The order of the six tests is in Table 5, also not legible in the text, except that TAP fills the CVLT delay.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | California Verbal Learning Task (16 spoken words, recall and recognition, delayed recall after 20 min) | not modeled here | Not modeled. The TAP subtests fill the 20-min delay. |
| 2 | Test of Attentional Performance: Alertness, Incompatibility (Simon effect), Working Memory (2-back), on a computer | not modeled here; catalog task [Simon Task](../tasks/hedtsk_simon.md) | Not modeled. Incompatibility is a Simon task (hedtsk_simon); Working Memory is a 2-back (hedtsk_n_back); Alertness is a reaction-time test. |
| 3 | Trail Making Test A and B (paper and pencil) | not modeled here; catalog task [Trail Making Task](../tasks/hedtsk_trail_making.md) | Not modeled. |
| 4 | Wortschatztest (choose the real German word in each of 43 rows of 6) | not modeled here | Not modeled. |
| 5 | LPS-2 subtest 3 (find the symbol that breaks the rule of a series, 3 min) | not modeled here | Not modeled. |
| 6 | Regensburg word fluency test (S-words and animals, 2 min each) | not modeled here; catalog task [Verbal Fluency Task](../tasks/hedtsk_verbal_fluency.md) | Not modeled. |
| 7 | Mood questionnaire MDBF, first time | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Before imaging. |
| 8 | MRI, about 70 min, including 15.5 min of resting-state fMRI (eyes open, low-contrast fixation cross) with continuous blood pressure, ECG, pulse and respiration | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Not modeled; the resting-state fMRI is a Rest task in the scanner. |
| 9 | New York Cognition Questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After imaging. |
| 10 | Blood pressure and anthropometric measurements, blood sample | not modeled here | Not a task; place in the day not stated in the text. |

**Assessment day 2 (EEG and psychological assessment).** About 4 hours: the mood questionnaire, a urine drug test and the 16-minute resting EEG within an EEG session of about 1.5 hours, and, at times the text does not give, the emotion and personality battery of questionnaires and a psychiatric interview.

**Order of the parts:** mixed. Methods, Procedure: "On the second assessment day (day 2), we acquired resting-state electroencephalogram (EEG) data and participants completed a psychological assessment including an emotion and personality test battery as well as a psychiatric interview." Methods, EEG: "Resting-state EEG (rs-EEG) was obtained in 216 participants who completed the second MDBF just before the EEG recording and underwent the Multi 8/2 drug strip test." Methods, EEG: "The whole experiment session took approximately 1.5 hours (including the 16-minute EEG recording)." Methods, Emotion and Personality Test Battery: "On day 2, participants were asked to answer electronic version of 18 emotion-related questionnaires (cf. ﬁrst18 sections below) in a randomized sequence on a computer (LimeSurvey version 2.0)" The mood questionnaire comes just before the EEG, and the 18 questionnaires of the battery are in a randomized order; where the drug test, the battery and the interview fall relative to the EEG is shown only in Fig. 1, which the extracted text does not hold. Hence mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Mood questionnaire MDBF, second time | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Just before the EEG recording. |
| 2 | Urine drug strip test (Multi 8/2) | not modeled here | Not a task; its place relative to the EEG is not stated in the text. |
| 3 | Resting EEG, 16 alternating 1-minute blocks with eyes closed and eyes open | modeled below: **Resting-state EEG with alternating eyes-closed and eyes-open blocks (dataset label resting)** | 16 min within an EEG session of about 1.5 hours; the paper does not say what else the session held. |
| 4 | Emotion and personality battery: 18 questionnaires on a computer in a randomized sequence, 1.5 to 2.5 hours with a short break after 45 min | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Not modeled; place relative to the EEG not stated in the text. |
| 5 | Psychiatric interview (SCID-I) and clinician ratings (Hamilton Depression Scale), with the Borderline Symptoms List and AUDIT | not modeled here | Not modeled; place relative to the EEG not stated in the text. |

## Resting-state EEG with alternating eyes-closed and eyes-open blocks (dataset label resting)

The participant sits in front of a computer screen in a shielded booth and stays awake, alternating 1-minute blocks with eyes closed and eyes open for 16 minutes, starting with eyes closed; in the eyes-open blocks the participant looks at a black cross on a white screen.

**In the study:** LEMON assessment day 2; the only part of the study in NEMAR dataset nm000179.

**In the dataset:** [nm000179](https://nemar.org/dataexplorer/detail?dataset_id=nm000179) `resting`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest in which the eye state alternates in 1-minute blocks (8 closed, 8 open, closed first) over 16 minutes, instead of one block of 3 to 10 minutes in one eye state; a fixation cross is shown on a screen in the eyes-open blocks. The catalog has no variant for alternating short eye-state blocks.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods, EEG, Resting-state EEG: "Participants were seated in front of a computer screen and asked to stay awake while ﬁxating eyes on a black cross presented on a white background (during the eyes-open sessions)."<br>Methods, EEG, Resting-state EEG: "The EEG session comprised a total of 16 blocks, each 60 s long, 8 with eyes-closed (EC) and 8 with eyes-open (EO) (EO and EC segments being interleaved), where the recording started with eyes-closed condition."<br>The participant is told to stay awake with the eyes closed or open; nothing calls for a response and nothing is reported, so keeping that state is the whole job, which is Hold a state. The cross of the eyes-open blocks only gives the eyes a place to rest; an eyes-open rest block with a fixation point is the Rest task, not Fixate, and nothing says that gaze was monitored. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Recruitment and Exclusion Criteria: "Participants received monetary compensation for volunteering in the study after the completion of all assessment days."<br>Nothing is won or lost during rest. The money paid was compensation for taking part in the whole study, which is not a motivator of the task. |
| Phases | none | none | inferred | Methods, EEG, Resting-state EEG: "The EEG session comprised a total of 16 blocks, each 60 s long, 8 with eyes-closed (EC) and 8 with eyes-open (EO) (EO and EC segments being interleaved), where the recording started with eyes-closed condition."<br>Each block is one minute of one eye state with no parts within it; the alternation of eye states is a manipulation, not a phase of a trial. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, EEG, Resting-state EEG: "Participants were seated in front of a computer screen and asked to stay awake while ﬁxating eyes on a black cross presented on a white background (during the eyes-open sessions)."<br>A computer screen shows the cross of the eyes-open blocks. No response device is used; the EEG cap is the recording, not the task's equipment. The dataset README speaks of an LED instead; the paper is followed (see notes). |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Methods, EEG, Resting-state EEG: "A 16-min rs-EEG was recorded"<br>One continuous 16-minute recording with no trials; the eye-state blocks are conditions of a continuous recording. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | young adults (not compared) | stated | Methods, Participants: "The young age group was between 20–35 years old (N = 153, 45 females, median age = 24 years, mean age = 25.1 years, standard deviation (SD) = 3.1) and the older age group was between 59–77 years old (N = 74, 37 females, median age = 67 years, mean age = 67.6 years, SD = 4.7)."<br>Two healthy age groups, 20-35 and 59-77 years, with no one of middle age; the few aged 31-35 or 59 lie at the edges of the young-adult and older-adult ranges, which are approximate, so adults is not listed. The participants were screened to be free of psychiatric and neurological disease, so patients does not apply. |

### Settings and material

**Material:** None for processing: a black cross on a white screen during the eyes-open blocks.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 60 | s | stated | Methods, EEG, Resting-state EEG: "The EEG session comprised a total of 16 blocks, each 60 s long" |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 16 (8 eyes-closed and 8 eyes-open blocks) | min | stated | Methods, EEG, Resting-state EEG: "A 16-min rs-EEG was recorded"<br>Methods, EEG, Resting-state EEG: "8 with eyes-closed (EC) and 8 with eyes-open (EO)"<br>The whole rest recording; the EEG session around it took about 1.5 hours. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the mood questionnaire, the participant sits in front of a computer screen in a shielded, sound-attenuated EEG booth with a 62-channel cap fitted. | stated | Methods, EEG: "Resting-state EEG (rs-EEG) was obtained in 216 participants who completed the second MDBF just before the EEG recording"<br>Methods, EEG, Resting-state EEG: "in an electrically shielded and sound-attenuated EEG booth using 62-channel (61 scalp electrodes plus 1 electrode recording the VEOG below the right eye) active ActiCAP electrodes" |
| 2 | The participant rests awake with eyes closed for 1 minute, then with eyes open for 1 minute looking at a black cross on a white screen; the program starts each block. | stated | Methods, EEG, Resting-state EEG: "The EEG session comprised a total of 16 blocks, each 60 s long, 8 with eyes-closed (EC) and 8 with eyes-open (EO) (EO and EC segments being interleaved), where the recording started with eyes-closed condition."<br>Methods, EEG, Resting-state EEG: "The blocks were introduced using Presentation software (version 16.5, Neurobehavioral Systems Inc., Berkeley, CA, USA)."<br>Methods, EEG, Resting-state EEG: "Participants were seated in front of a computer screen and asked to stay awake while ﬁxating eyes on a black cross presented on a white background (during the eyes-open sessions)." |
| 3 | The eyes-closed and eyes-open minutes alternate until 8 of each have been recorded, 16 minutes in all. | stated | Methods, EEG, Resting-state EEG: "8 with eyes-closed (EC) and 8 with eyes-open (EO) (EO and EC segments being interleaved)" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: closed, open (alternating 1-minute blocks, closed first) | stated | Methods, EEG, Resting-state EEG: "The EEG session comprised a total of 16 blocks, each 60 s long, 8 with eyes-closed (EC) and 8 with eyes-open (EO) (EO and EC segments being interleaved), where the recording started with eyes-closed condition."<br>Usage Notes, EEG Data: "The marker codings are S200 for eyes open at rest and S210 for eyes closed at rest." |
| Age group: young (20-35 years), older (59-77 years) | stated | Methods, Participants: "The young age group was between 20–35 years old"<br>Methods, Participants: "the older age group was between 59–77 years old"<br>A property of the participants, not of the task; the dataset is offered for studies of aging. |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 62 channels (61 scalp, 1 VEOG), released raw and preprocessed (1-45 Hz, ICA-cleaned, split into eyes-closed and eyes-open data); no analysis in the paper | stated | Methods, Resting-State EEG Data Preprocessing: "The raw EEG data from 203 participants used for preprocessing was downsampled from 2500 Hz to 250 Hz, bandpass ﬁltered within 1-45 Hz (8th order, Butterworth ﬁlter) and split into EO and EC conditions for the subsequent analyses."<br>Methods, EEG: "The raw rs-EEG data with preprocessed rs-EEG and localizer ﬁles are openly available." |
| Mood (MDBF: good-bad, awake-tired, calm-nervous) rated just before the recording | stated | Methods, EEG: "completed the second MDBF just before the EEG recording" |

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

**Participants:** n = 216. Resting EEG was obtained in 216 of the 227 healthy LEMON participants (young group 20-35 years, N = 153, 45 female; older group 59-77 years, N = 74, 37 female, figures for the whole sample); 203 were kept for preprocessing. The NEMAR dataset holds 215 participants.

**Recorded:** EEG (62 active ActiCAP electrodes, 61 scalp plus VEOG below the right eye, 10-10 system, FCz reference, ground at the sternum, BrainAmp MR plus, 0.015 Hz-1 kHz, 2500 Hz, impedance below 5 kOhm)

### Notes

What the participants did around the EEG (none of it is in this dataset or modeled): LEMON had two assessment days of about 4 hours each. Day 1 held a fixed-order battery of six cognitive tests (California Verbal Learning Task with a 20-min delayed recall; Test of Attentional Performance subtests Alertness, Incompatibility (Simon effect) and Working Memory (2-back); Trail Making Test A and B; the Wortschatztest vocabulary test; LPS-2 subtest 3 of reasoning; the Regensburg word fluency test), about 70 min of MRI including 15.5 min of resting-state fMRI with eyes open on a low-contrast fixation cross and continuous blood pressure, ECG, pulse and respiration, the first mood questionnaire (MDBF) before imaging and the New York Cognition Questionnaire after, blood pressure and anthropometric measurements and a blood sample. Day 2 held the EEG session (about 1.5 hours with the 16-min recording), preceded just before by the second MDBF, and a Multi 8/2 urine drug test; on the same day an emotion and personality battery of 18 questionnaires on a computer in randomized order (1.5-2.5 hours, a break after 45 min), three paper questionnaires at other times, and a psychiatric interview (SCID-I) with the Hamilton Depression Scale, Borderline Symptoms List and AUDIT. Some participants also came for follow-up experiments, from which a third blood pressure measurement, the Future Time Perspective questionnaire, a further MDBF and resting-state fMRI are included; none of it is in the EEG dataset. Where the EEG falls on day 2 relative to the battery and the interview, and the order of the day-1 parts, are given only in Fig. 1, which the extracted text does not hold. Not stated in the paper: how the participant was told to open or close the eyes (the blocks were started by Presentation, but the signal is not described), the wording of the rest instruction beyond staying awake, whether drowsiness was checked, and what was in view during the eyes-closed blocks. Dataset files that differ from the paper (the model follows the paper): README.md line 19 names a BrainVision actiCHamp amplifier, the paper a BrainAmp MR plus; README.md line 22 gives the ground as AFz (inferred from BrainVision convention), the paper the sternum; README.md lines 30-31 say the participant fixates an LED (off state) with eyes open and with eyes closed, the paper a black cross on a white background on a computer screen during the eyes-open blocks; README.md line 8 counts 215 participants, the paper 216 with resting EEG; README.md lines 13-14 give the age-group sizes of the whole sample (153 and 74, 227 in all) and say all were right-handed with normal or corrected-to-normal vision, which the paper does not say; participants.tsv has 215 rows with every age, sex, handedness, weight and height value n/a, so it adds nothing. README.md line 32 gives about 60 s per block and line 33 the markers S200 (eyes open) and S210 (eyes closed), which agree with the paper. The dataset has a single task label, resting, linked to the one task entry.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG with alternating eyes-closed and eyes-open blocks (dataset label resting): 0 differences from the base form of hedtsk_rest
