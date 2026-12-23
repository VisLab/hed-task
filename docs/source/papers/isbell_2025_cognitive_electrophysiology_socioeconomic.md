# Isbell et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-07 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Isbell, E., Peters, A. N., Richardson, D. M., &amp; Rodas De León, N. E. (2025). Cognitive Electrophysiology in Socioeconomic Context in Adulthood. Scientific Data, 12(1), 841.

**Paper:** DOI [10.1038/s41597-025-05209-z](https://doi.org/10.1038/s41597-025-05209-z); [full text read](https://doi.org/10.1038/s41597-025-05209-z)

**Datasets:** NEMAR [on006018](https://nemar.org/dataexplorer/detail?dataset_id=on006018); OpenNeuro [ds006018](https://openneuro.org/datasets/ds006018)

**Model file:** `data/paper_models/isbell_2025_cognitive_electrophysiology_socioeconomic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-07): The published data descriptor (Scientific Data); full text extracted from the PDF. There is no supplement; the paper points to the ERP CORE experiment control files on OSF for the tasks, which were not read.
- **dataset readme** (dataset file; full text, 2026-12-07): Dataset on006018 (OpenNeuro ds006018), README.md: data description, EEG recording, notes, references. It does not describe the tasks.
- **dataset participants** (dataset file; full text, 2026-12-07): Dataset on006018, participants.tsv: one row per participant with task availability, missingness reasons, the task list, the data collection log (EEG_Issues), noisy channels and questionnaire answers. Read by script for counts and the log entries.
- **dataset participants json** (dataset file; full text, 2026-12-07): Dataset on006018, participants.json: the description of each column of participants.tsv.

**Tasks modeled:** Passive auditory oddball, Active visual oddball, Simple visual search, Flanker

## Session structure

**recording session.** One session per participant in a sound-attenuated booth: the EEG tasks the participant's project included (any of the passive auditory oddball, the active visual oddball, the simple visual search and the flanker task), each recorded in its own file, with a break offered between tasks; then the questionnaires on socioeconomic status. Participants came from several projects, so not everyone did every task: 117 had the chance to do the auditory oddball, 100 the visual oddball, and 73 the visual search and flanker tasks.

**Order of the parts:** not stated. Methods, Participants: "some participants had the opportunity to complete certain tasks but not others due to the design of the ongoing projects." Methods, Participants: "For auditory oddball, 117 participants had the opportunity to complete the task. EEG data were missing for 3 participants due to equipment error (trigger code or headphone malfunction)." Methods, Participants: "For visual oddball, 100 participants had the opportunity to complete the task. EEG data were missing for 1 participant due to a participant-related issue (early departure)." Methods, Participants: "For flanker and visual search, 73 participants had the opportunity to complete the tasks. Across these participants, no EEG data were missing in the flanker task" Methods, Participants: "The participants completed each EEG task only once" Methods, EEG tasks: "Participants were seated on a comfortable chair in a sound-attenuated recording booth and were offered to take a break in between tasks." Methods, EEG recording: "EEG files were recorded for each task separately." Methods, Sociodemographic and individual indicators: "To prevent participants from considering their childhood and adulthood socioeconomic conditions before or during the tasks, we administered the SES questionnaires only after the EEG tasks were completed." Technical Validation: "trained researchers constantly monitored EEG waves on a separate monitor during the entire session." Methods, Sociodemographic and individual indicators: "The dataset includes participant age, gender (open-ended), handedness, and highest level of education." Methods, Objective childhood family SES: "we asked participants to think back to when they were 10 years old and answer questions about their parents/legal guardians." Methods, Subjective social status in childhood: "Subjective social status in childhood was measured with an adapted version of the MacArthur Scale of Subjective Social Status" Methods, Food security: "We used the six-item short form of the United States Department of Agriculture Household Food Security Survey Module" Methods, Home and neighborhood characteristics: "This survey included 8 items selected from the Adult Wellbeing subsection of the SIPP administered by the United States Census Bureau" Methods, Language background: "A subset of participants completed the Language and Social Background Questionnaire (LSBQ)" Methods, Attention-Deficit/Hyperactivity Disorder (ADHD) symptoms: "was used to assess symptoms consistent with ADHD in adults. This scale consists of 18 DSM-IV-TR criteria." participants.tsv lines 118-121 (sub-117 to sub-120), EEG_Issues: "Practice trials for VO not included in recording." (source: dataset participants) Methods, Participants: "To provide the largest sample size, we included all participants who completed the childhood and adulthood SES surveys and at least one of the EEG tasks of interest." participants.json line 25, PassiveAuditoryOddballEEG_missingness_reason: "categories include: task not administered, experimenter error, participant-related issue" (source: dataset participants json) participants.tsv line 13 (sub-012), PassiveAuditoryOddballEEG_missingness_reason and EEG_Issues: "Experimenter error" (source: dataset participants) participants.tsv line 20 (sub-019), EEG_Issues: "Did not complete TONE (due to headphone error). Researcher fixed the headphone error for future data collection after the session." (source: dataset participants) participants.tsv line 56 (sub-055), EEG_Issues: "TONE data was not collected due to a headphone error that could not be resolved during the session (sounds were not playing)." (source: dataset participants) participants.tsv line 85 (sub-084), EEG_Issues: "Videos and sounds stopped playing in the middle of the TONE task. Task was restarted and data was overwritten with the non-interupted version. At this point, the E-prime software is and will be used to run TONE moving forward." (source: dataset participants) participants.tsv line 127 (sub-126), EEG_Issues: "VO not collected due to lack of time during session." (source: dataset participants) participants.tsv line 13 (sub-012), EEG_Issues: "1) EOEC part of FL (starts around 10 secs and ends around 2:15)." (source: dataset participants) participants.tsv line 74 (sub-073), EEG_Issues: "FL was ended early due to researcher error (around the 9 minute mark)." (source: dataset participants) README.md line 6, Data Description: "as well as SES indicators in adulthood, such as educational attainment, individual and household income, food security, and home and neighborhood characteristics." (source: dataset readme) README.md line 15, Notes: "Date of birth and date of session were used to compute age in years, which is included in the dataset." (source: dataset readme) participants.json lines 69-79, NumBadChannels_Flanker and NumBadChannels_VisualSearch: "Total number of bad channels identified for the Visual Search task" (source: dataset participants json) The paper says the SES questionnaires came only after the EEG tasks, but gives no order for the EEG tasks themselves, and does not say when the ADHD and language questionnaires were given. The task list in participants.tsv (EEG_Tasks) always names the tasks in the same order, but it is a list of what was done, not a record of the order. The dataset files are cited for what they add or say differently: the data collection log in participants.tsv mentions practice trials for the visual oddball, an eyes-open and eyes-closed segment in one flanker file, a switch to E-prime for the auditory task, and missingness reasons worded differently from the paper; the README says income and age in years are included, which the paper says were removed or binned; participants.json swaps the descriptions of the flanker and visual search noisy-channel columns. These are listed in the notes of the tasks concerned.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | passive auditory oddball with a silent cartoon | modeled below: **Passive auditory oddball** | About 3.5 minutes; in the projects that included it (117 participants). |
| 2 | active visual oddball with letters | modeled below: **Active visual oddball** | 200 trials in 5 blocks; in the projects that included it (100 participants). participants.tsv lines 118-121 mention practice trials, which the paper does not. |
| 3 | simple visual search for the gap in a colored square | modeled below: **Simple visual search** | 320 trials in 8 blocks; in the projects that included it (73 participants). |
| 4 | arrow flanker task | modeled below: **Flanker** | 400 trials in 10 blocks; in the projects that included it (73 participants). |
| 5 | sociodemographic survey (age, gender, handedness, education, employment, income) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the EEG tasks. |
| 6 | retrospective childhood family SES (education of parents or guardians at age 10) and the MacArthur ladder of subjective social status in childhood | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the EEG tasks. |
| 7 | six-item USDA household food security short form | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the EEG tasks. |
| 8 | home and neighborhood characteristics (8 SIPP items) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the EEG tasks. |
| 9 | Language and Social Background Questionnaire (LSBQ) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | A subset of participants (82); when it was given is not stated. |
| 10 | WHO Adult ADHD Self-Report Scale (ASRS-V1.1), 18 items | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | When it was given is not stated. |

## Passive auditory oddball

The participant watches a silent cartoon (Pingu) on the monitor and is told to ignore the tones played over headphones. Most tones are louder standards; one in five is a quieter deviant. Nothing is asked about the tones.

**In the study:** One of up to four EEG tasks in one session; 117 of the 127 participants had the chance to do it. See `sessions`.

**In the dataset:** [on006018](https://nemar.org/dataexplorer/detail?dataset_id=on006018) `auditoryoddball`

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
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | inferred | Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor."<br>The participant is told to disregard the tones and no response is collected, so nothing is judged or chosen; the EEG reaction to the tones is the measure. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | none | stated | Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor."<br>The participant is told to disregard the sounds; the vocabulary's `none` covers material the player is told to ignore. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper says nothing about pay or any reward for performance, and nothing is won or lost in the task as described. |
| Phases | none | none | inferred | Methods, EEG tasks, Passive auditory oddball: "the task began with 15 frequent tones."<br>An opening run of 15 standard tones lets the auditory system habituate; it is part of the stream, not a phase with its own job. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor."<br>Auditory for the tones; visual for the silent cartoon that runs throughout. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>** | tones (differs) | stated | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "Therefore, we shortened the task duration (approximately 3.5 minutes long) and replaced the video with a child-friendly cartoon, “Pingu” the penguin."<br>The tones are the measured stream; the cartoon is a video that plays for the whole task. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | stated | Methods, EEG tasks: "The auditory stimuli were presented via Bose over-ear noise-canceling headphones."<br>Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor."<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm."<br>Tones through over-ear headphones; the cartoon on the computer monitor. No response device is used. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "Interstimulus intervals jittered between 450–550 milliseconds."<br>With no response the pace is set by the program: 100 ms tones separated by jittered intervals. Standards and deviants are mixed in one stream, which is one condition stream rather than intermixed task conditions. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years."<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)"<br>Adults aged 18 to 30, the age range of the original ERP CORE study. Self-reported ADHD symptoms were collected but no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Standard tones at 80 dB and rare deviant tones at 70 dB, each 100 ms, through headphones, while a silent Pingu cartoon plays on the monitor.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | .2 | proportion of trials that are deviants | stated | Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 80 | dB (standard tone) | stated | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 70 | dB (deviant tone) | stated | Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds." |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | deviant 10 dB quieter than the standard; otherwise the same tone | dB | inferred | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "we avoided any other changes to the original ERP CORE1 task (i.e., the ratio of frequent to rare tones and the tones themselves were kept constant)."<br>Both tones last 100 ms and the paper gives only loudness as their difference, so the deviant differs by intensity alone. The paper does not give the tone frequency. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 350 | trials | stated | Methods, EEG tasks, Passive auditory oddball: "Participants were presented with a total of 350 trials."<br>Methods, EEG tasks, Passive auditory oddball: "the task began with 15 frequent tones."<br>The paper gives 350 trials in total. The task opens with 15 standards; whether they are among the 350 is not stated. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 3.5 | minutes | stated | Methods, EEG tasks, Passive auditory oddball: "Therefore, we shortened the task duration (approximately 3.5 minutes long) and replaced the video with a child-friendly cartoon, “Pingu” the penguin." |

### Combined games

- experience passively, throughout. The participant watches a silent cartoon for the whole run; the tones, which are measured, are the stream to be ignored.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told aloud, then in writing on the screen, that sounds will play through the headphones and that they are to be disregarded while watching a silent video. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor." |
| 2 | A silent Pingu cartoon plays on the monitor for the whole task. | stated | Methods, EEG tasks, Passive auditory oddball: "Therefore, we shortened the task duration (approximately 3.5 minutes long) and replaced the video with a child-friendly cartoon, “Pingu” the penguin."<br>Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor." |
| 3 | The task opens with 15 standard tones. | stated | Methods, EEG tasks, Passive auditory oddball: "the task began with 15 frequent tones." |
| 4 | Tones of 100 ms follow one another with a jittered interval of 450 to 550 ms: 80% standard tones at 80 dB and 20% deviant tones at 70 dB, 350 trials in about 3.5 minutes. | stated | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "Interstimulus intervals jittered between 450–550 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "Participants were presented with a total of 350 trials."<br>Methods, EEG tasks, Passive auditory oddball: "Therefore, we shortened the task duration (approximately 3.5 minutes long) and replaced the video with a child-friendly cartoon, “Pingu” the penguin." |
| 5 | The participant makes no response. | inferred | Methods, EEG tasks, Passive auditory oddball: "Participants were informed that they would hear sounds through the headphones and were instructed to disregard them while watching a silent video presented on the computer monitor."<br>The participant is told to disregard the sounds and no response is described. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Tone: standard (80 dB, p = .8), deviant (70 dB, p = .2) | stated | Methods, EEG tasks, Passive auditory oddball: "In this task, the frequent (standard) tone appeared in 80% of trials, presented at 80 dB for 100 milliseconds."<br>Methods, EEG tasks, Passive auditory oddball: "The rare (oddball) tone occurred in the remaining 20% of trials, presented at 70 dB for 100 milliseconds." |

| Measurement | Basis | Evidence |
|---|---|---|
| Mismatch negativity (MMN) to the deviant tones | stated | Methods, EEG tasks, Passive auditory oddball: "The ERP CORE passive auditory oddball task was originally designed to elicit the MMN ERP component"<br>Methods, EEG tasks, Passive auditory oddball: "Similar to the ERP CORE task, the modified version used in our dataset also successfully elicited a robust MMN component" |
| Continuous EEG for analyses beyond ERPs, such as spectral analyses | stated | Background &amp; Summary: "The dataset provides full continuous EEG recordings for each task, providing opportunities for analyses beyond ERPs, such as spectral analyses and spectral parameterization approaches." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog |  |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | catalog |  |
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 114. 117 of the 127 young adults (18-30 years; recruited on a university campus and in the community of Merced County, California) had the chance to do the task; data are missing for 3 because of equipment error (trigger code or headphone malfunction). participants.tsv gives 'Experimenter error' as the reason for those 3.

**Recorded:** EEG, EOG

### Game model limits

The rule of Experience passively says only that the player is given nothing to do with what is presented, and the list of answers that nothing is asked, so the model does not say that the tones form an oddball series, with frequent standards and a rare, quieter deviant; that is only in the settings and the manipulations. Watching the silent cartoon is a second game run throughout, and that the tones are the stream to be ignored is only in its note.

### Notes

Not stated in the paper: the tone frequency (the paper says the tones were those of ERP CORE), whether the 15 opening standards are among the 350 trials, the constraint on successive deviants, practice, and any question after the task. The catalog's `hed_pitch_perception` is left out because the deviant differs in loudness, not pitch. Dataset disagreements: participants.tsv lines 13, 20 and 56 (sub-012, sub-019, sub-055) give the reason for the 3 missing recordings as 'Experimenter error', and participants.json line 25 lists 'experimenter error' as a category, where the paper says equipment error (trigger code or headphone malfunction); the log for sub-019 and sub-055 names a headphone error. participants.tsv line 85 (sub-084) says that after a playback failure 'the E-prime software is and will be used to run TONE moving forward', where the paper says the tasks were run with Presentation. Timing: stimulus duration 100 ms; between stimuli 450-550 ms.

## Active visual oddball

Letters A to E appear one at a time in the center of the screen. In each block one letter is the target; the participant presses 'up' on a game controller for the target and 'down' for any other letter.

**In the study:** One of up to four EEG tasks in one session; 100 of the 127 participants had the chance to do it. See `sessions`.

**In the dataset:** [on006018](https://nemar.org/dataexplorer/detail?dataset_id=on006018) `visualoddball`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** The Visual Oddball variant with letters, but every letter is answered (one button for targets, another for non-targets) where the base form withholds on non-targets, the target letter changes by block, and responses are on a gamepad.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>Each letter calls for a response under an instructed rule (target or non-target), and the answer depends only on the letter shown and the block's target. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented."<br>A single letter is shown; nothing else competes with it. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | No cue before each letter is described; the target letter is set for a whole block (see manipulations). |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)."<br>The answer depends on the letter shown and the block's target, which is part of the rule; no earlier item is compared. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>One button for targets and another for non-targets, so every letter is answered. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>The question asked of each letter is whether it is the target; with two buttons it is close to `classify`, but `detect` is kept, as in the catalog. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)."<br>Methods, EEG tasks, Active visual oddball: "Each letter functioned as a target in one experimental block and as a non-target in the remaining 4 blocks."<br>The rule is the same throughout; which letter is the target changes from block to block, which is a change of target under the same rule and is recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented."<br>Methods, EEG tasks, Active visual oddball: "Each letter was presented for 200 milliseconds."<br>Methods, EEG tasks, Active visual oddball: "The interstimulus interval was 1200–1400 milliseconds." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper says nothing about pay or any reward for performance, and nothing is won or lost in the task as described. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | open (not compared) | stated | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented."<br>Methods, EEG tasks, Active visual oddball: "The letters were presented in the Geneva font and covered a visual angle of 2.5 × 2.5°." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller."<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm."<br>The paper names a Logitech game controller, a hand-held gamepad, for the responses and a Dell LCD monitor for the visual stimuli. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, EEG tasks, Active visual oddball: "Each letter was presented for 200 milliseconds."<br>Methods, EEG tasks, Active visual oddball: "The interstimulus interval was 1200–1400 milliseconds."<br>Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)."<br>Methods, EEG tasks, Active visual oddball: "The task consisted of 200 trials, divided into 5 blocks."<br>Methods, EEG tasks, Active visual oddball: "Each letter functioned as a target in one experimental block and as a non-target in the remaining 4 blocks."<br>The letter and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The target letter is blocked (stated). Target and non-target letters are mixed within a block, but as in the auditory oddball that is the oddball's stimulus class in one stream, not intermixed task conditions, so `interleaved_trials` is not given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years."<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)"<br>Adults aged 18 to 30, the age range of the original ERP CORE study. Self-reported ADHD symptoms were collected but no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Single capital letters A to E in Geneva font on a medium gray background, one of which is the target in a given block.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | .2 | proportion of trials | stated | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200, in 5 blocks | trials | stated | Methods, EEG tasks, Active visual oddball: "The task consisted of 200 trials, divided into 5 blocks." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 5 | letters | stated | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented." |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 2.5 x 2.5 | degrees of visual angle | stated | Methods, EEG tasks, Active visual oddball: "The letters were presented in the Geneva font and covered a visual angle of 2.5 × 2.5°." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task aloud, then in writing on the screen, and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks: "In each visual task, there was a white fixation point (0.15° visual angle) at the center of the screen. Participants were asked to keep looking at this point throughout the task." |
| 2 | Each block has one target letter; each of the five letters is the target in one block, and the block order is randomized for each participant. | stated | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)."<br>Methods, EEG tasks, Active visual oddball: "Each letter functioned as a target in one experimental block and as a non-target in the remaining 4 blocks."<br>Methods, EEG tasks, Active visual oddball: "Block order was randomized for each participant." |
| 3 | A letter (A, B, C, D or E) appears for 200 ms. | stated | Methods, EEG tasks, Active visual oddball: "On each trial, a single capitalized letter (A, B, C, D, or E) was presented."<br>Methods, EEG tasks, Active visual oddball: "Each letter was presented for 200 milliseconds." |
| 4 | The participant presses 'up' on the game controller if it is the target and 'down' if it is not. | stated | Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller." |
| 5 | The next letter comes 1200 to 1400 ms later; 200 trials in 5 blocks. | stated | Methods, EEG tasks, Active visual oddball: "The interstimulus interval was 1200–1400 milliseconds."<br>Methods, EEG tasks, Active visual oddball: "The task consisted of 200 trials, divided into 5 blocks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Letter category: target (p = .2), non-target (p = .8) | stated | Methods, EEG tasks, Active visual oddball: "One letter was the target for a given block (20% of trials, i.e., rare/oddball stimuli), and the other 4 letters were non-targets (80% of trials, i.e., frequent/standard stimuli)." |
| Target letter: A, B, C, D, E, one per block | stated | Methods, EEG tasks, Active visual oddball: "Each letter functioned as a target in one experimental block and as a non-target in the remaining 4 blocks." |

| Measurement | Basis | Evidence |
|---|---|---|
| A well-established ERP index captured by the task (the component is not named in the paper) | stated | Background &amp; Summary: "two well-established ERP indices of brain functioning in adulthood, captured in the passive auditory oddball and active visual oddball tasks"<br>Methods, EEG tasks: "The active visual oddball, flanker, and visual search tasks were directly adopted from the ERP CORE task battery"<br>The paper calls the response of this task a well-established ERP index and says the task was taken from ERP CORE, but it does not name the component. From outside knowledge of ERP CORE (not a listed source), the component this task was built for is the P3. |
| Button responses (target or non-target) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Active visual oddball: "Participants were instructed to indicate whether the stimulus presented was a target or non-target, using the “up” button press for targets and the “down” button press for non-targets, on the game controller." |
| Continuous EEG for analyses beyond ERPs, such as spectral analyses | stated | Background &amp; Summary: "The dataset provides full continuous EEG recordings for each task, providing opportunities for analyses beyond ERPs, such as spectral analyses and spectral parameterization approaches." |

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

**Participants:** n = 99. 100 of the 127 young adults (18-30 years) had the chance to do the task; data are missing for 1 because of a participant-related issue (early departure).

**Recorded:** EEG, EOG

### Notes

Not stated in the paper: how the target letter is announced at the start of a block, the response deadline, any instruction about speed or accuracy, feedback, and practice. The paper does not name the P3; it calls the measures of this task and the auditory one well-established ERP indices. Dataset: participants.tsv lines 118-121 (sub-117 to sub-120) note 'Practice trials for VO not included in recording', so there were practice trials, which the paper does not mention. participants.tsv line 127 (sub-126) gives the reason for the one missing recording as 'VO not collected due to lack of time during session', where the paper says early departure. Timing: stimulus duration 200 ms; between trials 1200-1400 ms.

## Simple visual search

Each display has 24 small outlined squares, 12 on each side of the screen; one square on each side is colored, blue on one side and pink on the other. The participant presses 'up' if the square of the block's target color has its gap at the top and 'down' if at the bottom.

**In the study:** One of up to four EEG tasks in one session; 73 of the 127 participants had the chance to do it. See `sessions`.

**In the dataset:** [on006018](https://nemar.org/dataexplorer/detail?dataset_id=on006018) `visualsearch`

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
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>Each display calls for a response under an instructed rule about the square of the target color; nothing has to be kept from earlier displays. |
| Rule: *What competes with the correct response?* | no value fits | neighbouring items | inferred | Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently."<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials."<br>The black squares have left or right gaps, which call for no response since the buttons are for a top or a bottom gap. What competes is the square of the other color: as salient as the target, always in the opposite visual field, and with its own top or bottom gap, so on some trials it calls for the other button. `neighbouring_items` is for items next to the target; no value fits. See not_in_vocabulary. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)."<br>No cue comes before each display; the target color is given at the start of each block (see manipulations). |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | The response depends on the display and the block's target color, which is part of the rule. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>Every display holds a target square, and one of two buttons is pressed for its gap. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>The participant says which gap (top or bottom) the target square has: a feature of the target, not whether it is there (it always is) or where it is. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)."<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants."<br>The rule is the same throughout; the target color is given per block, which is a change of target under the same rule and is recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)."<br>Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds."<br>Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials."<br>A blue and a pink square appear in every display, so the square of the target color is always there to be judged. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper says nothing about pay or any reward for performance, and nothing is won or lost in the task as described. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | shapes, letters (differs) | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)."<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Outlined squares with a gap on one side. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller."<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm."<br>The paper names a Logitech game controller, a hand-held gamepad, for the responses and a Dell LCD monitor for the visual stimuli. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, interleaved trials (differs) | inferred | Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds."<br>Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds."<br>Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)."<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials."<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>The display and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The target color is set per block (stated); the side of the target and its gap vary from trial to trial within a block (stated). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years."<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)"<br>Adults aged 18 to 30, the age range of the original ERP CORE study. Self-reported ADHD symptoms were collected but no participant group is defined by a diagnosis. |

### Settings and material

**Material:** Displays of 24 outlined squares, 11 black squares with a left or right gap and one blue or pink square with a top or bottom gap in each visual field.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 24, 12 per visual field | squares | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 23 | squares | inferred | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)."<br>Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently."<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Counted: 22 black squares and the square of the color that is not the target. |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 0.45 x 0.45, gap 0.3 | degrees of visual angle | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320, in 8 blocks | trials | stated | Methods, EEG tasks, Simple visual search: "The task consisted of 320 trials, divided into 8 blocks." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task aloud, then in writing on the screen, and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks: "In each visual task, there was a white fixation point (0.15° visual angle) at the center of the screen. Participants were asked to keep looking at this point throughout the task."<br>Methods, EEG tasks, Simple visual search: "each participant was instructed at the beginning of the task to maintain fixation to the fixation point and the fixation point was visible throughout the task" |
| 2 | At the start of each block the participant is given the target color, pink or blue; the order of the target colors is counterbalanced across participants. | stated | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)."<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants." |
| 3 | A display of 24 squares, 12 in each visual field, appears for 500 ms: in each field 11 black squares with a left or right gap and one colored square with a top or bottom gap, the blue and the pink square on opposite sides. | stated | Methods, EEG tasks, Simple visual search: "On each trial, 24 outlined squares (0.45 × 0.45°) with a gap (0.3° visual angle) on one side were presented in the left and right visual fields (i.e., 12 items per visual field)."<br>Methods, EEG tasks, Simple visual search: "In each visual field, there were 11 black squares with a gap opening to the left or right side, determined randomly and independently."<br>Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials."<br>Methods, EEG tasks, Simple visual search: "Each stimuli array was presented for 500 milliseconds." |
| 4 | The participant presses 'up' on the game controller if the square of the target color has its gap at the top and 'down' if at the bottom. | stated | Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." |
| 5 | The next display comes 900 to 1100 ms later; 320 trials in 8 blocks. | stated | Methods, EEG tasks, Simple visual search: "The interstimulus interval was 900–1100 milliseconds."<br>Methods, EEG tasks, Simple visual search: "The task consisted of 320 trials, divided into 8 blocks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target color: blue, pink (by block, order counterbalanced across participants) | stated | Methods, EEG tasks, Simple visual search: "At the beginning of each block, participants were given a target color (pink or blue)."<br>Methods, EEG tasks, Simple visual search: "The target was either the blue or the pink square (0.50 probability) and the order of the targets was counterbalanced across participants." |
| Visual field of the target: left, right (randomized across trials) | stated | Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." |
| Gap of the target: top, bottom | stated | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." |

| Measurement | Basis | Evidence |
|---|---|---|
| The ERP component of interest of the ERP CORE task (the component is not named in the paper) | stated | Code availability: "The EEG tasks were originally optimized to capture ERP components of interest."<br>Methods, EEG tasks: "The active visual oddball, flanker, and visual search tasks were directly adopted from the ERP CORE task battery"<br>The paper says the tasks were optimized to capture ERP components of interest and that this one was taken from ERP CORE, but does not name the component. From outside knowledge of ERP CORE (not a listed source), the component this task was built for is the N2pc. |
| Button responses (top or bottom gap) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Simple visual search: "Participants were instructed to indicate whether the target square had a top or bottom gap, using the “up” button press when the target had a top gap and the “down” button press when the target had a bottom gap, on the game controller." |
| Continuous EEG for analyses beyond ERPs, such as spectral analyses | stated | Background &amp; Summary: "The dataset provides full continuous EEG recordings for each task, providing opportunities for analyses beyond ERPs, such as spectral analyses and spectral parameterization approaches." |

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

**Participants:** n = 72. 73 of the 127 young adults (18-30 years) had the chance to do the task; data are missing for 1, who disclosed color-blindness after the session started.

**Recorded:** EEG, EOG

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule competitor | `salient_distractor` | A distractor elsewhere in the display, as conspicuous as the target and carrying the response feature, that calls for a different response on some trials; here the square of the other pop-out color in the opposite visual field. The class is defined by a competitor that is not adjacent to the target and is singled out by salience rather than by position; another member is a search display with two color singletons in which the participant reports the one of the instructed color (the ERP CORE N2pc task, Kappenman 2021). `neighbouring_items` is for items next to the target, as in a flanker display. No candidate in data/vocabulary_candidates.json is the same idea; the same gap was named for the ERP CORE paper model. | Methods, EEG tasks, Simple visual search: "In addition, either 1 blue (x = 0.28, y = 0.33, 116 cd/m2) or 1 pink square (x = 0.35, y = 0.30, 118 cd/m2), with a gap on either the top or the bottom, was presented in each visual field."<br>Methods, EEG tasks, Simple visual search: "The blue and pink squares were always presented in opposite visual fields. Their location was randomized across trials." |

### Game model limits

What competes with the target is the square of the other color, as salient as the target and in the opposite half of the screen, with its own top or bottom gap, so that on some trials it calls for the other button. The model has no competitor value for this, since neighbouring items are the ones next to the target, and gives none (proposed value of the rule competitor: salient_distractor).

### Notes

Not stated in the paper: how the target color is shown at the start of a block, the eccentricity of the squares, the response deadline, any instruction about speed or accuracy, feedback, and practice. With 8 blocks and each color the target with probability .5, each color is presumably the target for 4 blocks (computed, not stated). The paper warns that the experimenter did not regularly remind participants who moved their eyes toward the target, so saccades are present for some participants. Dataset: participants.json lines 69-79 swap the descriptions of the noisy-channel columns: NumBadChannels_Flanker and BadChannels_Flanker are described as the Visual Search task and NumBadChannels_VisualSearch and BadChannels_VisualSearch as the Flanker task. The values follow the column names: the counts in participants.tsv reproduce the paper's Table 1 for each task. Timing: stimulus duration 500 ms; between trials 900-1100 ms.

## Flanker

A row of five arrowheads appears; the participant presses the left-hand or right-hand button for the direction of the central one, while the four flanking arrowheads point the same way or the opposite way. After each block a message asks for more speed or more accuracy if the error rate is too low or too high.

**In the study:** One of up to four EEG tasks in one session; 73 of the 127 participants had the chance to do it. See `sessions`.

**In the dataset:** [on006018](https://nemar.org/dataexplorer/detail?dataset_id=on006018) `flanker`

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
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>Each array calls for a response under an instructed rule, which depends only on the central arrowhead. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a> | neighbouring items | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | No cue before the array is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target."<br>The response depends on the central arrowhead alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>The participant says which direction the central arrowhead points. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | assumed | No change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds."<br>Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target."<br>Every array has a central arrowhead to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”"<br>The paper says nothing about pay or rewards. The message after a block asks for more speed or more accuracy only to keep the error rate between 10 and 20%; it does not put one of the two first for the task, and nothing is won or lost. |
| Phases | none | none | inferred | No part beyond the blocks of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | symbols | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target."<br>Arrowheads. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>Methods, EEG tasks: "Visual stimuli were displayed on a Dell LCD monitor with a 1280 × 1024 resolution, a 60 Hz refresh rate, and a viewing distance of 65 cm."<br>The paper names a Logitech game controller, a hand-held gamepad, for the responses and a Dell LCD monitor for the visual stimuli. The flanker section says only that a button is pressed with the left or right hand; the general methods give the game controller for all tasks. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | inferred | Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds."<br>Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds."<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized."<br>The array and the interval have set durations; the paper does not say that the program moves on whether or not the participant responds, so the pace is inferred. The four combinations of direction and congruency are randomized within the run (stated). |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | open (not compared) | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”"<br>At the end of each block a message reports, in effect, whether the block's error rate was too low or too high. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "we recruited participants between the ages of 18 and 30 years."<br>Methods, Participants: "The final dataset included 127 participants (Mean age: 21.37 years, SD = 2.60 years)"<br>Adults aged 18 to 30, the age range of the original ERP CORE study. Self-reported ADHD symptoms were collected but no participant group is defined by a diagnosis. |

### Settings and material

**Material:** A horizontal row of five arrowheads pointing left or right, the central one the target, centered on a fixation point.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | .5 | proportion of congruent trials | stated | Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 4 | arrowheads | inferred | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target."<br>Five arrowheads, the central one the target, leave four flankers. |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 1 x 1 | degrees of visual angle (each arrowhead) | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 400, in 10 blocks | trials | stated | Methods, EEG tasks, Flanker: "The task consisted of 400 trials, divided into 10 blocks." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | error rate below 10% or above 20% in a block | percent errors | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”"<br>The feedback message after a block depends on the block's error rate crossing these levels. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant is told the task aloud, then in writing on the screen, and is asked to keep looking at a white fixation point at the center of the screen throughout. | stated | Methods, EEG tasks: "We gave participants verbal instructions at the beginning of each task, which were followed by written instructions displayed on the screen."<br>Methods, EEG tasks: "In each visual task, there was a white fixation point (0.15° visual angle) at the center of the screen. Participants were asked to keep looking at this point throughout the task." |
| 2 | An array of five arrowheads appears for 200 ms, centered on the fixation point; the flankers point the same way as the central arrowhead on half the trials and the opposite way on the other half. | stated | Methods, EEG tasks, Flanker: "On each trial, a horizontal array of 5 arrowheads was presented, centered on a fixation point that was continuously visible throughout the task."<br>Methods, EEG tasks, Flanker: "Each array was presented for 200 milliseconds."<br>Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)." |
| 3 | The participant presses a button with the left or the right hand to match the direction of the central arrowhead. | stated | Methods, EEG tasks, Flanker: "Participants were instructed to press a button with their left or right hand to match the target’s direction."<br>Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses." |
| 4 | The next array comes 1200 to 1400 ms later; 400 trials in 10 blocks. | stated | Methods, EEG tasks, Flanker: "The interstimulus interval was 1200–1400 milliseconds."<br>Methods, EEG tasks, Flanker: "The task consisted of 400 trials, divided into 10 blocks." |
| 5 | At the end of each block the message 'Try to respond a bit faster.' appears if the block's error rate was below 10%, and 'Try to respond more accurately.' if it was above 20%. | stated | Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Flanker congruency: congruent, incongruent | stated | Methods, EEG tasks, Flanker: "In half of the trials, the flanking arrowheads matched the target’s direction (congruent), while in the other half, they pointed in the opposite direction (incongruent)."<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized." |
| Direction of the central arrowhead: left, right | stated | Methods, EEG tasks, Flanker: "Each arrowhead (1 × 1° visual angle) pointed either left or right, with the central arrowhead always serving as the target."<br>Methods, EEG tasks, Flanker: "The combinations of target direction (left vs. right) and flanker type (congruent vs. incongruent) were randomized." |

| Measurement | Basis | Evidence |
|---|---|---|
| Error-related neural responses | stated | Methods, EEG tasks, Flanker: "The task was optimized to elicit error-related neural responses"<br>The paper does not name the component. From outside knowledge of ERP CORE (not a listed source), it is the ERN. |
| Button responses and their accuracy (error rate per block) | stated | Methods, EEG tasks: "A Logitech game controller was used to collect behavioral responses."<br>Methods, EEG tasks, Flanker: "Therefore, to ensure a reasonable amount of error rate, participants received feedback at the end of each block as follows: If the error rate fell below 10%, participants were shown the message: “Try to respond a bit faster.” If the error rate exceeded 20%, participants were shown the message: “Try to respond more accurately.”" |
| Continuous EEG for analyses beyond ERPs, such as spectral analyses | stated | Background &amp; Summary: "The dataset provides full continuous EEG recordings for each task, providing opportunities for analyses beyond ERPs, such as spectral analyses and spectral parameterization approaches." |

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
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | coder | Methods, EEG tasks, Flanker: "The task was optimized to elicit error-related neural responses"<br>The paper says the task was optimized to elicit error-related neural responses; error detection is the process those responses are usually taken to reflect. |

### Participants and recording

**Participants:** n = 73. 73 of the 127 young adults (18-30 years) had the chance to do the task; no data are missing.

**Recorded:** EEG, EOG

### Notes

Not stated in the paper: the response deadline, which buttons of the controller were used, any instruction about speed or accuracy, the message when the error rate is between 10 and 20%, and practice. Dataset: participants.json lines 69-79 swap the descriptions of the Flanker and Visual Search noisy-channel columns (the values follow the column names and match the paper's Table 1). participants.tsv line 13 (sub-012) notes 'EOEC part of FL (starts around 10 secs and ends around 2:15)', which suggests an eyes-open and eyes-closed recording at the start of that participant's flanker file; the paper mentions no such recording. participants.tsv line 74 (sub-073) notes that the flanker task was ended early by researcher error. Timing: stimulus duration 200 ms; between trials 1200-1400 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Passive auditory oddball: 1 answers are still `assumed`
- Passive auditory oddball: 3 differences from the base form of hedtsk_mismatch_negativity
- Passive auditory oddball:   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- Passive auditory oddball:   facet stimulus_type: ['tones', 'video'], catalog ['tones']
- Passive auditory oddball:   facet task_io_device: ['computer_screen', 'headphones'], catalog ['headphones']
- Active visual oddball: 1 answers are still `assumed`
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
