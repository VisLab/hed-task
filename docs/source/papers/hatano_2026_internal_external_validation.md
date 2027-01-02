# Hatano et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hatano, K., Kuroda, N., Uda, H., Sakakura, K., Cools, M. J., Luat, A. F., Osawa, S.-I., Nemoto, H., Ukishiro, K., Endo, H., Nakasato, N., Takayama, Y., Iijima, K., Iwasaki, M., &amp; Asano, E. (2026). Internal and external validation of comprehensive high-frequency activity biomarkers for epilepsy surgery. Clinical Neurophysiology, 190, 2111981.

**Paper:** DOI [10.1016/j.clinph.2026.2111981](https://doi.org/10.1016/j.clinph.2026.2111981); [full text read](https://doi.org/10.1016/j.clinph.2026.2111981)

**Datasets:** NEMAR [on007118](https://nemar.org/dataexplorer/detail?dataset_id=on007118); OpenNeuro [ds007118](https://openneuro.org/datasets/ds007118); NEMAR [on007119](https://nemar.org/dataexplorer/detail?dataset_id=on007119); OpenNeuro [ds007119](https://openneuro.org/datasets/ds007119); NEMAR [on007120](https://nemar.org/dataexplorer/detail?dataset_id=on007120); OpenNeuro [ds007120](https://openneuro.org/datasets/ds007120)

**Model file:** `data/paper_models/hatano_2026_internal_external_validation.json` (template version 0.10)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper (Clinical Neurophysiology 2026); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary data of the paper (Tables S1-S7, Figs. S1-S12: hyperparameters and further analyses); not available here.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of datasets on007118, on007119 and on007120 (identical text): non-REM sleep iEEG, authors and funding.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of datasets on007118, on007119 and on007120 (identical files): age, sex, clinical variables, outcome and cohort of 233 participants; checked against Table 1 of the paper.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json and .nemar/metadata.json of datasets on007118, on007119 and on007120: names of the three parts, recording sites, funding.

## Session structure

**extraoperative video-iEEG monitoring stay.** After electrode implantation each patient is monitored with iEEG and video in hospital to capture seizures and define the seizure onset zone; one interictal non-REM sleep segment from this recording is analysed. Resective surgery and at least one year of follow-up come after.

**Order of the parts:** fixed. Methods 2.3, iEEG: "Extraoperative iEEG was recorded at a sampling rate of 1,000 Hz with a 0.016–300 Hz band-pass filter, along with simultaneous video recording, using a Neurofax Digital EEG system (Nihon Kohden, Tokyo, Japan)." Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in" Methods 2.1, Participants: "interictal iEEG during nonREM sleep, recorded ≥ two hours apart from seizure events." The analysed sleep segment is the only modeled part, so its order is fixed. The length of monitoring and the night on which the segment fell are not stated beyond being the earliest suitable segment.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | non-REM sleep during clinical monitoring | modeled below: **Non-REM sleep during extraoperative iEEG monitoring (no dataset task label)** | Earliest least artifactual non-REM sleep segment at least 2 h from any seizure: 20 min at Detroit Medical Center, 5 min at Tohoku University and NCNP. |

## Non-REM sleep during extraoperative iEEG monitoring (no dataset task label)

A child or adult with drug-resistant focal epilepsy, with electrodes implanted on or in the brain, sleeps during in-hospital monitoring while brain signals and video are recorded for clinical reasons. Nothing is shown and nothing is asked; afterwards the researchers take the earliest clean stretch of non-REM sleep (20 minutes at the Detroit center, 5 minutes at the two Japanese centers) at least two hours away from any seizure.

**In the study:** The only recording of the study: an interictal stretch of non-REM sleep taken from the clinical extraoperative video-iEEG monitoring of each patient before resective epilepsy surgery, at three centers, analysed retrospectively for high-frequency activity.

**In the dataset:** [on007118](https://nemar.org/dataexplorer/detail?dataset_id=on007118) (no task label), [on007120](https://nemar.org/dataexplorer/detail?dataset_id=on007120) (no task label), [on007119](https://nemar.org/dataexplorer/detail?dataset_id=on007119) (no task label)

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named and no differences are computed. The nearest catalog task is hedtsk_rest (Hold state), which is wakeful and instructed; here the patient sleeps with no instruction and only non-REM sleep is analysed. Proposed new task: sleep recording.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Methods 2.1, Participants: "interictal iEEG during nonREM sleep, recorded ≥ two hours apart from seizure events."<br>Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in"<br>Methods 2.3, iEEG: "Extraoperative iEEG was recorded at a sampling rate of 1,000 Hz with a 0.016–300 Hz band-pass filter, along with simultaneous video recording, using a Neurofax Digital EEG system (Nihon Kohden, Tokyo, Japan)."<br>The recording is clinical extraoperative video-iEEG monitoring in which the patient sleeps; the paper describes no task, stimulus or instruction, and the non-REM sleep segment is picked from the record afterwards by the investigators. That is Be observed. It is not Hold state, which needs an instruction to keep a state, and not Experience passively, since nothing is presented. |
| Responses | no response is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in"<br>The patient is asleep and nothing is asked of them, so there is nothing to try for; the paper mentions no task or instruction. |
| Phases | none | inferred | The analysed segment is one continuous stretch of sleep; no phase of the vocabulary applies. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods 2.1, Participants: "curative resective surgery for drugresistant focal epilepsy following iEEG monitoring"<br>Methods 2.3, iEEG: "Extraoperative iEEG was recorded at a sampling rate of 1,000 Hz with a 0.016–300 Hz band-pass filter, along with simultaneous video recording, using a Neurofax Digital EEG system (Nihon Kohden, Tokyo, Japan)."<br>The recording is the extraoperative iEEG monitoring of patients in presurgical evaluation, with video, in hospital, which is the definition of clinical_setting. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n2">sleep stage n2</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n3">sleep stage n3</a> | stated | Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in"<br>Methods 2.1, Participants: "interictal iEEG during nonREM sleep, recorded ≥ two hours apart from seizure events."<br>Only non-REM sleep is analysed, which the paper says includes stage 2 and slow-wave sleep, that is stages N2 and N3. The paper does not say how sleep was staged or whether a segment could hold stage N1. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-infants">infants</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Table 1, Participant profile (derivation cohort, n = 142, age in years): "10.5 ± 7.3 (range: 0–45)"<br>Table 1, Participant profile (Detroit temporal external cohort, n = 35, age in years): "10.0 ± 5.1 (range: 0–20)"<br>Table 1, Participant profile (Tohoku University cohort, n = 26, age in years): "25.7 ± 8.8 (range: 12–42)"<br>Table 1, Participant profile (NCNP cohort, n = 30, age in years): "20.9 ± 11.5 (range: 5–45)"<br>Methods 2.1, Participants: "curative resective surgery for drugresistant focal epilepsy following iEEG monitoring"<br>participants.tsv, column age (233 rows; the same file in all three datasets): "sub-127	0	female	4	presence	presence	yes	yes	right	yes	42.34	1	Derivation_cohort" (source: dataset participants)<br>Table 1 gives ages from 0 to 45 years across the cohorts (0-45 in the derivation cohort, 0-20 in the Detroit temporal cohort, 12-42 at Tohoku, 5-45 at NCNP); participants.tsv lists ages 0 to 3 years for many Detroit patients and adults up to 45. All had drug-resistant focal epilepsy and underwent resective surgery, so patients applies. |

### Settings and material

**Material:** None presented: the patient sleeps during in-hospital monitoring while subdural and/or depth iEEG and video are recorded.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 | min (the analysed non-REM sleep segment per patient, Detroit Medical Center: derivation and temporal external cohorts) | stated | Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min (the analysed non-REM sleep segment per patient, Tohoku University and NCNP cohorts) | stated | Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in"<br>Discussion 4.8, Methodological limitations related to iEEG data sampling: "We analyzed only the first 5–20 min of non-REM sleep." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Platinum subdural electrodes (3 mm diameter) and/or depth electrodes are implanted for clinical presurgical evaluation of drug-resistant focal epilepsy. | stated | Methods 2.3, iEEG: "Platinum subdural electrodes (3 mm diameter) and/or depth"<br>Methods 2.1, Participants: "curative resective surgery for drugresistant focal epilepsy following iEEG monitoring" |
| 2 | The patient stays in hospital while iEEG (1000 Hz, 0.016-300 Hz band-pass) and video are recorded; nothing is presented and nothing is asked during sleep. | inferred | Methods 2.3, iEEG: "Extraoperative iEEG was recorded at a sampling rate of 1,000 Hz with a 0.016–300 Hz band-pass filter, along with simultaneous video recording, using a Neurofax Digital EEG system (Nihon Kohden, Tokyo, Japan)."<br>The recording parameters and the video are stated. The paper describes no task, stimulus or instruction during the monitoring; that nothing was presented or asked is inferred from the clinical setting and from the selection of the sleep segment afterwards. |
| 3 | Afterwards the investigators take the earliest, least artifactual segment of non-REM sleep (which the paper says includes stage 2 and slow-wave sleep) at least two hours away from any seizure: 20 minutes at Detroit Medical Center, 5 minutes at Tohoku University and NCNP. Contacts outside the cortex and channels and epochs with artifacts are left out after visual review. | stated | Methods 2.6, HFA characterization: "We extracted the earliest, least artifactual iEEG segment obtained during non-REM sleep, including stage 2 and slow-wave sleep, from each participant (20 min at Detroit Medical Center and 5 min in"<br>Methods 2.6, HFA characterization: "The analyzed data were recorded at least 2 h away from seizure events."<br>Methods 2.6, HFA characterization: "Electrode contacts located outside the cortex were excluded from the analysis."<br>Methods 2.6, HFA characterization: "iEEG recordings were visually reviewed by board-certified clinical neurophysiologists and/or epileptologists." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the recording. The analyses compare electrode sites (seizure onset zone against non-epileptic sites) and patient groups (cohort, MRI-defined etiology, surgical outcome); none of these is varied by the study. | inferred | Abstract, Methods: "We quantified interictal HFA occurrence rates together with a comprehensive set of morphological features in people with drug-resistant epilepsy in a derivation cohort (N = 142), a temporal external cohort (N = 35), and two geographical external cohorts (N = 26 and N = 30)."<br>Nothing is presented or changed during sleep; the cohorts are defined by center and date of monitoring. |

| Measurement | Basis | Evidence |
|---|---|---|
| Rate of interictal high-frequency activity (at or above 80 Hz) at each electrode site, by four detectors (Short Time Energy, Short Line Length, Hilbert, MNI) | stated | Methods 2.6, HFA characterization: "Four algorithms implemented in RIPPLELAB (https://github.com/ BSP-Uniandes/RIPPLELAB; Navarrete et al., 2016) were employed for detection of HFA at"<br>Abstract, Methods: "We quantified interictal HFA occurrence rates together with a comprehensive set of morphological features in people with drug-resistant epilepsy in a derivation cohort (N = 142), a temporal external cohort (N = 35), and two geographical external cohorts (N = 26 and N = 30)." |
| Morphology of each HFA event: duration, maximum spectral power, frequency at maximum power, normalized spectral entropy | stated | Methods 2.6, HFA characterization: "We quantified the duration (ms), maximum spectral power (µV2), frequency band at maximum spectral power (Hz), and normalized spectral entropy as HFA morphological features." |
| SOZ probability score of each electrode site from an XGBoost model (HFA rate and morphology, location, age), compared with the clinically defined seizure onset zone and the postoperative ILAE outcome | stated | Methods 2.7, Training and internal cross-validation of the SOZ classification model: "The model assigned an SOZ probability score (range: 0 to 1) to each electrode site."<br>Methods 2.3, iEEG: "The SOZ was defined as the sites showing the earliest, sustained rhythmic or repetitive discharges not attributable to state changes and preceding habitual seizure symptoms."<br>Methods 2.5, Resection: "Postoperative seizure outcome was assessed independently at each participating center and categorized according to the International League Against Epilepsy (ILAE) outcome scale as Class 1 or other classes, based on assessments performed at least one year after resection." |

### Participants and recording

**Participants:** n = 233. 233 patients with drug-resistant focal epilepsy who underwent iEEG monitoring and resective surgery, with at least one year of follow-up: a derivation cohort of 142 at Detroit Medical Center (iEEG January 2007 to August 2016; ages 0-45; 79 of them, seizure-free with a habitual seizure captured, trained the SOZ model), a temporal external cohort of 35 at the same center (September 2016 to May 2022; ages 0-20), and geographical external cohorts of 26 at Tohoku University (2011-2015; ages 12-42) and 30 at NCNP Tokyo (2017-2019; ages 5-45).

**Recorded:** iEEG (platinum subdural electrodes, 3 mm diameter, and/or depth electrodes; 1000 Hz, 0.016-300 Hz band-pass; Nihon Kohden Neurofax), video

### Game model limits

Be observed has no rule questions, so the model does not say what sets this recording apart: a short stretch of non-REM sleep (5 or 20 minutes) chosen afterwards from clinical monitoring, at least two hours from any seizure, in patients with electrodes on and in the brain. These are said only in the procedure and the settings.

### Notes

The paper has no task figure: Fig. 1 is a schematic of anatomical labels, electrode categories and the model, so no timings come from a figure. The paper does not say how long monitoring lasted, what the patients were told about sleep, whether medication was tapered, how sleep was staged, at what time of night the segments fell, or whether the datasets hold only the analysed 5- or 20-minute segments; the mirror holds only the top-level files (README.md, dataset_description.json, participants.tsv, participants.json, CHANGES), so the shared recordings and the division of participants among the three parts (part 1 on007118, part 2 on007120, part 3 on007119) were not checked. The supplement (Tables S1-S7, Figs. S1-S12: hyperparameters, feature differences, outcome analyses) was not available; it holds analyses, not what the participants did. Not in the dataset and not modeled: MRI, the clinical determination of the seizure onset zone from captured seizures, the surgery and the follow-up of at least one year. Paper and dataset agree on the four cohorts and their sizes (participants.tsv column cohort: 142 Derivation_cohort, 35 Temporal_external_cohort, 26 Geographical_external_cohort1, which matches Tohoku, 30 Geographical_external_cohort2, which matches NCNP), the age ranges and mean ages of Table 1, and the counts of daily seizures, MRI lesions, left-sided resections, captured seizures, incomplete SOZ resections, extratemporal resections and ILAE Class 1 outcomes. Dataset files that differ from the paper: (1) participants.tsv (lines 2-234, column sex; the same file in on007118, on007119 and on007120) gives 72 females in the derivation cohort, 18 in the temporal external cohort, 12 in Geographical_external_cohort1 and 17 in Geographical_external_cohort2, where Table 1 of the paper gives 70, 17, 14 and 13. The dataset's male counts (70, 17, 14, 13) equal Table 1's female counts exactly, so the sex column of participants.tsv or the label of the Table 1 row appears inverted. (2) dataset_description.json line 28 (all three datasets) lists the Japan Society for the Promotion of Science grants without 202560576 to N.K., which the paper's funding statement and README.md line 11 include; .nemar/metadata.json of on007118 (funding list, lines 69-102) and of on007120 also lack it, while that of on007119 (line 90) has it. (3) README.md line 11 and dataset_description.json line 28 give the grant to M.I. as 22K09296, the paper as JP22K09296. (4) README.md line 3 cites the paper as in press; the paper was published in 2026 after the dataset's version of 2025-12-22 (CHANGES line 1), so this is not a contradiction. (5) participants.json line 32 describes daily seizures as reported by the participant, which cannot hold for the infants of age 0-1 in participants.tsv; the paper does not say who reported them.

