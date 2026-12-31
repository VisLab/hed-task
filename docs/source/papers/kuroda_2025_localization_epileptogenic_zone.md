# Kuroda et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Kuroda, N., Uda, H., Inoue, K., Kitazawa, Y., Osawa, S.-I., Nemoto, H., Ishida, M., Ukishiro, K., Luat, A. F., Endo, H., Nakasato, N., &amp; Asano, E. (2025). Localization of the Epileptogenic Zone Using Neural Spatial Volatility in Epilepsy Surgery. Neurology, 105(4), e213906.

**Paper:** DOI [10.1212/WNL.0000000000213906](https://doi.org/10.1212/WNL.0000000000213906); [full text read](https://doi.org/10.1212/WNL.0000000000213906)

**Datasets:** NEMAR [on006107](https://nemar.org/dataexplorer/detail?dataset_id=on006107); OpenNeuro [ds006107](https://openneuro.org/datasets/ds006107)

**Model file:** `data/paper_models/kuroda_2025_localization_epileptogenic_zone.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper (Neurology 2025); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the paper (eMethods 1-4, eFigures 1-5, eTables 1-21); not available here: the file supplied as the supplement is a copy of the article.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json of dataset on006107 (OpenNeuro ds006107): name, authors, ethics approvals.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of dataset on006107: age, sex, clinical variables, outcome, follow-up and cohort of 166 participants; checked against the paper.

## Session structure

**extraoperative video-iEEG monitoring stay.** After electrode placement each patient is monitored with video and iEEG at the bedside for 2 to 7 days as part of the presurgical evaluation; one 5-minute slow-wave sleep segment from this recording is analysed.

**Order of the parts:** fixed. Methods, Extraoperative iEEG Recording: "We recorded video-iEEG signals for 2–7 days" Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures." The analysed sleep segment is the only part of the stay that is modeled, so its order is fixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | slow-wave sleep during clinical monitoring | modeled below: **Slow-wave sleep during extraoperative iEEG monitoring (no dataset task label)** | Earliest artifact-free 5-minute slow-wave sleep segment at least 2 h from any habitual seizure. |

## Slow-wave sleep during extraoperative iEEG monitoring (no dataset task label)

A child or adult with drug-resistant focal epilepsy, with electrodes placed on the surface of the brain, sleeps in a hospital bed while the brain signal is recorded around the clock for clinical reasons. Nothing is shown and nothing is asked; afterwards the researchers take the earliest 5 minutes of deep (slow-wave) sleep free of artifact and at least two hours away from any seizure.

**In the study:** The only recording of the study: a 5-minute stretch of slow-wave sleep taken from the clinical, continuous video-iEEG monitoring of each patient before epilepsy surgery, in a derivation cohort (Detroit) and a validation cohort (Sendai), analysed retrospectively.

**In the dataset:** [on006107](https://nemar.org/dataexplorer/detail?dataset_id=on006107) (no task label)

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named and no differences are computed. The nearest catalog task is hedtsk_rest (Hold a state), which is wakeful and instructed; here the patient sleeps with no instruction and only slow-wave sleep is analysed. Proposed new task: sleep recording.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Methods, Extraoperative iEEG Recording: "As part of our routine presurgical evaluation for patients with drug-resistant epilepsy, we placed platinum subdural electrodes (with a center-to-center distance of 1 cm)"<br>Methods, Extraoperative iEEG Recording: "We recorded video-iEEG signals for 2–7 days"<br>Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Discussion, limitations: "bedside during slow-wave sleep and did not analyze iEEG biomarkers obtained intraoperatively under general anesthesia"<br>The recording is clinical video-iEEG monitoring at the bedside during which the patient sleeps; the study delivered no stimulus and gave no instruction, and the slow-wave sleep segment was picked from the record afterwards. That is Be observed. It is not Hold a state, which needs an instruction to keep a state, and not Experience passively, since nothing is presented. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Extraoperative iEEG Recording: "We recorded video-iEEG signals for 2–7 days"<br>Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The video-iEEG is recorded without break for days and the analysed 5 minutes are one continuous segment with no trials. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Discussion, limitations: "bedside during slow-wave sleep and did not analyze iEEG biomarkers obtained intraoperatively under general anesthesia"<br>The analysed data are from sleep during clinical monitoring; nothing is asked of the sleeping patient and nothing is won or lost, which is nothing_asked. |
| Phases | none | inferred | The analysed segment is one continuous stretch of sleep; no phase of the vocabulary applies. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods, Extraoperative iEEG Recording: "As part of our routine presurgical evaluation for patients with drug-resistant epilepsy, we placed platinum subdural electrodes (with a center-to-center distance of 1 cm)"<br>Discussion, limitations: "bedside during slow-wave sleep and did not analyze iEEG biomarkers obtained intraoperatively under general anesthesia"<br>The recording is made at the bedside in hospital as part of the routine presurgical evaluation of patients under care, which is clinical_setting. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n3">sleep stage n3</a> | stated | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Methods, Extraoperative iEEG Recording: "Surface electrooculography and electromyography electrodes were applied to monitor the onset of seizure symptoms and sleep stages."<br>Only a slow-wave sleep segment is analysed, which is stage N3 by the definition of that value. EOG and EMG were recorded to monitor sleep stages; the paper does not give the staging criteria here and refers to earlier work for them. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | inferred | Results, Derivation Cohort: "(72 male patients [51.4%]; mean age, 13.1 years [range 4–44 years]"<br>Results, Validation Cohort: "(12 male patients [46.2%]; mean age 25.7 years [range 12–42 years]"<br>Abstract, Methods: "studying patients with drug-resistant focal epilepsy who underwent curative epilepsy surgery following intracranial EEG (iEEG) recording"<br>participants.tsv line 49 (sub-48, the oldest participant): "sub-48	44	Male" (source: dataset participants)<br>The derivation cohort was aged 4 to 44 years and the validation cohort 12 to 42 years. By participants.tsv, 72 of the 166 are 12 or younger, 55 are 13 to 17, 26 are 18 to 30 and 13 are over 30, so children, adolescents, young adults and adults all took part. All had drug-resistant focal epilepsy and went on to resective surgery, so patients applies. |

### Settings and material

**Material:** None presented: the patient sleeps in a hospital bed while subdural iEEG, surface EOG and EMG, and video are recorded.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min (the analysed slow-wave sleep segment per patient) | stated | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Methods, Computation of Phase-Amplitude Coupling Between HFO and Slow Wave: "between HFOs and slow waves using iEEG with a common average reference during the same period mentioned above."<br>The study chose a fixed 5-minute segment of slow-wave sleep per patient; HFO rate and modulation index are computed over the same segment. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 2-7 | days of continuous video-iEEG monitoring | stated | Methods, Extraoperative iEEG Recording: "We recorded video-iEEG signals for 2–7 days"<br>The length of the whole clinical recording from which the segment was taken. The sentence is in the description of the routine at the Detroit centre; the paper does not give the monitoring length for the Sendai cohort separately. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | As part of the routine presurgical evaluation, platinum subdural electrodes 1 cm apart are placed over the affected hemisphere; surface EOG and EMG electrodes are applied to monitor seizure symptoms and sleep stages. | stated | Methods, Extraoperative iEEG Recording: "As part of our routine presurgical evaluation for patients with drug-resistant epilepsy, we placed platinum subdural electrodes (with a center-to-center distance of 1 cm)"<br>Methods, Extraoperative iEEG Recording: "Surface electrooculography and electromyography electrodes were applied to monitor the onset of seizure symptoms and sleep stages." |
| 2 | The patient stays in hospital while video and iEEG are recorded continuously for 2 to 7 days, sampled at 1000 Hz. Antiseizure medications are stopped and resumed once habitual seizures have been captured. | stated | Methods, Extraoperative iEEG Recording: "We recorded video-iEEG signals for 2–7 days"<br>Methods, Derivation Cohort: "The inclusion criteria encompassed patients who underwent extraoperative iEEG recording using subdural electrodes with a 1,000 Hz sampling rate"<br>Methods, Extraoperative iEEG Recording: "Antiseizure medications were discontinued and resumed after capturing habitual seizure events."<br>Discussion, limitations: "bedside during slow-wave sleep and did not analyze iEEG biomarkers obtained intraoperatively under general anesthesia" |
| 3 | Nothing is presented and nothing is asked of the patient during sleep. | inferred | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Discussion, limitations: "bedside during slow-wave sleep and did not analyze iEEG biomarkers obtained intraoperatively under general anesthesia"<br>The paper does not say this. The recording is clinical monitoring at the bedside, the paper describes no stimulus and no instruction, and the analysed segment is picked from the record afterwards, during slow-wave sleep. |
| 4 | Afterwards the researchers take the earliest available artifact-free 5 minutes of slow-wave sleep at least two hours away from any habitual seizure. | stated | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures." |

| Measurement | Basis | Evidence |
|---|---|---|
| Rate of high-frequency oscillations (80 Hz and above) per minute at each electrode site, detected with the MNI detector in RIPPLELAB on common-average-referenced iEEG | stated | Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "We detected HFO events during the earliest available 5-minute, artifact-free iEEG segment recorded during slow-wave sleep, at least 2 hours apart from habitual seizures."<br>Methods, Computation of the Occurrence Rate of High-Frequency Oscillation: "For this, we used the default settings of the Montreal Neurologic Institute HFO detection algorithm" |
| Modulation index: coupling between the amplitude of high-frequency activity above 150 Hz and the phase of 3-4 Hz slow waves, at each electrode site | stated | Methods, Computation of Phase-Amplitude Coupling Between HFO and Slow Wave: "The MI calculated the strength of coupling between the amplitude of HFOs above 150 Hz and the instantaneous phase of 3–4 Hz slow waves" |
| Spatial volatility of the HFO rate and of the modulation index: the mean absolute difference between a site and its adjacent electrodes (four in the example of Figure 1; the number of adjacent sites differs between sites) | stated | Methods, Computation of Neural Spatial Volatility: "We computed neural spatial volatility at each electrode site by assessing"<br>Figure 1 (the equation is printed in the figure; the extracted text holds only its caption): "The equation used to compute intracranial EEG (iEEG) biomarker volatility at electrode site A5"<br>Results, Ancillary Analysis 2: "the number of adjacent electrode sites included in the spatial volatility calculation had no independent inﬂuence on these values." |
| Rate of interictal spikes and its spatial volatility (ancillary analysis) | stated | Methods, Ancillary Analysis 3: "We additionally evaluated the predictive performance of multivariate logistic regression models that incorporated either spike rate or spike spatial volatility" |

### Participants and recording

**Participants:** n = 166. 166 patients with drug-resistant focal epilepsy who had extraoperative subdural iEEG before curative focal resection and at least 1 year of follow-up. Derivation cohort: 140 patients at Detroit Medical Center (2007-2018), aged 4-44 years (mean 13.1), 72 male; 98 reached ILAE Class 1. Validation cohort: 26 patients at Tohoku University Hospital (2011-2015), aged 12-42 years (mean 25.7), 12 male; 16 reached ILAE Class 1.

**Recorded:** iEEG (platinum subdural electrodes, 1 cm center-to-center; 1000 Hz sampling; band pass 0.016-300 Hz), EOG (surface), EMG (surface), video

### Game model limits

Be observed has no rule questions, so the model does not say what sets this recording apart: a 5-minute stretch of slow-wave sleep chosen afterwards from days of clinical monitoring, at least two hours from any seizure, in patients with electrodes on the brain and medication withdrawn. These are only in the procedure and the settings.

### Notes

The paper has no task figure: Figure 1 shows how spatial volatility is computed and the other figures show results, so no timings were taken from a figure. The file supplied as the supplement is a byte-for-byte copy of the article PDF, so the supplement (eMethods 1-4, eFigures 1-5, eTables 1-21, which hold the computation of spatial volatility, the eligibility flow and the spike methods) was not available. The paper does not say how slow-wave sleep was identified (it refers to earlier work), what the patients were told about sleep, at what time of night the segments fall, whether the Sendai recordings followed the same protocol as the Detroit ones (2-7 days, EOG and EMG, medication withdrawal), or in which segment the spikes of the ancillary analysis were counted. The mirror holds only the top-level files (README.md, dataset_description.json, participants.tsv, participants.json), so the length of the shared recordings was not checked. Not in the dataset and not modeled: MRI and CT, the surgery, and the postoperative follow-up, whose outcome (ILAE class) is in participants.tsv. The paper does not mention payment; these were clinical recordings, analysed retrospectively. Paper and dataset agree on the cohorts (140 Derivation and 26 Validation rows), sex (72 and 12 male), age ranges (4-44 and 12-42; means 13.1 and 25.7 computed from participants.tsv), and the counts of Table 1 that participants.tsv also holds (daily seizures, medications, side, MRI lesion, seizures captured, failed SOZ resection, extratemporal resection, ILAE class); dataset_description.json names Kuroda, Asano and Nakasato as authors and the IRBs of Wayne State and Tohoku Universities, as the paper does, and the paper gives ds006107 as its data. Dataset file that differs from the paper: participants.json line 95 gives the units of followup as 'Derivation or Validation', while the column holds the follow-up period in months (12 to 130), as the paper reports it, and the cohort is in the separate column cohort, whose units at line 103 are empty.

