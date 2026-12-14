# Getzmann et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Getzmann, S., Gajewski, P. D., Schneider, D., &amp; Wascher, E. (2024). Resting-state EEG data before and after cognitive activity across the adult lifespan and a 5-year follow-up. Scientific Data, 11, 988.

**Paper:** DOI [10.1038/s41597-024-03797-w](https://doi.org/10.1038/s41597-024-03797-w); [full text read](https://doi.org/10.1038/s41597-024-03797-w)

**Datasets:** NEMAR [on005385](https://nemar.org/dataexplorer/detail?dataset_id=on005385); OpenNeuro [ds005385](https://openneuro.org/datasets/ds005385)

**Model file:** `data/paper_models/getzmann_2024_resting_state_eeg.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset on005385 (OpenNeuro ds005385): overview, apparatus, task organization and task details.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset on005385: 608 rows with sex, age, handedness and the sessions taken part in.
- **dataset summary** (other; full text, 2026-12-09): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on005385; the mirror holds no task sidecar or events file, and the task labels EyesClosed and EyesOpen come from the NEMAR task table.

## Session structure

**measurement day (session 1 baseline; session 2 follow-up about 5 years later).** One morning in the laboratory, about two hours of cognitive tasks framed by two rest recordings. 608 participants took session 1 (2016-2023); 208 of them took session 2 (2021-2024), whose procedure is the same.

**Order of the parts:** mixed. Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)." Methods, Task and procedure: "The EC condition is always recorded prior to the EO condition." Methods, Task and procedure: "In order to assess potential effects of task performance and fatigue on brain activity, the rs-EEG measurements are repeated after the cognitive test battery is completed." Methods, Task and procedure: "These tasks are carried out one after the other with short breaks, with the entire procedure taking about two hours." Methods, Task and procedure: "In order to promote a state of wakefulness, the testing was conducted during the morning at the same time for all participants." Methods, Task and procedure: "The procedure for this ongoing follow-up measurement is exactly the same as for the first measurement." The rest recordings have a fixed place: eyes closed then eyes open, before and again after the battery. The paper lists the five battery tasks but does not say in which order they were run, so the order of the battery parts is not stated; hence mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | rest with eyes closed, then rest with eyes open (pre), EEG | modeled below: **Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen)** | 3 min each, eyes closed always first; dataset files acq-pre. Fixed place: first. |
| 2 | perceptual control task: respond to luminance changes of one of two symmetrical bars (visual attention), EEG | not modeled here | Part of the about 2-hour battery; not in this dataset and not modeled. Place within the battery not stated. |
| 3 | psychomotor sustained attention task, 10 min, responses to visual stimuli at random intervals (vigilance), EEG | not modeled here; catalog task [Psychomotor Vigilance Task](../tasks/hedtsk_psychomotor_vigilance.md) | Part of the battery; not in this dataset and not modeled. Place within the battery not stated. |
| 4 | Simon task (stimulus-response conflict), EEG | not modeled here; catalog task [Simon Task](../tasks/hedtsk_simon.md) | Part of the battery; not in this dataset and not modeled. Place within the battery not stated. |
| 5 | AX-Continuous Performance Task (updating and statistical learning), EEG | not modeled here; catalog task [AX Continuous Performance Task](../tasks/hedtsk_ax_continuous_performance.md) | Part of the battery; not in this dataset and not modeled. Place within the battery not stated. |
| 6 | multi-speaker listening task: respond to target speech while ignoring competing speech (speech-in-noise perception, auditory selective attention), EEG | not modeled here | Part of the battery; not in this dataset and not modeled. Place within the battery not stated. |
| 7 | rest with eyes closed, then rest with eyes open (post), EEG | modeled below: **Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen)** | 3 min each, eyes closed first; dataset files post. Fixed place: last, about two hours after the first rest recordings. |

## Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen)

The participant sits still and relaxed for 3 minutes with eyes closed and then for 3 minutes with eyes open while EEG is recorded, once before and once after about two hours of cognitive tasks.

**In the study:** Dortmund Vital Study measurement day; recorded before and after an about 2-hour battery of five cognitive tasks, at baseline (session 1) and at the 5-year follow-up (session 2).

**In the dataset:** [on005385](https://nemar.org/dataexplorer/detail?dataset_id=on005385) `EyesClosed`, [on005385](https://nemar.org/dataexplorer/detail?dataset_id=on005385) `EyesOpen`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated rest with eyes closed and with eyes open, 3 minutes each, the low end of the 3 to 10 minutes of the base form; eye state and position relative to task blocks (before and after a battery) are catalog manipulations.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Background &amp; Summary: "rs-EEG is measured during a state of rest, that is, while remaining still and relaxed, and without performing any assigned cognitive tasks."<br>README.md, Task details: "During the resting-state EEG measurement, the subjects should sit quietly and relaxed." (source: dataset readme)<br>The participant is recorded at rest with the eyes closed or open for 3 minutes each, with nothing to answer, and no stimulus described; keeping that state is the whole job, which is Hold a state. The paper describes rest as remaining still and relaxed without an assigned task, and the dataset README says the participants were to sit quietly and relaxed, so this is instructed rest, not Be observed. No fixation mark is mentioned, so it is not Fixate. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during rest; the paper mentions no reward. |
| Phases | none | none | inferred | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Each recording is one unbroken 3-minute block in one eye state, with no parts within it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Each eye state is one 3-minute recording with no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | young adults (not compared) | stated | Methods, Participants: "rs-EEG data from a total of 608 participants (age range 20–70 years, mean 44.1 years, SD 14.5;"<br>Methods, Participants: "The participants reported to be healthy and free of medication that might affect their attention during the experimental sessions."<br>Healthy participants aged 20 to 70 years with a fairly even age distribution, so young adults, adults and older adults were tested. No group is defined by a diagnosis. |

### Settings and material

**Material:** None: the participant sits with eyes closed, then with eyes open.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 per eye state | min | stated | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Abstract: "The EEG was measured for three minutes with eyes open and eyes closed before and after a 2-hour block of cognitive experimental tasks." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | In the morning, after the EEG cap is fitted, the participant sits still and relaxed with eyes closed for 3 minutes. | stated | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Methods, Task and procedure: "The EC condition is always recorded prior to the EO condition."<br>Methods, Task and procedure: "In order to promote a state of wakefulness, the testing was conducted during the morning at the same time for all participants."<br>README.md, Task details: "During the resting-state EEG measurement, the subjects should sit quietly and relaxed." (source: dataset readme)<br>README.md, Initial setup: "In the next step the EEG cap was mounted, and the tasks explained." (source: dataset readme) |
| 2 | The participant then sits still and relaxed with eyes open for 3 minutes. | stated | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Methods, Task and procedure: "The EC condition is always recorded prior to the EO condition." |
| 3 | After about two hours of cognitive tasks, the eyes-closed and then the eyes-open recordings are repeated in the same way. | stated | Methods, Task and procedure: "In order to assess potential effects of task performance and fatigue on brain activity, the rs-EEG measurements are repeated after the cognitive test battery is completed."<br>Methods, Task and procedure: "Thus, the pre-test and post-test EEG measurements are about two hours" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: closed, open (closed always first) | stated | Methods, Task and procedure: "Before the start of the cognitive test battery, the rs-EEG activity is measured for 3 minutes with eyes closed (EC), and 3 minutes with eyes open (EO)."<br>Methods, Task and procedure: "The EC condition is always recorded prior to the EO condition." |
| Time relative to the cognitive test battery: before (pre), after (post), about two hours apart | stated | Methods, Task and procedure: "In order to assess potential effects of task performance and fatigue on brain activity, the rs-EEG measurements are repeated after the cognitive test battery is completed."<br>Methods, Task and procedure: "Thus, the pre-test and post-test EEG measurements are about two hours"<br>Fig. 2 caption: "for each session EEG files of four measurement conditions are provided, containing resting-state EEG with eyes closed (EyesClosed) and eyes open (EyesOpen), before (acq-pre) and after (post) the cognitive test battery." |
| Measurement session: baseline (session 1), follow-up about 5 years later (session 2) | stated | Methods, Participants: "took also part in a follow-up measurement conducted between 2021 and 2024 (session 2), approximately 5 years after the baseline measurement."<br>Methods, Task and procedure: "The procedure for this ongoing follow-up measurement is exactly the same as for the first measurement." |
| Age of the participant: 20 to 70 years | stated | Methods, Participants: "rs-EEG data from a total of 608 participants (age range 20–70 years, mean 44.1 years, SD 14.5;"<br>A property of the participant, not of the task; the dataset is offered for studies of age. |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 64 channels, raw and not preprocessed (no analysis in the paper) | stated | Technical Validation: "The data was checked for completeness and includes the non-preprocessed raw EEG."<br>Methods, Recording setup: "The EEG signal was recorded with a 1000-Hz sampling rate and filtered online by a 250-Hz low-pass filter." |
| Reliability (ICC) of absolute alpha power (8-13 Hz) across the four recordings of session 1, and of microstate measures, reported from earlier studies of these data | stated | Technical Validation: "The ICC ranged between 0.92 and 0.94 in the EC condition and between 0.87 and 0.90 in the EO condition" |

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

**Participants:** n = 608. 608 healthy adults of the Dortmund Vital Study, aged 20-70 (mean 44.1, SD 14.5), 376 female, 566 right-handed, recorded at baseline 2016-2023; 208 of them (130 female) recorded again at follow-up 2021-2024, about 5 years later.

**Recorded:** EEG (64 channels, elastic cap, FCz reference, BrainVision Brainamp DC, 1000 Hz)

### Notes

What the paper says about the cognitive tasks, which are not in this dataset and are not modeled: the Dortmund Vital Study battery has five standardized EEG tasks run one after the other with short breaks, about two hours in all - a perceptual control task (respond to luminance changes of one of two symmetrically presented bars; visual attention), a 10-minute psychomotor sustained attention task (responses to visual stimuli at random interstimulus intervals; vigilance), a Simon task (stimulus-response conflict), the AX-Continuous Performance Task (updating and statistical learning), and a multi-speaker listening task (respond to target speech while ignoring competing speech; speech-in-noise perception and auditory selective attention). The order of the five tasks is not given. Not stated in the paper: the wording of the rest instruction (the paper's background defines rest as remaining still and relaxed; the README says sit quietly and relaxed), whether a fixation mark or a blank screen was in view in the eyes-open recording, how the participant was told to open the eyes, and whether alertness was checked. Testing was in the morning to promote wakefulness. Dataset files compared with the paper: participants.tsv agrees with it (608 rows; 376 F, 232 M; 566 right, 40 left, 2 n/a handedness; ages 20-70, mean 44.07; 208 with session2 yes). The README adds details the paper does not give (README.md line 75: a quiet laboratory room, the participant seated, actiCap system; README.md line 97: sit quietly and relaxed) without contradicting it. README.md line 20 cites OpenNeuro version 1.0.0 of ds005385, the paper version 1.0.2, and dataset_description.json (line 24) names version 1.0.3 as its source. dataset_description.json (line 5) lists the authors in the reverse order of the paper (Wascher first). participants.json describes columns late_ses1 and late_ses2 (late triggers; recordings probably not continuous) that the paper does not mention.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen): 3 answers are still `assumed`
- Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen): 1 answers are `stated` only by a dataset file, not by the paper
- Resting-state EEG with eyes closed and eyes open, before and after the cognitive test battery (dataset labels EyesClosed, EyesOpen): 0 differences from the base form of hedtsk_rest
