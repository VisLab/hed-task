# Amorim et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Amorim, E., Zheng, W.-L., Ghassemi, M. M., Aghaeeaval, M., Kandhare, P., Karukonda, V., Lee, J. W., Herman, S. T., Sivaraju, A., Gaspard, N., Hofmeijer, J., van Putten, M. J. A. M., Sameni, R., Reyna, M. A., Clifford, G. D., &amp; Westover, M. B. (2023). The International Cardiac Arrest Research (I-CARE) Consortium Electroencephalography Database. Critical Care Medicine, 51(12), 1802-1811.

**Paper:** DOI [10.1097/CCM.0000000000006074](https://doi.org/10.1097/CCM.0000000000006074); [full text read](https://doi.org/10.1097/CCM.0000000000006074)

**Datasets:** NEMAR [nm000289](https://nemar.org/dataexplorer/detail?dataset_id=nm000289); PhysioNet [i-care](https://physionet.org/content/i-care/2.1/)

**Model file:** `data/paper_models/amorim_2023_international_cardiac_arrest.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The medRxiv preprint of the paper (doi:10.1101/2023.08.28.23294672, posted 28 August 2023), not the published version; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Table S1 and Figure S1: patient characteristics and QEEG categories by hospital. Not available.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000289: the dataset, clinical variables, what the deposit contains, the BIDS conversion.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset nm000289: hospital, age, sex, arrest details, temperature management, outcome and recording summary per patient.

## Session structure

**ICU monitoring.** One continuous clinical EEG recording per patient in the intensive care unit, starting a median 14 hours after return of spontaneous circulation and lasting hours to days.

**Order of the parts:** fixed. Results: "The median time to EEG initiation from the time of ROSC was 14 (IQR: 15) hours." Methods, EEG data: "It is routine practice to continue EEG for 24-72h, but recordings may be abbreviated or prolonged if patients regain consciousness, have withdrawal of life-sustaining therapies, die, or develop seizures seizures." There is one part, so there is no order to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | continuous ICU EEG monitoring | modeled below: **Continuous ICU EEG monitoring after cardiac arrest** | Mean 53-102 hours by outcome group; gaps where monitoring was interrupted. |

## Continuous ICU EEG monitoring after cardiac arrest

A patient who stays in a coma after being resuscitated from cardiac arrest lies in the intensive care unit with EEG electrodes on, as part of routine care, for hours to days; nothing is shown and nothing is asked. The patients are often sedated and cooled. The EEG is afterwards analysed by an automated program for spikes and background continuity, and the outcome is graded months later.

**In the study:** The only recording of the database: continuous clinical EEG of comatose patients in the intensive care unit after cardiac arrest, gathered from seven hospitals and used as the data of the George B. Moody PhysioNet Challenge 2023.

**In the dataset:** [nm000289](https://nemar.org/dataexplorer/detail?dataset_id=nm000289) (no task label)

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named and no differences are computed. The nearest catalog task, Rest (hedtsk_rest), is Hold a state: an awake participant instructed to rest for minutes, where this is clinical monitoring of comatose patients over hours to days with no instruction. Proposed new task: ICU EEG monitoring of patients in coma.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Abstract: "Individuals aged 16 or older who were comatose after return of spontaneous circulation following a cardiac arrest who had continuous EEG monitoring were included."<br>Abstract: "Interventions: not applicable."<br>Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)."<br>Discussion: "The EEG recordings included in this study were obtained during routine clinical care"<br>The patients are comatose and are recorded during routine intensive care; the paper names no intervention, stimulus, task or instruction. Their state takes its own course and what happened (epileptiform activity, background continuity, outcome) is labelled afterwards from the record. That is Be observed: not Hold a state, which needs an instruction, and not Experience passively, since nothing is presented. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Clinical Data: "The EEG monitoring is typically started within hours of cardiac arrest and continues for several hours to days depending on the patients’ condition"<br>Methods, EEG data: "Patients may need to have brain monitoring interrupted transiently while in the ICU, so gaps in the data can be present."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The EEG runs without trials for hours to days, with gaps only where monitoring was interrupted; the 10-second epochs and hourly summaries are units of the later analysis, not trials. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)."<br>The patients are in a coma and nothing is asked of them, so there is nothing to try for; the vocabulary names a patient monitored on a ward as its example. |
| Phases | none | inferred | The monitoring is one continuous recording, cut into hourly files only for storage; no phase of the vocabulary applies. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)."<br>Abstract: "Seven academic or teaching hospitals from the U.S. and Europe."<br>The patients are recorded at the bedside in an intensive care unit while under care. |
| Facet: Participant state | no value fits | stated | Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)."<br>Methods, Clinical Data: "Sedation and analgesia were used as needed by treating clinicians."<br>The patients are in a coma, and many are sedated, for at least the start of the recording; some regain consciousness during it. An empty value would mean awake, and the only values (asleep and the sleep stages) are for natural sleep, so no value fits. The proposed value is in not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Abstract: "Individuals aged 16 or older who were comatose after return of spontaneous circulation following a cardiac arrest who had continuous EEG monitoring were included."<br>Methods, Local Data Deidentification: "To protect patient privacy, all ages above 89 were aggregated into a single category and encoded as"<br>Table 1: "Age (years, mean, median, std, iqr)"<br>participants.tsv, column age: sub-0761 is 16 and sub-0737 is 17; 30 of 606 patients with an age are 18-30, 353 are 60 or older, the highest value is 90 (source: dataset participants)<br>The paper itself gives only the eligibility rule (16 or older), the encoding of ages above 89 as 90, and the Table 1 means (53 to 66 years); it never says that a patient under 18 or aged 18-30 was included. The adolescents and young adults rest on participants.tsv of the dataset, which has one patient of 16, one of 17 and 30 aged 18-30; the paper does not contradict it. The participants are a group defined by a diagnosis (coma after cardiac arrest), so patients applies. |

### Settings and material

**Material:** None presented: a comatose patient lies in the intensive care unit while 19-channel 10-20 EEG, and in some patients ECG and other channels, are recorded during routine care.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | mean 53-61 (CPC 1, 2 or 5) and 71-102 (CPC 3 or 4); routinely 24-72 | h | stated | Results: "Mean duration of EEG recording was longer for patients with CPC 3 or CPC 4 (71-102 hours) compared to patients with CPC 1, CPC 2, or CPC 5 (53-61 hours)."<br>Methods, EEG data: "It is routine practice to continue EEG for 24-72h, but recordings may be abbreviated or prolonged if patients regain consciousness, have withdrawal of life-sustaining therapies, die, or develop seizures seizures."<br>The length of the monitoring was set by clinical practice and the patient's course, not by the study; it is given as reported. The median start was 14 hours after return of spontaneous circulation. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After cardiac arrest and return of spontaneous circulation, a patient who stays in a coma (Glasgow Coma Scale below 9 or unable to follow commands) is admitted to the intensive care unit. | stated | Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)." |
| 2 | As part of routine care, EEG electrodes are placed by the 10-20 system and the EEG is recorded, typically starting within hours of the arrest (median 14 hours after return of circulation) and continuing for hours to days; it may be interrupted for transport or tests. | stated | Methods, Clinical Data: "The EEG monitoring is typically started within hours of cardiac arrest and continues for several hours to days depending on the patients’ condition"<br>Results: "The median time to EEG initiation from the time of ROSC was 14 (IQR: 15) hours."<br>Methods, EEG data: "Patients may need to have brain monitoring interrupted transiently while in the ICU, so gaps in the data can be present."<br>Discussion: "gaps in data due to patient disconnection for transport for procedures and testing" |
| 3 | Meanwhile the patient receives usual care: in most, body temperature is held at 33 or 36 degrees Celsius by a closed-loop device, and sedatives, analgesics and neuromuscular blockade are given as the clinicians decide. | stated | Methods, Clinical Data: "Patient temperature after cardiac arrest is controlled using a closed-loop feedback device (TTM) in most patients. The temperature level can be set at 33 degrees Celsius, 36 degrees Celsius, or no set temperature."<br>Methods, Clinical Data: "Sedation and analgesia were used as needed by treating clinicians."<br>Methods, Clinical Data: "Neuromuscular blockade during TTM initiation was only systematically used in one institution, with the remaining hospitals using neuromuscular blockade as needed." |
| 4 | Nothing is presented and nothing is asked of the patient. | inferred | Abstract: "Interventions: not applicable."<br>Discussion: "The EEG recordings included in this study were obtained during routine clinical care"<br>That nothing is presented or asked is inferred from the clinical purpose and from the paper's silence about any stimulus or instruction. |
| 5 | The recording routinely runs 24-72 hours; it is cut short or prolonged when the patient regains consciousness, has life-sustaining therapy withdrawn, dies, or develops seizures. | stated | Methods, EEG data: "It is routine practice to continue EEG for 24-72h, but recordings may be abbreviated or prolonged if patients regain consciousness, have withdrawal of life-sustaining therapies, die, or develop seizures seizures." |
| 6 | Afterwards an automated program measures spike frequency, background continuity and artifact in 10-second epochs, summarized hourly, and neurological outcome is graded at 3-6 months on the Cerebral Performance Category scale. | stated | Abstract: "Automated spike frequency, background continuity, and artifact detection on EEG were calculated with 10 second resolution and summarized hourly."<br>Abstract: "Neurological outcome was determined at 3-6 months using the best Cerebral Performance Category (CPC) scale." |

| Measurement | Basis | Evidence |
|---|---|---|
| Spike frequency of epileptiform discharges (category: epileptiform activity at 1 Hz or more), per hour | stated | Abstract: "Automated spike frequency, background continuity, and artifact detection on EEG were calculated with 10 second resolution and summarized hourly." |
| Background continuity index (continuous, discontinuous, burst suppression, suppressed), per hour | stated | Methods, Quantitative EEG analysis: "across four levels of background continuity (continuous [BCI &gt;90%], discontinuous [BCI 50-90%], burst suppression [BCI 10-50%], and suppressed [BCI &lt;10%])" |
| Share of artifactual EEG | stated | Abstract: "Automated spike frequency, background continuity, and artifact detection on EEG were calculated with 10 second resolution and summarized hourly." |
| Neurological outcome: best Cerebral Performance Category (1-5) at 3-6 months | stated | Abstract: "Neurological outcome was determined at 3-6 months using the best Cerebral Performance Category (CPC) scale." |

### Participants and recording

**Participants:** n = 1020. 1,020 comatose patients aged 16 or older after in-hospital or out-of-hospital cardiac arrest, from seven hospitals (four in the U.S., two in the Netherlands analysed as one site, one in Belgium). Outcome: 603 died (59%), 48 (5%) severe disability (CPC 3 or 4), 369 (36%) good recovery (CPC 1-2). Most (77%) had targeted temperature management at 33 degrees Celsius. The NEMAR dataset holds the public release of 607 patients from five hospitals.

**Recorded:** EEG (19 channels, 10-20 system; sampling rate 200-2,040 Hz by the paper), ECG and additional reference channels in some patients

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet participant_state | `impaired_consciousness` | The participant's consciousness is reduced by illness, injury or a drug, not by natural sleep: coma, the unresponsive wakefulness syndrome, deep sedation or general anesthesia. Defined by a pathological or drug-induced loss of responsiveness, as against asleep (natural sleep, from which one wakes) and the awake default. Another case: EEG recorded during general anesthesia with propofol in the operating room. No candidate in data/vocabulary_candidates.json names it. | Methods, Clinical Data: "All comatose patients included were admitted to an ICU and underwent EEG monitoring (coma is defined as Glasgow Coma Scale &lt;9 or inability to follow commands)."<br>Methods, Clinical Data: "Sedation and analgesia were used as needed by treating clinicians." |

### Game model limits

Be observed has no rule questions, so the model does not say what is left to take its course and labelled (here the EEG patterns and the recovery of comatose patients), how long the observation runs (hours to days), or what is done to the patient meanwhile that is not a stimulus (cooling, sedation, neuromuscular blockade); these are only in the procedure. No value of participant_state says coma or sedation, so the facet has none (proposed value of the facet participant_state: impaired_consciousness).

### Notes

The PDF read is the medRxiv preprint (August 2023), not the published Critical Care Medicine paper; the citation is of the published paper, whose title the dataset README gives without (I-CARE), and the published text may differ. The supplement (Table S1, Figure S1) was not available. The paper is a database description: it does not describe the EEG setup at the bedside, the electrode type, whether video was recorded, which patients were sedated when, or whether any clinical stimulation (such as reactivity testing) was done during the recording; none is modeled. The QEEG categories and CPC outcome are computed or graded afterwards and are measurements, not tasks. No process of data/process_details.json names coma or brain injury, so no process is listed. The sampling rate range 200 to 2,040 Hz is as the paper gives it; 2,048 Hz is probably meant (see the dataset differences below). Dataset files that differ from the paper: (1) participants.json lines 39 and 46 say the outcome and CPC are at hospital discharge, while the paper says best CPC at 3-6 months (6 months by phone in the Netherlands; at discharge only for those already at CPC 1-2). (2) README.md line 17 lists sampling rates up to 2048 Hz, the paper says 200 Hz to 2,040 Hz. (3) README.md line 9 defines coma as Glasgow Coma Score &lt;= 8 only; the paper adds or inability to follow commands. (4) README.md line 27 and participants.json lines 59 and 63 count hours after cardiac arrest, while the paper says the EEG was timed from return of spontaneous circulation (and README.md line 9 itself says times are relative to ROSC). (5) participants.json line 51 calls CPC 4 coma/vegetative state, the paper unresponsive wakefulness syndrome. (6) README.md line 9 and .nemar/metadata.json line 5 say comatose adults; the paper includes patients from 16, and participants.tsv has a 16- and a 17-year-old. (7) README.md line 27 names the BIDS task label icu, while the NEMAR task table has no label for nm000289; the empty label is linked here as instructed. .nemar/metadata.json line 5 says five hospitals because the public release holds five of the seven (README.md line 17), which agrees with the paper.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Continuous ICU EEG monitoring after cardiac arrest: 1 answers have no value that fits
