# Redwan et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-11 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Redwan, S. M., Uddin, M. P., Ulhaq, A., Sharif, M. I., &amp; Krishnamoorthy, G. (2024). Power spectral density-based resting-state EEG classification of first-episode psychosis. Scientific Reports, 14, 15154.

**Paper:** DOI [10.1038/s41598-024-66110-0](https://doi.org/10.1038/s41598-024-66110-0); [full text read](https://doi.org/10.1038/s41598-024-66110-0)

**Datasets:** NEMAR [on003944](https://nemar.org/dataexplorer/detail?dataset_id=on003944); OpenNeuro [ds003944](https://openneuro.org/datasets/ds003944)

**Model file:** `data/paper_models/redwan_2024_power_spectral_density.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-11): The published paper (Scientific Reports, open access); full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-11): README.md of NEMAR dataset on003944 (OpenNeuro ds003944): the recording, the two samples and the phenotype files.
- **dataset participants** (dataset file; full text, 2026-12-11): participants.tsv (82 rows: group, age, sex, race, ethnicity) and participants.json of NEMAR dataset on003944.
- **dataset description** (dataset file; full text, 2026-12-11): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on003944; the mirror holds no subject folder, task sidecar or events file.
- **phalen 2020** (other; full text, 2026-12-11): The dataset's original paper, on the same recording of on003944 (MEG and EEG recorded together; it analyses the MEG): Phalen, H., Coffman, B. A., Ghuman, A., Sejdić, E., &amp; Salisbury, D. F. (2020). Non-Negative Matrix Factorization Reveals Resting-State Cortical Alpha Network Abnormalities in the First Episode Schizophrenia-Spectrum. Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 5(10), 961-970. https://doi.org/10.1016/j.bpsc.2019.06.010. Full text extracted from the PDF; read for the eye state and the fixation cross, which this paper does not give.

## Session structure

**EEG recording session.** One resting EEG recording of about five minutes per subject, taken from the public dataset; the paper describes no other part of the session.

**Order of the parts:** not stated. Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system." Materials and methods, Electroencephalography (EEG): "The MEG and EEG datasets are separate and only the EEG datasets were publicly available." The paper reanalyses a public dataset and reports only the resting recording; it does not say what else happened in the session or when the clinical assessments were made, beyond medication being recorded at the time of the EEG scan.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | resting-state EEG recording | modeled below: **Resting-state EEG recording** | About five minutes. |

## Resting-state EEG recording

The participant rests for about five minutes with the eyes open on a central cross, with nothing to do, while EEG is recorded. This paper describes the recording only as resting-state; the eye state and the cross come from the dataset's original paper (Phalen 2020), which describes the same recording.

**In the study:** The only recording the paper uses: one 5-minute resting-state EEG recording per subject, taken from the public dataset (OpenNeuro ds003944, Resting Task 1) and reanalysed by machine learning; the authors did not record any data themselves.

**In the dataset:** [on003944](https://nemar.org/dataexplorer/detail?dataset_id=on003944) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-open rest of five minutes with a central fixation cross (eye state and cross from Phalen 2020, the same recording), within the 3 to 10 minutes of the base form; patients with first-episode psychosis and healthy controls.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Introduction: "Recent resting-state studies show that EEG can also be used to decode intrinsic brain activity in a task-negative state."<br>Methods and Materials: "Subjects were instructed to fixate upon a central cross for the duration of the test." (source: phalen 2020)<br>The paper calls the recording resting-state, a task-negative state with no stimulus, and the participants are patients and controls tested in a laboratory system, so the rest was asked of them; an instructed rest is Hold a state. The paper never gives the instruction itself or the eye state, so the instruction is inferred, not stated. Nothing in the paper suggests sleep or an uninstructed clinical recording, which would be Be observed. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Introduction: "Recent resting-state studies show that EEG can also be used to decode intrinsic brain activity in a task-negative state."<br>Nothing is won or lost in a resting recording; the participant rests because asked to. The paper says nothing about payment, which would not be a motivator anyway. |
| Phases | none | none | inferred | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>One unbroken block of about five minutes; there are no phases. The 30-s segments are cut in the analysis, not in the recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | stated | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Materials and methods, Power spectral density (PSD): "Segmenting EEG data of ~ 5 min length into 30 s results in 9 to 10 segments for each subject."<br>About five minutes of continuous EEG with no trials; the analysis cuts it into 30-s segments afterwards. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | inferred | Materials and methods, Electroencephalography (EEG): "The subject population consists of 72 subjects (44 patients and 28 controls matched for age, gender, and estimated premorbid IQ)."<br>Table 1 (demographic information of the subject population): "Average age (SD) 21.96 (4.66) 21.33 (3.88) 22.36 (5.06)"<br>participants.tsv, line 73: "sub-2223	Control	12.7994524298426	M" (source: dataset participants)<br>participants.tsv, line 29: "sub-2081	Psychosis	35.9151266255989	M" (source: dataset participants)<br>Table 1 gives a mean age of about 22 years (SD 4.66) and one group is defined by a diagnosis of first-episode psychosis, so young_adults and patients are listed. The paper gives no age range; the 72 subjects it uses (participants.tsv without the ten ids ending in A) range from 12.8 to 35.9 years, with 13 under 18 and 2 aged 31 or more, so adolescents and adults are listed from the dataset file. |

### Settings and material

**Material:** None; nothing is presented.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min (one resting recording; the paper also says about 5 min, giving 9 to 10 segments of 30 s) | stated | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Materials and methods, Power spectral density (PSD): "Segmenting EEG data of ~ 5 min length into 30 s results in 9 to 10 segments for each subject."<br>README.md, line 4: "To obtain resting data, EEG channels were recorded for 5 minutes using an Elekta Neuromag Vectorview system." (source: dataset readme) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant wears a 60-channel EEG cap (10-10 system, low impedance), with two eye channels and one heart channel. | stated | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Materials and methods, Preprocessing: "with a sampling frequency of 1000 Hz. The online reference used in this system is the linked mastoids. Two additional electrooculogram (EOG) channels and an electrocardiogram (ECG) channel are also included in the data." |
| 2 | The participant rests for about five minutes with the eyes open, keeping them on a central cross, with nothing else to do, while EEG is recorded on an Elekta Neuromag Vectorview system. | inferred | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Materials and methods, Preprocessing: "The EEG signals used in this work are obtained in a 5-min period using a low-impedance 10-10 system"<br>Introduction: "Recent resting-state studies show that EEG can also be used to decode intrinsic brain activity in a task-negative state."<br>Methods and Materials: "Five minutes of eyes open resting MEG data were collected in a magnetically shielded room." (source: phalen 2020)<br>Methods and Materials: "Subjects were instructed to fixate upon a central cross for the duration of the test." (source: phalen 2020)<br>This paper gives the 5 min resting recording but not the eye state or what was in view. Phalen 2020, the dataset's original paper, describes the same recording (MEG and EEG recorded together) as eyes open with a central fixation cross; that is taken over here. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Participant group: first-episode psychosis (44) versus healthy controls (28), between subjects; the groups are balanced for classification by borderline-SMOTE oversampling. | stated | Materials and methods, Electroencephalography (EEG): "The subject population consists of 72 subjects (44 patients and 28 controls matched for age, gender, and estimated premorbid IQ)."<br>Introduction: "A medium-sized dataset of 28 controls and 44 patients has been balanced using borderline-SMOTE" |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG, 60 channels at 1000 Hz with a linked-mastoid online reference, plus two EOG channels and one ECG channel, taken from the public dataset | stated | Materials and methods, Electroencephalography (EEG): "To obtain resting data, EEG was recorded for 5 min using an Elekta Neuromag Vectorview system with a low-impedance 60-channel cap following the 10-10 system."<br>Materials and methods, Preprocessing: "with a sampling frequency of 1000 Hz. The online reference used in this system is the linked mastoids. Two additional electrooculogram (EOG) channels and an electrocardiogram (ECG) channel are also included in the data."<br>Materials and methods, Electroencephalography (EEG): "The MEG and EEG datasets are separate and only the EEG datasets were publicly available." |
| Power spectral density (Thomson multitaper) in the delta, theta, alpha and low-beta bands for each 30-s segment after 0.5-35 Hz filtering and ICA removal of eye and heart components, 240 features per segment, classified as patient or control by Gaussian process, random forest, support vector machine, multilayer perceptron and AdaBoost classifiers with fivefold cross-validation | stated | Introduction: "The core objective of this work is to combine the PSD of delta (0.5–4 Hz), theta (4–8 Hz), alpha (8–12 Hz), and low-beta (12–16 Hz) bands of resting-state EEG for the machine learning approaches."<br>Materials and methods, Preprocessing: "We apply temporal band-pass filtering of 0.5–35 Hz before applying ICA to remove low-frequency drifts and high-frequency components that are not needed for this study."<br>Materials and methods, Preprocessing: "We extract 20 Independent Components (ICs) from all the channels to find out which components correspond to EOG and ECG artifacts and remove those components."<br>Materials and methods, Power spectral density (PSD): "In summary, the data is divided into 30 s segments, and four PSD bands for each subject are computed."<br>Results: "The performance of each model is evaluated using fivefold cross-validation with 80% data used for training and 20% for testing." |
| Cross-spectral density between channels (Morlet wavelet) to check sensor-to-sensor coherence, and sLORETA source power of the group grand averages on the MNI152 template, compared between groups by t-test | stated | Discussion: "we employed sLORETA to estimate cortical EEG sources for the weighted grand average signal of the control and FEP"<br>Discussion: "Since individual anatomical data were not available, we used the standard MNI152 brain template for EEG source estimation in the sample subjects."<br>Materials and methods, Cross-spectral density (CSD): "we verify sensor-to-sensor coherence by calculating the CSD of the channels to justify using spectral features for further analysis."<br>Materials and methods, Cross-spectral density (CSD): "In our approach, we utilize the Morlet wavelet to decompose"<br>Discussion: "Subsequently, a t-test was conducted to compare the power spectral differences between the cortical source estimates of the two averaged signals." |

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

**Participants:** n = 72. 72 subjects: 44 first-episode psychosis patients (30 male, 14 female; mean age 22.36, SD 5.06) and 28 controls (16 male, 12 female; mean age 21.33, SD 3.88), matched for age, gender and estimated premorbid IQ (Table 1); the subjects of the public dataset ds003944 without the ten subjects of the second sample.

**Recorded:** EEG (60-channel low-impedance 10-10 cap, Elekta Neuromag Vectorview system, 1000 Hz, linked-mastoid online reference), EOG (two channels) and ECG (one channel), MEG (Elekta Neuromag, recorded with the EEG for 53 of the participants; not analysed in this paper)

### Game model limits

Hold a state has no rule questions, so the model does not record that the eyes were open (taken from Phalen 2020, which describes the same recording); that is said only in the procedure (a rule for eye state is the vocabulary candidate cand_census__not_a_game__eye_state). The instruction to fixate a central cross is not coded either.

### Notes

Sources and the link to the dataset. This paper is a machine-learning reanalysis by other authors of the public EEG of OpenNeuro ds003944 (NEMAR on003944); it names the accession number and the dataset title in Materials and methods and in Data availability. The authors recorded nothing themselves, and the paper says nothing of the instructions given during the recording. The paper has no task figure: Figures 1 to 8 show independent components, artifact removal, cross-spectral matrices, spectra, confusion matrices and source power. How this account differs from the dataset's original paper (Phalen 2020, modeled in its own file), and what it adds: (1) Eye state: this paper does not mention eye state or a fixation cross; the procedure and summary take eyes open and the central cross from Phalen 2020 (source phalen_2020), which describes the same recording. (2) Duration: both give 5 minutes; this paper also says about 5 minutes, cut into 9 to 10 segments of 30 s. (3) Subjects and groups: Phalen 2020 analyses the MEG of 53 participants (31 first-episode schizophrenia-spectrum, 22 controls); this paper uses the EEG of 72 (44 first-episode psychosis, 28 controls), and says that MEG was recorded for 53 participants while EEG was collected for 72, which is an account of the difference that Phalen 2020 does not give. Its group label is first-episode psychosis, as in participants.json line 10, where Phalen 2020 says schizophrenia-spectrum. (4) Data dropped: this paper leaves out the ten subjects of the second sample (README.md line 7, ids ending in A), giving 72 of the 82 subjects of participants.tsv. Its Table 1 matches participants.tsv without those ten exactly: 28 Control (16 M, 12 F, mean age 21.33), 44 Psychosis (30 M, 14 F, mean age 22.36), and race counts 46 White, 17 Black, 5 Asian, 3 Mixed, 1 Undisclosed, which the paper labels ethnicity although participants.tsv holds them in its race column. Preprocessing removes ICA components (eye and heart) and filters at 0.5-35 Hz but drops no segments or subjects that the paper reports. (5) Added by this paper: the sampling rate (1000 Hz), the linked-mastoid online reference, the two EOG channels and one ECG channel in the data, and that no individual structural MRI is in the dataset (it uses the MNI152 template). It also lists the phenotype files of the dataset, which it does not use in the analysis apart from Table 1. (6) Attribution: the paper calls the MEG study 'the MEG study by Salisbury et al.' and cites it as reference 5, which is Phalen et al.; the dataset's authors (dataset_description.json lines 9-11) are the authors it names for the datasets. What the dataset files say differently from this paper: none found beyond the race/ethnicity label noted in (4); the README (lines 4-5) agrees on 5 minutes, the Vectorview system and the 60-channel 10-10 cap, and like the paper gives no eye state. Parts of the study not in the dataset: none of the analysis is a task; the clinical assessments in the dataset's phenotype files get no task entry. Not stated in the paper: the instruction given, eye state, posture, whether a fixation mark was shown, whether drowsiness was checked, and what else happened in the session.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG recording: 1 answers are still `assumed`
- Resting-state EEG recording: 0 differences from the base form of hedtsk_rest
