# Isbell et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Isbell, E., Rodas De León, N. E., &amp; Richardson, D. M. (2024). Childhood family socioeconomic status is linked to adult brain electrophysiology. PLoS ONE, 19(8), e0307406.

**Paper:** DOI [10.1371/journal.pone.0307406](https://doi.org/10.1371/journal.pone.0307406); [full text read](https://doi.org/10.1371/journal.pone.0307406)

**Datasets:** NEMAR [on005863](https://nemar.org/dataexplorer/detail?dataset_id=on005863); OpenNeuro [ds005863](https://openneuro.org/datasets/ds005863)

**Model file:** `data/paper_models/isbell_2024_childhood_family_socioeconomic.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published article (PLoS ONE); full text extracted from the PDF. It describes only the passive auditory oddball and the active visual oddball. The supporting information S1 Text (how the auditory task was modified, descriptive tables) was not available.
- **supplement** (supplement; not read): S1 Text (DOCX): why and how the passive auditory oddball was modified, the childhood SES questionnaire and coding, descriptive tables and figures. Not available here.
- **isbell 2025** (other; full text, 2026-12-09): The same laboratory's data descriptor of the dataset this paper's participants belong to: Isbell, E., Peters, A. N., Richardson, D. M., &amp; Rodas De León, N. E. (2025). Cognitive Electrophysiology in Socioeconomic Context in Adulthood. Scientific Data, 12(1), 841. https://doi.org/10.1038/s41597-025-05209-z. Full text extracted from the PDF; used for the flanker and visual search tasks, which this paper does not describe, and for the spoken and written instructions.
- **dataset readme** (dataset file; full text, 2026-12-09): Dataset on005863 (OpenNeuro ds005863), README.md: data description, notes, references. It does not describe the tasks.
- **dataset participants** (dataset file; full text, 2026-12-09): Dataset on005863, participants.tsv: one row per participant with project, the tasks completed (EEG_Tasks), session date, a data collection log (Issues, AdditionalNotes) and questionnaire answers. Read by script for counts and the log entries.
- **dataset participants json** (dataset file; full text, 2026-12-09): Dataset on005863, participants.json: the description of each column of participants.tsv.

**Tasks modeled:** Passive auditory oddball, Active visual oddball, Simple visual search, Flanker

## Session structure

**recording session.** One session per participant: the ERP tasks (the passive auditory oddball and the active visual oddball, with a break offered between tasks; participants of one project also did the flanker and visual search tasks, which this paper does not describe), then the questionnaires on childhood family SES. The dataset adds questionnaires on food security, home and neighborhood, language background and ADHD symptoms, which the paper does not mention.

**Order of the parts:** not stated. Method, Oddball tasks: "Participants were offered to take a break in between tasks." Method, Childhood family SES: "The SES questionnaires were administered after the completion of the ERP tasks to avoid prompting the participants to think about their childhood SES before or during the ERP tasks." Method, Childhood family SES: "participants were asked to think back to when they were 10 years old to answer the questions." Method, Participants: "Due to experimenter error, participant performance, or ERP data quality, we had usable data for only one of the two ERP tasks for some participants." Method, Participants: "The data collection for the study started on February 23rd, 2023, and ended on June 16th, 2023." participants.tsv, column EEG_Tasks (for example line 2, sub-001): "Flanker (FL), Visual Search (VS), Visual Oddball (VO)" (source: dataset participants) participants.tsv, column EEG_Tasks (for example line 16, sub-015): "Flanker (FL), Visual Search (VS), Visual Oddball (VO), Passive Auditory Oddball (TONE)" (source: dataset participants) participants.json line 100, EEG_Tasks: "Tasks completed by the participant" (source: dataset participants json) README.md line 6, Data Description: "The EEG data were recorded with tasks directly acquired from the Event-Related Potentials Compendium of Open Resources and Experiments ERP CORE (Kappenman et al., 2021), or adapted from these tasks (Isbell et al., 2024)." (source: dataset readme) README.md line 10, Notes: "Each participant completed each EEG task only once." (source: dataset readme) Background &amp; Summary: "this dataset includes EEG tasks and self-report measures which have not been included in any prior publication, comprising two additional EEG tasks from ERP CORE1 (a simple visual search and a flanker task)" (source: isbell 2025) The paper says the SES questionnaires came after the ERP tasks but gives no order for the tasks. participants.tsv lists the tasks each participant completed, always in the same order, but that is a list, not a record of the order. Of the 92 participants whose sessions fall on or before 2023-06-16 (86 analyzed plus 6 excluded in the paper), 73 have the flanker and 72 the visual search task listed; all flanker and visual search recordings of the dataset are from that period. The dataset's other questionnaires (food security, home and neighborhood, language, ADHD) are in participants.json; when they were given is not stated in this paper.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | passive auditory oddball with a silent cartoon | modeled below: **Passive auditory oddball** | About 3.5 minutes. |
| 2 | active visual oddball with letters | modeled below: **Active visual oddball** | 200 trials in 5 blocks. participants.tsv lines 118-121 mention practice trials, which the paper does not. |
| 3 | simple visual search for the gap in a colored square | modeled below: **Simple visual search** | COCOA project participants only (participants.tsv); not described in this paper. |
| 4 | arrow flanker task | modeled below: **Flanker** | COCOA project participants only (participants.tsv); not described in this paper. |
| 5 | sociodemographic questionnaire (age, gender, education, race/ethnicity) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the ERP tasks. |
| 6 | retrospective childhood family SES: highest education of up to 4 parents or legal guardians at age 10, and an adapted MacArthur ladder (1-10) of the family's subjective social status | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the ERP tasks. |
| 7 | food security, home and neighborhood characteristics, language background and adult ADHD symptoms (ASRS) questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | In the dataset files only (participants.json lines 123-238); not mentioned in this paper. |

## Passive auditory oddball

The participant watches a silent cartoon (Pingu) on the monitor and is told to ignore the tones played over headphones. Most tones are louder standards; one in five is a quieter deviant. Nothing is asked about the tones.

**In the study:** One of the two ERP tasks of the paper, run in one session with the active visual oddball (and, for some participants, the flanker and visual search tasks of the dataset). See `sessions`.

**In the dataset:** [on005863](https://nemar.org/dataexplorer/detail?dataset_id=on005863) `auditoryoddball`

### Relation to the catalog

**Base form of [Mismatch Negativity Task](../tasks/hedtsk_mismatch_negativity.md).** A passive auditory oddball with an intensity (loudness) deviant, run while the participant watches a silent cartoon, as the catalog's base form describes (the silent video is its combined passive game). The remaining computed differences (visual, video, computer_screen) are facets of the video and do not change the game. Shortening to 350 trials (about 3.5 minutes) is a setting, not a variant.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | inferred | Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>The participant is told to disregard the tones and no response is collected, so nothing is judged or chosen; the EEG reaction to the tones is the measure. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | none | stated | Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>The participant is told to ignore the sounds; the vocabulary's `none` covers material the player is told to ignore. |
| Rule: *Is anything asked afterwards?* | <a href="../tasks/vocabulary.html#rule-experience-passively-report-after-none">none</a> | not compared | assumed | The paper mentions no question about the tones or the cartoon after the task. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Method, Participants: "All participants received cash for their participation."<br>Participants were paid cash for taking part; nothing in the task depends on performance, so nothing is won or lost. |
| Phases | none | none | inferred | Method, Oddball tasks, Passive auditory oddball: "The task began with 15 frequent tones to allow for the auditory system to habituate to the standard tone."<br>An opening run of 15 standard tones lets the auditory system habituate to the standard; it is part of the stream, not a phase with its own job. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>Auditory for the tones; visual for the silent cartoon that runs throughout. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>** | tones (differs) | stated | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "we reduced the duration of the task to approximately 3.5 minutes and changed the video that accompanies the task to a more engaging child-friendly cartoon"<br>The tones are the measured stream; the cartoon is a video that plays for the whole task. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | stated | Method, Oddball tasks, Passive auditory oddball: "The auditory stimuli were presented with noise-canceling headphones."<br>Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>Method, Oddball tasks: "The visual stimuli were presented on a Dell LCD monitor with a resolution of 1280 x 1024, a refresh rate of 60 Hz, and a viewing distance of 95 cm."<br>Tones through noise-canceling headphones; the cartoon on the computer monitor. No response device is used. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "Interstimulus intervals jittered between 450–550 ms."<br>With no response the pace is set by the program: 100 ms tones separated by jittered intervals. Standards and deviants are mixed in one stream, which is one condition stream rather than intermixed task conditions. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, Participants: "The age range for participant recruitment was set to be 18 to 30 years"<br>Method, Participants: "The final analytical sample consisted of 86 adults between the ages of 18 and 30 years (M = 21.85, SD = 2.74)."<br>Adults aged 18 to 30, recruited to match the age range of the ERP CORE study; no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Standard tones at 80 dB and rare deviant tones at 70 dB, each 100 ms, through headphones, while a silent Pingu cartoon plays on the monitor.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | .2 | proportion of trials that are deviants | stated | Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 80 | dB (standard tone) | stated | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 70 | dB (deviant tone) | stated | Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials." |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | deviant 10 dB quieter than the standard; otherwise the same tone | dB | inferred | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "The other task characteristics were kept consistent with ERP CORE."<br>Both tones last 100 ms and the paper gives only loudness as their difference, and says the other characteristics follow ERP CORE, so the deviant differs by intensity alone. The paper does not give the tone frequency. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 350 | trials | stated | Method, Oddball tasks, Passive auditory oddball: "Participants were presented with 350 trials."<br>Method, Oddball tasks, Passive auditory oddball: "The task began with 15 frequent tones to allow for the auditory system to habituate to the standard tone."<br>Method, Oddball tasks, Passive auditory oddball: "The original ERP CORE passive auditory oddball task [55] included 1000 trials (approximately 10 minutes long)."<br>The paper gives 350 trials, cut down from the 1000 of ERP CORE. The task opens with 15 standards; whether they are among the 350 is not stated. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 3.5 | minutes | stated | Method, Oddball tasks, Passive auditory oddball: "we reduced the duration of the task to approximately 3.5 minutes and changed the video that accompanies the task to a more engaging child-friendly cartoon" |

### Combined games

- experience passively, throughout. The participant watches a silent cartoon for the whole run; the tones, which are measured, are the stream to be ignored.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told that a series of sounds will play through the headphones and that they are to be ignored while watching a silent video. | stated | Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025) |
| 2 | A silent Pingu cartoon plays on the monitor for the whole task. | stated | Method, Oddball tasks, Passive auditory oddball: "we reduced the duration of the task to approximately 3.5 minutes and changed the video that accompanies the task to a more engaging child-friendly cartoon"<br>Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video." |
| 3 | The task opens with 15 standard tones. | stated | Method, Oddball tasks, Passive auditory oddball: "The task began with 15 frequent tones to allow for the auditory system to habituate to the standard tone." |
| 4 | Tones of 100 ms follow one another with a jittered interval of 450 to 550 ms: 80% frequent tones at 80 dB and 20% rare tones at 70 dB, 350 trials in about 3.5 minutes. | stated | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "Interstimulus intervals jittered between 450–550 ms."<br>Method, Oddball tasks, Passive auditory oddball: "Participants were presented with 350 trials."<br>Method, Oddball tasks, Passive auditory oddball: "we reduced the duration of the task to approximately 3.5 minutes and changed the video that accompanies the task to a more engaging child-friendly cartoon" |
| 5 | The participant makes no response. | inferred | Method, Oddball tasks, Passive auditory oddball: "Participants were told they would hear a series of sounds and were instructed to ignore the sounds while watching the silent video."<br>Method, Data analytic plan: "All artifact-free trials were used in MMN analyses since there were no response demands."<br>The participant is told to ignore the sounds, and the paper says the task had no response demands. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Tone: standard (80 dB, p = .8), deviant (70 dB, p = .2) | stated | Method, Oddball tasks, Passive auditory oddball: "A frequent tone was presented at 80 dB for 100 ms in 80% of trials."<br>Method, Oddball tasks, Passive auditory oddball: "A rare tone was presented at 70 dB for 100 ms in 20% of trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Mismatch negativity (MMN): mean amplitude 125-225 ms of the rare-minus-frequent difference wave over a frontocentral cluster (Fz, F3, F4, FC1, FC2, C3, C4), all artifact-free trials | stated | Introduction, Present study: "we recorded ERPs from young adults (N = 86) during a passive auditory oddball and an active visual oddball task, which were optimized to capture two wellestablished and widely used event-related potentials (ERP) components—the Mismatch Negativity (MMN) and P3b respectively"<br>Method, ERP amplitude and data quality scores: "ERP time-window mean amplitude scores (hereafter referred to as mean amplitude) were extracted for MMN between 125 and 225 ms in the auditory oddball task, and for P3b between 300 and 600 ms in the visual oddball task"<br>Method, ERP amplitude and data quality scores: "we computed difference waves (rare minus frequent) to isolate the experimental effects in the auditory and visual oddball tasks."<br>Method, ERP amplitude and data quality scores: "We created multi-site channel clusters for ERP analyses as follows: Fz, F3, F4, FC1, FC2, C3, C4 for MMN; Pz, P3, and P4 for P3b."<br>Method, Data analytic plan: "All artifact-free trials were used in MMN analyses since there were no response demands." |
| Data quality of the MMN difference wave (bootstrapped standardized measurement error) | stated | Method, ERP amplitude and data quality scores: "To provide an objective data quality metric for the MMN and P3b difference waves, bootstrapped standardized measurement error (bSME) scores [70] were computed." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog |  |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | catalog |  |
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 73. Young adults aged 18-30 recruited on a university campus and at community centers in the Western United States; 86 are in the analytic sample, of whom 73 have MMN scores (Table 1). Some had usable data for only one of the two ERP tasks because of experimenter error, participant performance or data quality; 1 was excluded from the auditory oddball as an aSME outlier.

**Recorded:** EEG, EOG

### Game model limits

The rule answers of Experience passively say only that nothing is asked, so the model does not say that the tones form an oddball series, with frequent standards and a rare, quieter deviant; that is only in the settings and the manipulations. Watching the silent cartoon is a second game run throughout, and that the tones are the stream to be ignored is only in its note.

### Notes

Not stated in the paper: the tone frequency (the paper says the other characteristics follow ERP CORE), whether the 15 opening standards are among the 350 trials, the constraint on successive deviants, practice, and any question after the task. That instructions were given aloud and then on the screen is from the same laboratory's data descriptor (Isbell et al. 2025), which describes the same task. The catalog's `hed_pitch_perception` is left out because the deviant differs in loudness, not pitch. Dataset disagreements: participants.tsv line 20 (sub-019, session 2023-02-27, within the paper's collection period) says the TONE task was not completed because of a headphone error, an equipment error, where the paper names only experimenter error, participant performance and data quality as reasons for missing data. participants.tsv line 85 (sub-084, 2024-02-22, after the paper's collection period) says that from then on E-prime was used to run TONE, where the paper says the tasks were run with Presentation; this concerns later participants of the dataset only. The 2025 data descriptor (Isbell 2025) gives equipment error, trigger code or headphone malfunction, as the reason for 3 missing auditory oddball recordings, which agrees with the dataset log. Timing: stimulus duration 100 ms; between stimuli 450-550 ms.

## Active visual oddball

Letters A to E appear one at a time in the center of the screen. In each block one letter is the target; the participant presses 'up' on a game controller for the target and 'down' for any other letter.

**In the study:** One of the two ERP tasks of the paper, run in one session with the passive auditory oddball (and, for some participants, the flanker and visual search tasks of the dataset). See `sessions`.

**In the dataset:** [on005863](https://nemar.org/dataexplorer/detail?dataset_id=on005863) `visualoddball`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** The Visual Oddball variant with letters, but every letter is answered (one button for targets, another for non-targets) where the base form withholds on non-targets, the target letter changes by block, and responses are on a game controller.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block."<br>Each letter calls for a response under an instructed rule (target or non-target), and the answer depends only on the letter shown and the block's target. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms."<br>A single letter is shown; nothing else competes with it. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | No cue before each letter is described; the target letter is set for a whole block (see manipulations). |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)."<br>The answer depends on the letter shown and the block's target, which is part of the rule; no earlier item is compared. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | stated | Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block."<br>One button for targets and another for non-targets, so every letter is answered. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | stated | Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block."<br>The question asked of each letter is whether it is the target; with two buttons it is close to `classify`, but `detect` is kept, as in the catalog. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025)<br>Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)."<br>Method, Oddball tasks, Active visual oddball: "Each of the five letters served as a target in one block of the experiment and as a non-target in the other four blocks, with the order of blocks randomized across participants."<br>The rule is the same throughout; which letter is the target changes from block to block, which is a change of target under the same rule and is recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms."<br>Method, Oddball tasks, Active visual oddball: "Sequential stimuli were presented over the fixation point and separated by an interstimulus interval of 1200–1400 milliseconds." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | stated | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)." |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Method, Participants: "All participants received cash for their participation."<br>Participants were paid cash for taking part; nothing in the task depends on performance, so nothing is won or lost. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | open (not compared) | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Method, Oddball tasks, Active visual oddball: "This task was identical to the ERP CORE version, except for how behavioral responses were collected (we used a game controller instead of a keyboard)."<br>Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block."<br>Method, Oddball tasks: "The visual stimuli were presented on a Dell LCD monitor with a resolution of 1280 x 1024, a refresh rate of 60 Hz, and a viewing distance of 95 cm."<br>The paper says responses were collected with a game controller instead of the keyboard of ERP CORE, and the letters were shown on a Dell LCD monitor. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms."<br>Method, Oddball tasks, Active visual oddball: "Sequential stimuli were presented over the fixation point and separated by an interstimulus interval of 1200–1400 milliseconds."<br>Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)."<br>Method, Oddball tasks, Active visual oddball: "Participants completed 200 trials, divided into 5 blocks."<br>Method, Oddball tasks, Active visual oddball: "Each of the five letters served as a target in one block of the experiment and as a non-target in the other four blocks, with the order of blocks randomized across participants."<br>The letter and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The target letter is blocked (stated). Target and non-target letters are mixed within a block, but as in the auditory oddball that is the oddball's stimulus class in one stream, not intermixed task conditions, so `interleaved_trials` is not given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, Participants: "The age range for participant recruitment was set to be 18 to 30 years"<br>Method, Participants: "The final analytical sample consisted of 86 adults between the ages of 18 and 30 years (M = 21.85, SD = 2.74)."<br>Adults aged 18 to 30, recruited to match the age range of the ERP CORE study; no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Single capital letters A to E in Geneva font over a white fixation point on a medium gray background, one of which is the target in a given block.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | .2 | proportion of trials | stated | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200, in 5 blocks | trials | stated | Method, Oddball tasks, Active visual oddball: "Participants completed 200 trials, divided into 5 blocks." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 5 | letters | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms." |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | buttons | stated | Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block." |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 2.5 x 2.5 | degrees of visual angle | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Method, Oddball tasks, Active visual oddball: "was presented at the center of the screen, and participants were instructed to maintain fixation on this point throughout the task."<br>Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025) |
| 2 | Each block has one target letter; each of the five letters is the target in one block, and the block order is randomized across participants. | stated | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)."<br>Method, Oddball tasks, Active visual oddball: "Each of the five letters served as a target in one block of the experiment and as a non-target in the other four blocks, with the order of blocks randomized across participants." |
| 3 | A letter (A, B, C, D or E) appears over the fixation point for 200 ms. | stated | Method, Oddball tasks, Active visual oddball: "On each trial, a single capitalized letter of five letters (e.g., A, B, C, D, or E) in the Geneva font appeared on the display, covering a visual angle of 2.5 x 2.5˚ for 200 ms." |
| 4 | The participant presses 'up' on the game controller if it is the target and 'down' if it is not. | stated | Method, Oddball tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target, using an "up" button press or a non-target letter using a "down" button press on the game controller for that given block." |
| 5 | The next letter comes 1200 to 1400 ms later; 200 trials in 5 blocks. | stated | Method, Oddball tasks, Active visual oddball: "Sequential stimuli were presented over the fixation point and separated by an interstimulus interval of 1200–1400 milliseconds."<br>Method, Oddball tasks, Active visual oddball: "Participants completed 200 trials, divided into 5 blocks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Letter category: target (p = .2), non-target (p = .8) | stated | Method, Oddball tasks, Active visual oddball: "In each block, 1 letter was designated the target stimulus (rare: 20% probability), and the other 4 were designated as non-targets (frequent: 80% probability)." |
| Target letter: A, B, C, D, E, one per block | stated | Method, Oddball tasks, Active visual oddball: "Each of the five letters served as a target in one block of the experiment and as a non-target in the other four blocks, with the order of blocks randomized across participants." |

| Measurement | Basis | Evidence |
|---|---|---|
| P3b: mean amplitude 300-600 ms of the rare-minus-frequent difference wave over a parietal cluster (Pz, P3, P4), correct trials only | stated | Introduction, Present study: "we recorded ERPs from young adults (N = 86) during a passive auditory oddball and an active visual oddball task, which were optimized to capture two wellestablished and widely used event-related potentials (ERP) components—the Mismatch Negativity (MMN) and P3b respectively"<br>Method, ERP amplitude and data quality scores: "ERP time-window mean amplitude scores (hereafter referred to as mean amplitude) were extracted for MMN between 125 and 225 ms in the auditory oddball task, and for P3b between 300 and 600 ms in the visual oddball task"<br>Method, ERP amplitude and data quality scores: "we computed difference waves (rare minus frequent) to isolate the experimental effects in the auditory and visual oddball tasks."<br>Method, ERP amplitude and data quality scores: "We created multi-site channel clusters for ERP analyses as follows: Fz, F3, F4, FC1, FC2, C3, C4 for MMN; Pz, P3, and P4 for P3b."<br>Method, Data analytic plan: "Only correct trials were included in P3b analyses." |
| Discriminability d' from hits and false alarms | stated | Method, Behavioral performance: "was calculated as a measure of behavioral performance in the active visual oddball task" |
| Data quality of the P3b difference wave (bootstrapped standardized measurement error) | stated | Method, ERP amplitude and data quality scores: "To provide an objective data quality metric for the MMN and P3b difference waves, bootstrapped standardized measurement error (bSME) scores [70] were computed." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |

### Participants and recording

**Participants:** n = 75. Young adults aged 18-30; 86 are in the analytic sample, of whom 75 have P3b and d' scores (Table 1). 2 were excluded from the visual oddball as aSME outliers.

**Recorded:** EEG, EOG

### Notes

Not stated in the paper: how the target letter is announced at the start of a block, the response deadline (trials with responses faster than 200 ms or slower than 1000 ms were dropped from the ERP analysis, which is not said to be a deadline given to the participant), any instruction about speed or accuracy, feedback, and practice. That instructions were given aloud and then on the screen is from the same laboratory's data descriptor (Isbell et al. 2025). The viewing distance is 95 cm in this paper and 65 cm in the 2025 data descriptor of the same laboratory, which covers these participants. Dataset disagreements: participants.tsv lines 118-121 (sub-117 to sub-120, SASA project, April 2023, within the paper's collection period) note 'Practice trials for VO not included in recording', so there were practice trials, which the paper does not mention. participants.tsv line 127 (sub-126, 2023-05-01) says the visual oddball was not collected for lack of time, a reason the paper does not list (it names experimenter error, participant performance and data quality). Timing: stimulus duration 200 ms; between trials 1200-1400 ms.

## Simple visual search

Each display has 24 small outlined squares, 12 on each side of the screen; one square on each side is colored, blue on one side and pink on the other. The participant presses 'up' if the square of the block's target color has its gap at the top and 'down' if at the bottom.

**In the study:** Not described in this paper; recorded in the same session as the oddball tasks for the participants of one project, as participants.tsv shows. Modeled from the 2025 data descriptor. See `sessions`.

**In the dataset:** [on005863](https://nemar.org/dataexplorer/detail?dataset_id=on005863) `visualsearch`

### Relation to the catalog

**New variant of [Visual Search Task](../tasks/hedtsk_visual_search.md).** The target is always present, defined by a color given per block, and the participant reports a feature (gap position) instead of present or absent; set size is fixed. The paired square of the other color puts an equally salient competitor in the opposite field on every trial. The Guided Search variant is the nearest (target feature known before the display), but there the feature comes before each display, not for a block.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025)<br>Each display calls for a response under an instructed rule about the square of the target color; nothing has to be kept from earlier displays. |
| Rule: *What competes with the correct response?* | no value fits | neighbouring items | inferred | Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025)<br>The black squares have left or right gaps, which call for no response since the buttons are for a top or a bottom gap. What competes is the square of the other color: as salient as the target, always in the opposite visual field, and with its own top or bottom gap, so on some trials it calls for the other button. `neighbouring_items` is for items next to the target; no value fits. See not_in_vocabulary. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)." (source: isbell 2025)<br>No cue comes before each display; the target color is given at the start of each block (see manipulations). |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | The response depends on the display and the block's target color, which is part of the rule. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025)<br>Every display holds a target square, and one of two buttons is pressed for its gap. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025)<br>The participant says which gap (top or bottom) the target square has: a feature of the target, not whether it is there (it always is) or where it is. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025) |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants." (source: isbell 2025)<br>The rule is the same throughout; the target color is given per block, which is a change of target under the same rule and is recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds." (source: isbell 2025) |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025)<br>A blue and a pink square appear in every display, so the square of the target color is always there to be judged. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The 2025 data descriptor does not mention pay. Isbell 2024 (Method, Participants) says the participants of its collection period, the ones who did this task, were paid cash for taking part, not for performance; nothing is won or lost in the task as described. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025) |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | shapes, letters (differs) | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Outlined squares with a gap on one side. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025)<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm." (source: isbell 2025)<br>The paper names a Logitech game controller, a hand-held gamepad, for the responses and a Dell LCD monitor for the visual stimuli. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, interleaved trials (differs) | inferred | Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>The display and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The target color is set per block (stated); the side of the target and its gap vary from trial to trial within a block (stated). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years." (source: isbell 2025)<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)" (source: isbell 2025)<br>Adults aged 18 to 30, recruited to match the age range of the ERP CORE study; no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Displays of 24 outlined squares, 11 black squares with a left or right gap and one blue or pink square with a top or bottom gap in each visual field.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 24, 12 per visual field | squares | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 23 | squares | inferred | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Counted: 22 black squares and the square of the color that is not the target. |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 0.45 x 0.45, gap 0.3 | degrees of visual angle | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320, in 8 blocks | trials | stated | Methods, EEG tasks, Simple visual search: "The task consisted of 320 trials, divided into 8 blocks." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | buttons | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task aloud, then in writing on the screen, and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025)<br>Methods, EEG tasks: "In each visual task, there was a white fixation point (0.15° visual angle) at the center of the screen. Participants were asked to keep looking at this point throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "each participant was instructed at the beginning of the task to maintain fixation to the fixation point and the fixation point was visible throughout the task" (source: isbell 2025) |
| 2 | At the start of each block the participant is given the target color, pink or blue; the order of the target colors is counterbalanced across participants. | stated | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants." (source: isbell 2025) |
| 3 | A display of 24 squares, 12 in each visual field, appears for 500 ms: in each field 11 black squares with a left or right gap and one colored square with a top or bottom gap, the blue and the pink square on opposite sides. | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds." (source: isbell 2025) |
| 4 | The participant presses 'up' on the game controller if the square of the target color has its gap at the top and 'down' if at the bottom. | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025) |
| 5 | The next display comes 900 to 1100 ms later; 320 trials in 8 blocks. | stated | Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The task consisted of 320 trials, divided into 8 blocks." (source: isbell 2025) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target color: blue, pink (by block, order counterbalanced across participants) | stated | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants." (source: isbell 2025) |
| Visual field of the target: left, right (randomized across trials) | stated | Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025) |
| Gap of the target: top, bottom | stated | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025) |

| Measurement | Basis | Evidence |
|---|---|---|
| The ERP component of interest of the ERP CORE task (the component is not named in the paper) | stated | Code availability: "The EEG tasks were originally optimized to capture ERP components of interest." (source: isbell 2025)<br>Methods, EEG tasks: "The active visual oddball, flanker, and visual search tasks were directly adopted from the ERP CORE task battery" (source: isbell 2025)<br>The paper says the tasks were optimized to capture ERP components of interest and that this one was taken from ERP CORE, but does not name the component. From outside knowledge of ERP CORE (not a listed source), the component this task was built for is the N2pc. |
| Button responses (top or bottom gap) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." (source: isbell 2025) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention) | catalog |  |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention) | catalog |  |

### Participants and recording

**Participants:** n = 72. participants.tsv lists the visual search task for 72 participants, all with sessions on or before 2023-06-16, the end of this paper's data collection; the data descriptor says 73 had the chance to do it and 1 disclosed color-blindness after the session started. This paper does not report on the task.

**Recorded:** EEG, EOG

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule competitor | `salient_distractor` | A distractor elsewhere in the display, as conspicuous as the target and carrying the response feature, that calls for a different response on some trials; here the square of the other pop-out color in the opposite visual field. The class is defined by a competitor that is not adjacent to the target and is singled out by salience rather than by position; another member is a search display with two color singletons in which the participant reports the one of the instructed color (the ERP CORE N2pc task, Kappenman 2021). `neighbouring_items` is for items next to the target, as in a flanker display. No candidate in data/vocabulary_candidates.json is the same idea; the same gap was named for the ERP CORE paper model. | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field." (source: isbell 2025)<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." (source: isbell 2025) |

### Game model limits

What competes with the target is the square of the other color, as salient as the target and in the opposite half of the screen, with its own top or bottom gap, so that on some trials it calls for the other button. The model has no competitor value for this, since neighbouring items are the ones next to the target, and gives none (proposed value of the rule competitor: salient_distractor).

### Notes

This paper does not describe this task. participants.tsv of the dataset (column EEG_Tasks) lists it for participants of the COCOA project whose sessions fall in this paper's data collection period, and the same laboratory's data descriptor (Isbell et al. 2025) describes it and says the dataset adds it to the tasks of this paper; it is modeled from the descriptor, so every quotation is from there. Not stated in the descriptor: how the target color is shown at the start of a block, the eccentricity of the squares, the response deadline, any instruction about speed or accuracy, feedback, and practice. With 8 blocks and each color the target with probability .5, each color is presumably the target for 4 blocks (computed, not stated). The descriptor warns that saccades toward the target are present for some participants. Dataset: participants.tsv line 44 (sub-043) notes 'Did not complete VS.'; line 36 (sub-035) notes major drift in FL and VS. No dataset file contradicts the descriptor on this task. The viewing distance is 65 cm in the 2025 data descriptor and 95 cm in Isbell 2024, whose collection period these recordings fall in; which one applied to these participants is not known. Sizes are given in degrees of visual angle in both papers, so the settings do not depend on it. Timing: stimulus duration 500 ms; between trials 900-1100 ms.

## Flanker

A row of five arrowheads appears; the participant presses the left-hand or right-hand button for the direction of the central one, while the four flanking arrowheads point the same way or the opposite way. After each block a message asks for more speed or more accuracy if the error rate is too low or too high.

**In the study:** Not described in this paper; recorded in the same session as the oddball tasks for the participants of one project, as participants.tsv shows. Modeled from the 2025 data descriptor. See `sessions`.

**In the dataset:** [on005863](https://nemar.org/dataexplorer/detail?dataset_id=on005863) `flanker`

### Relation to the catalog

**Base form of [Eriksen Flanker Task](../tasks/hedtsk_eriksen_flanker.md).** The arrow form with no neutral flankers. The computed differences are the gamepad, the randomly intermixed trial types and the block feedback on error rate, none of which changes the job.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025)<br>Each array calls for a response under an instructed rule, which depends only on the central arrowhead. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a> | neighbouring items | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." (source: isbell 2025) |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | No cue before the array is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025)<br>The response depends on the central arrowhead alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025) |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025)<br>The participant says which direction the central arrowhead points. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025) |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | assumed | No change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds." (source: isbell 2025) |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025)<br>Every array has a central arrowhead to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" (source: isbell 2025)<br>The 2025 data descriptor does not mention pay or rewards. Isbell 2024 (Method, Participants) says the participants of its collection period, the ones who did this task, were paid cash for taking part, not for performance. The message after a block asks for more speed or more accuracy only to keep the error rate between 10 and 20%; it does not put one of the two first for the task, and nothing is won or lost. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025) |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | symbols | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025)<br>Arrowheads. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025)<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm." (source: isbell 2025)<br>The paper names a Logitech game controller, a hand-held gamepad, for the responses and a Dell LCD monitor for the visual stimuli. The flanker section says only that a button is pressed with the left or right hand; the general methods give the game controller for all tasks. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | inferred | Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized." (source: isbell 2025)<br>The array and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The four combinations of direction and congruency are randomized within the run (stated). |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | open (not compared) | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" (source: isbell 2025)<br>At the end of each block a message reports, in effect, whether the block's error rate was too low or too high. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years." (source: isbell 2025)<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)" (source: isbell 2025)<br>Adults aged 18 to 30, recruited to match the age range of the ERP CORE study; no participant group is defined by a diagnosis. |

### Settings and material

**Material:** A horizontal row of five arrowheads pointing left or right, the central one the target, centered on a fixation point.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | .5 | proportion of congruent trials | stated | Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 4 | arrowheads | inferred | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025)<br>Five arrowheads, the central one the target, leave four flankers. |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 1 x 1 | degrees of visual angle (each arrowhead) | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 400, in 10 blocks | trials | stated | Methods, EEG tasks, Flanker: "The task consisted of 400 trials, divided into 10 blocks." (source: isbell 2025) |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | error rate below 10% or above 20% in a block | percent errors | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" (source: isbell 2025)<br>The feedback message after a block depends on the block's error rate crossing these levels. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task aloud, then in writing on the screen, and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen." (source: isbell 2025)<br>Methods, EEG tasks: "In each visual task, there was a white fixation point (0.15° visual angle) at the center of the screen. Participants were asked to keep looking at this point throughout the task." (source: isbell 2025) |
| 2 | An array of five arrowheads appears for 200 ms, centered on the fixation point; the flankers point the same way as the central arrowhead on half the trials and the opposite way on the other half. | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." (source: isbell 2025) |
| 3 | The participant presses a button with the left or the right hand to match the direction of the central arrowhead. | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." (source: isbell 2025)<br>Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." (source: isbell 2025) |
| 4 | The next array comes 1200 to 1400 ms later; 400 trials in 10 blocks. | stated | Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The task consisted of 400 trials, divided into 10 blocks." (source: isbell 2025) |
| 5 | At the end of each block the message 'Try to respond a bit faster.' appears if the block's error rate was below 10%, and 'Try to respond more accurately.' if it was above 20%. | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" (source: isbell 2025) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Flanker congruency: congruent, incongruent | stated | Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized." (source: isbell 2025) |
| Direction of the central arrowhead: left, right | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized." (source: isbell 2025) |

| Measurement | Basis | Evidence |
|---|---|---|
| Error-related neural responses | stated | Methods, EEG tasks, Flanker: "The task was optimized to elicit error-related neural responses" (source: isbell 2025)<br>The paper does not name the component. From outside knowledge of ERP CORE (not a listed source), it is the ERN. |
| Button responses and their accuracy (error rate per block) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." (source: isbell 2025)<br>Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" (source: isbell 2025) |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | coder | Methods, EEG tasks, Flanker: "The task was optimized to elicit error-related neural responses" (source: isbell 2025)<br>The paper says the task was optimized to elicit error-related neural responses; error detection is the process those responses are usually taken to reflect. |

### Participants and recording

**Participants:** n = 73. participants.tsv lists the flanker task for 73 participants, all with sessions on or before 2023-06-16, the end of this paper's data collection. This paper does not report on the task.

**Recorded:** EEG, EOG

### Notes

This paper does not describe this task. participants.tsv of the dataset (column EEG_Tasks) lists it for participants of the COCOA project whose sessions fall in this paper's data collection period, and the same laboratory's data descriptor (Isbell et al. 2025) describes it and says the dataset adds it to the tasks of this paper; it is modeled from the descriptor, so every quotation is from there. Not stated in the descriptor: the response deadline, which buttons of the controller were used, any instruction about speed or accuracy, the message when the error rate is between 10 and 20%, and practice. Dataset: participants.tsv line 2 (sub-001) notes 'EOEC part of FL (starts around 10 secs and ends around 2:15)', which suggests an eyes-open and eyes-closed recording at the start of that participant's flanker file; neither paper mentions one. participants.tsv line 74 (sub-073) notes that the flanker task was ended early by researcher error. The viewing distance is 65 cm in the 2025 data descriptor and 95 cm in Isbell 2024, whose collection period these recordings fall in; which one applied to these participants is not known. Sizes are given in degrees of visual angle in both papers, so the settings do not depend on it. Timing: stimulus duration 200 ms; between trials 1200-1400 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Passive auditory oddball: 1 answers are still `assumed`
- Passive auditory oddball: 3 differences from the base form of hedtsk_mismatch_negativity
- Passive auditory oddball:   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- Passive auditory oddball:   facet stimulus_type: ['tones', 'video'], catalog ['tones']
- Passive auditory oddball:   facet task_io_device: ['computer_screen', 'headphones'], catalog ['headphones']
- Active visual oddball: 2 differences from the base form of hedtsk_oddball
- Active visual oddball:   rule response_demand: 'always_respond', catalog 'withhold_on_some'
- Active visual oddball:   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Simple visual search: 1 answers are still `assumed`
- Simple visual search: 1 answers have no value that fits
- Simple visual search: 4 differences from the base form of hedtsk_visual_search
- Simple visual search:   rule rule_asks: 'classify', catalog 'detect'
- Simple visual search:   facet stimulus_type: ['shapes'], catalog ['letters', 'shapes']
- Simple visual search:   facet task_io_device: ['computer_screen', 'handheld_controller'], catalog ['computer_screen', 'keys_or_buttons']
- Simple visual search:   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials', 'interleaved_trials']
- Flanker: 1 answers are still `assumed`
- Flanker: 2 differences from the base form of hedtsk_eriksen_flanker
- Flanker:   facet task_io_device: ['computer_screen', 'handheld_controller'], catalog ['computer_screen', 'keys_or_buttons']
- Flanker:   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
