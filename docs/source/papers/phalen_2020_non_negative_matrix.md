# Phalen et al. (2020)

:::{warning}
**Draft model.** Coded 2026-12-11 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Phalen, H., Coffman, B. A., Ghuman, A., Sejdić, E., &amp; Salisbury, D. F. (2020). Non-Negative Matrix Factorization Reveals Resting-State Cortical Alpha Network Abnormalities in the First Episode Schizophrenia-Spectrum. Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 5(10), 961-970.

**Paper:** DOI [10.1016/j.bpsc.2019.06.010](https://doi.org/10.1016/j.bpsc.2019.06.010); PMID [31451387](https://pubmed.ncbi.nlm.nih.gov/31451387/); [full text read](https://doi.org/10.1016/j.bpsc.2019.06.010)

**Datasets:** NEMAR [on003944](https://nemar.org/dataexplorer/detail?dataset_id=on003944); OpenNeuro [ds003944](https://openneuro.org/datasets/ds003944)

**Model file:** `data/paper_models/phalen_2020_non_negative_matrix.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-11): The published paper (PMC author manuscript); full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-11): README.md of NEMAR dataset on003944 (OpenNeuro ds003944): the recording, the two samples and the phenotype files.
- **dataset participants** (dataset file; full text, 2026-12-11): participants.tsv (82 rows: group, age, sex, race, ethnicity) and participants.json of NEMAR dataset on003944.
- **dataset description** (dataset file; full text, 2026-12-11): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on003944; the mirror holds no subject folder, task sidecar or events file.

## Session structure

**MEG/EEG recording session.** One five-minute eyes-open resting recording with MEG and EEG recorded together; the structural MRI and the clinical assessments were also done, on days the paper does not give.

**Order of the parts:** not stated. Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room." Methods and Materials: "and MEG were recorded, but only the resting MEG is reported here." Methods and Materials: "Structural MRI was obtained for use in MEG source modeling." The rest recording is the only task. The paper does not say what else happened in the MEG session or when the MRI and the assessments were done.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eyes-open resting recording | modeled below: **Eyes-open resting recording** | Five minutes. |

## Eyes-open resting recording

The participant sits in a magnetically shielded room with eyes open and looks at a cross in the middle of the view for five minutes, doing nothing else, while brain activity is recorded.

**In the study:** The only task of the study: one 5-minute eyes-open resting recording per participant, with MEG and EEG recorded together; the paper analyses the MEG only.

**In the dataset:** [on003944](https://nemar.org/dataexplorer/detail?dataset_id=on003944) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-open rest of five minutes with a central fixation cross, within the 3 to 10 minutes of the base form; patients with first-episode psychosis and healthy controls.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room."<br>Methods and Materials: "Subjects were instructed to fixate upon a central cross for the duration of the test."<br>The participant is instructed to rest with eyes open and keep the eyes on a central cross for five minutes, with nothing to respond to; an instructed rest is Hold a state. Following the batch rule, an eyes-open rest block with a fixation point is the Rest task, not Fixate, and keeping the eyes on the cross is said in the procedure rather than coded as a second game. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods and Materials: "All subjects provided informed consent and were paid for participation."<br>Nothing is won or lost during the recording; the participant rests because instructed to. Payment for taking part is not a motivator. |
| Phases | none | none | inferred | Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room."<br>One unbroken block of rest; there are no phases. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | stated | Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room."<br>Methods and Materials: "phase-locking between rest-state signals that lack event-initiated epochs."<br>Five minutes of continuous data with no trials or stimulus events; the analysis cuts it into 600-ms windows afterwards. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | inferred | Methods and Materials: "Participants were 31 first episode schizophrenia subjects (FESz) and 22 healthy controls (HC), group matched for age, gender, and estimated premorbid IQ."<br>Table 1 (demographic and clinical data): "FESz 31 (20/11) 21.7 (5.0)"<br>Table 1 (demographic and clinical data): "22 (13/9) 0.69"<br>Table 1 gives a mean age of 21.7 years in both groups (SD 5.0 and 3.7) and one group is defined by a diagnosis of first-episode schizophrenia-spectrum psychosis, so patients is listed. The paper gives no age range; the dataset's participants.tsv, which holds more subjects than the paper, has ages from 12.8 to 35.9 years. |

### Settings and material

**Material:** None; a central fixation cross is in view throughout.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min (one eyes-open resting recording) | stated | Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room."<br>README.md, line 4: "To obtain resting data, EEG channels were recorded for 5 minutes using an Elekta Neuromag Vectorview system." (source: dataset readme) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Bipolar eye leads (above and below the left eye, beside both eyes) and heart leads (below each collarbone) are attached, and the participant wears an EEG cap carrying four head position coils whose locations are digitized. | stated | Methods and Materials: "Bipolar leads were placed above and below the left eye (VEOG) and lateral to the outer canthi of both eyes (HEOG)."<br>Methods and Materials: "Bipolar ECG leads were placed just below the left and right clavicle."<br>Methods and Materials: "Four head position indicator (HPI) coils were placed between electrodes on the surface of the EEG cap" |
| 2 | In a magnetically shielded room the participant keeps the eyes open and looks at a central cross for five minutes, with nothing else to do, while MEG and EEG are recorded and head position is tracked continuously. | stated | Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room."<br>Methods and Materials: "Subjects were instructed to fixate upon a central cross for the duration of the test."<br>Methods and Materials: "and MEG were recorded, but only the resting MEG is reported here."<br>Methods and Materials: "Head position was tracked continuously throughout the experiment." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Participant group: first-episode schizophrenia-spectrum psychosis (31) versus healthy controls (22), between subjects; eye state is fixed at open and is not varied. | stated | Methods and Materials: "Participants were 31 first episode schizophrenia subjects (FESz) and 22 healthy controls (HC), group matched for age, gender, and estimated premorbid IQ."<br>Methods and Materials: "We acquired resting state data with eyes open as we were interested in entropy measures of network-level activity, and spectral entropy is greatest in eyes-open EEG (43)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting MEG, 306-channel whole-head Elekta Neuromag at 1000 Hz, projected to the cortical surface (from the 204 planar gradiometers) using each participant's structural MRI | stated | Methods and Materials: "MEG data were recorded using a 306-channel whole-head MEG system (Elekta Neuromag) with a sampling rate of 1000 Hz (online bandpass filter = 0.1–330 Hz)."<br>Methods and Materials: "Source activity was then estimated from 204 planar gradiometers using Minimum Norm Estimation (MNE) (47)."<br>Methods and Materials: "Structural MRI was obtained for use in MEG source modeling." |
| Alpha-band phase locking between 40 Brodmann areas per hemisphere in 600-ms windows, decomposed by non-negative matrix factorization into networks whose energy and entropy are compared between groups and correlated with PANSS factor scores | stated | Abstract, Methods: "Non-negative matrix factorization was applied to single trial alpha phase locking values from all subjects to determine alpha networks."<br>Abstract, Methods: "Within networks, energy and entropy were compared."<br>Methods and Materials: "Non-overlapping windows of 600ms were chosen, corresponding to δ = 6 times the mid-alpha band period of 100ms."<br>Methods and Materials: "clinical measures were reduced to total, positive, negative, and thought disorder factors of the PANSS." |
| EEG recorded at the same time but not reported in the paper; the dataset holds this EEG (60-channel 10-10 cap) | stated | Methods and Materials: "and MEG were recorded, but only the resting MEG is reported here."<br>README.md, line 5: "EEG was recorded using a low-impedance 10-10 system 60-channel cap." (source: dataset readme) |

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

**Participants:** n = 53. 31 first episode schizophrenia-spectrum subjects (20 male, 11 female; mean age 21.7, SD 5.0; seven unmedicated) and 22 healthy controls (13 male, 9 female; mean age 21.7, SD 3.7), group matched for age, gender and estimated premorbid IQ; paid for participation.

**Recorded:** MEG (306-channel whole-head Elekta Neuromag, 1000 Hz, online bandpass 0.1-330 Hz; continuous head position tracking with four HPI coils), EEG (recorded with the MEG but not reported in the paper; the dataset README gives a low-impedance 60-channel 10-10 cap recorded on the Elekta Neuromag Vectorview system), VEOG, HEOG and ECG (bipolar leads), Structural MRI (Siemens TIM Trio 3 T, multi-echo MPRAGE) for source modelling

### Game model limits

Hold a state has no rule questions, so the model does not record that the eyes are open rather than closed, which the authors chose on purpose for their entropy measures; that is said only in the procedure (a rule for eye state is the vocabulary candidate cand_census__not_a_game__eye_state). The instruction to fixate a central cross is not coded either, as the batch rule for rest blocks says.

### Notes

Sources and the link to the dataset. The rest recording is described by the paper (Methods and Materials): eyes open, five minutes, a central fixation cross, a magnetically shielded room. The paper has no task figure; its Figures 1 to 3 are the processing pipeline, the choice of the number of networks and the group-differing networks. The link to NEMAR on003944 (OpenNeuro ds003944) is given by the dataset's dataset_description.json (line 4, ReferencesAndLinks cites this paper; line 2 names the dataset 'EEG: First Episode Psychosis vs. Control Resting Task 1'). The paper reports only the MEG of these sessions; it says EEG was also recorded but not reported. The dataset holds the EEG only, with no MEG, no structural MRI, no events file and no task label; the 5-minute rest is the dataset's one recording per subject. What the dataset files say that the paper does not, or says differently (each answer above comes from the paper unless the evidence cites a dataset file): (1) participants.tsv has 82 rows, 32 Control (20 male, 12 female, ages 12.8 to 30.5) and 50 Psychosis (34 male, 16 female, ages 13.0 to 35.9); the paper has 53 participants, 22 healthy controls (13/9) and 31 patients (20/11), mean age 21.7, with no range. The dataset is therefore not the paper's sample alone, and the paper does not say which subjects of the dataset it used. (2) README.md line 3 says resting EEG and MEG were gathered for two independently collected samples, and line 6 that this dataset is the first sample plus ten subjects of the second (sub-2140A to sub-2221A, listed on line 7, the ten participant ids ending in A); the paper does not mention two samples. (3) participants.json line 10 labels the patient group 'First Episode Psychosis'; the paper's group is first episode schizophrenia-spectrum psychosis. (4) README.md lines 4-5 describe the EEG: 5 minutes, a low-impedance 60-channel 10-10 cap, recorded on the Elekta Neuromag Vectorview system; the paper gives no EEG details beyond the cap carrying the head position coils. The README does not say eyes open or mention the fixation cross; those come from the paper only. (5) README.md lines 9-18 list phenotype files (BPRS, SANS, SAPS, GAF/GAS, SFS, MATRICS, WASI, Hollingshead, medication in chlorpromazine equivalents); the paper reports SES, WASI IQ, MATRICS, GAS, SAPS, SANS, PANSS factor scores, medication and duration of untreated psychosis. BPRS and SFS are not reported in the paper, and the paper's PANSS scores and duration of untreated psychosis are not among the README's files. The phenotype directory is not in the local mirror and was not read. (6) The dataset's author list (dataset_description.json) shares two of the paper's five authors and adds one person not on the paper. Parts of the study not in the dataset: the clinical and cognitive assessments (Table 1) and the structural MRI get no task entry; the paper does not say on which day they were done relative to the rest recording. Not stated in the paper: whether participants sat or lay in the MEG, how the cross was shown, whether drowsiness was checked, what came before or after the rest recording in the session, and how many participants were excluded, if any.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Eyes-open resting recording: 1 answers are still `assumed`
- Eyes-open resting recording: 0 differences from the base form of hedtsk_rest
