# Chowdhury et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Chowdhury, N. S., Bi, C., Furman, A. J., Chiang, A. K. I., Skippen, P., Si, E., Millard, S. K., Margerison, S. M., Spies, D., Keaser, M. L., Da Silva, J. T., Chen, S., Schabrun, S. M., &amp; Seminowicz, D. A. (2025). Predicting individual pain sensitivity using a novel cortical biomarker signature. JAMA Neurology, 82(3), 237-246.

**Paper:** DOI [10.1001/jamaneurol.2024.4857](https://doi.org/10.1001/jamaneurol.2024.4857); [full text read](https://doi.org/10.1001/jamaneurol.2024.4857)

**Datasets:** NEMAR [on005486](https://nemar.org/dataexplorer/detail?dataset_id=on005486); OpenNeuro [ds005486](https://openneuro.org/datasets/ds005486)

**Model file:** `data/paper_models/chowdhury_2025_predicting_individual_pain.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published article (JAMA Neurology 2025); full text extracted from the PDF, and Figure 1 looked at in the PDF.
- **supplement** (supplement; not read): Supplement 1 (eMethods, eTables 1-2, eFigures 1-13), which the paper says holds all further details of participants and methods; not available.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of NEMAR dataset on005486 (OpenNeuro ds005486): a DOI badge and a provenance note only.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on005486: name PREDICT, the authors, modality EEG only, 371 GB in 1337 files; the mirror holds no task sidecar or events file and no file list, so the dataset carries no task label.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv of NEMAR dataset on005486: 159 rows, sub-001 to sub-159, with age and sex all n/a.

## Session structure

**laboratory visits on days 0, 2 and 5, and pain diaries on days 1 to 30.** Three laboratory visits on days 0, 2 and 5. At each visit pressure pain thresholds, the resting EEG and the TMS motor map of the masseter are measured; at the end of the day 0 and day 2 visits NGF is injected into the right masseter. Baseline questionnaires are taken on day 0. From day 1 to day 30 the participant rates jaw pain in an electronic diary at 10 AM and 7 PM.

**Order of the parts:** mixed. Methods, Experimental Protocol: "Participants attended the laboratory on day 0, 2, and 5." Methods, Experimental Protocol: "Baseline questionnaire data were collected on day 0." Methods, Experimental Protocol: "Pressure pain thresholds (eFigure 4 in Supplement 1), PAF, and CME were measured on day 0, 2, and 5." Methods, Experimental Protocol: "NGF was injected into the right masseter muscle at the end of the day 0 and 2 laboratory sessions." Methods, Experimental Protocol: "Electronic pain diaries were collected from days 1 to 30 at 10 AM and 7 PM each day, where participant rated their pain (0-10) during various activities." Figure 1 (the order of events is printed in the figure; the extracted text holds only its caption): "A, We measured peak alpha frequency (PAF) and corticomotor excitability (CME) at each session." Figure 1A shows, for each visit, PAF (the resting EEG) first, then CME (the TMS map), then the NGF injection on days 0 and 2, and the text puts the injection at the end of the visit. Where the pressure pain thresholds and the day 0 questionnaires fall within the visit is not stated in the paper (the supplement, not read, may say), so the order is mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | baseline questionnaires (including the Pain Catastrophizing Scale), day 0 | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Day 0 only; place within the visit not stated. Not in the dataset; not modeled. |
| 2 | pressure pain thresholds | not modeled here | Days 0, 2 and 5; described only in the supplement; place within the visit not stated. Not in the dataset; not modeled. |
| 3 | 5-minute eyes-closed resting-state EEG | modeled below: **Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain** | Days 0, 2 and 5; before the TMS map in Figure 1A. Day 0 is before any injection; days 2 and 5 are during NGF-induced pain. |
| 4 | TMS motor mapping of the right masseter: single pulses over a 1 cm grid over left M1, MEPs recorded by EMG | not modeled here | Days 0, 2 and 5, after the resting EEG. The dataset holds EEG only (by its metadata); not modeled. |
| 5 | injection of nerve growth factor into the right masseter muscle | not modeled here | End of the day 0 and day 2 visits only; a treatment, not a task. |
| 6 | electronic pain diary: pain (0-10) during activities such as chewing and yawning | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At home, days 1 to 30, at 10 AM and 7 PM. Not in the dataset; not modeled. |

## Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain

The participant rests with eyes closed for 5 minutes while EEG is recorded from 63 electrodes, once before and twice during several days of jaw pain caused by injections into the chewing muscle.

**In the study:** PREDICT trial; recorded at the laboratory visits on day 0 (before the first NGF injection), day 2 (after the first injection, before the second) and day 5 (after both injections).

**In the dataset:** [on005486](https://nemar.org/dataexplorer/detail?dataset_id=on005486) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest with eyes closed for 5 minutes, inside the 3 to 10 minutes of the base form; eye state and block duration are catalog manipulations. Repeating it across days of experimentally induced pain is a feature of the study, not of the task.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods, Experimental Protocol: "PAF was obtained via a 5-minute eyes-closed resting-state electroencephalography recording from 63 electrodes."<br>A 5-minute eyes-closed resting-state recording gives the participant nothing to respond to and nothing to report; keeping the resting state is the whole job, which is Hold a state. The paper does not give the instruction, but a resting-state recording with eyes closed is instructed rest, not Be observed, and with eyes closed there is no fixation mark. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during the rest recording; the paper mentions no reward. Payment for taking part, if any, is not stated and would not be a motivator. |
| Phases | none | none | inferred | Methods, Experimental Protocol: "PAF was obtained via a 5-minute eyes-closed resting-state electroencephalography recording from 63 electrodes."<br>Each recording is one unbroken 5-minute block in one eye state, with no parts within it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Methods, Experimental Protocol: "PAF was obtained via a 5-minute eyes-closed resting-state electroencephalography recording from 63 electrodes."<br>Each recording is one 5-minute block with no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | young adults (not compared) | stated | Abstract, Design, Setting, and Participants: "Participants were healthy adults aged 18 to 44 years with no history of chronic pain or a neurological or psychiatric condition."<br>Results: "The PREDICT trial enrolled 159 healthy participants, with 150 participants remaining after dropouts."<br>Healthy adults aged 18 to 44 years (mean about 25), which spans young adults and the lower end of adults. No group is defined by a diagnosis; the pain is induced in healthy volunteers. |

### Settings and material

**Material:** None: the participant rests with eyes closed.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min (one eyes-closed recording per visit) | stated | Methods, Experimental Protocol: "PAF was obtained via a 5-minute eyes-closed resting-state electroencephalography recording from 63 electrodes." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | On day 0, with the EEG cap of 63 electrodes fitted, the participant rests with eyes closed for 5 minutes while EEG is recorded; the TMS motor map follows, and NGF is injected into the right masseter muscle at the end of the visit. | stated | Methods, Experimental Protocol: "PAF was obtained via a 5-minute eyes-closed resting-state electroencephalography recording from 63 electrodes."<br>Methods, Experimental Protocol: "NGF was injected into the right masseter muscle at the end of the day 0 and 2 laboratory sessions."<br>Figure 1 (the order of events is printed in the figure; the extracted text holds only its caption): "A, We measured peak alpha frequency (PAF) and corticomotor excitability (CME) at each session." |
| 2 | On day 2, now with jaw pain from the first injection, the participant rests with eyes closed for 5 minutes again; the TMS map follows and a second NGF injection is given at the end of the visit. | inferred | Methods, Experimental Protocol: "Pressure pain thresholds (eFigure 4 in Supplement 1), PAF, and CME were measured on day 0, 2, and 5."<br>Methods, Experimental Protocol: "NGF was injected into the right masseter muscle at the end of the day 0 and 2 laboratory sessions."<br>Introduction: "Repeated NGF injections induce progressively developing prolonged pain lasting up to 4 weeks"<br>Figure 1 (the order of events is printed in the figure; the extracted text holds only its caption): "A, We measured peak alpha frequency (PAF) and corticomotor excitability (CME) at each session."<br>That the participant is in pain on day 2 follows from the course of NGF pain the paper describes (developing over days, most prominent in days 1 to 7); the paper does not report pain at the moment of recording. |
| 3 | On day 5, after both injections, the participant rests with eyes closed for 5 minutes a third time, followed by the TMS map; no injection is given. | stated | Methods, Experimental Protocol: "Pressure pain thresholds (eFigure 4 in Supplement 1), PAF, and CME were measured on day 0, 2, and 5."<br>Figure 1 (the order of events is printed in the figure; the extracted text holds only its caption): "A, We measured peak alpha frequency (PAF) and corticomotor excitability (CME) at each session." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Day of recording, and with it the induced pain: day 0 (before any NGF injection), day 2 (after one injection), day 5 (after two injections) | stated | Methods, Experimental Protocol: "Pressure pain thresholds (eFigure 4 in Supplement 1), PAF, and CME were measured on day 0, 2, and 5."<br>Abstract, Exposure: "Participants received an injection of nerve growth factor (NGF) to the right masseter muscle on days 0 and 2 to induce prolonged temporomandibular pain lasting up to 4 weeks." |
| Pain sensitivity group, from the diary ratings of days 1 to 7: high, low (labeled by growth mixture modeling, then predicted from day 0 PAF and the day 0 to day 5 change in CME) | stated | Introduction: "The aim of the PREDICT trial was to determine whether individuals could be accurately classified as having high or low pain sensitivity based on baseline PAF and CME facilitator/depressor classification."<br>A grouping of participants made after the fact, not a condition of the task. |

| Measurement | Basis | Evidence |
|---|---|---|
| Sensorimotor peak alpha frequency (8-12 Hz) from an independent component with a sensorimotor scalp topography, at day 0 as the predictor; also at sensor level and with a 9-11 Hz window as robustness checks | stated | Methods, Experimental Protocol: "Sensorimotor PAF was computed by identifying the component in the signal (transformed by independent component analysis) that had a clear alpha peak (8-12 Hz) on frequency decomposition and a scalp topography suggestive of a sensorimotor source."<br>Results, Results Reproducible Across Methodological Choices: "vs sensor-level data (with a sensorimotor region of interest), using different frequency windows (8-12 Hz vs 9-11 Hz) and using different CME calculation methods (map volume vs map area)." |
| Test-retest reliability of peak alpha frequency across days 0, 2 and 5 | stated | Abstract, Results: "PAF and CME biomarkers showed good to excellent test-retest reliability."<br>Discussion: "We found that participants exhibit stable PAF across days despite the presence of pain" |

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

**Participants:** n = 159. 159 healthy adults aged 18 to 44 enrolled (70 female, 89 male; mean age 25.1, SD 6.1); 150 remained after dropouts (66 female, 84 male; mean 25.1, SD 6.2): the first 100 the training set, the next 50 the test set.

**Recorded:** EEG (63 electrodes; system, reference and sampling rate are in the supplement, not read)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet participant_state | `induced_bodily_condition` | The participant is recorded while under a bodily condition that the experimenter induced before the task and that lasts through it: a prolonged pain from an injection, as here, the effect of a drug or of sleep deprivation, fatigue after exercise. The class is the induced condition, not pain alone; a resting EEG after a night of sleep deprivation would also fall in it. No candidate in data/vocabulary_candidates.json is the same idea. | Abstract, Exposure: "Participants received an injection of nerve growth factor (NGF) to the right masseter muscle on days 0 and 2 to induce prolonged temporomandibular pain lasting up to 4 weeks."<br>Methods, Experimental Protocol: "NGF was injected into the right masseter muscle at the end of the day 0 and 2 laboratory sessions."<br>The facet participant_state covers only consciousness and sleep, and the facets have no other place for a condition of the participant that the design induces; here it is what separates the day 0 recording from those of days 2 and 5. |

### Game model limits

Hold a state has no rule questions, so the model says only that the participant rests with eyes closed for 5 minutes. It cannot say that two of the three recordings are made while the participant is in prolonged jaw pain induced by NGF injections; that is carried by a manipulation and by a proposed value of participant_state.

### Notes

What the dataset holds: the NEMAR mirror of on005486 has no task sidecar, events file or file list, and its README gives only provenance; dataset_description.json and the NEMAR metadata give the name PREDICT, the paper's authors and EEG as the only modality (371 GB, 1336 data files). That the EEG files are the 5-minute eyes-closed resting recordings of days 0, 2 and 5 is a guess from the paper, which names no other EEG recording; the TMS mapping (EMG of the masseter) may or may not be included, and nothing in the mirror says. What the paper reports that is not modeled: TMS motor mapping of the right masseter at each visit (single pulses to left M1 at each site of a 1 cm grid, MEPs recorded by EMG, corticomotor excitability as map volume summed over active sites, change from day 0 to day 5 classed as facilitation or depression); pressure pain thresholds at each visit (described only in the supplement); baseline questionnaires on day 0, including the Pain Catastrophizing Scale; NGF injections into the right masseter at the end of the day 0 and day 2 visits; and electronic pain diaries at 10 AM and 7 PM from day 1 to day 30, rating pain 0-10 during activities, with pain on chewing plus yawning over days 1 to 7 as the primary outcome. Not stated in the paper (the eMethods of Supplement 1, not read, may say): the rest instruction, whether the participant sat or lay, the EEG system, reference, sampling rate and montage, the time of day, and where the pressure pain thresholds fall in the visit. Figure 1A shows the resting EEG before the TMS map and the injection at each visit. Dataset files compared with the paper: none says anything different from the paper. participants.tsv has 159 rows (sub-001 to sub-159), which agrees with the 159 enrolled; its age and sex columns are all n/a (participants.tsv lines 2-160), where the paper gives 70 female and 89 male, mean age 25.1. dataset_description.json lists the same 14 authors in the same order as the paper (line 8 writes Alan KI Chiang for Alan K. I. Chiang) and names version 1.0.0 (line 27) while its source DOI is OpenNeuro version 1.0.1 (line 24); CHANGES line 2 says version 1.0.1 corrected the .vhdr files. The paper's abstract and results give different sex counts because they count the 150 analysed and the 159 enrolled.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain: 2 answers are still `assumed`
- Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain: 1 answers use the nearest value
- Five-minute eyes-closed resting-state EEG on days 0, 2 and 5 of NGF-induced jaw pain: 0 differences from the base form of hedtsk_rest
