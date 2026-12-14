# Miltiadous et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Miltiadous, A., Tzimourta, K. D., Afrantou, T., Ioannidis, P., Grigoriadis, N., Tsalikakis, D. G., Angelidis, P., Tsipouras, M. G., Glavas, E., Giannakeas, N., &amp; Tzallas, A. T. (2023). A Dataset of Scalp EEG Recordings of Alzheimer’s Disease, Frontotemporal Dementia and Healthy Subjects from Routine EEG. Data, 8(6), 95.

**Paper:** DOI [10.3390/data8060095](https://doi.org/10.3390/data8060095); [full text read](https://doi.org/10.3390/data8060095)

**Datasets:** NEMAR [on004504](https://nemar.org/dataexplorer/detail?dataset_id=on004504); OpenNeuro [ds004504](https://openneuro.org/datasets/ds004504)

**Model file:** `data/paper_models/miltiadous_2023_dataset_scalp_eeg.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor (Data 2023); full text extracted from the PDF. Section 3.1 (Recording) is garbled in the extraction.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset on004504 (OpenNeuro ds004504): participants, recordings, preprocessing.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset on004504: 88 rows with gender, age, group and MMSE.
- **dataset summary** (other; full text, 2026-12-09): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on004504; the mirror holds no subject folder, task sidecar or events file.

## Session structure

**routine clinical EEG.** One routine EEG per participant at the neurology department of AHEPA University Hospital, seated with eyes closed.

**Order of the parts:** fixed. 2.2. Participants: "All the recordings were acquired from routine EEG of patients of the aforementioned groups." 2. Data Description: "This dataset contains the EEG resting state-closed eyes recordings from 88 subjects in total." The paper describes a single eyes-closed recording per participant and nothing else, so the session has one part. Whether the clinical protocol had other parts is not said.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | rest with eyes closed, seated, EEG | modeled below: **Resting-state EEG with eyes closed, routine clinical EEG (dataset files task-eyesclosed in the paper)** | About 13.5 min (AD), 12 min (FTD), 13.8 min (CN) on average; 5.1 to 21.3 min in all. |

## Resting-state EEG with eyes closed, routine clinical EEG (dataset files task-eyesclosed in the paper)

The participant sits with eyes closed and rests for about 12 to 14 minutes (5 to 21 minutes in all) while a routine clinical EEG is recorded; nothing is presented and nothing is asked.

**In the study:** Routine clinical EEG at the 2nd Department of Neurology, AHEPA University Hospital, Thessaloniki; one recording per participant.

**In the dataset:** [on004504](https://nemar.org/dataexplorer/detail?dataset_id=on004504) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated eyes-closed rest; the recordings (about 12 to 14 minutes on average, 5.1 to 21.3 in all) are mostly longer than the 3 to 10 minutes of the base form, and are taken from routine clinical EEG of patients and controls.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Abstract: "The dataset was collected using a clinical EEG system with 19 scalp electrodes while participants were in a resting state with their eyes closed."<br>2.2. Participants: "All the recordings were acquired from routine EEG of patients of the aforementioned groups."<br>README.md, Recordings (line 12): "Each recording was performed according to the clinical protocol with participants being in a sitting position having their eyes closed." (source: dataset readme)<br>The participant sits at rest with the eyes closed throughout the recording, with nothing presented and nothing to answer; keeping that state is the whole job, which is Hold a state. The README says the recording followed the clinical protocol with the participant seated and eyes closed, which implies an instruction to close the eyes and rest, so this is instructed rest and not Be observed, even though it was recorded in a hospital. No fixation mark is involved, so it is not Fixate. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during a routine EEG; neither the paper nor the README mentions a reward. |
| Phases | none | none | inferred | 2. Data Description: "This dataset contains the EEG resting state-closed eyes recordings from 88 subjects in total."<br>2.1. EEG Recordings: "Each recording lasted approximately 13.5 min for the AD group (min = 5.1, max = 21.3), 12 min for the FTD group (min = 7.9, max = 16.9), and 13.8 min for the CN group (min = 12.5, max = 16.5)."<br>Each participant gives one unbroken eyes-closed recording with no parts within it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | 2.1. EEG Recordings: "Each recording lasted approximately 13.5 min for the AD group (min = 5.1, max = 21.3), 12 min for the FTD group (min = 7.9, max = 16.9), and 13.8 min for the CN group (min = 12.5, max = 16.5)."<br>Each participant gives one continuous recording of about 12 to 14 minutes with no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | stated | Abstract: "The dataset contains recordings of 36 Alzheimer’s patients, 23 frontotemporal dementia patients, and 29 healthy age-matched subjects."<br>2.2. Participants: "The mean age of the AD group was 66.4 years (SD = 7.9), for the FTD group it was 63.6 (SD = 8.2), and for the CN group it was 67.9 (SD = 5.4)."<br>Table 1 (Participant Description)<br>Two groups are defined by a diagnosis (Alzheimer's disease and frontotemporal dementia), so patients applies; healthy controls were also tested. Table 1 gives ages from 44 to 79, with group means of 64 to 68, so adults and older adults were tested. |

### Settings and material

**Material:** None: the participant sits with eyes closed.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 13.5 (AD), 12 (FTD), 13.8 (CN); range 5.1 to 21.3 | min | stated | 2.1. EEG Recordings: "Each recording lasted approximately 13.5 min for the AD group (min = 5.1, max = 21.3), 12 min for the FTD group (min = 7.9, max = 16.9), and 13.8 min for the CN group (min = 12.5, max = 16.5)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | During a routine clinical EEG, after the 19 scalp electrodes and 2 reference electrodes are placed, the participant sits with eyes closed and rests while the EEG is recorded for about 12 to 14 minutes. | stated | Abstract: "The dataset was collected using a clinical EEG system with 19 scalp electrodes while participants were in a resting state with their eyes closed."<br>2.2. Participants: "All the recordings were acquired from routine EEG of patients of the aforementioned groups."<br>2.1. EEG Recordings: "Each recording lasted approximately 13.5 min for the AD group (min = 5.1, max = 21.3), 12 min for the FTD group (min = 7.9, max = 16.9), and 13.8 min for the CN group (min = 12.5, max = 16.5)."<br>README.md, Recordings (line 12): "Each recording was performed according to the clinical protocol with participants being in a sitting position having their eyes closed." (source: dataset readme) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Diagnostic group: Alzheimer's disease (36), frontotemporal dementia (23), healthy controls (29) | stated | Abstract: "The dataset contains recordings of 36 Alzheimer’s patients, 23 frontotemporal dementia patients, and 29 healthy age-matched subjects."<br>2.2. Participants: "The initial diagnosis for the AD and FTD patients was performed according to the criteria provided by the Diagnostic and Statistical Manual of Mental Disorders"<br>A property of the participant, not of the task; the dataset is offered for comparing the groups. Eye state is not varied: every recording is eyes closed. |
| Cognitive state: MMSE score, 0 to 30 (group means 17.75 AD, 22.17 FTD, 30 controls) | stated | 2. Data Description: "The cognitive and neuropsychological state was evaluated by the international Mini-Mental State Examination (MMSE)."<br>A property of the participant reported for each subject in Table 1, not a manipulation of the task. |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 19 channels, 500 Hz, raw and preprocessed (band-pass 0.5-45 Hz, ASR, ICA) | stated | Abstract: "The dataset was collected using a clinical EEG system with 19 scalp electrodes while participants were in a resting state with their eyes closed."<br>2.1. EEG Recordings: "The sampling rate was 500 Hz and the resolution was 10 uV/mm." |
| Relative band power of five bands (delta, theta, alpha, beta, gamma) in 4-s epochs, used to classify AD vs. controls and FTD vs. controls with leave-one-subject-out validation (benchmark) | stated | 3.3.1. Feature Extraction: "Finally, the relative ratio of PSD of each band for each epoch was calculated, resulting in the feature matrix that consisted of 5 features for each row."<br>3.3.2. Classification: "The Leave-One-Subject-Out (LOSO) validation method has been used for the performance evaluation of the algorithms" |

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

**Participants:** n = 88. 36 patients with Alzheimer's disease (mean age 66.4, MMSE 17.75), 23 with frontotemporal dementia (mean age 63.6, MMSE 22.17) and 29 healthy age-matched controls (mean age 67.9, MMSE 30), all recorded during routine EEG at AHEPA University Hospital, Thessaloniki.

**Recorded:** EEG (19 scalp electrodes and 2 reference electrodes, 10-20 system, clinical EEG system, 500 Hz; the paper (Section 3.1, garbled) and the README name a Nihon Kohden EEG 2100 device)

### Notes

The paper is a data descriptor: it describes the recording only as resting state with the eyes closed during routine clinical EEG, and its Methods section 3.1 (Recording) is garbled in the extracted text (two page layers printed over each other, line 643 of the extracted text), so the seated position is taken from the dataset README (README.md line 12), which repeats that section; the department, the device (Nihon Kohden 2100) and the mastoid references are legible in the garbled Section 3.1 and agree with the README. Not stated in the paper or the README: the wording of the instruction given to the participant, whether the participant was told to stay awake or was checked for drowsiness, whether the routine clinical protocol included other parts such as eyes-open periods, hyperventilation or photic stimulation (common in routine clinical EEG) and whether those were cut from the files, why the healthy controls had a routine clinical EEG, and whether the patients were inpatients or outpatients. The recording lengths differ widely (5.1 to 21.3 min in the AD group), which the paper does not explain. The README (line 28) says eye-movement artifacts were found in some recordings despite the eyes-closed condition. The game type is hold_state rather than be_observed because the recording follows a clinical protocol in which the participant sits with eyes closed, which implies an instruction; the paper does not quote the instruction, so this is inferred. The environment is left empty: the recording was made in the neurology department of a university hospital, but as a routine EEG of seated patients and controls, not at a ward bedside or in an operating room, which is what clinical_setting means; this is a judgment call. Dataset files compared with the paper: participants.tsv agrees with Table 1 (88 rows; 36 A, 29 C, 23 F; MMSE values identical; group mean ages 66.4, 63.7 and 67.9; ages 44 to 79). Differences: (1) the paper (2.3. Dataset Structure) names the files sub-0XX_task-eyesclosed_eeg.set, so the dataset as published carried the task label eyesclosed, while the NEMAR task table (hed-task data/mappings/nemar_task_to_hed.tsv line 2152) lists dataset on004504 with an empty task label; the mirror holds no subject folders, so the file names could not be checked. (2) dataset_description.json line 31 names OpenNeuro version 1.0.9 of ds004504 as its source; the paper cites version 1.0.2. (3) dataset_description.json line 17 spells an author Evripidis Glavas; the paper has Euripidis Glavas. (4) README.md line 12 and the garbled Section 3.1 of the paper (line 643 of the extracted text) both place A1 and A2 on the mastoids; the paper's Section 3.1 adds that they served as reference electrodes as well as for the impedance check, so this is not a difference. (5) README.md line 14 says the recording montages were anterior-posterior bipolar and referential with Cz as common reference, and the referential one is in the dataset; the paper's abstract says a monopolar montage was used to collect the signals. These agree in substance (referential is monopolar). Dataset on006036 also names this paper but is the dataset of a separate paper (ntetska_2025_complementary_dataset_scalp) and is not listed here.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG with eyes closed, routine clinical EEG (dataset files task-eyesclosed in the paper): 2 answers are still `assumed`
- Resting-state EEG with eyes closed, routine clinical EEG (dataset files task-eyesclosed in the paper): 0 differences from the base form of hedtsk_rest
