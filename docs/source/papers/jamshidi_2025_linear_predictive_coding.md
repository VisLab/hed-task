# Jamshidi et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Jamshidi, S., Espinoza, A. I., Heinzman, J. T., May, P., Uc, E. Y., Narayanan, N. S., &amp; Dasgupta, S. (2025). Linear predictive coding electroencephalography algorithms predict mortality in Parkinson’s disease. Clinical Parkinsonism &amp; Related Disorders, 13, 100409.

**Paper:** DOI [10.1016/j.prdoa.2025.100409](https://doi.org/10.1016/j.prdoa.2025.100409); [full text read](https://doi.org/10.1016/j.prdoa.2025.100409)

**Datasets:** NEMAR [on007020](https://nemar.org/dataexplorer/detail?dataset_id=on007020); OpenNeuro [ds007020](https://openneuro.org/datasets/ds007020)

**Model file:** `data/paper_models/jamshidi_2025_linear_predictive_coding.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published article (Clinical Parkinsonism &amp; Related Disorders 2025); full text extracted from the PDF, and Figure 1 viewed in the PDF.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of NEMAR dataset on007020 (OpenNeuro ds007020): purpose, participants, acquisition, file layout.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of NEMAR dataset on007020: 94 rows with survival_status only.
- **dataset summary** (other; full text, 2026-12-10): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on007020; the mirror holds no subject folder, task sidecar or events file.

## Session structure

**resting-state EEG visit.** One resting-state EEG per patient, in the medication ON state.

**Order of the parts:** fixed. 2.1. Participants: "All EEG recordings of PD patients were performed in the medication “ON” state to enhance clinical applicability." Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)." The paper describes one rest recording per patient and nothing else recorded at the visit, so the session has one part. Whether the visit had other parts is not said; the clinical scores of Table 1 come from the clinic, at a time the paper does not give.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | rest with eyes open, EEG | modeled below: **Resting-state EEG, eyes open, of patients with Parkinson's disease (dataset label rest)** | The paper calls the recordings 2 min long (Introduction) and analyses all of it; it does not mention a longer recording. |

## Resting-state EEG, eyes open, of patients with Parkinson's disease (dataset label rest)

The patient rests with eyes open while EEG is recorded; nothing is presented and nothing is asked. Two minutes of each recording were analysed.

**In the study:** Resting-state EEG of 94 outpatients with Parkinson's disease at the University of Iowa, 2017 to 2021, used to classify 3-year mortality; one recording per patient.

**In the dataset:** [on007020](https://nemar.org/dataexplorer/detail?dataset_id=on007020) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-open rest (eye state from the dataset README); the two-minute recording is shorter than the 3 to 10 minutes of the base form, and the participants are patients with Parkinson's disease.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | 2.3. EEG data collection and preprocessing: "Resting-state EEG signals were recorded using a 64-channel actiCAP system, (Brain Products GmbH, Gilching, Germany), sampled at 500 Hz."<br>README.md, EEG Acquisition Details (line 13): "Recording type: Resting-state EEG (eyes open)" (source: dataset readme)<br>README.md, EEG Acquisition Details (line 18): "Recording condition: “task-rest” (no task)" (source: dataset readme)<br>The paper and the dataset call the recording resting state, and the README says eyes open with no task; nothing is presented and nothing is answered, so keeping the resting state is the whole job, which is Hold a state. The patients were outpatients recorded for a research protocol, so this is instructed rest and not Be observed. No fixation mark is mentioned, so it is not Fixate. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during a rest recording; neither the paper nor the README mentions a reward. |
| Phases | none | none | inferred | Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)."<br>Each patient gives one unbroken rest recording with no parts within it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)."<br>2.2. Study design: "Truncation analysis was used to evaluate the robustness of the classifier under three levels of data length shortening (90 %, 66 %, or 50 %) at the end of the two minute data segments."<br>Each patient gives one continuous recording, of which a two-minute segment was analysed; there are no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | stated | 2.1. Participants: "We recruited 94 PD patients from the University of Iowa Movement Disorders Clinic between 2017 and 2021."<br>3.1. Patient characteristics: "On average, the deceased group was older (median [range]: 72 [64–82] vs. 68 [57–82] years, p = 0.004)"<br>Table 1: "Clinical and demographic comparisons between Living (n = 72) and Deceased (n = 22) PD patients in this study."<br>All participants have Parkinson's disease, so patients applies. Ages range from 57 to 82 (medians 68 and 72), so adults and older adults were tested. |

### Settings and material

**Material:** None: the patient rests with eyes open.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min (the recordings, as the paper describes them; all of it analysed) | stated | Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)."<br>1. Introduction: "using resting-state EEG recordings (2 min, 64 channels; 59 retained for analysis after artifact rejection)"<br>2.2. Study design: "Truncation analysis was used to evaluate the robustness of the classifier under three levels of data length shortening (90 %, 66 %, or 50 %) at the end of the two minute data segments."<br>2.5. LOOCV classification: "EEG data were truncated from the recording end to 90 %, 66 %, and 50 % of their original duration."<br>The Introduction calls the recordings 2 min long, and the truncation is made from the recording end as a share of the original duration, so the 2 minutes are the whole recording as the paper describes it; the paper never says a longer recording was cut down. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | With a 64-channel EEG cap in place and on their usual Parkinson medication, the patient rests with eyes open, with no task, while the EEG is recorded; two minutes of the recording are analysed. | stated | 2.3. EEG data collection and preprocessing: "Resting-state EEG signals were recorded using a 64-channel actiCAP system, (Brain Products GmbH, Gilching, Germany), sampled at 500 Hz."<br>2.1. Participants: "All EEG recordings of PD patients were performed in the medication “ON” state to enhance clinical applicability."<br>Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)."<br>README.md, EEG Acquisition Details (line 13): "Recording type: Resting-state EEG (eyes open)" (source: dataset readme)<br>README.md, EEG Acquisition Details (line 18): "Recording condition: “task-rest” (no task)" (source: dataset readme) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Mortality status as the paper labels it ('3-year mortality'): deceased (22) or living (72) at chart review in 2023 to 2024 | stated | Abstract, Methods: "2-minutes resting-state EEG from 94 PD patients was used for binary classification of 3-year mortality status (22 deceased)."<br>Table 1: "Clinical and demographic comparisons between Living (n = 72) and Deceased (n = 22) PD patients in this study."<br>Table 1, row Time to death (months), deceased group: "45 [9–79]"<br>2.1. Participants: "chart review from 2023 to 2024, and data analyses were completed in 2025."<br>participants.tsv (94 rows: 22 deceased, 72 living) (source: dataset participants)<br>A property of the patient, determined afterwards from the chart, not a manipulation of the task. The paper calls the label 3-year mortality (Abstract; 2.4; 2.5), but Table 1 gives the deceased group's time from EEG to death as median 45 months, range 9 to 79, so not every deceased patient died within 3 years; the dataset's participants.tsv holds only living or deceased. |
| Length of the analysed segment: 100, 90, 66 or 50 percent of the two minutes (truncated from the end) | stated | 2.2. Study design: "Truncation analysis was used to evaluate the robustness of the classifier under three levels of data length shortening (90 %, 66 %, or 50 %) at the end of the two minute data segments."<br>An analysis choice applied to the recorded data, not something the patient experienced. |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 64 channels (59 analysed), 500 Hz, Pz reference | stated | 2.3. EEG data collection and preprocessing: "Resting-state EEG signals were recorded using a 64-channel actiCAP system, (Brain Products GmbH, Gilching, Germany), sampled at 500 Hz."<br>2.3. EEG data collection and preprocessing: "The Pz electrode was used as a reference and excluded from analysis."<br>1. Introduction: "using resting-state EEG recordings (2 min, 64 channels; 59 retained for analysis after artifact rejection)" |
| LEAPD index from linear predictive coding of each channel, used to classify 3-year mortality (accuracy, sensitivity, specificity, AUC) and correlated with the days from EEG to death | stated | 2.4. LEAPD and Feature Extraction to determine the LEAPD index: "Filtered EEG data from each of the 94 PD patients were encoded into LPC vectors using linear predictive coding."<br>2.8. Performance metrics: "Classification performance was evaluated using accuracy, sensitivity, specificity, and the area under the receiver operating characteristic curve (AUC)."<br>2.2. Study design: "We then correlated the resulting LEAPD indices with the number of days between EEG acquisition and death." |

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

**Participants:** n = 94. 94 patients with Parkinson's disease from the University of Iowa Movement Disorders Clinic, recorded 2017 to 2021 in the medication ON state; 72 living and 22 deceased at chart review (median age 68 and 72, range 57 to 82).

**Recorded:** EEG (64-channel actiCAP, Brain Products, 500 Hz, Pz reference; TP9, TP10, FT9 and FT10 removed as noisy, 59 channels analysed)

### Notes

The paper (2.3) says only that resting-state EEG was recorded; it does not say whether the eyes were open or closed, the posture, the instruction given, where the participant looked, or where the EEG was recorded. The eye state (open) is taken from the dataset README (README.md line 13), which also calls the recording task-rest with no task (line 18). The paper calls the recordings 2 min long (Introduction) and truncates them from the recording end (2.5); it does not mention a longer recording, so the 2 minutes are taken as the whole recording. The patients were outpatients of the University of Iowa Movement Disorders Clinic, recorded in the medication ON state. The paper's Figure 1 (page 3) is the analysis workflow, not a task schematic, and prints no timing of the recording. The paper has no questionnaire or behavioural task in the dataset; the clinical measures of Table 1 (age, sex, disease duration, Hoehn-Yahr, UPDRS III, LEDD, MoCA, time to death) are reported by the paper but are not in the dataset, whose participants.tsv holds only survival_status. Inside the paper, Table 1 gives LEDD medians of 750 (living) and 950 (deceased) mg/day while 3.1 gives 935.7 and 798.8; this is a discrepancy within the paper, not with the dataset. The paper calls the label 3-year mortality (Abstract; 2.4; 2.5), but Table 1 gives the deceased group's time from EEG to death as median 45 months, range 9 to 79, so not every deceased patient died within 3 years; the dataset's participants.tsv holds only living or deceased. Link between paper and dataset (link likely): the paper (2.9) promises the data on OpenNeuro without a number. What agrees: dataset_description.json names four of the paper's seven authors (Jamshidi, Espinoza, Dasgupta, Narayanan) and the title EEG Mortality Dataset in Parkinson's Disease; participants.tsv has 94 rows, all with sub-PD identifiers, 22 deceased and 72 living, the same counts as the paper (Table 1); the sampling rate (500 Hz, README.md line 16) and the site (University of Iowa, README.md line 34) agree; the recording is resting-state EEG in both; CHANGES dates version 1.0.0 to 2025-12-02, three days after the article went online on 29 November 2025, which fits the paper's promise (2.9) to release the data post-publication; README.md lines 22 to 27 give one session (ses-01) and one task-rest recording per subject, as the paper has one recording per patient. Differences between the dataset files and the paper: (1) README.md line 3 says the dataset holds recordings of people with Parkinson's disease and age-matched healthy control subjects; the paper has 94 PD patients and no controls, and participants.tsv has 94 rows, every one a sub-PD identifier labelled living or deceased, so no control appears in the files. (2) README.md line 13 says eyes open; the paper does not give the eye state (not a contradiction, but the answer rests on the README). (3) README.md line 3 says standard clinical EEG systems at Neurology Clinic and line 14 a Clinical BrainVision EEG system; the paper (2.3) names a 64-channel actiCAP system by Brain Products, a research system (BrainVision is the Brain Products brand, so these may be the same equipment). (4) README.md line 17 gives the montage as the standard 10-20 system; the paper has 64 channels, Pz as reference. (5) README.md line 5 says the dataset was used to tell subjects later deceased from those who remained living; the paper classifies 3-year mortality status. These agree in substance. The mirror holds no subject folders, so the channel count and recording length in the files could not be checked.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG, eyes open, of patients with Parkinson's disease (dataset label rest): 2 answers are still `assumed`
- Resting-state EEG, eyes open, of patients with Parkinson's disease (dataset label rest): 0 differences from the base form of hedtsk_rest
