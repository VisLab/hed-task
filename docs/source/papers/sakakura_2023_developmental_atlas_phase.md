# Sakakura et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Sakakura, K., Kuroda, N., Sonoda, M., Mitsuhashi, T., Firestone, E., Luat, A. F., Marupudi, N. I., Sood, S., &amp; Asano, E. (2023). Developmental atlas of phase-amplitude coupling between physiologic high-frequency oscillations and slow waves. Nature Communications, 14, 6435.

**Paper:** DOI [10.1038/s41467-023-42091-y](https://doi.org/10.1038/s41467-023-42091-y); [full text read](https://doi.org/10.1038/s41467-023-42091-y)

**Datasets:** NEMAR [on004551](https://nemar.org/dataexplorer/detail?dataset_id=on004551); OpenNeuro [ds004551](https://openneuro.org/datasets/ds004551)

**Model file:** `data/paper_models/sakakura_2023_developmental_atlas_phase.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper (Nature Communications 2023); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary information of the paper (patient ages, eligibility flow, further tables and movies); not available here.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of dataset on004551 (OpenNeuro ds004551): number of individuals, sleep state, coordinate system.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of dataset on004551: age, sex and handedness of 114 participants; checked against the paper.

## Session structure

**extraoperative video-iEEG monitoring stay.** After electrode implantation each patient is monitored with video and iEEG at the bedside for 2 to 7 days; one 20-minute slow-wave sleep epoch from this recording is analysed. Some patients took the PPVT at some time before surgery.

**Order of the parts:** fixed. Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz, for 2–7 days" Methods, Identification of slow-wave sleep: "and analyzed the earliest available, artifact-free, 20 min slow-wave sleep iEEG epochs that were at least 2 ho apart from ictal events" Results, Relationship between MI and neuropsychological score: "A total of 50 patients underwent Peabody Picture Vocabulary Test (PPVT)36 prior to the surgery" The analysed sleep epoch is the only modeled part, so its order is fixed. When the PPVT was given relative to monitoring is not stated beyond being before surgery.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | slow-wave sleep during clinical monitoring | modeled below: **Slow-wave sleep during extraoperative iEEG monitoring (no dataset task label)** | Earliest artifact-free 20-minute slow-wave sleep epoch at least 2 h from any seizure; peak onset time around 1 am. |
| 2 | Peabody Picture Vocabulary Test (50 patients), before surgery | not modeled here | Clinical neuropsychological test; not in the dataset and not modeled. |

## Slow-wave sleep during extraoperative iEEG monitoring (no dataset task label)

A child or adult with drug-resistant epilepsy, with electrodes implanted on the surface of the brain, sleeps in a hospital bed while the brain signal is recorded around the clock for clinical reasons. Nothing is shown and nothing is asked; afterwards the researchers pick the earliest 20 minutes of deep (slow-wave) sleep at least two hours away from any seizure.

**In the study:** The only recording of the study: a 20-minute stretch of slow-wave sleep taken from the clinical, continuous video-iEEG monitoring of each patient before epilepsy surgery, analysed retrospectively.

**In the dataset:** [on004551](https://nemar.org/dataexplorer/detail?dataset_id=on004551) (no task label)

### Relation to the catalog

**New task.** No catalog task has the game type Be observed, so no task is named and no differences are computed. The nearest catalog task is hedtsk_rest (Hold a state), which is wakeful and instructed; here the patient sleeps with no instruction and only slow-wave sleep is analysed. Proposed new task: sleep recording.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz"<br>Methods, Patients: "iEEG contained an artifact-free 20 min slow-wave sleep epoch at least two hours apart from clinical seizure events"<br>Discussion: "Conversely, our study did not provide any of the participating patients with a pre-sleep visual task or a post-sleep behavioral test."<br>The recording is clinical bedside monitoring in which the patient sleeps; the study gave no task before or after sleep, delivered no stimulus and gave no instruction to keep a state, and the slow-wave sleep epoch was picked from the record afterwards by visual inspection. That is Be observed. It is not Hold a state, which needs an instruction to keep a state, and not Experience passively, since nothing is presented. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz"<br>Methods, Identification of slow-wave sleep: "and analyzed the earliest available, artifact-free, 20 min slow-wave sleep iEEG epochs that were at least 2 ho apart from ictal events"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The iEEG is recorded without break for days and the analysed 20 minutes are one continuous epoch with no trials; the 30-second epochs are units of the sleep check, not trials. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Discussion: "Conversely, our study did not provide any of the participating patients with a pre-sleep visual task or a post-sleep behavioral test."<br>Nothing is won or lost and nothing is asked of the sleeping patient; there is nothing to try for, which is nothing_asked. |
| Phases | none | inferred | The analysed epoch is one continuous stretch of sleep; no phase of the vocabulary applies. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz"<br>Methods, Extraoperative video-iEEG: "Intracranial EEG recording aimed to determine the boundaries of the presumed epileptogenic zone and functionally important cortices."<br>The recording is made at the bedside in the hospital, during the presurgical evaluation of patients under care, which is the definition of clinical_setting. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n3">sleep stage n3</a> | stated | Methods, Patients: "iEEG contained an artifact-free 20 min slow-wave sleep epoch at least two hours apart from clinical seizure events"<br>Methods, Identification of slow-wave sleep: "We ensured that slow-wave sleep iEEG signals at nonepileptic sites displayed low-frequency ( &lt; 2 Hz) activity for at least 20% of the time during each 30 s epoch."<br>Only slow-wave sleep is analysed, which is stage N3 by the definition of that value; the paper's check (activity below 2 Hz for at least 20% of each 30-second epoch) is the usual criterion for N3. The paper does not name a scoring standard and the recording is not otherwise staged. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-infants">infants</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | inferred | Methods, Statistical analysis to confirm physiological enhancement of MI and HFO in the occipital lobe: "in a cohort of 14 children aged between 1.0 and 3.9 years and 100 individuals aged 4 years or older"<br>Discussion: "the generation of developmental atlases based on iEEG signals from 114 patients, including infants and toddlers"<br>Results, Developmental atlas of cortical MI: "remained qualitatively similar when excluding three patients over 21 years old from the analyses"<br>Methods, Focal resection and postoperative seizure outcome: "all 114 patients achieved ILAE Class-1 outcome at the last followup"<br>participants.tsv (114 rows; ages 1 to 41.5): "sub-040	41.5	f	n/a" (source: dataset participants)<br>The patients were aged 1.0 to 41.5 years: the paper says the sample includes infants and toddlers, 14 children were under 4 years and three patients were over 21. participants.tsv gives seven patients under 2 years, most between 2 and 17, ages 18.4 to 30.8 among the young adults, and 41.5, which falls in adults. All had drug-resistant focal epilepsy and underwent resective surgery, so patients applies. |

### Settings and material

**Material:** None presented: the patient sleeps in a hospital bed while subdural iEEG, deltoid EMG, EOG and video are recorded.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 | min (the analysed slow-wave sleep epoch per patient) | stated | Methods, Patients: "iEEG contained an artifact-free 20 min slow-wave sleep epoch at least two hours apart from clinical seizure events"<br>Methods, Modulation index (MI): "to automatically compute MI during a 20 min slow-wave sleep epoch"<br>The study chose a fixed 20-minute epoch of slow-wave sleep per patient; MI and HFO rates are computed over it. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 2-7 | days of continuous bedside iEEG monitoring | stated | Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz, for 2–7 days"<br>Methods, Extraoperative video-iEEG: "The spatial extent and duration of iEEG sampling were solely determined by clinical needs"<br>The length of the whole clinical recording from which the epoch was taken; it was set by clinical needs, not by the study. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A neurosurgeon implants platinum subdural disk electrodes on the hemisphere suspected to hold the epileptogenic zone; surface EMG electrodes are put on the deltoid muscles and EOG electrodes near the eyes to track body movements. | stated | Methods, Extraoperative video-iEEG: "A licensed neurosurgeon surgically implanted platinum subdural disk electrodes (3 mm diameter and 10 mm center-to-center distance) on the hemisphere suspected to contain the epileptogenic zone"<br>Methods, Extraoperative video-iEEG: "followed by the placement of surface electromyographic electrodes on the deltoid muscles and electrooculographic electrodes (2.5 cm below and 2.5 cm lateral to the outer canthi) to assess body movements during iEEG recording" |
| 2 | The patient stays in hospital while video and iEEG are recorded continuously at the bedside, at 1000 Hz, for 2 to 7 days, for clinical purposes. Nothing is presented and nothing is asked during sleep. | stated | Methods, Extraoperative video-iEEG: "Following implantation, iEEG data was continuously recorded at the bedside with a sampling rate of 1000 Hz, for 2–7 days"<br>Methods, Extraoperative video-iEEG: "Intracranial EEG recording aimed to determine the boundaries of the presumed epileptogenic zone and functionally important cortices."<br>Discussion: "Conversely, our study did not provide any of the participating patients with a pre-sleep visual task or a post-sleep behavioral test." |
| 3 | Afterwards the researchers pick by eye the earliest artifact-free 20 minutes of slow-wave sleep at least two hours away from any seizure, checking that sites outside the epileptic zone show activity below 2 Hz for at least 20% of each 30-second epoch. Most picked epochs start around 1 am. | stated | Methods, Identification of slow-wave sleep: "and analyzed the earliest available, artifact-free, 20 min slow-wave sleep iEEG epochs that were at least 2 ho apart from ictal events"<br>Methods, Identification of slow-wave sleep: "We ensured that slow-wave sleep iEEG signals at nonepileptic sites displayed low-frequency ( &lt; 2 Hz) activity for at least 20% of the time during each 30 s epoch."<br>Results, Slow-wave sleep: "with the peak onset time observed at 1:00 am" |

| Measurement | Basis | Evidence |
|---|---|---|
| Modulation index: coupling between the amplitude of high-frequency oscillations (80 Hz and above, also 150 Hz and above) and the phase of slow waves (0.5-1 Hz, 3-4 Hz, and 1-Hz bands up to 8 Hz), at each electrode site | stated | Methods, Modulation index (MI): "to automatically compute MI during a 20 min slow-wave sleep epoch" |
| Rate of high-frequency oscillations per minute at each electrode site, by four detectors (short time energy, short line length, Hilbert, MNI) | stated | Methods, High-frequency oscillation (HFO): "During the same 20 min slow-wave sleep iEEG epochs described above, we used the RIPPLELAB software"<br>Methods, High-frequency oscillation (HFO): "using four different detection algorithms" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | authors | Methods, Modulation index (MI): "a surrogate marker of the delta-nested HFO that have been hypothesized to underly consolidation of long-term memory related to given sensory representations"<br>The authors take the coupling of high-frequency oscillations to slow waves in sleep as a marker of activity thought to underlie memory consolidation, and frame their hypothesis on visual memory. They gave no memory task and found no link with the PPVT score, and caution against a causal reading, so the link is a hypothesis of the authors only. |

### Participants and recording

**Participants:** n = 114. 114 patients with drug-resistant focal epilepsy, ages 1.0-41.5 years (mean 11.4), 47.4% female, studied at Children's Hospital of Michigan or Harper University Hospital between January 2007 and November 2020; all became seizure-free (ILAE class 1) after focal resection. Sampled hemisphere left 45.6%, right 43.0%, both 11.4%; MRI-visible lesion in 66.7%; on average 2.0 antiseizure medications (range 1-5).

**Recorded:** iEEG (subdural platinum disk electrodes, 3 mm diameter, 10 mm spacing; 1000 Hz), EMG (deltoid muscles), EOG, video

### Game model limits

Be observed has no rule questions, so the model does not say what sets this recording apart: that it is a fixed 20-minute stretch of slow-wave sleep chosen afterwards from days of clinical monitoring, at least two hours from any seizure, in patients with electrodes on the brain. These are only in the procedure and the settings.

### Notes

The paper has no task figure: its figures show electrode coverage and results, so none was looked at for timings. The paper does not say what the patients were told about sleep, whether sleep was in a darkened room, whether medication was tapered during monitoring, or whether the dataset holds only the 20-minute epochs or more of the recording; the mirror holds only the top-level files (README.md, dataset_description.json, participants.tsv, participants.json), so the length of the shared recordings was not checked. The supplement (Supplementary Table 1 on patient ages, Supplementary Fig. 3 on eligibility) was not available. Not in the dataset and not modeled: the Peabody Picture Vocabulary Test, given before surgery to 50 patients, which the paper relates to the modulation index; MRI and CT; the surgery and follow-up. The paper does not mention payment; these were clinical recordings. Paper and dataset agree on the number of patients (114), the age range (1.0-41.5), the mean age (11.4; computed from participants.tsv) and the share of women (54 of 114, 47.4%). Dataset files that differ from the paper: (1) dataset_description.json line 2 and .nemar/metadata.json lines 4-5 call the participants children ('iEEG on children during slow wave sleep'; '114 children'), while the paper's sample runs to 41.5 years with three patients over 21, as participants.tsv also shows (for example line 41, sub-040, 41.5 years). (2) README.md line 3 and .nemar/metadata.json line 5 cite the manuscript as in preparation; the paper was published in 2023, so this is the dataset's version date, not a contradiction. (3) participants.json lines 12 and 22 describe sex and handedness as reported by the participant, which cannot hold for the infants; the handedness column of participants.tsv is n/a for all 114, and the paper does not report handedness.

