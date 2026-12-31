# Ghassemi et al. (2018)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Ghassemi, M. M., Moody, B. E., Lehman, L. H., Song, C., Li, Q., Sun, H., Mark, R. G., Westover, M. B., &amp; Clifford, G. D. (2018). You Snooze, You Win: the PhysioNet/Computing in Cardiology Challenge 2018. Computing in Cardiology, 45, 1-4.

**Paper:** DOI [10.22489/CinC.2018.049](https://doi.org/10.22489/CinC.2018.049); [full text read](https://doi.org/10.22489/CinC.2018.049)

**Datasets:** NEMAR [nm000225](https://nemar.org/dataexplorer/detail?dataset_id=nm000225); PhysioNet [challenge-2018](https://physionet.org/content/challenge-2018/1.0.0/)

**Model file:** `data/paper_models/ghassemi_2018_you_snooze_you.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published Challenge paper (4 pages); full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000225: overview, channels, annotations, participants metadata, sessions, notes.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset nm000225: age, sex, split, recording duration, sleep-stage and event counts per subject.

## Session structure

**overnight polysomnography.** One overnight clinical polysomnographic recording per patient in the sleep laboratory of Massachusetts General Hospital, about 7.7 hours long. Each patient appears in only one recording; the 1,983 recordings were split into a training set (994) and a test set (989) for the Challenge.

**Order of the parts:** fixed. Table 1: "Recording time (h) 7.7 (0.7) 7.7 (0.7) 7.7 (0.7)" 2.1. Data Source: "There were no subjects in common between the training and test sets." There is one part, so there is no order to set. The training and test sets are a division of the patients for the Challenge, not two sessions of one patient.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | overnight sleep recording | modeled below: **Overnight polysomnographic sleep recording** | Recording time 7.7 h (SD 0.7), time in bed 7.5 h (SD 0.7), sleep time 6.2 h (SD 1.2) (Table 1). |

## Overnight polysomnographic sleep recording

A patient spends the night in the hospital sleep laboratory with sensors attached and sleeps; nothing is shown and nothing is asked. Afterwards a scorer labels each 30-second stretch with a sleep stage and marks arousals, classed by cause (apneas and hypopneas among them).

**In the study:** The only recording of the study: clinical overnight sleep studies at the MGH Sleep Lab, analysed retrospectively and released as the data of the PhysioNet/Computing in Cardiology Challenge 2018 on the detection of arousals during sleep.

**In the dataset:** [nm000225](https://nemar.org/dataexplorer/detail?dataset_id=nm000225) `sleep`

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named and no differences are computed. The nearest catalog task is hedtsk_rest (Hold a state): both record spontaneous activity with nothing presented, but the Rest Task asks the participant to stay awake, still and relaxed for a few minutes, while here the patient is given no instruction and sleeps through a whole night. Proposed new task: overnight sleep recording (polysomnography).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Abstract: "various physiological signals (EEG, EOG, EMG, ECG, SaO2) collected during polysomnographic sleep studies to detect sources of arousal (non-apnea) during sleep."<br>2.2. Expert Labeling: "The EEG signals were scored in nonoverlapping 30-second epochs according to the AASM standards as one of five stages"<br>2.1. Data Source: "The Partners Institutional Review Board approved retrospective analysis of the MGH dataset without requiring additional consent."<br>The recordings are clinical sleep studies: the patient sleeps, no stimulus is delivered and no task or instruction to keep a state is described, and what happened (stages, arousals, breathing events) is labelled afterwards by a scorer from the record. That is Be observed. It is not Hold a state, which needs an instruction to keep a state, and not Experience passively, since nothing is presented. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Table 1: "Recording time (h) 7.7 (0.7) 7.7 (0.7) 7.7 (0.7)"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The night is recorded without break and has no trials; the 30-second epochs are units of the later scoring, not trials. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Nothing is won or lost and there is no speed or accuracy instruction. The patient is asked to do nothing and tries for nothing, which is nothing_asked. |
| Phases | none | inferred | The night is one continuous recording; no phase of the vocabulary applies. For split-night CPAP studies the night has a diagnostic part and a treatment part, which is a clinical division, not a phase of a game. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | 2.1. Data Source: "A total of 1,983 PSG recordings were provided by the Massachusetts General Hospital"<br>2.1. Data Source: "Sleep Lab in the Sleep Division"<br>Table 1: "Reason for visit (%)"<br>The recordings were made at the bedside in a hospital sleep laboratory, on patients who came for diagnosis or for CPAP treatment, that is, patients under care. The value names a ward or an operating room as examples; a hospital sleep laboratory is taken as the same kind of place. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n1">sleep stage n1</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n2">sleep stage n2</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n3">sleep stage n3</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-rem">sleep stage rem</a> | stated | 2.2. Expert Labeling: "The EEG signals were scored in nonoverlapping 30-second epochs according to the AASM standards as one of five stages: wake (W), rapid eye movement (REM), non-REM stage 1 (N1), non-REM stage 2 (N2), and non-REM stage 3 (N3)."<br>Table 1: "Sleep time (h)"<br>The recording covers the whole night, through all sleep stages and periods of waking; Table 2 gives the share of time in each stage. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | inferred | Table 1: "Age"<br>Table 1: "55 (14.4) 55 (14.3) 55 (14.4)"<br>Overview: "Demographics: mean age 55 +/- 14 years (range 18-93), 65% male, 35% female" (source: dataset readme)<br>Table 1: "Diagnostic"<br>Table 1: "Split night CPAP"<br>A mean age of 55 years with a standard deviation of 14.4 spans young adults to older adults; the dataset README gives the range 18 to 93, which participants.tsv confirms. The participants were sleep-clinic patients who came for diagnosis of a sleep disorder or for CPAP treatment, a group defined by a clinical referral, so patients applies. |

### Settings and material

**Material:** None presented: the patient sleeps through a night in the sleep laboratory while EEG, EOG, chin EMG, respiration, airflow, oxygen saturation and ECG are recorded; some patients wear CPAP for part or all of the night.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 7.7 (SD 0.7) | h | stated | Table 1: "Recording time (h) 7.7 (0.7) 7.7 (0.7) 7.7 (0.7)"<br>The length of a clinical overnight study, taken as the recording time; it is reported as measured, not set by the study. Time in bed and sleep time are results of the night, not its length, and are given in the note of the session part. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient comes to the hospital sleep laboratory for an overnight study, either to diagnose a sleep disorder or to be treated with CPAP for part (split night) or all of the night. | inferred | Table 1: "Reason for visit (%)"<br>Table 1: "Split night CPAP"<br>Table 1: "All night CPAP"<br>Table 1 gives the reasons for visit only by name; that split night means CPAP for part of the night is the usual clinical meaning of the term. |
| 2 | Technicians attach polysomnography sensors following the AASM standards: six EEG channels, one EOG channel, chin EMG, chest and abdominal respiration belts, airflow, oxygen saturation and one ECG lead. | stated | 2.1. Data Source: "The technicians captured the PSG following the AASM standards. There were thirteen signals including six channels of electroencephalography (EEG) at F3-M2, F4-M1, C3-M2, C4-M1, O1-M2, and O2-M1"<br>2.1. Data Source: "electromyography (EMG) was measured at the chin; two channels of respiration signal from the abdomen and chest; airflow and oxygen saturation (SaO2); and one ECG channel" |
| 3 | The patient goes to bed and sleeps; the recording runs through the night, about 7.7 hours. Nothing is presented and nothing is asked of the patient. | inferred | Table 1: "Recording time (h) 7.7 (0.7) 7.7 (0.7) 7.7 (0.7)"<br>The paper describes clinical sleep studies and mentions no stimulus, task or instruction; that nothing was presented or asked is inferred from that silence and from the clinical purpose. |
| 4 | Afterwards one of seven scorers labels each 30-second epoch as wake, N1, N2, N3 or REM, and marks arousals, each classed by cause: spontaneous, RERA, bruxism, hypoventilation, hypopnea, apnea (central, obstructive, mixed), vocalization, snore, periodic leg movement, Cheyne-Stokes breathing or partial airway obstruction. | stated | 2.2. Expert Labeling: "In total, seven scorers annotated the dataset, but with one scorer per PSG."<br>2.2. Expert Labeling: "Subject waveforms were also annotated for the presence of arousals that interrupted their sleep. The annotated arousals were classified as either: spontaneous arousals, respiratory effort related arousals (RERA), bruxisms, hypoventilations, hypopneas, apneas (central, obstructive and mixed), vocalizations, snores, periodic leg movements, Cheyne-Stokes breathing or partial airway obstructions." |

| Measurement | Basis | Evidence |
|---|---|---|
| Sleep stage of each 30-second epoch (wake, N1, N2, N3, REM) | stated | 2.2. Expert Labeling: "The EEG signals were scored in nonoverlapping 30-second epochs according to the AASM standards as one of five stages" |
| Arousals from sleep, with onset, end and type | stated | 2.2. Expert Labeling: "Subject waveforms were also annotated for the presence of arousals that interrupted their sleep." |
| Apnea and hypopnea arousals (central, obstructive and mixed apneas, hypopneas), counted by the Challenge as non-target arousals | stated | 2.2. Expert Labeling: "hypopneas, apneas (central, obstructive and mixed)"<br>Table 2: "Number of non-target arousals" |

### Participants and recording

**Participants:** n = 1983. 1,983 patients of the MGH Sleep Lab (994 in the training set, 989 in the test set); age 55 (SD 14.4) years; 65% male; BMI 33 (SD 7.6); apnea-hypopnea index 19 (SD 14.4); Epworth Sleepiness Scale 8.6 (SD 5.3). Reason for visit: diagnostic 41.8%, split-night CPAP 38.35%, all-night CPAP 19.85%. Many took medication (for example hypertension drugs 40.9%, sleep aids 28.3%, antidepressants 26.1%, benzodiazepines 16.1%).

**Recorded:** EEG (6 channels: F3-M2, F4-M1, C3-M2, C4-M1, O1-M2, O2-M1), EOG (1 channel, left side), EMG (chin), respiration (abdomen and chest), airflow, oxygen saturation (SaO2), ECG (1 channel)

### Game model limits

Be observed has no rule questions, so the model does not say what sets this recording apart from other Be observed recordings: a rule question would have had to ask how long the observed period is (a whole night here, as against minutes or days), whether the state is natural sleep, illness or a drug, and whether anything is applied to the participant that is not a stimulus to perceive, such as the CPAP worn for part or all of the night by about 58% of the patients. The environment value clinical_setting is defined by a ward or an operating room; a hospital sleep laboratory is taken to belong to it.

### Notes

The paper is a Challenge report and says little about the recording night itself: it does not say what the patients were told, when lights went out, whether audio or video was recorded for these studies, or at what point of the night CPAP started in the split-night studies. Payment is not mentioned; these were clinical visits. The patients completed the Epworth Sleepiness Scale (Table 1), a self-report questionnaire; when it was given is not stated, and as a clinical intake measure it is not modeled as a task. The 30-second epochs are units of scoring, not trials. The arousal labels of the 989 test recordings are withheld. No process of data/process_details.json names sleep or arousal from sleep, so no process is listed. Dataset files that differ from the paper: (1) README.md line 21 says the EEG montage is referenced against the contralateral mastoids (M1/M2), and .nemar/metadata.json line 6 says a referential mastoid montage, while the paper (2.1) says EEG and EOG were referenced to the contralateral ear lobe (its channel names use M1/M2). (2) README.md lines 40-44 and participants.json lines 45-56 list only four arousal types (RERA, spontaneous, snore, PLM), while the paper (2.2, Table 2) also has bruxism (30), Cheyne-Stokes breathing (3), hypoventilation (4), noise (1), partial airway obstruction (11) and vocalizations. (3) participants.json lines 30-44 call n_wake, n_n1, n_n2, n_n3 and n_rem the number of 30-second epochs per stage, but the values cannot be epoch counts: participants.tsv line 2 (sub-tr030005, 7.15 h) has 29+37+26+5+3 = 100 epochs, 50 minutes; and the training means (wake 23.7, N1 43.4, N2 38.8, N3 12.0, REM 6.8) do not match the stage percentages of the paper's Table 2 (wake 28.0, N1 19.6, N2 51.0, N3 14.0, REM 15.5). The event counts of participants.tsv do match Table 2 (RERA 43,822; spontaneous 70; snore 28; PLM 36; hypopnea 56,936; central 22,763; mixed 2,641; obstructive 32,547). (4) README.md line 16 and .nemar/metadata.json line 5 describe the patients as having suspected (mainly obstructive) sleep apnea; the paper gives only the reason for visit (diagnostic, split-night CPAP, all-night CPAP) and does not name the suspected disorder. (5) dataset_description.json line 2 names the dataset Training although it holds the test set too, and lines 19-22 list NIBIB grants and MathWorks, while the paper names NIH grant R01-GM104987 (probably the funding of the BIDS conversion, a guess). Not in the paper but not contradicting it: the age range 18-93 (README.md line 15, consistent with participants.tsv), the hypopnea criterion of at least 30% flow reduction (README.md line 38), and that updated arousal annotations supersede the originals (README.md line 61).

