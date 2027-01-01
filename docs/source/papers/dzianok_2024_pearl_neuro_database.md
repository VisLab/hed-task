# Dzianok and Kublik (2024)

:::{warning}
**Draft model.** Coded 2026-12-07 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Dzianok, P., &amp; Kublik, E. (2024). PEARL-Neuro Database: EEG, fMRI, health and lifestyle data of middle-aged people at risk of dementia. Scientific Data, 11(1), 276.

**Paper:** DOI [10.1038/s41597-024-03106-5](https://doi.org/10.1038/s41597-024-03106-5); [full text read](https://doi.org/10.1038/s41597-024-03106-5)

**Datasets:** NEMAR [on004796](https://nemar.org/dataexplorer/detail?dataset_id=on004796); OpenNeuro [ds004796](https://openneuro.org/datasets/ds004796)

**Model file:** `data/paper_models/dzianok_2024_pearl_neuro_database.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-07): The published data descriptor; full text extracted from the PDF. Supplementary Table 1 (impedances) was not obtained; it holds no task methods.
- **dataset readme** (dataset file; full text, 2026-12-07): README.md of dataset on004796 (OpenNeuro ds004796): description of the database and release history with the resting-state marker corrections.
- **dataset sidecar msit** (dataset file; full text, 2026-12-07): task-msit_events.json of dataset on004796: event_type and trial_type levels.
- **dataset sidecar sternberg** (dataset file; full text, 2026-12-07): task-sternberg_events.json of dataset on004796: event_type and trial_type levels.

**Tasks modeled:** Multi-source interference task (dataset label msit), Sternberg memory task (dataset label sternberg), Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest)

## Session structure

**first phase: psychometric session.** One individual meeting in a quiet room with all 192 participants: information and consent, the demographic and health questionnaire, a battery of psychometric tests done on their own except the CVLT, and then a buccal swab for genotyping. Only the 79 invited to the second phase did the EEG and fMRI sessions.

**Order of the parts:** not stated. Methods, Environment, First phase: "Then, a session of psychometric testing was conducted; all tests were completed by the subjects on their own, except for the CVLT test, which required researcher involvement. After the testing session, a buccal swab sample was taken for genetic testing" The paper lists the tests but not the order in which they were given.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic and health questionnaire (with AUDIT) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | Beck Depression Inventory, Rosenberg Self-Esteem Scale, Mini-COPE, NEO-FFI, handedness inventory | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Polish adaptations. |
| 3 | Raven's Progressive Matrices, standard version | not modeled here; catalog task [Matrix Reasoning Task](../tasks/hedtsk_ravens_progressive_matrices.md) | Time limited to 30 minutes. |
| 4 | California Verbal Learning Test | not modeled here | Given by the researcher. Not in the catalog; hedtsk_free_recall is the nearest list-learning task. |
| 5 | buccal swab for APOE and PICALM genotyping | not modeled here | After the tests. |

**second phase: EEG session.** Done in a quiet room, the participant alone in front of a monitor. About half the participants had this session before the fMRI session and half after (31 EEG first, 39 fMRI first), on separate days; blood was taken on yet another day.

**Order of the parts:** fixed. Table 3: "Experimental procedure details: EEG session." Methods, Environment, Second phase: "The tables include the order of each procedure and task and the estimated time." Methods, General information: "An approximately equal number of subjects underwent an EEG session, followed by an fMRI session, and vice versa to avoid a task learning bias in either design" Methods, Environment, Second phase: "During the EEG session, the participant was sitting alone in a quiet room on a comfortable chair in front of a monitor." Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)." README.md, line 42: "the S1 marker indicates the end of the instruction phase—when the participant presses "Enter" to begin a condition (either eyes-open or eyes-closed)." (source: dataset readme) Table 3 gives the order of the parts within the session; the order of the EEG and fMRI sessions was balanced across participants.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | laboratory documents | not modeled here | About 5-15 minutes. |
| 2 | EEG cap preparation | not modeled here | About 60-80 minutes. |
| 3 | resting state, eyes open then eyes closed, in one file | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 4 minutes eyes open, then 6 minutes eyes closed; each condition started by pressing Enter after its instruction, and a sound marks the end. |
| 4 | MSIT instruction and training | not modeled here | About 5-8 minutes; repeated until understood. |
| 5 | MSIT | modeled below: **Multi-source interference task (dataset label msit)** | About 10 minutes, numeric keypad. |
| 6 | Sternberg instruction and training | not modeled here | About 5-8 minutes. |
| 7 | Sternberg memory task | modeled below: **Sternberg memory task (dataset label sternberg)** | About 13 minutes, arrow keys. |
| 8 | CapTrak electrode localization | not modeled here | About 30 minutes. |

**second phase: fMRI session.** Done in a 3 T scanner with goggles for display and a response grip. About half the participants had this session before the EEG session and half after. Dataset disagreement: README.md lines 32-33 list the resting-state protocol with two conditions, eyes open and eyes closed, under both EEG and fMRI, and .nemar/metadata.json says the same; the paper says the fMRI rest was eyes closed only, for 12 minutes.

**Order of the parts:** fixed. Table 4: "Experimental procedure details: fMRI session." Methods, Environment, Second phase: "The tables include the order of each procedure and task and the estimated time." Methods, General information: "An approximately equal number of subjects underwent an EEG session, followed by an fMRI session, and vice versa to avoid a task learning bias in either design" Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes." Table 4 gives the order of the parts within the session.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | laboratory documents and MRI consent | not modeled here | About 5-15 minutes. |
| 2 | preparation in the scanner | not modeled here | About 5-8 minutes. |
| 3 | MSIT instruction and training | not modeled here | About 5-8 minutes. |
| 4 | Sternberg instruction and training | not modeled here | About 5-8 minutes. |
| 5 | resting state, eyes closed | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Instruction about 2-4 minutes, then 12 minutes of eyes-closed rest (Methods, Resting-state session); Table 4 gives about 15 minutes for the recording, which probably includes scanner setup (a guess; the paper does not explain the difference). |
| 6 | MSIT | modeled below: **Multi-source interference task (dataset label msit)** | About 10 minutes, two runs. |
| 7 | Sternberg memory task | modeled below: **Sternberg memory task (dataset label sternberg)** | About 13 minutes. |

## Multi-source interference task (dataset label msit)

Three digits appear in a row, two the same and one different. The participant presses the key whose number is the odd digit, not the key at its position; in congruent trials the other two digits are zeros and the odd digit sits at its own key position, in incongruent trials the other two are digits that name another key and the odd digit is out of place.

**In the study:** Second phase of the study: run in the EEG session and again in the fMRI session, on separate days, after the resting-state recording in EEG and after it in fMRI as well.

**In the dataset:** [on004796](https://nemar.org/dataexplorer/detail?dataset_id=on004796) `msit`

### Relation to the catalog

**New variant of [Eriksen Flanker Task](../tasks/hedtsk_eriksen_flanker.md).** The MSIT (Bush and colleagues) is not in the catalog by name. Its incongruent trials combine two conflicts: the flanking digits name another key, and the odd digit's position conflicts with the position of its key. This is the combination of the Hybrid Simon-Flanker variant of the Eriksen Flanker task (hedvar_eriksen_flanker__hybrid_simon_flanker): the competitor is the neighbouring items, as in every flanker form, with a position conflict added. It differs from that variant in the digits, the three keys whose numbers the digits name (identify rather than classify), the neutral zeros of the congruent trials and the mixed trial order, so it is proposed as a new variant of the Eriksen Flanker task named Multi-Source Interference Task. If the MSIT is wanted as a task of its own, it would be a new task in the conflict and interference family.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Each display calls for one response under a fixed instructed rule (press the value of the unique digit); nothing studied earlier is needed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-neighbouring-items">neighbouring items</a> (nearest value) | neighbouring items | stated | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task (MSIT): "i.e., the target digit location and the response button location are not the same, which prolong reaction times"<br>Methods, Multi-source interference task, list of possible trials: "High-demanding condition, incongruent: contingency-equalized design presenting each unique stimulus"<br>Two sources compete with the correct key on incongruent trials: the two distractor digits next to the target name another key (neighbouring_items), and the target's position in the row favours the key at that position (the Simon-type conflict, which irrelevant_dimension describes). The rule takes one value; neighbouring_items is given, as in the catalog's Hybrid Simon-Flanker variant, and fit is nearest because the positional conflict is left unsaid. The proposed class is in not_in_vocabulary. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Multi-source interference task (MSIT): "A dark, blank screen was displayed during the interstimulus interval."<br>A blank screen comes before each display; no cue is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>The answer depends on the digits on the screen alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Every display has a target digit to report; no trials without a response are described. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a>** | classify (differs) | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>The participant reports which digit is the odd one by pressing the key of its value, which names the item rather than sorting it into a category. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Task details: "There was a short training session before the main experiment, during which the participants could familiarize themselves with the tasks. The training was repeated if the participants answered incorrectly until they understood the instructions."<br>The participant is told the rule and practises it until the instructions are understood. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>The same rule applies throughout; only congruency varies. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Multi-source interference task (MSIT): "The stimuli were displayed on the screen for 1,000 ms, and ISI varied between"<br>Methods, Multi-source interference task (MSIT): "A dark, blank screen was displayed during the interstimulus interval."<br>Each display is shown for 1 s and separated from the next by a blank interval. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Every display calls for the main response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>One of three number keys, 1, 2 or 3, is pressed for every row. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | **3** | 2 (differs) | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, points or speed-accuracy emphasis is mentioned for the MSIT. The cash payment for the second phase is payment for taking part, not a motivator. |
| Phases | none | none | inferred | Training precedes the task but is practice, not a phase of the game; no other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Multi-source interference task (MSIT): "The stimuli were displayed on the screen for 1,000 ms, and ISI varied between"<br>Digits are shown on a screen; no sound is described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>** | symbols (differs) | stated | Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>Methods, Multi-source interference task, list of possible trials: "High-demanding condition, incongruent: contingency-equalized design presenting each unique stimulus"<br>The displays are rows of the digits 0 to 3. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Task details: "Participants responded using a keyboard (Sternberg memory task) and numeric keypad (MSIT) during the EEG session and with a response grip (Smitlab response grip) during the fMRI session."<br>Methods, Task details: "The stimuli were displayed on a monitor during the EEG session and on goggles (VisualSystem HD, NNL, nordicneurolabs inc.) during the fMRI session"<br>In EEG the participant used a numeric keypad and watched a monitor; in fMRI a hand-held response grip with buttons and goggles. The keypad and the grip are keys_or_buttons. The monitor is computer_screen, and so are the MR goggles, which show the same flat image and do not follow the head. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | inferred | Methods, Multi-source interference task (MSIT): "The stimuli were displayed on the screen for 1,000 ms, and ISI varied between"<br>Methods, Multi-source interference task (MSIT): "Maximally 4 trials of the same condition were displayed in a row, and maximally 2 identical stimuli were displayed in a row."<br>Methods, Multi-source interference task (MSIT): "Sixteen sets of predefined stimuli sequences were prepared with the use of the OptimizeX genetic algorithm"<br>Methods, Multi-source interference task (MSIT): "(on average: ~1,804 ms from all sets)"<br>Each display lasts 1 s and the program sets a jittered interval from predefined sequences, so the program sets the pace; the paper does not say that a trial moves on whether or not the participant responds, so fixed_time_trials is inferred. Congruent and incongruent trials are mixed in optimized sequences with at most 4 of one condition in a row. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Background &amp; Summary: "we invited participants between the age of 50 and 63"<br>Methods, General information: "79 participants continued the experiment through its second phase"<br>Participants were 50 to 63 years old, which spans the adults (31-59) and older_adults (60 and over) values. They are healthy carriers or non-carriers of risk alleles, not a diagnosed group, so patients is not listed. |

### Settings and material

**Material:** Rows of three digits in gray on a dark background: congruent rows 100, 020, 003 and incongruent rows such as 221, 233, 131 in which the odd digit is not at its own key position and the two equal digits name another key.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 166 (two runs of 83), balanced between congruent and incongruent | trials | stated | Methods, Multi-source interference task (MSIT): "The task was prepared in two runs, 83 stimuli per each run which lasted for ~4.2 minutes"<br>Methods, Multi-source interference task (MSIT): "therefore the number of trials per condition was also balanced; 166 trials in total; task lasted for ~8.5 minutes in total" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 4.2 per run, about 8.5 in all | minutes | stated | Methods, Multi-source interference task (MSIT): "The task was prepared in two runs, 83 stimuli per each run which lasted for ~4.2 minutes"<br>Methods, Multi-source interference task (MSIT): "therefore the number of trials per condition was also balanced; 166 trials in total; task lasted for ~8.5 minutes in total" |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 0.5 | proportion of trials | stated | Methods, Multi-source interference task (MSIT): "therefore the number of trials per condition was also balanced; 166 trials in total; task lasted for ~8.5 minutes in total"<br>The number of trials per condition was balanced, so half the trials are congruent. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 6 per run of the task: 3 congruent displays and one of 4 sets of 3 incongruent displays, drawn for each individual experiment (per participant or per session, not stated) | displays | inferred | Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>Methods, Multi-source interference task, list of possible trials: "High-demanding condition, incongruent: contingency-equalized design presenting each unique stimulus"<br>Methods, Multi-source interference task, list of possible trials: "For each individual experiment, a set of incongruent stimuli was randomly drawn to avoid a possible contingency learning bias"<br>Three congruent displays are listed, and one of four sets of three incongruent displays was drawn for each individual experiment; the paper does not say whether that means each participant or each session (EEG and fMRI separately). |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the recorded run the participant is instructed and practises; practice is repeated until the instructions are understood. | stated | Methods, Task details: "There was a short training session before the main experiment, during which the participants could familiarize themselves with the tasks. The training was repeated if the participants answered incorrectly until they understood the instructions."<br>Table 3: "MSIT instruction and training" |
| 2 | A row of three digits appears for 1 s: two are the same and one differs. | stated | Methods, Multi-source interference task (MSIT): "The stimuli were displayed on the screen for 1,000 ms, and ISI varied between"<br>Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position" |
| 3 | The participant presses the key (1, 2 or 3) that matches the value of the odd digit, whatever its position. | stated | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Task details: "Participants responded using a keyboard (Sternberg memory task) and numeric keypad (MSIT) during the EEG session and with a response grip (Smitlab response grip) during the fMRI session." |
| 4 | A blank dark screen follows for about 1 to 8 s before the next row. | stated | Methods, Multi-source interference task (MSIT): "A dark, blank screen was displayed during the interstimulus interval."<br>Methods, Multi-source interference task (MSIT): "The stimuli were displayed on the screen for 1,000 ms, and ISI varied between" |
| 5 | Each of the two runs of 83 rows has a 10 s break marked by a plus sign in its middle. | stated | Methods, Multi-source interference task (MSIT): "In each run, a 10-second break, marked with ... was included in the middle of the run."<br>Methods, Multi-source interference task (MSIT): "The task was prepared in two runs, 83 stimuli per each run which lasted for ~4.2 minutes" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Congruency: congruent (low-demanding; distractors are zeros and the target is at its own key position), incongruent (high-demanding; distractors are other response digits and the target is away from its key position) | stated | Methods, Multi-source interference task (MSIT): "The digits can be displayed in a congruent way (congruent, low-demanding condition; i.e., the target digit value and its position are the same, which fastens the reaction time towards congruent trials"<br>Methods, Multi-source interference task (MSIT): "i.e., the target digit location and the response button location are not the same, which prolong reaction times"<br>Methods, Multi-source interference task, list of possible trials: "Low-demanding condition, congruent: 100, 020, 003."<br>Methods, Multi-source interference task, list of possible trials: "High-demanding condition, incongruent: contingency-equalized design presenting each unique stimulus" |
| Recording: EEG session, fMRI session | stated | Methods, General information: "EEG recordings and fMRI scans were performed on separate days." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time by congruency (congruent vs incongruent) | stated | Technical Validation, Tasks reliability: "Participants were significantly slower to respond to the high-demanding incongruent MSIT condition versus the low-demanding congruent condition in EEG"<br>Table 10 |
| EEG (128 channels) during the task | stated | Methods, Recording software and devices: "EEG data was recorded with the use of the Brain Products systems" |
| fMRI BOLD during the task, in an event-related design | stated | Methods, Multi-source interference task (MSIT): "Sixteen sets of predefined stimuli sequences were prepared with the use of the OptimizeX genetic algorithm"<br>Methods, Multi-source interference task (MSIT): "to reduce the collinearity in the event-related task design, especially for fMRI purposes" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | authors | Methods, Multi-source interference task (MSIT): "The task measures the ability to ignore distracting information and focus on the task-relevant information."<br>Methods, Multi-source interference task (MSIT): "this manipulation creates cognitive interference."<br>The authors say the task measures the ability to ignore distracting information. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Methods, Multi-source interference task (MSIT): "The task measures the ability to ignore distracting information and focus on the task-relevant information."<br>Focusing on task-relevant information is selective attention. |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog | Linked to the Eriksen Flanker task. |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog | Linked to the Eriksen Flanker task. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog | Linked to the Eriksen Flanker task. |

### Participants and recording

**Participants:** n = 79. Second-phase subgroup of 79 healthy right-handed adults aged 50-63 (39 men, 40 women), APOE/PICALM risk-allele carriers and a matched group with neutral alleles. Not all did both sessions: fMRI data are missing for 9 participants, fMRI behavioral files are also missing for sub-58 and sub-77, and sub-60's fMRI data were excluded; sub-09 and sub-24 lack some MSIT trials in the fMRI images (28 and 4 trials).

**Recorded:** EEG (128 channels, actiCHamp, 1000 Hz), fMRI (3 T Siemens Prisma FIT, TR 0.8 s)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule competitor | `several_competitors` | Two or more of the listed kinds of competitor act on the same trial, so the correct response is opposed from more than one source at once: here the flanking items (neighbouring_items) and the target's own position (the Simon-type irrelevant_dimension). Another task in the class: the catalog's Hybrid Simon-Flanker variant, and a Stroop display placed at a response-incompatible location. No candidate in data/vocabulary_candidates.json is the same idea; cand_respond_based_on_rules__competitor__contrasted is about a competitor present in some conditions and absent in others. | Methods, Multi-source interference task (MSIT): "they have to identify the target, which is a unique digit, while ignoring distractors (two other, identical digits) by pressing the button corresponding to the digit value, and not its position"<br>Methods, Multi-source interference task (MSIT): "i.e., the target digit location and the response button location are not the same, which prolong reaction times" |

### Game model limits

On incongruent trials two things oppose the correct key at once: the two flanking digits name another key, and the odd digit sits at a position that favours a different key. The model can give only one competitor, the flanking digits, so the conflict from position is left unsaid (a proposed value, several_competitors).

### Notes

Not stated in the paper: the instruction on speed and accuracy for the MSIT, whether feedback was given in the recorded runs, the response deadline, the key layout of the numeric keypad and of the response grip, and the exact ISI distribution. The paper's text gives 122 as an example of a congruent trial while its list of trials gives 100, 020 and 003; the list is taken here. The paper's own note says the fMRI version for five participants (sub_01, sub_20, sub_33, sub_60, sub_78) was built without the limit of 4 same-condition trials in a row. In the fMRI session the MSIT came after the resting-state recording; the paper lists MSIT and Sternberg training together before the rest recording there. The dataset sidecar task-msit_events.json agrees with Table 5 of the paper (S 1-3 responses, S 4 FS (incongruent), S 5 00 (congruent), S 10 break); no disagreement with the paper was found in it. Timing: stimulus duration 1000 ms; between trials about 1000-8140 ms, mean about 1804.

## Sternberg memory task (dataset label sternberg)

A string of 4 or 8 consonants is shown, then a plus sign during a short wait. Three single letters then appear one after another, and for each the participant presses one key if it was in the string and another if it was not.

**In the study:** Second phase of the study: run in the EEG session and again in the fMRI session, on separate days, after the MSIT in each.

**In the dataset:** [on004796](https://nemar.org/dataexplorer/detail?dataset_id=on004796) `sternberg`

### Relation to the catalog

**New variant of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** The task meets the inclusion test (a memory set of letters, then probes judged in or out of the set) but three probes follow each memory set instead of one, so later probes are answered after earlier ones have been seen and answered; no variant of the catalog task has this. The high-load set of 8 letters is also beyond the 1-6 items of the inclusion test. Proposed variant: Sternberg with several probes per set. The paper does not report accuracy, which the catalog lists as a measure.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>A set of letters is studied, held over a retention period and then tested with probes. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | stated | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set"<br>Each memory set is studied once and followed by its three probes; the next trial has a new set. The three probes are one test of that set, so this stays one study-test round per set. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | stated | Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen."<br>Only a plus sign is shown during the retention period. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen."<br>The string is shown first; probes follow after the retention period. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | inferred | Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen."<br>Methods, Sternberg memory task: "the interval between the whole trials (understood as a memory set, retention, probes) was set in the range of 1300–2800 ms (increments of 100 ms"<br>The length of the retention period is not given in the text; a trial of set, retention and three probes inside a 13-minute run of 48 sets lasts seconds. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items">items</a> (default) | items | stated | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Single consonant letters; order is not tested. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Every letter of the string is to be remembered; no letters are marked to ignore. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>The string is viewed; nothing else is done with it. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-old-new">old new</a> | old new | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>For each probe the participant says whether it was in the string. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Sternberg memory task: "the interval between the whole trials (understood as a memory set, retention, probes) was set in the range of 1300–2800 ms (increments of 100 ms"<br>Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set"<br>Each letter string with its retention period and its three probes is one trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>One key for a letter of the string and one for another letter. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen."<br>The probes come after the string has gone. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Task details: "There was a short training session before the main experiment, during which the participants could familiarize themselves with the tasks. The training was repeated if the participants answered incorrectly until they understood the instructions."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Three single letters follow each string, and each is answered. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructed-emphasis">instructed emphasis</a>** | instructions only (differs) | inferred | Methods, Sternberg memory task: "Participants are required to respond as quickly as possible and as accurately as possible (without sacrificing accuracy for speed response)."<br>Participants are to respond as fast and as accurately as possible but without sacrificing accuracy for speed, which puts accuracy first. The sentence is in the paper's general description of the paradigm, in the present tense, before the description of the study's own procedure begins; it is taken as this study's instruction, so the answer is inferred rather than stated. If it is read as the ordinary fast-and-accurate instruction the value would be instructions_only. |
| Phases | none | none | inferred | Training precedes the task but is practice; no other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen."<br>Methods, Task details: "The stimuli were displayed on a monitor during the EEG session and on goggles (VisualSystem HD, NNL, nordicneurolabs inc.) during the fMRI session"<br>Letters and the plus sign are shown on the display; no sound is described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>** | numbers (differs) | stated | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set"<br>Memory sets and probes are consonant letters. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Task details: "Participants responded using a keyboard (Sternberg memory task) and numeric keypad (MSIT) during the EEG session and with a response grip (Smitlab response grip) during the fMRI session."<br>Methods, Task details: "The stimuli were displayed on a monitor during the EEG session and on goggles (VisualSystem HD, NNL, nordicneurolabs inc.) during the fMRI session"<br>In EEG the participant pressed the left and right arrow keys of a keyboard and watched a monitor; in fMRI two buttons of a response grip and goggles. The keyboard and the grip are keys_or_buttons. The monitor is computer_screen, and so are the MR goggles, which show the same flat image and do not follow the head. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | Methods, Sternberg memory task: "The interval between the probe presentations was set to the range of 800–1800 ms (in increments of 200 ms"<br>Methods, Sternberg memory task: "the interval between the whole trials (understood as a memory set, retention, probes) was set in the range of 1300–2800 ms (increments of 100 ms"<br>The program sets the intervals between probes and between trials, so the pace is set by the program. Whether a probe stays on until the response is not stated, nor whether the 4-letter and 8-letter sets were blocked or mixed, so neither blocked_trials nor interleaved_trials is listed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Background &amp; Summary: "we invited participants between the age of 50 and 63"<br>Methods, General information: "79 participants continued the experiment through its second phase"<br>Participants were 50 to 63 years old, which spans the adults (31-59) and older_adults (60 and over) values. They are healthy carriers or non-carriers of risk alleles, not a diagnosed group, so patients is not listed. |

### Settings and material

**Material:** Strings of 4 or 8 consonants drawn from 16, shown in gray on a dark background with a plus sign in the middle of the string, followed by single-consonant probes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 (low-demanding) or 8 (high-demanding) | consonants per memory set | stated | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "and 24 highly-demanding memory sets including 8 letters" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 48 memory sets (24 of each size), each followed by 3 probes (144 probes) | trials | inferred | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "and 24 highly-demanding memory sets including 8 letters"<br>Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set"<br>24 sets of each size are listed; 144 probes is 48 sets times 3 probes. |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | balanced (about 0.5) | share of probes in the set | stated | Methods, Sternberg memory task: "The number of target (letter included in the memory set) and non-target (letter not included in the memory set) probes was balanced across the task." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 16 | consonants (B C D F G H J K L N P R S T W Z) | stated | Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set (B, C, D, F, G, H, J, K, L N, P, R, S, T, W, Z)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 13 | minutes (recording, Table 3) | stated | Table 3: "Sternberg memory task recording" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the recorded run the participant is instructed and practises; practice is repeated until the instructions are understood. | stated | Methods, Task details: "There was a short training session before the main experiment, during which the participants could familiarize themselves with the tasks. The training was repeated if the participants answered incorrectly until they understood the instructions." |
| 2 | A string of 4 or 8 consonants is shown. | stated | Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "and 24 highly-demanding memory sets including 8 letters" |
| 3 | A plus sign is shown during the retention period. | stated | Methods, Sternberg memory task: "During the retention period, a ... sign was presented on the screen." |
| 4 | Three single-letter probes follow one after another, 800 to 1800 ms apart; for each the participant presses the right arrow key (or first grip button) if it was in the string and the left arrow key (or middle grip button) if not. | stated | Methods, Sternberg memory task: "Three probes were presented after each memory set, and each included one letter from the consonant set"<br>Methods, Sternberg memory task: "In the case of our procedure, the individual was presented with the strings of letters and then with single-letter probes and needed to answer if the letter presented was included in the string (by pressing the right arrow key on the keyboard during the EEG or the first button on the response pad during fMRI), or not (by pressing the left arrow key on the keyboard during the EEG or middle button on the response pad during fMRI)."<br>Methods, Sternberg memory task: "The interval between the probe presentations was set to the range of 800–1800 ms (in increments of 200 ms" |
| 5 | The next trial starts 1300 to 2800 ms later; three 8 s breaks, marked by a black square, are spread through the task. | stated | Methods, Sternberg memory task: "the interval between the whole trials (understood as a memory set, retention, probes) was set in the range of 1300–2800 ms (increments of 100 ms"<br>Methods, Sternberg memory task: "Three breaks lasting for 8 seconds were introduced in the task and were signed by a black square" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Memory load: 4 letters (low-demanding), 8 letters (high-demanding) | stated | Methods, Sternberg memory task: "Predefined letter combinations, containing only consonants, were used: 24 low-demanding memory sets including 4 letters"<br>Methods, Sternberg memory task: "and 24 highly-demanding memory sets including 8 letters"<br>task-sternberg_events.json, event_type levels S 3 and S 4: "Low-demanding condition trial ... High-demanding condition trial" (source: dataset sidecar sternberg) |
| Probe: in the memory set (target), not in the set (non-target) | stated | Methods, Sternberg memory task: "The number of target (letter included in the memory set) and non-target (letter not included in the memory set) probes was balanced across the task." |
| Recording: EEG session, fMRI session | stated | Methods, General information: "EEG recordings and fMRI scans were performed on separate days." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time by memory load | stated | Technical Validation, Tasks reliability: "participants were significantly slower to respond to a highly-demanding Sternberg condition versus a low-demanding condition in EEG"<br>Table 10 |
| Response to each probe (true, not true) | stated | Table 5: "Sternberg Not true True Low-demanding condition High-demanding condition" |
| EEG (128 channels) and fMRI BOLD during the task | stated | Methods, General information: "During both sessions, we used a resting-state protocol, as well as two cognitive tasks" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Methods, Sternberg memory task: "The Sternberg Memory Task is a widely used psychological paradigm designed to investigate short-term or working memory processes."<br>The authors describe the paradigm as a probe of short-term or working memory. |
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 79. Second-phase subgroup of 79 healthy right-handed adults aged 50-63 (39 men, 40 women), APOE/PICALM risk-allele carriers and a matched group with neutral alleles. EEG Sternberg data are missing for one participant (sub-51) and fMRI data for 9; fMRI behavioral files are also missing for sub-58 and sub-77, and sub-60's fMRI data were excluded, so the fMRI Sternberg comparison has t(66), 67 participants.

**Recorded:** EEG (128 channels, actiCHamp, 1000 Hz), fMRI (3 T Siemens Prisma FIT, TR 0.8 s)

### Notes

Not stated in the text: how long the memory set, the retention period and each probe are shown (Fig. 5 shows a sample trial but its timings are not in the extracted text), whether a probe waits for the response, whether the 4-letter and 8-letter sets are blocked or mixed, whether a probe can repeat a letter or an earlier probe, whether feedback was given, and accuracy. The memory sets are written with a plus sign in the middle (K W + C F), read here as a string shown at once; this is inferred from the word string. Dataset disagreement: task-sternberg_events.json line 28 describes the trial_type level response as 'Response to the stimulus: 1, 2 or 3', while the paper (Methods, Sternberg memory task, and Table 5) gives two responses, true and not true; the sidecar's event_type levels (lines 14-20) agree with Table 5. Timing: between stimuli 800-1800 ms in 200 ms steps between probes; between trials 1300-2800 ms in 100 ms steps between trials.

## Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest)

The participant stays still and quiet with the eyes open for 4 minutes and then with the eyes closed for 6 minutes during the EEG session, and with the eyes closed for 12 minutes in the scanner; each EEG condition starts when the participant presses Enter after reading its instruction.

**In the study:** Second phase: the EEG session (third item, after cap preparation) and the fMRI session (after the task training, before the MSIT and Sternberg recordings).

**In the dataset:** [on004796](https://nemar.org/dataexplorer/detail?dataset_id=on004796) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** EEG: 4 min eyes open then 6 min eyes closed; fMRI: 12 min eyes closed.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Methods, Resting-state session: "A resting-state protocol was used to study spontaneous brain activity when no specific task was given."<br>The participants were instructed to remain still and quiet with the eyes open or closed, and no task was given; keeping the instructed state is the whole job, which is Hold state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes."<br>Each eye state is one unbroken stretch of rest, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during rest; the paper mentions no reward. |
| Phases | none | none | inferred | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Each eye condition is one unbroken recording; no phase of the vocabulary applies. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Background &amp; Summary: "we invited participants between the age of 50 and 63"<br>Methods, General information: "79 participants continued the experiment through its second phase"<br>Participants were 50 to 63 years old, which spans the adults (31-59) and older_adults (60 and over) values. They are healthy carriers or non-carriers of risk alleles, not a diagnosed group, so patients is not listed. |

### Settings and material

**Material:** None; a written instruction before each condition and a sound at the end.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 (EEG, eyes open) | min | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6 (EEG, eyes closed) | min | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 12 (fMRI, eyes closed) | min | stated | Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | In the EEG session, after the cap is prepared, the participant reads the instruction for the eyes-open condition and presses Enter to start it. | stated | Table 3: "Resting state protocol instruction and recording: eyes-open and then eyes-closed condition saved in 1 file ~10 minutes"<br>Table 5 |
| 2 | The participant stays still and quiet with the eyes open for 4 minutes, then reads the next instruction, presses Enter and stays still and quiet with the eyes closed for 6 minutes; a sound marks the end. | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Methods, Resting-state session: "Both conditions were saved in one file."<br>Table 5 |
| 3 | In the fMRI session, after an instruction of about 2-4 minutes, the participant rests with the eyes closed for 12 minutes; the experimenters can see the eyes through the goggles and check wakefulness. | stated | Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes."<br>Table 4<br>Methods, Task details: "which also allowed researchers to see participants’ eyes and track their engagement in the task and their wakefulness" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, closed (EEG: open first, then closed; fMRI: closed only) | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes." |
| Recording: EEG, fMRI (separate sessions, order balanced across participants) | stated | Methods, Resting-state session: "During the EEG session, subjects were instructed to remain still and quiet, firstly with the eyes open (for 4 minutes) and then with the eyes closed (for 6 minutes)."<br>Methods, Resting-state session: "During the fMRI session, a closed-eye condition was used that lasted for 12 minutes." |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG and resting-state fMRI (functional connectivity is named as a use; the paper only validates the data) | stated | Methods, Resting-state session: "A resting-state protocol was used to study spontaneous brain activity when no specific task was given." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 79. The 79 second-phase participants, healthy right-handed adults aged 50-63; fMRI data are missing for 9 of them. Some EEG files lacked start markers for a condition, which were added in release 1.1.0 (README.md lines 42-48).

**Recorded:** EEG (128 channels, actiCHamp, 1000 Hz), fMRI (3 T Siemens Prisma FIT, TR 0.8 s)

### Notes

Dataset disagreement: README.md line 33 lists the resting-state protocol with two conditions, eyes open and eyes closed, under both EEG and fMRI; the paper (Methods, Resting-state session) says the fMRI rest was eyes closed only, for 12 minutes. The paper is followed. Table 4 gives about 15 minutes for the fMRI rest recording against 12 minutes in the text; the difference is not explained. Not stated: whether a fixation mark or anything else was on the monitor or in the goggles during the eyes-open condition.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Multi-source interference task (dataset label msit): 3 answers are still `assumed`
- Multi-source interference task (dataset label msit): 1 answers use the nearest value
- Multi-source interference task (dataset label msit): 4 differences from the base form of hedtsk_eriksen_flanker
- Multi-source interference task (dataset label msit):   rule rule_asks: 'identify', catalog 'classify'
- Multi-source interference task (dataset label msit):   game_answer options: '3', catalog '2'
- Multi-source interference task (dataset label msit):   facet stimulus_type: ['numbers'], catalog ['symbols']
- Multi-source interference task (dataset label msit):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
- Sternberg memory task (dataset label sternberg): 2 answers are still `assumed`
- Sternberg memory task (dataset label sternberg): 2 differences from the base form of hedtsk_sternberg_item_recognition
- Sternberg memory task (dataset label sternberg):   motivator incentive: ['instructed_emphasis'], catalog ['instructions_only']
- Sternberg memory task (dataset label sternberg):   facet stimulus_type: ['letters'], catalog ['numbers']
- Sternberg memory task (dataset label sternberg): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
- Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest): 1 answers are still `assumed`
- Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest): 0 differences from the base form of hedtsk_rest
- Resting state, eyes open then closed (EEG) and eyes closed (fMRI) (dataset label rest): no session places this task
