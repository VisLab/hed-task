# Xie et al. (2019)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Xie, W., Jensen, S. K. G., Wade, M., Kumar, S., Westerlund, A., Kakon, S. H., Haque, R., Petri, W. A., &amp; Nelson, C. A. (2019). Growth faltering is associated with altered brain functional connectivity and cognitive outcomes in urban Bangladeshi children exposed to early adversity. BMC Medicine, 17(1), 199.

**Paper:** DOI [10.1186/s12916-019-1431-5](https://doi.org/10.1186/s12916-019-1431-5); [full text read](https://doi.org/10.1186/s12916-019-1431-5)

**Datasets:** NEMAR [on002181](https://nemar.org/dataexplorer/detail?dataset_id=on002181); OpenNeuro [ds002181](https://openneuro.org/datasets/ds002181)

**Model file:** `data/paper_models/xie_2019_growth_faltering_associated.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper (BMC Medicine 2019); full text extracted from the PDF.
- **supplement** (supplement; not read): Additional file 1 of the paper: supplemental methods (EEG artifact processing, FC pipeline) and results. Not available as text; the task itself is described in the main paper.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on002181 (OpenNeuro ds002181): cohorts by participant number and the screensaver viewing.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of dataset on002181: participant_id, age in months, sex.

## Session structure

**EEG visit.** One EEG visit per child, at 6 months for the infant cohort and at 36 months for the toddler cohort. The only task is the 2-minute screensaver recording; at the same visit the mother was interviewed (Family Care Indicators) and the child's head circumference was measured. Length or height was measured at 3, 4.5 and 6 months (infants) or 24, 30 and 36 months (toddlers), the last at the EEG age; the paper does not say whether at the same visit. Cognition was tested later (MSEL at 27 months, WPPSI-III at 48 months); none of these is modeled.

**Order of the parts:** fixed. Methods, EEG data collection and processing: "The EEG data were collected at 6 months (M = 6.09, SD = .13) for the infant cohort and at 36 months for the toddler cohort (M = 36.88, SD = .19)." Methods, Cognitive assessment: "Cognitive outcome of the infant cohort was assessed with the Mullen Scales of Early Learning (MSEL) at 27 months" Methods, Cognitive assessment: "The cognitive outcome of the toddler cohort was assessed with the Wechsler Preschool and Primary Scale of Intelligence (WPPSI-III) at 48 months" Methods, Covariates: "Family caregiving activities were also assessed at the time of the EEG assessment via maternal interviews using the Family Care Indicators (FCI)" Methods, Covariates: "Finally, head circumference was measured in centimeters at the time of the EEG data collection." Methods, Participants: "The final infant sample consisted of 92 (40M/52F) children whose growth data were collected at 3, 4.5, and 6 months. The final toddler sample consisted of 118 (65M/53F) children whose growth data were collected at 24, 30, and 36 months." README: "The children were watching screen savers for 2 minutes." (source: dataset readme) Only one task is recorded, so there is no order of parts to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | screensaver viewing during EEG | modeled below: **Screensaver viewing (dataset label Baseline)** | 2 minutes. |

## Screensaver viewing (dataset label Baseline)

Infants of 6 months and children of 36 months watch a screensaver of abstract shapes with soothing sounds for 2 minutes while EEG is recorded. Nothing is asked of them.

**In the study:** The only EEG recording of the study: infants of the infant cohort at 6 months and children of the toddler cohort at 36 months, one recording each.

**In the dataset:** [on002181](https://nemar.org/dataexplorer/detail?dataset_id=on002181) `Baseline`

### Relation to the catalog

**New task.** The paper calls the recording resting-state (baseline), but a screensaver with sounds is shown, so it is not the catalog Rest Task (Hold a state, nothing presented). No catalog task is free watching of a non-task display with no instruction, no judgment and no report; the Langer 2017 model treats movie watching the same way.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, EEG data collection and processing: "EEG was recorded from a 128-channel HydroCel Geodesic Sensor Net (HGSN) that was connected to a NetAmps 300 amplifier (Electrical Geodesic Inc., Eugene, OR) while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>Background: "resting-state (baseline) EEG data were collected at 6 months"<br>README: "These are the EEG baseline data used in the study on the association between stunting and EEG brain functional connectivity in Bangladeshi children (https://doi.org/10.1101/447722)." (source: dataset readme)<br>A display with sound is presented and the children only watch it; no judgment, choice or response is asked and the measure is the EEG during it. The paper calls the recording resting-state (baseline), but something is presented, so it is Experience passively, not Hold a state (Rest). |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>No instruction is reported. Infants of 6 months cannot be instructed, and the screensaver serves to keep the child looking and still rather than to set a job. The 36-month-olds may have been told to watch, which would be attend, but the paper does not say so; the inference holds for the infant cohort only, and for the toddler cohort the answer is an assumption from the paper's silence. |
| Rule: *Is anything asked afterwards?* | <a href="../tasks/vocabulary.html#rule-experience-passively-report-after-none">none</a> | inferred | No question or rating after the recording is described, and the infants could not give one. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>Nothing is asked of the children and nothing is won or lost; they only watch the screensaver. |
| Phases | none | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>One continuous 2-minute display; no parts are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>The screensaver is seen and its sounds are heard. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>A screensaver is a moving animated display, which video covers, and its content is abstract shapes with no meaning, which abstract_patterns covers (shapes is for simple geometric forms, which the paper does not say they were). The paper does not say what the soothing sounds were, so no sound type is listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>A screensaver runs on a computer display. The device that played the sounds is not stated, so none is listed. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>Methods, EEG data collection and processing: "The filtered data were then segmented into 1-s epochs"<br>One unbroken 2-minute recording; the 1-s epochs are cut in the analysis, not trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-infants">infants</a>, <a href="../tasks/vocabulary.html#facet-population-children">children</a> | stated | Methods, EEG data collection and processing: "The EEG data were collected at 6 months (M = 6.09, SD = .13) for the infant cohort and at 36 months for the toddler cohort (M = 36.88, SD = .19)."<br>Methods, Participants: "The final infant sample consisted of 92 (40M/52F) children whose growth data were collected at 3, 4.5, and 6 months."<br>Methods, Participants: "The final toddler sample consisted of 118 (65M/53F) children whose growth data were collected at 24, 30, and 36 months."<br>README: "Data with an ID &lt;  2000 were collected for a cohort of  36-month-old toddlers, and those with an ID &gt; 2000 were collected for a cohort of 6-month-old infants." (source: dataset readme)<br>The infant cohort was recorded at 6 months (infants) and the toddler cohort at 36 months (children, about 2 to 12 years). Both groups were children from an urban slum in Dhaka, Bangladesh, screened for neurological and sensory problems; they are not a patient group. |

### Settings and material

**Material:** A computer screensaver of moving abstract shapes with soothing sounds.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>Methods, Participants: "their EEG data were excluded due to insufficient (&lt; 60s out of 120s) clean data (N = 16) after artifact rejection" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The child is fitted with a 128-channel EEG net. | stated | Methods, EEG data collection and processing: "EEG was recorded from a 128-channel HydroCel Geodesic Sensor Net (HGSN) that was connected to a NetAmps 300 amplifier (Electrical Geodesic Inc., Eugene, OR) while children watched a screensaver with abstract shapes and soothing sounds for 2 min." |
| 2 | The child watches a screensaver of abstract shapes with soothing sounds for 2 minutes while EEG is recorded; nothing is asked of the child. | stated | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Age cohort: 6 months (infant cohort), 36 months (toddler cohort) | stated | Methods, EEG data collection and processing: "The EEG data were collected at 6 months (M = 6.09, SD = .13) for the infant cohort and at 36 months for the toddler cohort (M = 36.88, SD = .19)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Whole-brain functional connectivity between 48 cortical regions (weighted phase lag index) in source space, in the theta, alpha, beta and gamma bands | stated | Methods, EEG FC analysis in the source space: "Whole-brain FC between the 48 ROIs was estimated using the weighted phase lag index (wPLI [36])"<br>Background: "Brain FC in the theta, alpha, and beta frequency bands were examined because activation in these bands is commonly used to study the neural correlates of cognitive development" |
| Peak frequency of the whole-brain functional connectivity spectrum | stated | Results, Child growth and brain FC: "The peak frequency picked up by the “findpeaks.m” function in MATLAB was analyzed as a function of HAZ for the two cohorts" |
| Functional connectivity within and between the frontal, temporal, parietal and occipital lobes in the theta and beta bands (exploratory) | stated | Methods, EEG FC analysis in the source space: "The 48 ROIs were further categorized into four different lobes—frontal (F), temporal (T), parietal (P), and occipital (O), and the FC within and between the four lobes (i.e., FF, FT, FP, FO, TT, TP, TO, PP, PO, OO) were calculated"<br>Results, Child growth and FC within/between brain lobes: "Exploratory analyses were conducted to examine whether FC in the theta and beta bands within and between the four brain lobes varied as a function of HAZ." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, EEG data collection and processing: "while children watched a screensaver with abstract shapes and soothing sounds for 2 min."<br>The children take in a moving visual display; the paper names no process for the recording. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Discussion: "synchronization in this band was suppressed during the experiment when children were watching (attending to) a screensaver with abstract shapes"<br>The authors describe the children as attending to the screensaver throughout, which is why they expect alpha to be suppressed; they do not name the process. |

### Participants and recording

**Participants:** n = 210. Final samples: 92 infants (40M/52F) recorded at 6 months and 118 children (65M/53F) recorded at 36 months, from an urban slum in Dhaka, Bangladesh; each cohort originally held 130. The dataset participants.tsv lists 103 infants and 123 toddlers.

**Recorded:** EEG (128 channels)

### Game model limits

The game model has no way to say that the display is there to keep a young child looking and still rather than to be processed; Experience passively with no instruction is the closest it comes, and the paper itself treats the recording as a resting baseline.

### Notes

Not stated in the paper: what the soothing sounds were, how they were played, the screen and viewing distance, whether the child sat on a caregiver's lap, any instruction to the 36-month-olds, and whether the screensaver was the same for both cohorts. The instruction answer none rests on the age of the infants; for the toddlers it may have been attend. The dataset names the preprint (doi 10.1101/447722); this model cites the published paper. Dataset files that differ from the paper: participants.tsv lists 226 participants (123 with IDs below 2000, the 36-month cohort, and 103 above 2000, the 6-month cohort), where the paper's final samples are 118 and 92 out of 130 each; the paper excluded 16 children for too little clean EEG and 34 for missing growth or EEG data, so the dataset seems to hold recordings of children later excluded (a guess). participants.tsv gives sex as n/a for all 226 participants, where the paper gives sex counts. The local dataset mirror holds no task-* files; the label Baseline is taken from the NEMAR task table.

