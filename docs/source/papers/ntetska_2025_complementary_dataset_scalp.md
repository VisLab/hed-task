# Ntetska et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Ntetska, A., Miltiadous, A., Tsipouras, M. G., Tzimourta, K. D., Afrantou, T., Ioannidis, P., Tsalikakis, D. G., Sakkas, K., Oikonomou, E. D., Grigoriadis, N., Angelidis, P., Giannakeas, N., &amp; Tzallas, A. T. (2025). A Complementary Dataset of Scalp EEG Recordings Featuring Participants with Alzheimer’s Disease, Frontotemporal Dementia, and Healthy Controls, Obtained from Photostimulation EEG. Data, 10, 64.

**Paper:** DOI [10.3390/data10050064](https://doi.org/10.3390/data10050064); [full text read](https://doi.org/10.3390/data10050064)

**Datasets:** NEMAR [on006036](https://nemar.org/dataexplorer/detail?dataset_id=on006036); OpenNeuro [ds006036](https://openneuro.org/datasets/ds006036)

**Model file:** `data/paper_models/ntetska_2025_complementary_dataset_scalp.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of the dataset on006036 (OpenNeuro ds006036), read whole.
- **dataset sidecar** (dataset file; full text, 2026-12-09): task-photomark_events.json of the dataset on006036, read whole.
- **dataset participants** (dataset file; fragments, 2026-12-09): participants.tsv and participants.json of the dataset on006036: the columns and the counts by group and sex.

## Session structure

**routine clinical EEG.** One routine EEG per participant: an eyes-closed rest recording (the companion dataset), then eyes-open hyperventilation and photic stimulation. This dataset holds the photic stimulation recording.

**Order of the parts:** fixed. 2.2 Participants: "According to the clinical protocol, a routine EEG consisted of eyes-closed recording followed by eyes-open hyperventilation and photo-stimulation recordings, meaning that the recordings in the previous dataset were followed by the recordings presented in this dataset." 3.1 Recordings: "The structured sequence of stimulation was identical for all subjects, supporting comparability across groups" The clinical protocol sets the order of the parts and the stimulation sequence was the same for everyone. Whether hyperventilation came before the photic stimulation, after it, or between its trains is not said.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | rest with eyes closed, seated (published as dataset on004504) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Not in this dataset; modeled in miltiadous_2023_dataset_scalp_eeg. |
| 2 | hyperventilation with eyes open | not modeled here | Named in the clinical protocol only; not described and apparently not in this dataset. |
| 3 | intermittent photic stimulation with eyes open | modeled below: **Intermittent photic stimulation with eyes open (dataset label photomark)** | About 4.4 to 6.4 min on average per group, 1.25 to 10.05 min in all. |

## Intermittent photic stimulation with eyes open (dataset label photomark)

The participant sits with eyes open in a dimly lit room while a light flashes at 5 Hz, then 10, 15 and 20 Hz, and for a few participants up to 30 Hz; nothing else is asked.

**In the study:** The photic stimulation part of a routine clinical EEG at the 2nd Department of Neurology, AHEPA University Hospital, Thessaloniki; it follows the eyes-closed rest recording of the same participants published as the companion dataset (Miltiadous et al. 2023).

**In the dataset:** [on006036](https://nemar.org/dataexplorer/detail?dataset_id=on006036) `photomark`

### Relation to the catalog

**New task.** The catalog has no task for photic stimulation or another steady-state stimulation delivered with no task; the nearest catalog task, hedtsk_rest, presents nothing. The model of the steady-state visual stimulation of huang_2022_m3cv_multi_subject is also new_task for the same reason.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.1 EEG Recordings: "Participants were exposed to photic stimulation while sitting with their eyes open during the recordings."<br>3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "The design allowed assessment of photic driving responses at multiple frequencies, while also capturing EEG segments with variations in eye state."<br>A flashing light is delivered and the EEG response to it is what is recorded; the participant makes no judgment, choice or response and nothing is reported afterwards. Stimulation delivered with nothing to judge or answer is Experience passively. It is not Hold a state, because a stimulus is delivered, and not Be observed, because the participant is told to keep the eyes open and a stimulus is presented. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | inferred | 3.1 Recordings: "Although participants were instructed to keep their eyes open during the photic stimulation sessions, it is important to note that, due to the cognitive impairment associated with their conditions, some participants occasionally closed their eyes or moved, without being explicitly instructed to do so."<br>The only instruction the paper reports is to keep the eyes open; nothing is said about attending to the light, looking at a point or doing anything with it. Keeping the eyes open is what lets the light reach the eyes, not an instruction about the material, so the participant is given no instruction about what is presented. If the clinical routine included a request to look at the lamp, attend would apply; the paper does not say. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | 3.1 Recordings: "Each stimulation frequency was presented for a standard interval of time"<br>3.1 Recordings: "The structured sequence of stimulation was identical for all subjects, supporting comparability across groups"<br>2.1 EEG Recordings: "Each recording lasted approximately 4.86 min for the AD group (min = 1.30 min, max = 8.77 min), 4.42 min for the FTD group (min = 1.25 min,"<br>2.1 EEG Recordings: "max = 10.05 min), and 6.43 min for the CN group (min = 3.17 min, max = 9.17 min)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each participant gives one continuous recording with no trials and no responses; within it each frequency is presented for its own stretch of time in a fixed ascending order, so the levels of the stimulation frequency are blocked. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | 3.1 Recordings: "Although participants were instructed to keep their eyes open during the photic stimulation sessions, it is important to note that, due to the cognitive impairment associated with their conditions, some participants occasionally closed their eyes or moved, without being explicitly instructed to do so."<br>The participant receives stimulation with no task; being told to keep the eyes open is like being told to sit still and does not give anything to try for. No reward is mentioned. |
| Phases | none | inferred | The stimulation series is one run with no learning, test or other phases; the frequency steps are levels of the stimulus, not phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>Abstract: "This new dataset enables the study of brain responses to visual stimulation across different cognitive states"<br>Photic stimulation is light delivered to the eyes. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a> | stated | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "at 5 Hz, 10 Hz, 15 Hz, 20 Hz, and, where tolerated, as high as 30 Hz for some subjects."<br>value, Levels, PHOTO 5Hz: "Presentation onset of a 5 Hz flickering photic stimulus." (source: dataset sidecar)<br>A light flashing at a set rate (5 to 30 Hz) is a flickering_pattern, not lights, which is for a light that comes on as a single signal or flash. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-light-source">light source</a> | inferred | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "Ambient lighting was kept dim to reduce glare and improve participant comfort during the photic stimulation protocol."<br>Intermittent photic stimulation in a clinical EEG is given with a photic stimulation lamp, which is light_source. The paper does not name the stimulator; that it is a lamp and not a screen is inferred from the term intermittent photic stimulation and from the clinical EEG protocol. No response device is used. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | 3.1 Recordings: "Each stimulation frequency was presented for a standard interval of time"<br>3.1 Recordings: "The structured sequence of stimulation was identical for all subjects, supporting comparability across groups"<br>2.1 EEG Recordings: "Each recording lasted approximately 4.86 min for the AD group (min = 1.30 min, max = 8.77 min), 4.42 min for the FTD group (min = 1.25 min,"<br>2.1 EEG Recordings: "max = 10.05 min), and 6.43 min for the CN group (min = 3.17 min, max = 9.17 min)."<br>Each participant gives one continuous recording with no trials and no responses; within it each frequency is presented for its own stretch of time in a fixed ascending order, so the levels of the stimulation frequency are blocked. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | 2. Data Description: "This dataset includes EEG recordings from a total of 88 subjects with their eyes open in a multiple photic stimulation setting."<br>2. Data Description: "23 were affected by frontotemporal dementia (FTD group), and 29 were cognitively normal (CN group)."<br>2.2 Participants: "The mean ages for the groups were 66.4 years"<br>Appendix A, Table A1<br>Two groups are defined by a diagnosis (Alzheimer's disease and frontotemporal dementia), so patients applies; 29 healthy controls were also tested. Table A1 gives ages from 44 to 79 with group means of 63.6 to 67.9, so adults and older adults were tested. |

### Settings and material

**Material:** A flashing light at 5, 10, 15 and 20 Hz (up to 30 Hz for some participants), presented in a dimly lit clinical EEG room.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 5, 10, 15, 20 in ascending order; up to 25 or 30 for a few participants where tolerated; 5 only for two participants (Table A1) | Hz | stated | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "at 5 Hz, 10 Hz, 15 Hz, 20 Hz, and, where tolerated, as high as 30 Hz for some subjects."<br>Appendix A, Table A1 caption: "The last column mentions the highest frequency of photo-stimulation each participant was subjected to."<br>Appendix A, Table A1<br>The highest frequency per participant is read from the last row of each page of Table A1 in the extracted text: 20 Hz for most, 25 Hz for three, 30 Hz for two and 5 Hz for two. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | mean 4.86 (AD), 4.42 (FTD), 6.43 (CN); range 1.25 to 10.05 | min | stated | 2.1 EEG Recordings: "Each recording lasted approximately 4.86 min for the AD group (min = 1.30 min, max = 8.77 min), 4.42 min for the FTD group (min = 1.25 min,"<br>2.1 EEG Recordings: "max = 10.05 min), and 6.43 min for the CN group (min = 3.17 min, max = 9.17 min)."<br>The length of the whole recording, which holds the full series of stimulation frequencies; the time given to each frequency is not stated. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the eyes-closed rest recording of the routine EEG (the companion dataset), the participant sits with eyes open in a dimly lit room and is told to keep the eyes open. | stated | 2.1 EEG Recordings: "Participants were exposed to photic stimulation while sitting with their eyes open during the recordings."<br>2.2 Participants: "According to the clinical protocol, a routine EEG consisted of eyes-closed recording followed by eyes-open hyperventilation and photo-stimulation recordings, meaning that the recordings in the previous dataset were followed by the recordings presented in this dataset."<br>3.1 Recordings: "Although participants were instructed to keep their eyes open during the photic stimulation sessions, it is important to note that, due to the cognitive impairment associated with their conditions, some participants occasionally closed their eyes or moved, without being explicitly instructed to do so."<br>3.1 Recordings: "Ambient lighting was kept dim to reduce glare and improve participant comfort during the photic stimulation protocol." |
| 2 | A light flashes at 5 Hz for a set time, then at 10, 15 and 20 Hz, and for some participants at higher rates up to 30 Hz where tolerated; the sequence is the same for everyone. | stated | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "at 5 Hz, 10 Hz, 15 Hz, 20 Hz, and, where tolerated, as high as 30 Hz for some subjects."<br>3.1 Recordings: "Each stimulation frequency was presented for a standard interval of time"<br>3.1 Recordings: "The structured sequence of stimulation was identical for all subjects, supporting comparability across groups" |
| 3 | The participant makes no response. Eye closures and movements that happen anyway are marked in the event files. | stated | 3.1 Recordings: "Although participants were instructed to keep their eyes open during the photic stimulation sessions, it is important to note that, due to the cognitive impairment associated with their conditions, some participants occasionally closed their eyes or moved, without being explicitly instructed to do so."<br>3.1 Recordings: "These spontaneous behaviors were carefully annotated in the event files accompanying the dataset, ensuring accurate documentation of the actual participant state during each recording segment."<br>value, Levels, closed eyes: "Subject closed eyes." (source: dataset sidecar) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulation frequency: 5, 10, 15, 20 Hz, and 25 or 30 Hz for some participants (within participant, fixed ascending order) | stated | 3.1 Recordings: "Based on this protocol, the same group of participants was exposed to intermittent photic stimulation at a series of increasingly higher frequencies, beginning at 5 Hz and advancing in increments of 5 Hz"<br>3.1 Recordings: "at 5 Hz, 10 Hz, 15 Hz, 20 Hz, and, where tolerated, as high as 30 Hz for some subjects."<br>3.1 Recordings: "The structured sequence of stimulation was identical for all subjects, supporting comparability across groups" |
| Group: Alzheimer's disease, frontotemporal dementia, cognitively normal controls (between participants) | stated | 2. Data Description: "This dataset includes EEG recordings from a total of 88 subjects with their eyes open in a multiple photic stimulation setting."<br>2. Data Description: "23 were affected by frontotemporal dementia (FTD group), and 29 were cognitively normal (CN group)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Relative band power of delta, theta, alpha, beta and gamma (power in the band over power in 0.5-45 Hz), from Welch spectra of 4-s windows with 50% overlap of the preprocessed recordings | stated | 3.3.1 Feature Extraction: "In this work, 4 s windows with 50% overlap were extracted from the EEG recordings."<br>3.3.1 Feature Extraction: "The preprocessed data were used to compute the Relative Band Power (RBP) across five standard frequency bands." |
| Accuracy, precision, recall, F1 score and specificity of classifiers (LightGBM, SVM, MLP, PCA with kNN) separating AD from CN and FTD from CN, with leave-one-subject-out validation, on this dataset alone and combined with the eyes-closed dataset | stated | 3.3.2 Classification: "To evaluate the performance of this algorithms, the Leave-One-Subject-Out (LOSO) validation method was selected."<br>3.3.2 Classification: "In order to evaluate the synergistic capabilities of this dataset with the previously reported dataset, the combined datasets were again used to evaluate the classification performance of the same algorithms." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | 3.1 Recordings: "The design allowed assessment of photic driving responses at multiple frequencies, while also capturing EEG segments with variations in eye state."<br>The recording captures the visual cortex's response to the flashing light (photic driving); the paper names no cognitive process. |

### Participants and recording

**Participants:** n = 88. 36 patients with Alzheimer's disease (mean age 66.4, MMSE 17.75), 23 with frontotemporal dementia (mean age 63.6, MMSE 22.17) and 29 cognitively normal controls (mean age 67.9, MMSE 30); 44 male, 44 female; the same participants, in the same order, as the companion eyes-closed dataset.

**Recorded:** EEG (19 scalp electrodes and 2 mastoid electrodes A1 and A2, 10-20 system, Nihon Kohden 2100 clinical EEG device, 500 Hz, referential montage)

### Game model limits

Experience passively says only that a flashing light was presented with nothing to judge or answer; the fixed ascending series of frequencies, which is the design, appears only as a setting and a manipulation. The one thing asked of the participant, to keep the eyes open, has no rule in this game type and is said in the procedure, and the spontaneous eye closures of the patients are not part of the model at all.

### Notes

The paper is a data descriptor. Not stated: the stimulator (a photic stimulation lamp is inferred), its distance, intensity and flash duration, how long each frequency was presented ('a standard interval of time'), whether there were unstimulated pauses between the frequency trains, what decided whether a participant went beyond 20 Hz, and whether the participant was told to look at the lamp. Rest: the brief asked whether the photomark recordings hold a rest part. The paper describes the recordings only as eyes-open photic stimulation and puts the eyes-closed rest in the companion dataset (on004504, modeled in miltiadous_2023_dataset_scalp_eeg); the events sidecar defines no level for a rest or no-stimulation period, only the frequency onsets, a 'Photo/HV mark' sync pulse and annotated eye opening, eye closing and eye movement. The local mirror holds no per-recording events.tsv, so whether stretches without flashing occur between trains (usual in clinical photic stimulation) could not be checked; no rest entry is modeled. Hyperventilation: the paper says the routine EEG had eyes-open hyperventilation and photo-stimulation after the eyes-closed recording; nothing says the hyperventilation is in this dataset, and the sidecar's 'Photo/HV mark' level is described as a hardware synchronization pulse. It is listed as a session part only. Dataset files that differ from the paper: (1) README.md line 6 says each recording was made with the participants sitting with their eyes closed, and line 8 says the recording was performed in a resting state, eyes-closed condition; the paper says eyes open under photic stimulation. Both README sentences appear to be copied from the companion dataset; README.md line 4 itself agrees with the paper ('During the recordings, participants were seated with their eyes open while being exposed to photic stimulation.'), so the eyes-closed sentences of lines 6 and 8 are the odd ones out. (2) README.md line 8 says a Butterworth band-pass filter 0.5-45 Hz was applied; the paper (3.2) says a FIR band-pass filter. (3) task-photomark_events.json lines 17-20 define onsets only for 5, 10, 15 and 20 Hz; the paper and README line 4 say up to 30 Hz, and Table A1 gives 25 or 30 Hz as the highest frequency for five participants. (4) participants.tsv has no column for the highest stimulation frequency, which the caption of Table A1 says the table has. The highest-frequency counts are read from the extracted text of Table A1 and may be off if a value was lost in extraction. The paper and the dataset's participants.tsv agree in group counts (36 A, 23 F, 29 C) and sex (44 F, 44 M).

