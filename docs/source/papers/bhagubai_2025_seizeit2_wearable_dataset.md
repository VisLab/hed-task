# Bhagubai et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Bhagubai, M., Chatzichristos, C., Swinnen, L., Macea, J., Zhang, J., Lagae, L., Jansen, K., Schulze-Bonhage, A., Sales, F., Mahler, B., Weber, Y., Van Paesschen, W., &amp; De Vos, M. (2025). SeizeIT2: Wearable dataset of patients with focal epilepsy. Scientific Data, 12, 1228.

**Paper:** DOI [10.1038/s41597-025-05580-x](https://doi.org/10.1038/s41597-025-05580-x); [full text read](https://doi.org/10.1038/s41597-025-05580-x)

**Datasets:** NEMAR [on005873](https://nemar.org/dataexplorer/detail?dataset_id=on005873); OpenNeuro [ds005873](https://openneuro.org/datasets/ds005873)

**Model file:** `data/paper_models/bhagubai_2025_seizeit2_wearable_dataset.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published Data Descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Table S1: per-patient clinical characteristics, recording durations and seizure counts. Not available.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on005873 (OpenNeuro ds005873): Overview and Methods.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of dataset on005873: participant_id and sex only.

## Session structure

**monitoring admission.** One stay on the epilepsy monitoring unit of 24 hours or longer, recorded continuously and stored as files of about 4 hours.

**Order of the parts:** fixed. Methods, Study Design and Participants: "Participants were included if they had a history of refractory epilepsy and were admitted to the Epilepsy Monitoring Unit (EMU) for routine 24 hour or long-term vEEG monitoring as a presurgical evaluation procedure." Methods, Dataset Content: "with a total of 2850 recordings with an average duration of 4 hours per recording (most recordings are sequential from 24 hour recording sessions)." There is one part, so there is no order to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | video-EEG monitoring with the wearable device | modeled below: **Video-EEG monitoring with the wearable Sensor Dot (SeizeIT2)** | 24 hours or longer; recordings average 4 hours. |

## Video-EEG monitoring with the wearable Sensor Dot (SeizeIT2)

A patient with focal epilepsy stays on the epilepsy monitoring unit for 24 hours or longer while video, scalp EEG and two small wearable modules (behind-the-ear EEG, chest ECG, arm EMG and movement) record continuously. The patient is given nothing to do and nothing is presented; afterwards clinicians mark the seizures from the video and the scalp EEG.

**In the study:** The only recording of the study: patients admitted to one of five European epilepsy monitoring units for presurgical video-EEG monitoring wore the Sensor Dot device as an extra recording.

**In the dataset:** [on005873](https://nemar.org/dataexplorer/detail?dataset_id=on005873) `szMonitoring`

### Relation to the catalog

**New task.** No catalog task has the game type Be observed. The nearest catalog task, Rest (hedtsk_rest), is Hold a state: an instructed state for minutes, where this is clinical monitoring with no instruction over a day or more.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Methods, Study Design and Participants: "Participants were included if they had a history of refractory epilepsy and were admitted to the Epilepsy Monitoring Unit (EMU) for routine 24 hour or long-term vEEG monitoring as a presurgical evaluation procedure."<br>Methods, Study Design and Participants: "During the study, participants underwent standard vEEG monitoring procedures with the Sensor Dot device used as an additional recording modality."<br>Technical Validation, Data quality: "The annotations were based on video records of the patients during monitoring and the full-scalp EEG data recorded with the EMU equipment."<br>Description of the dataset: "admitted to the Epilepsy Monitoring Unit (EMU) for long-term vEEG monitoring as a presurgical evaluation procedure." (source: dataset readme)<br>The patients undergo the standard monitoring of an epilepsy monitoring unit, a ward recording; the paper describes no instruction to keep a state and no stimulus, and the events of interest, the seizures, take their own course and are labelled afterwards by clinicians from the video and the scalp EEG. That is Be observed, the reading agreed for a ward recording with no instruction, rather than Hold a state, which needs an instructed state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Dataset Content: "with a total of 2850 recordings with an average duration of 4 hours per recording (most recordings are sequential from 24 hour recording sessions)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). There are no trials: the recording runs continuously for hours, cut into files of about 4 hours. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, Study Design and Participants: "During the study, participants underwent standard vEEG monitoring procedures with the Sensor Dot device used as an additional recording modality."<br>Nothing is won, lost or delivered, and the patients are asked to do nothing: they take part in routine clinical monitoring, so there is nothing to try for. Admission for presurgical evaluation is the clinical reason for the stay, not an incentive within the game. |
| Phases | none | inferred | The monitoring is one continuous recording with no phases. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a> (nearest value) | inferred | Methods, Recording Setup: "The module itself contains ACC and GYR sensors, which measure movement data."<br>Technical Validation, Data quality: "The annotations were based on video records of the patients during monitoring and the full-scalp EEG data recorded with the EMU equipment."<br>The patient makes no responses. Two devices record what the patient does: the accelerometers and gyroscopes in the wearable modules, which record body movement (motion_capture), and the video camera of video-EEG, whose film is what the clinicians label the seizures from. No value names a camera that films the participant for later scoring, so the facet is nearest; the proposed value is in not_in_vocabulary. The EEG, ECG and EMG electrodes are the recording, not devices of the task. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods, Study Design and Participants: "Participants were included if they had a history of refractory epilepsy and were admitted to the Epilepsy Monitoring Unit (EMU) for routine 24 hour or long-term vEEG monitoring as a presurgical evaluation procedure."<br>Technical Validation, Seizure detection (discussion): "Additionally, the recording environment in which the data were obtained is the hospital."<br>The patients are recorded on the epilepsy monitoring unit of a hospital, under clinical care. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a> | inferred | Methods, Dataset Content: "with a total of 2850 recordings with an average duration of 4 hours per recording (most recordings are sequential from 24 hour recording sessions)."<br>Data Records: "and vigilance (state of the patient during the seizure) are included as well."<br>Recordings come from 24-hour sessions, so part of each recording is sleep, and each seizure is annotated with the patient's vigilance state. The paper does not say how much was sleep or whether sleep stages were scored, so no stage is given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-patients">patients</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | inferred | Methods, Study Design and Participants: "was carried out to validate the Sensor Dot device in adult and pediatric patients with epilepsy in a controlled environment."<br>Methods, Study Design and Participants: "The University Hospital Leuven was the only center that enrolled pediatric patients."<br>Methods, Study Design and Participants: "The dataset includes only data from patients with focal epilepsy who experienced one or more seizure episodes during the monitoring period."<br>All participants are patients with refractory focal epilepsy. The paper says adult and pediatric patients were included but gives no ages; pediatric is read as children and adolescents and adult as young adults and adults. Older adults are not excluded by anything in the paper but are not stated; the per-patient characteristics are in the supplement, which was not read. |

### Settings and material

**Material:** None: nothing is presented; the patient is filmed and recorded with scalp EEG and two wearable modules while on the ward.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 24 hours or longer per admission; recordings average 4 hours, most sequential parts of 24-hour sessions; about 11,600 hours in all | hours | stated | Methods, Study Design and Participants: "Participants were included if they had a history of refractory epilepsy and were admitted to the Epilepsy Monitoring Unit (EMU) for routine 24 hour or long-term vEEG monitoring as a presurgical evaluation procedure."<br>Methods, Dataset Content: "with a total of 2850 recordings with an average duration of 4 hours per recording (most recordings are sequential from 24 hour recording sessions)."<br>Methods, Dataset Content: "The complete dataset contains around 11 600 hours of wearable data" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A patient with refractory focal epilepsy is admitted to the epilepsy monitoring unit for routine 24-hour or long-term video-EEG monitoring before possible surgery. | stated | Methods, Study Design and Participants: "Participants were included if they had a history of refractory epilepsy and were admitted to the Epilepsy Monitoring Unit (EMU) for routine 24 hour or long-term vEEG monitoring as a presurgical evaluation procedure." |
| 2 | Scalp EEG electrodes are placed by the 10-20 system or the 25-electrode array, and the patient is filmed throughout. | stated | Methods, Recording Setup: "The participants were recorded with the specific center’s vEEG monitoring equipment, where the EEG electrodes were placed according to the 10-20 system or the 25-electrode array of the International Federation of Clinical Neurophysiology."<br>Technical Validation, Data quality: "The annotations were based on video records of the patients during monitoring and the full-scalp EEG data recorded with the EMU equipment." |
| 3 | Two wearable modules are attached: one on the upper back wired to electrodes behind the ears (two behind the ear on the side of suspected seizure onset and one behind the other ear, or two behind each ear when generalized seizures were suspected), and one on the left chest wired to ECG electrodes and to EMG electrodes on the left deltoid; both record movement. | stated | Methods, Recording Setup: "Two recording devices were used: one placed in the patient’s upper back using a patch and connected to electrodes attached behind the ear, on the mastoid bone (EEG SD); another placed on the left side of the chest, with two electrodes extended to the lower left rib cage and the fourth intercostal space in the left parasternal position to measure ECG, and two electrodes extended to the left deltoid muscle to measure EMG data (ECG/EMG SD)."<br>Methods, Recording Setup: "The EEG SD electrode placement depended on the patient’s medical history and is based on the seizure type and onset."<br>Methods, Recording Setup: "When the seizures were suspected to originate from the left hemisphere, two electrodes were placed on the left side and one on the right side, forming one left same-side channel and one cross-head channel."<br>Methods, Recording Setup: "the cross-head channel was non-existent and replaced by an additional lateral channel by using two electrodes on each ear."<br>Methods, Recording Setup: "The module itself contains ACC and GYR sensors, which measure movement data." |
| 4 | The patient goes through the standard monitoring of the unit for 24 hours or more, with nothing to do for the study; staff check the placement and impedance of the modules each day. | inferred | Methods, Study Design and Participants: "During the study, participants underwent standard vEEG monitoring procedures with the Sensor Dot device used as an additional recording modality."<br>Technical Validation, Data quality: "All participants were monitored during the recordings, with daily checks on the wearable"<br>Methods, Recording Setup: "The placement and impedance of each module were checked at the beginning and routinely during the monitoring sessions."<br>The paper names no instruction or activity for the patient beyond standard monitoring; what the standard monitoring of each unit included is not described. |
| 5 | Afterwards, neurologists at each center mark each seizure's start and end, type, side and lobe of onset, and the patient's vigilance from the video and the scalp EEG, and the marks are copied onto the wearable recording. | stated | Methods, Study Design and Participants: "vEEG data were analyzed by the clinicians at each center, and seizure annotations were mapped onto the wearable data using the same start and end times, as well as clinical characteristics such as seizure type, lateralization, localization, and any additional symptoms."<br>Technical Validation, Data quality: "The annotations were based on video records of the patients during monitoring and the full-scalp EEG data recorded with the EMU equipment."<br>Data Records: "and vigilance (state of the patient during the seizure) are included as well." |

| Measurement | Basis | Evidence |
|---|---|---|
| Seizures marked by clinicians: onset and duration, type (focal aware, focal impaired awareness, focal to bilateral tonic-clonic, focal of unclear awareness, subclinical, unknown), side and lobe of onset, and vigilance | stated | Data Records: "type of event (in the ‘eventType’ field) and, in the case of a seizure event, the lateralization (hemisphere in which the seizure onset is observed), localization (cerebral lobe of the seizure onset)"<br>Data Records: "and vigilance (state of the patient during the seizure) are included as well."<br>Methods, Dataset Content: "The majority of the seizures were focal aware (FA) and focal impaired awareness (FIA), with 316 and 391 occurrences, respectively."<br>Methods, Dataset Content: "In total, 883 focal seizures were recorded with the wearable device." |
| Performance of two automated seizure detectors (a support vector machine and ChronoNet) on the wearable EEG: sensitivity, false alarms per hour, AUROC, AUPR and AUSF on the validation patients | stated | Technical Validation, Seizure detection: "The sensitivity and the false alarm rate per hour were used to report the performance of the models."<br>Technical Validation, Seizure detection: "The training set corresponds to the data from patients sub-001 to sub-096 and the validation set from patients sub-097 to sub-125 from the repository." |

### Participants and recording

**Participants:** n = 125. 125 patients with refractory focal epilepsy (51 female, 41%), adult and pediatric (pediatric patients only at UZ Leuven), from five European epilepsy monitoring units; only patients with at least one seizure during monitoring were kept. Ages are not given in the paper.

**Recorded:** Wearable behind-the-ear EEG (2 channels, Sensor Dot), ECG (wearable), EMG, left deltoid (wearable), Accelerometer and gyroscope (both wearable modules), Video-EEG with full scalp EEG by each center's equipment, used for the annotations; not in the dataset

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet task_io_device | `video_camera` | A camera that films the participant so that what they visibly do can be scored afterwards by an observer: the video of video-EEG monitoring, a sleep or intensive-care recording, an infant's looking or a child's play coded from film. Defined by recording visible behaviour for later scoring, as against motion_capture, which measures the positions of the limbs or body. No candidate in data/vocabulary_candidates.json names it. | Technical Validation, Data quality: "The annotations were based on video records of the patients during monitoring and the full-scalp EEG data recorded with the EMU equipment." |

### Game model limits

Be observed has no rule questions, so the model does not say what is left to take its course and labelled (here seizures, as against sleep stages or daily activity), who labels it (clinicians from video and scalp EEG), how long the observation runs, or whether anything is done to bring the events on; these are only in the procedure and the settings. The device facet is nearest because no value names the video camera from whose film the seizures were labelled (proposed value of the facet task_io_device: video_camera).

### Notes

Not stated in the paper: the patients' ages, any instructions given to them, how much of each recording was sleep, and whether the units used seizure provocation such as medication reduction, sleep deprivation, hyperventilation or photic stimulation as part of standard monitoring; if they did, parts of the recording would not be pure Be observed. The supplement (Table S1, per-patient characteristics) was not read. The dataset files differ from the paper: README.md line 27 says patients were admitted for long-term vEEG monitoring, the paper says routine 24 hour or long-term; README.md line 23 gives 2024 as the year the project ran, the paper says data collection ran from January 2020 to June 2022; README.md line 37 gives about 11 640 hours and 886 seizures (317 FA, 393 FIA, 12 focal of unclear awareness, 2 subclinical, 93 unknown onset), the paper about 11 600 hours and 883 seizures (316 FA, 391 FIA, 115 unclear awareness of which 17 subclinical, 6 unknown onset); participants.tsv (rows 2-126) lists 62 female and 63 male, the paper 51 female.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Video-EEG monitoring with the wearable Sensor Dot (SeizeIT2): 1 answers use the nearest value
