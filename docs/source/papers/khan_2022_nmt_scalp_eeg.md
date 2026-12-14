# Khan et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Khan, H. A., Ul Ain, R., Kamboh, A. M., Butt, H. T., Shafait, S., Alamgir, W., Stricker, D., &amp; Shafait, F. (2022). The NMT scalp EEG dataset: An open-source annotated dataset of healthy and pathological EEG recordings for predictive modeling. Frontiers in Neuroscience, 15, 755817.

**Paper:** DOI [10.3389/fnins.2021.755817](https://doi.org/10.3389/fnins.2021.755817); [full text read](https://doi.org/10.3389/fnins.2021.755817)

**Datasets:** NEMAR [nm000181](https://nemar.org/dataexplorer/detail?dataset_id=nm000181)

**Model file:** `data/paper_models/khan_2022_nmt_scalp_eeg.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published article (Frontiers in Neuroscience); full text extracted from the PDF, and Figure 2 looked at in the PDF.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of NEMAR dataset nm000181: a short overview, source and license.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json of NEMAR dataset nm000181: name, author and source record.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of NEMAR dataset nm000181: 2417 participants, age and sex all n/a.

**Tasks modeled:** Routine clinical EEG, awake, Routine clinical EEG, asleep (children aged 2 years or less)

## Session structure

**routine EEG visit, patient over 2 years old.** One visit to the hospital EEG room between 11:00 and 17:00: consent, then one awake recording of about 15 minutes.

**Order of the parts:** fixed. Section 2.1, Data Collection Protocol: "Before recording sessions, patients were given a consent form containing a summary of the project and asking whether they would consent to contributing their EEG data for the project repository." Section 2.1, Data Collection Protocol: "Recording sessions were conducted between 11:00 and 17:00 h." Section 2.2, Data Statistics: "The average duration of each record is 15 min." Consent is given before the recording; there is one recording, so there is nothing else to order.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | consent form, read and signed | not modeled here | Before the recording; not modeled. |
| 2 | routine EEG recording, awake | modeled below: **Routine clinical EEG, awake** | About 15 minutes on average. |

**routine EEG visit, child aged 2 years or less.** One visit between 11:00 and 17:00: a guardian gives consent, then the child is recorded asleep.

**Order of the parts:** fixed. Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep." Section 2.1, Data Collection Protocol: "Recording sessions were conducted between 11:00 and 17:00 h." Ethics Statement: "Written informed consent to participate in this study was provided by the participants’ legal guardian/next of kin." Consent comes before the recording; there is one recording. That a guardian signs rests on the Ethics Statement.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | consent form, signed by a guardian | not modeled here | Not modeled. |
| 2 | routine EEG recording, asleep | modeled below: **Routine clinical EEG, asleep (children aged 2 years or less)** | Duration not given separately. |

## Routine clinical EEG, awake

A patient sent for a routine EEG has 19 scalp electrodes and two ear electrodes put on and is recorded for about 15 minutes by a technician in the hospital's EEG room. The paper does not say what the patient was asked to do; a routine recording of an awake patient is taken to be a rest recording.

**In the study:** The only recording of the study: one routine diagnostic scalp EEG per patient at the EEG recording room of a military hospital, later labelled normal or abnormal by neurologists.

**In the dataset:** [nm000181](https://nemar.org/dataexplorer/detail?dataset_id=nm000181) (no task label)

### Relation to the catalog

**Unclear; compared with [Rest Task](../tasks/hedtsk_rest.md).** If the routine recording is plain rest, it is the Rest Task (hedtsk_rest) in its base form, about 15 minutes long and longer than the usual 3 to 10. The paper does not say what patients did; a clinical routine EEG often adds eyes opening and closing, hyperventilation and flashing light, which would make it a Rest Task with activation procedures, a form the catalog does not have.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | assumed | Section 1, Introduction: "Electroencephalogram (EEG) is a noninvasive method used to record the brain’s spontaneous electrical activity over a period of time."<br>Section 2.1, Data Collection Protocol: "All adult patients were advised to get a full night’s sleep before the recording session."<br>Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>Section 2.1, Data Collection Protocol: "with 5 years of experience of managing the hospital’s EEG recording room."<br>The paper describes the recording only as a routine EEG session of spontaneous brain activity run by a technician in the hospital's EEG room; it gives no instruction, no stimulus and no response. Adults were asked to sleep well the night before and only children of 2 years or less were recorded asleep, which implies the others were recorded awake. An awake patient recorded with nothing to do is taken to be at instructed rest, which is Hold a state; that the patient was told to rest, keep still or close the eyes is assumed. If the recordings included the usual activation procedures of a clinical EEG (eyes opening and closing, hyperventilation, flashing light), the paper does not mention them. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during a routine EEG and the paper mentions no reward; the patient is taken to do what the technician asks. |
| Phases | none | none | assumed | The paper describes one continuous recording; no phases such as eyes-closed and eyes-open periods or activation procedures are mentioned. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Section 2.2, Data Statistics: "The average duration of each record is 15 min."<br>Section 1, Introduction: "Electroencephalogram (EEG) is a noninvasive method used to record the brain’s spontaneous electrical activity over a period of time."<br>There are no trials: each recording is one continuous stretch of about 15 minutes of spontaneous activity. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-patients">patients</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | young adults (not compared) | stated | Section 1, Introduction: "2,417 recordings from unique patients (1,608 male, 808 female, 1 gender unknown) spanning around 625 h."<br>Section 2.2, Data Statistics: "The age ranges from under 1 year old up to 90 years old;"<br>Section 5, Discussion: "The NMT dataset contains data from a relatively younger population (average age = 24.64 years)"<br>Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>All participants are hospital patients sent for EEG; about 83 percent of their recordings were labelled normal, so the group is defined by being referred for a diagnostic EEG rather than by one diagnosis. Ages run up to 90 years; the patients of this entry are those over 2 years old, so children to older adults. The paper does not give the reasons for referral. |

### Settings and material

**Material:** None: nothing is presented; the patient is recorded with 19 scalp electrodes and two ear references.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 15 on average per recording; most recordings 5 to 25, a few up to about 40 (Figure 2); about 625 hours in all | minutes (one recording per patient; not given separately for the sleep recordings of young children) | stated | Section 2.2, Data Statistics: "The average duration of each record is 15 min."<br>Figure 2 (the durations are printed in the figure; the extracted text holds only its caption): "The number of recordings in the NMT dataset for each range of duration in minutes."<br>Section 1, Introduction: "2,417 recordings from unique patients (1,608 male, 808 female, 1 gender unknown) spanning around 625 h." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before coming in, the patient is told to avoid sedatives and sleep medication, to keep taking any anti-epileptic drugs as prescribed, and, if an adult, to get a full night's sleep. | stated | Section 2.1, Data Collection Protocol: "All patients were instructed to avoid taking any sedatives or sleep medication before coming in for a recording session."<br>Section 2.1, Data Collection Protocol: "Patients on anti-epileptic drugs were instructed to continue consuming them according to their prescription."<br>Section 2.1, Data Collection Protocol: "All adult patients were advised to get a full night’s sleep before the recording session." |
| 2 | The patient is given a consent form in English and Urdu and signs it to give the recording to the repository. | stated | Section 2.1, Data Collection Protocol: "Before recording sessions, patients were given a consent form containing a summary of the project and asking whether they would consent to contributing their EEG data for the project repository."<br>Section 2.1, Data Collection Protocol: "Patients who consented to contributing their data provided written approval by signing the consent forms."<br>Ethics Statement: "Written informed consent to participate in this study was provided by the participants’ legal guardian/next of kin."<br>The Ethics Statement says consent was given by the legal guardian or next of kin; the protocol says patients signed. For minors a guardian presumably signed. |
| 3 | Between 11:00 and 17:00 a technician puts on 19 scalp electrodes in the 10-20 layout and two ear electrodes as reference, and records the EEG for about 15 minutes. | stated | Section 2.1, Data Collection Protocol: "Recording sessions were conducted between 11:00 and 17:00 h."<br>Section 2.1, Data Collection Protocol: "with 5 years of experience of managing the hospital’s EEG recording room."<br>Section 2.2, Data Statistics: "There are 19 channels on the scalp, channels A1 and A2 are reference channels on auricle of the ear."<br>Section 2.2, Data Statistics: "The average duration of each record is 15 min." |
| 4 | During the recording the patient rests quietly; what the patient was asked to do (eyes open or closed, hyperventilation, flashing light) is not stated. | assumed | Section 1, Introduction: "Electroencephalogram (EEG) is a noninvasive method used to record the brain’s spontaneous electrical activity over a period of time."<br>The paper is silent on instructions during the recording; rest is assumed because the recording is described as one of spontaneous activity in an awake patient. |
| 5 | Afterwards hospital staff trained in EEG label the recording normal or abnormal, and two neurologists accept or change the label; recordings they disagree on are left out. | stated | Section 2.1, Data Collection Protocol: "Each EEG record was marked as either normal or abnormal by the neurological staff of hospital trained in EEG interpretation."<br>Section 2.1, Data Collection Protocol: "Both neurologists had to agree on a label before it was included in the dataset." |

| Measurement | Basis | Evidence |
|---|---|---|
| Label of the whole recording, normal or abnormal (pathological), agreed by two neurologists | stated | Section 2.1, Data Collection Protocol: "Each EEG record was marked as either normal or abnormal by the neurological staff of hospital trained in EEG interpretation."<br>Section 2.1, Data Collection Protocol: "Both neurologists had to agree on a label before it was included in the dataset."<br>Section 1, Introduction: "There are 2002 normal EEG recordings and 415 abnormal EEG recordings in NMT dataset version 1.0." |
| Accuracy, F1-score and AUC of deep learning classifiers (ChronoNet, Shallow and Deep CNN, a CNN-LSTM hybrid) at telling normal from abnormal recordings, on a fixed test set of 185 recordings | stated | Section 4, Experiments and Results: "Out of the total 2,417 recordings, a set of 185 recordings (90 abnormal and 95 normal) have been set aside as an independent"<br>Section 3.5, Performance Evaluation Metrics: "We employed three distinct metrics to evaluate the performance of different algorithms in our experiments." |

### Participants and recording

**Participants:** 2,417 recordings from unique patients (1,608 male, 808 female, 1 gender unknown) at the Pak-Emirates Military Hospital, Rawalpindi, aged under 1 to 90 years (average 24.64); 2002 recordings labelled normal and 415 abnormal. This entry holds the patients over 2 years old; the paper does not say how many that is.

**Recorded:** Scalp EEG, 19 channels in the 10-20 system with linked-ear reference (A1, A2), 200 Hz, KT88-2400 system (Contec Medical Systems)

### Game model limits

Hold a state has no rule questions, so the model does not say what state the patient held (eyes open or closed, still, awake); the paper does not say either, and the game type itself is assumed from what a routine EEG of an awake patient usually is. Any activation procedures of the clinical routine, such as hyperventilation or flashing light, would be a second job and a stimulus that the model does not have.

### Notes

The paper says nothing about what patients were asked to do during the recording: no eye state, no hyperventilation, no flashing light, no instruction to rest. It says only that recordings ran between 11:00 and 17:00, that adults were advised to sleep well beforehand, that sedatives were to be avoided, and that children aged 2 years or less were recorded asleep. The reasons for referral, the diagnoses, the share of inpatients and outpatients, and how many patients were over 2 years old are not given. The README of the dataset says nothing about the recording procedure. The dataset files differ from the paper: README.md line 3 and dataset_description.json line 2 expand NMT as 'Neurodiagnostic Montage Template', the paper as NUST-MH-TUKL EEG; README.md line 10 says variable sampling rates, the paper says the sampling rate of all channels is 200 Hz; dataset_description.json line 7 gives the author as Hussain A. Khan, the paper's first author is Hassan Aqeel Khan; participants.tsv (rows 2-2418) gives age and sex as n/a for all 2417 participants, while the paper reports age and gender per record (1,608 male, 808 female, 1 unknown) in its Labels.csv. The link between paper and dataset is likely, not certain: the first author's surname, the dataset name NMT, the count of 2,417 recordings and the 19 channels plus 2 ear references agree; dataset_description.json line 9 cites Khan, H.A. (2022), matching the first author's initials and the year; README.md line 8 describes clinical normal and abnormal recordings; participants.tsv holds one participant per recording, as the paper's unique patients; the paper points to a NUST download page, while NEMAR mirrors a Zenodo record (10.5281/zenodo.10909103) that the paper does not name. The dataset holds no task label and no events files, so the recordings of young children asleep cannot be told apart from the others in the dataset files; the paper's normal/abnormal labels and train/eval split are not in the NEMAR participants file.

## Routine clinical EEG, asleep (children aged 2 years or less)

A child aged 2 years or less is recorded with scalp EEG while asleep, for a routine diagnostic recording run by a technician. Nothing is asked of the child and nothing is presented.

**In the study:** The same routine diagnostic EEG, recorded during sleep for the youngest patients.

**In the dataset:** [nm000181](https://nemar.org/dataexplorer/detail?dataset_id=nm000181) (no task label)

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named. The nearest catalog task is hedtsk_rest (Hold a state), which asks an awake participant to rest; here a young child is recorded asleep with no instruction. Proposed new task: daytime sleep EEG recording.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | stated | Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>Section 1, Introduction: "Electroencephalogram (EEG) is a noninvasive method used to record the brain’s spontaneous electrical activity over a period of time."<br>The paper says the recordings of children aged 2 years or less were made while they were asleep. A sleeping child is given nothing to do and nothing is presented; the recording is labelled afterwards by neurologists. That is Be observed. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>The child is asleep, so nothing is asked of the child and there is nothing to try for. |
| Phases | none | inferred | Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>One continuous recording during sleep, with no phases. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Section 2.2, Data Statistics: "The average duration of each record is 15 min."<br>There are no trials: the recording is one continuous stretch of sleep. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a> | stated | Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>The child is asleep throughout, as far as the paper says. Sleep stages were not scored or reported, so no stage is given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-patients">patients</a>, <a href="../tasks/vocabulary.html#facet-population-infants">infants</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a> | stated | Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>Section 2.2, Data Statistics: "The age ranges from under 1 year old up to 90 years old;"<br>Section 1, Introduction: "2,417 recordings from unique patients (1,608 male, 808 female, 1 gender unknown) spanning around 625 h."<br>Patients sent for EEG, aged from under 1 year to 2 years: infants, and children at the age of 2. How many there were is not given. |

### Settings and material

**Material:** None: nothing is presented; the sleeping child is recorded with 19 scalp electrodes and two ear references.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 15 on average per recording; most recordings 5 to 25, a few up to about 40 (Figure 2); about 625 hours in all | minutes (one recording per patient; not given separately for the sleep recordings of young children) | inferred | Section 2.2, Data Statistics: "The average duration of each record is 15 min."<br>Figure 2 (the durations are printed in the figure; the extracted text holds only its caption): "The number of recordings in the NMT dataset for each range of duration in minutes."<br>Section 1, Introduction: "2,417 recordings from unique patients (1,608 male, 808 female, 1 gender unknown) spanning around 625 h."<br>The paper gives the length only over all records (Section 2.2 and Figure 2); the sleep recordings of children aged 2 years or less are taken to fall within it. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The child is brought in without sedatives or sleep medication; anti-epileptic drugs are continued as prescribed; a parent or guardian signs the consent form. | stated | Section 2.1, Data Collection Protocol: "All patients were instructed to avoid taking any sedatives or sleep medication before coming in for a recording session."<br>Section 2.1, Data Collection Protocol: "Patients on anti-epileptic drugs were instructed to continue consuming them according to their prescription."<br>Ethics Statement: "Written informed consent to participate in this study was provided by the participants’ legal guardian/next of kin." |
| 2 | Between 11:00 and 17:00, while the child is asleep, a technician records the EEG from 19 scalp electrodes and two ear references. | stated | Section 2.1, Data Collection Protocol: "Recording sessions were conducted between 11:00 and 17:00 h."<br>Section 2.1, Data Collection Protocol: "For children aged 2 years or less, recording sessions were conducted while they were asleep."<br>Section 2.1, Data Collection Protocol: "with 5 years of experience of managing the hospital’s EEG recording room."<br>Section 2.2, Data Statistics: "There are 19 channels on the scalp, channels A1 and A2 are reference channels on auricle of the ear." |
| 3 | Afterwards the recording is labelled normal or abnormal by hospital staff and confirmed by two neurologists. | stated | Section 2.1, Data Collection Protocol: "Each EEG record was marked as either normal or abnormal by the neurological staff of hospital trained in EEG interpretation."<br>Section 2.1, Data Collection Protocol: "Both neurologists had to agree on a label before it was included in the dataset." |

| Measurement | Basis | Evidence |
|---|---|---|
| Label of the whole recording, normal or abnormal (pathological), agreed by two neurologists | stated | Section 2.1, Data Collection Protocol: "Each EEG record was marked as either normal or abnormal by the neurological staff of hospital trained in EEG interpretation."<br>Section 2.1, Data Collection Protocol: "Both neurologists had to agree on a label before it was included in the dataset." |
| Accuracy, F1-score and AUC of deep learning classifiers (ChronoNet, Shallow and Deep CNN, a CNN-LSTM hybrid) at telling normal from abnormal recordings, on a fixed test set of 185 recordings | stated | Section 4, Experiments and Results: "Out of the total 2,417 recordings, a set of 185 recordings (90 abnormal and 95 normal) have been set aside as an independent"<br>Section 3.5, Performance Evaluation Metrics: "We employed three distinct metrics to evaluate the performance of different algorithms in our experiments."<br>The classifiers were trained and tested on all records; the paper does not set the sleep recordings apart. |

### Participants and recording

**Participants:** The patients aged 2 years or less among the 2,417; the paper does not give their number (Figure 3 shows the age distribution only in bands).

**Recorded:** Scalp EEG, 19 channels in the 10-20 system with linked-ear reference (A1, A2), 200 Hz, KT88-2400 system (Contec Medical Systems)

### Game model limits

Be observed has no rule questions, so the model does not say how sleep was brought about or what kind of sleep was recorded. The paper rules out sedatives and sleep medication (Section 2.1), so sleep was natural; it does not say whether the child was sleep-deprived beforehand, how long the child slept, or which sleep stages the recording holds.

### Notes

The paper says in one sentence that children aged 2 years or less were recorded asleep; it does not say how many such children there were, whether the child woke during the recording, or how long these recordings were. The paper rules out sedatives and sleep medication (Section 2.1), so sleep was natural; it does not say whether the child was sleep-deprived beforehand, how long the child slept, or which sleep stages the recording holds. The Ethics Statement says consent was given by the legal guardian or next of kin, while the protocol of Section 2.1 says patients signed the consent forms. The dataset files differ from the paper: README.md line 3 and dataset_description.json line 2 expand NMT as 'Neurodiagnostic Montage Template', the paper as NUST-MH-TUKL EEG; README.md line 10 says variable sampling rates, the paper says the sampling rate of all channels is 200 Hz; dataset_description.json line 7 gives the author as Hussain A. Khan, the paper's first author is Hassan Aqeel Khan; participants.tsv (rows 2-2418) gives age and sex as n/a for all 2417 participants, while the paper reports age and gender per record (1,608 male, 808 female, 1 unknown) in its Labels.csv. The link between paper and dataset is likely, not certain: the first author's surname, the dataset name NMT, the count of 2,417 recordings and the 19 channels plus 2 ear references agree; dataset_description.json line 9 cites Khan, H.A. (2022), matching the first author's initials and the year; README.md line 8 describes clinical normal and abnormal recordings; participants.tsv holds one participant per recording, as the paper's unique patients; the paper points to a NUST download page, while NEMAR mirrors a Zenodo record (10.5281/zenodo.10909103) that the paper does not name. The dataset holds no task label and no events files, so the recordings of young children asleep cannot be told apart from the others in the dataset files; the paper's normal/abnormal labels and train/eval split are not in the NEMAR participants file.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Routine clinical EEG, awake: 5 answers are still `assumed`
- Routine clinical EEG, awake: 0 differences from the base form of hedtsk_rest
- Routine clinical EEG, asleep (children aged 2 years or less): 2 answers are still `assumed`
