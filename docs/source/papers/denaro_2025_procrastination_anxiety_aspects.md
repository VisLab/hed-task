# Denaro et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Denaro, C. M., Hartley, A. A., Couperus, J. W., Bukach, C. M., &amp; Reed, C. L. (2025). Procrastination and anxiety aspects of self-control predict individual differences in the mismatch negativity (MMN). International Journal of Psychophysiology, 214, 113202.

**Paper:** DOI [10.1016/j.ijpsycho.2025.113202](https://doi.org/10.1016/j.ijpsycho.2025.113202); [full text read](https://doi.org/10.1016/j.ijpsycho.2025.113202)

**Datasets:** NEMAR [on007069](https://nemar.org/dataexplorer/detail?dataset_id=on007069); OpenNeuro [ds007069](https://openneuro.org/datasets/ds007069)

**Model file:** `data/paper_models/denaro_2025_procrastination_anxiety_aspects.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper; full text extracted from the PDF, and its figures viewed in the PDF (Figure 1 is an ERP figure; there is no task figure).
- **dataset readme** (dataset file; full text, 2026-12-10): Dataset on007069 (OpenNeuro ds007069), README.md (whole file): project, sites, years, reference to Kappenman et al. (2021), race key.
- **dataset sidecar** (dataset file; full text, 2026-12-10): Dataset on007069, task-AuditoryOddball_events.json: event codes for the opening standards, common and rare tones.
- **dataset participants** (dataset file; full text, 2026-12-10): Dataset on007069, participants.tsv and participants.json: age, gender, race and handedness of 281 participants.

## Session structure

**two-session study.** In session 1 participants gave demographic data and filled in six self-control questionnaires in random order; in session 2 they did the passive auditory oddball task with EEG. Each session took about an hour.

**Order of the parts:** mixed. 2.2 Procedure: "The study took place over two experimental sessions; each session was approximately one hour in duration." 2.2 Procedure: "In session 1, participants provided demographic data and completed six questionnaires presented in random order across participants." 2.2 Procedure: "In session 2, participants completed a passive auditory oddball task designed to optimally elicit the MMN while EEG data was collected" The sessions come in a fixed order; the questionnaires within session 1 were in random order across participants.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Session 1; not in the dataset. |
| 2 | six self-control questionnaires (ATQ effortful control, Multidimensional Perfectionism, BIS-11, Lay's Procrastination, Perceived Stress Scale, Beck Anxiety Inventory) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Session 1, in random order across participants; not in the dataset. |
| 3 | passive auditory oddball with EEG | modeled below: **passive auditory oddball (MMN)** | Session 2; 1000 tones in one stream. |

## passive auditory oddball (MMN)

The participant watches a silent sand-art video while tones play through earbuds in the background. Most tones are louder standards; one in five is a quieter deviant. Nothing is asked about the tones.

**In the study:** Session 2 of two; the only task with EEG.

**In the dataset:** [on007069](https://nemar.org/dataexplorer/detail?dataset_id=on007069) `AuditoryOddball`

### Relation to the catalog

**Base form of [Mismatch Negativity Task](../tasks/hedtsk_mismatch_negativity.md).** An intensity deviant in a passive oddball through earphones, with a silent video watched meanwhile, as the catalog's procedure describes ('Participants typically ignore the sounds while reading or watching a silent video') and its base form codes as a combined passive game. The computed differences are facets of the video: its modality, type and the monitor that shows it.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | inferred | 2.2 Procedure: "In session 2, participants completed a passive auditory oddball task designed to optimally elicit the MMN while EEG data was collected"<br>2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>2.2 Procedure: "while a sequence of successive tones played in the background."<br>Abstract: "low-level processing indexed by the mismatch negativity (MMN) elicited from a passive auditory oddball task."<br>The paper calls the task a passive auditory oddball: the tones play in the background while the participant watches a silent video, nothing is asked about the tones and no response is recorded; the EEG response to them is the measure. That is Experience passively. Watching the video is a second game run throughout, recorded under combined_with. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | none | inferred | 2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>2.2 Procedure: "while a sequence of successive tones played in the background."<br>2.2 Procedure: "The paradigm was directly modeled after Kappenman et al."<br>README.md, line 3: "The task design can be found in the publication by Kappenman et al.(2021)." (source: dataset readme)<br>The paper does not give the instruction about the tones. It says they played in the background of a silent video and calls the task passive, and it says the paradigm copies Kappenman et al. (2021), where participants were told to ignore the tones. Either reading - told to ignore them or told nothing about them - is the value none. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>Each tone is one item with its own onset, and a silent gap follows it. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.1 Participants: "Participants received either partial course credit or financial compensation."<br>2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>Course credit or pay is for taking part, not for performance; the participant watches a video while the tones play, and nothing is won or lost. |
| Phases | none | none | inferred | 2.2 Procedure: "Fifteen standard tones established the auditory context for the standard tone and then both tones were presented in a random sequence, with the constraint that standard tones were presented 80 % of the time and deviant tones were presented 20 % of the time."<br>The opening fifteen standards set the auditory context; they are part of the one stream of tones, not a phase with its own job. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>Auditory for the tones; visual for the silent video watched throughout. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>** | tones (differs) | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>2.2 Procedure: "All participants viewed the same video."<br>The standards and deviants are tones that differ in loudness; the paper does not give their pitch. The silent sand-art video plays for the whole task and is the same for every participant. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | stated | 2.2 Procedure: "Auditory stimuli were presented over Etmotic ER3C earphones"<br>2.2 Procedure: "earbuds were fitted to each participant."<br>2.2 Procedure: "ViewPixx monitor (43.5 cm diagonal) using Presentation v 19.0 11.02.16 software (Neurobehavioral Systems)."<br>The tones come through insert earphones (earbuds fitted to each participant), which the value headphones covers; the video is shown on a ViewPixx monitor. No response device is used. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>2.2 Procedure: "while a sequence of successive tones played in the background."<br>2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450"<br>Nothing is answered, so the pace cannot depend on the participant: each tone lasts 100 ms and the onsets follow each other at a jittered 450-550 ms. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | 2.1 Participants: "Recruited from Hampshire College, University of Richmond, and Claremont McKenna College and the surrounding Amherst MA, Richmond VA, and Claremont, CA communities, 246 adults provided complete data sets for this study: Mage = 19.49 years (SD = 1.35), range 18 to 24 years"<br>College students and community members aged 18 to 24. |

### Settings and material

**Material:** Standard tones at 80 dBA and quieter deviant tones at 70 dBA, 100 ms each, played through insert earphones while a silent sand-art video plays on a monitor.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.2 | proportion of deviant tones | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>2.2 Procedure: "Fifteen standard tones established the auditory context for the standard tone and then both tones were presented in a random sequence, with the constraint that standard tones were presented 80 % of the time and deviant tones were presented 20 % of the time." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 80 (standard), 70 (deviant) | dBA | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 1000 tones (800 standards, 200 deviants), the first 15 all standards | tones | stated | 2.2 Procedure: "There was a total of 1000 tones (800 standard, 200 deviant)."<br>2.2 Procedure: "Fifteen standard tones established the auditory context for the standard tone and then both tones were presented in a random sequence, with the constraint that standard tones were presented 80 % of the time and deviant tones were presented 20 % of the time." |

### Combined games

- experience passively, throughout. The participant watches a silent video for the whole run; the tones, which are measured, play in the background.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits 75 cm from the monitor with insert earphones (earbuds) fitted. | stated | 2.2 Procedure: "Participants were seated 75 cm from the monitor, with their feet flat on the floor and torso centered with the monitor."<br>2.2 Procedure: "earbuds were fitted to each participant." |
| 2 | A silent sand-art video plays on the monitor and the participant watches it; it is the same video for everyone. | stated | 2.2 Procedure: "During the experiment, participants watched a continuously visible silent video"<br>2.2 Procedure: "All participants viewed the same video." |
| 3 | Fifteen standard tones (80 dBA, 100 ms) play first. | stated | 2.2 Procedure: "Fifteen standard tones established the auditory context for the standard tone and then both tones were presented in a random sequence, with the constraint that standard tones were presented 80 % of the time and deviant tones were presented 20 % of the time."<br>2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>task-AuditoryOddball_events.json, value Levels, lines 18-20: ""180": "First stream of common"" (source: dataset sidecar) |
| 4 | Tones then follow every 450 to 550 ms, onset to onset: standards (80 percent) and quieter deviants (70 dBA, 20 percent) in random order, 1000 tones in all. | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>2.2 Procedure: "Fifteen standard tones established the auditory context for the standard tone and then both tones were presented in a random sequence, with the constraint that standard tones were presented 80 % of the time and deviant tones were presented 20 % of the time."<br>2.2 Procedure: "There was a total of 1000 tones (800 standard, 200 deviant)." |
| 5 | The participant makes no response to the tones. | inferred | 2.2 Procedure: "while a sequence of successive tones played in the background."<br>2.2 Procedure: "In session 2, participants completed a passive auditory oddball task designed to optimally elicit the MMN while EEG data was collected"<br>The paper calls the task passive, with the tones in the background of the video, and describes no response or response measure. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Tone type: standard (80 dBA, p = 0.8), deviant (70 dBA, p = 0.2) | stated | 2.2 Procedure: "sequential standard tones (80 dBA, with p = 0.8) or deviant tones (70 dBA, with p = 0.2) were presented in pseudorandom order for 100 ms, with a jittered SOA of 450–550 ms (rectangular distribution, average of 500 ms)."<br>task-AuditoryOddball_events.json, value Levels, line 19: ""80": "Common Tone"" (source: dataset sidecar)<br>task-AuditoryOddball_events.json, value Levels, line 20: ""70": "Rare Tone"" (source: dataset sidecar) |

| Measurement | Basis | Evidence |
|---|---|---|
| MMN mean amplitude and 50 percent fractional area latency at Fz, 130-230 ms, from the deviant-minus-standard difference wave | stated | 2.3.2 ERP data analysis: "Standard from Deviant conditions. We measured from the Fz electrode, which demonstrated a clear negativity for the MMN"<br>2.3.2 ERP data analysis: "we selected a 130 to 230 ms time window to calculate mean amplitude and 50 % fractional area latency." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog |  |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | catalog |  |
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 246. Adults recruited at Hampshire College, the University of Richmond and Claremont McKenna College and their communities, for partial course credit or pay; 246 with complete data sets, mean age 19.49 (SD 1.35), range 18-24; 155 female, 15 nonbinary or gender nonconforming, 8 preferring not to respond. All reported normal hearing and no neurological history.

**Recorded:** EEG, EOG

### Game model limits

The rule of Experience passively says only that the player is given nothing to do with what is presented, and the list of answers that nothing is asked, so the model does not say that the tones form an oddball series with frequent louder standards and a rare quieter deviant; that is only in the settings and the manipulations. Watching the silent video is a second game run throughout, and that the tones are the measured stream in the background is only in its note.

### Notes

Not stated in the paper: what the participant was told about the tones (ignore them, or nothing), any check that the video was watched, any question afterwards, the tone frequency, rise and fall times, whether two deviants could follow each other, and the task's length in minutes. The paper says the paradigm was directly modeled after Kappenman et al. (2021); compared with the ERP CORE MMN task (hed-task data/paper_models/kappenman_2021_erp_core.json) the tone loudness (80 and 70 dB), the 100 ms tones, the 20 percent deviants, the opening fifteen standards, the 1000 tones and the same sand-art video agree. What differs: the tones come through Etymotic ER3C insert earphones (ERP CORE: two free-field speakers), the viewing distance is 75 cm (ERP CORE 100 cm), the monitor is a ViewPixx and the software Presentation, and the 450-550 ms interval is called an SOA (onset to onset), where ERP CORE gives 450-550 ms as the silent interval after the tone; the paper does not mention ERP CORE's rule that no two deviants follow each other. The paper (section 2.2) spells the earphone maker 'Etmotic'. Session 1 (demographics and six questionnaires in random order: ATQ effortful control, Multidimensional Perfectionism, BIS-11, Lay's Procrastination, Perceived Stress, Beck Anxiety Inventory) is not in the dataset and gets no entry. Link between paper and dataset likely, not confirmed. What agrees: the PURSUE project, the three sites (paper: Hampshire College, University of Richmond, Claremont McKenna College; on007069 README.md line 3: Massachusetts, Virginia, Southern California), the task (a passive auditory oddball after Kappenman et al., 2021; on007069 dataset_description.json line 10 names the dataset 'PURSUE MMN Auditory Oddball'), and the authors (the dataset's authors Couperus, Bukach and Reed in on007069 dataset_description.json are authors of the paper). What does not settle it: the paper names no NEMAR or OpenNeuro dataset (its data availability statement points to OSF, https://osf.io/r87pk/), the dataset names no paper, and the counts differ. Dataset files that differ from the paper: (1) on007069 participants.tsv lines 2-282 list 281 participants with ages 18 to 33 (280 with an age) and gender codes 170 female, 84 male, 20 other, 6 prefer not to respond, 1 empty; the paper's sample is 246 aged 18 to 24 with 155 female, 15 nonbinary or gender nonconforming and 8 preferring not to respond, so the paper uses a subset (those with complete data sets). (2) on007069 README.md line 3 names the project site pursureerp.com; the paper (2.1 Participants) gives https://pursue.richmond.edu/. (3) on007069 README.md line 3 says the task design and its details are those of Kappenman et al. (2021) and its supplement; the paper says it was modeled on it but reports earphones, a 75 cm viewing distance and an interval given as SOA, which differ from the ERP CORE supplement. (4) on007069 task-AuditoryOddball_events.json lines 21-23 list codes 202, 255 and 4 as Unknown, which the paper does not describe; codes 180 (first stream of common), 80 (common tone) and 70 (rare tone) at lines 18-20 agree with the paper's opening standards and its 80 and 70 dBA tones. Timing: stimulus duration 100 ms per tone; onset to onset 550-650 ms (rectangular distribution, mean 600), onset to onset; between stimuli 450-550 ms (rectangular distribution, mean 500) of silence between tones.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- passive auditory oddball (MMN): 3 differences from the base form of hedtsk_mismatch_negativity
- passive auditory oddball (MMN):   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- passive auditory oddball (MMN):   facet stimulus_type: ['tones', 'video'], catalog ['tones']
- passive auditory oddball (MMN):   facet task_io_device: ['computer_screen', 'headphones'], catalog ['headphones']
