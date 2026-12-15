# Wakeman and Henson (2015)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Wakeman, D. G., &amp; Henson, R. N. (2015). A multi-subject, multi-modal human neuroimaging dataset. Scientific Data, 2, 150001.

**Paper:** DOI [10.1038/sdata.2015.1](https://doi.org/10.1038/sdata.2015.1); PMID [25977808](https://pubmed.ncbi.nlm.nih.gov/25977808/); [full text read](https://pmc.ncbi.nlm.nih.gov/articles/PMC4412149/)

**Datasets:** NEMAR [on003645](https://nemar.org/dataexplorer/detail?dataset_id=on003645); OpenNeuro [ds003645](https://openneuro.org/datasets/ds003645)

**Model file:** `data/paper_models/wakeman_2015_multimodal_faces.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset sidecar** (dataset file; full text, 2026-12-02): Event sidecar files task-FacePerception_events.json (with HED) and task-FaceRecognition_events.json (no HED) of dataset on003645 (OpenNeuro ds003645).

**Tasks modeled:** FacePerception, FaceRecognition

## Session structure

**M/EEG session.** Simultaneous MEG and EEG. Practice on 23 separate photographs, then six runs of the face task, then, after the recording, a familiarity rating of each of the 300 faces. This is the session in dataset on003645.

**Order of the parts:** fixed. Methods, M/EEG acquisition: "Following the practice, stimuli were presented in six, 7.5 min runs." Methods, M/EEG acquisition: "After the M/EEG acquisition, participants saw each of the 300 faces again, but now used three buttons to indicate whether"

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice of the symmetry judgment | not modeled here | 23 photographs not used in the main experiment, repeated until the participant was comfortable with the task. Not modeled. |
| 2 | face task, six runs of 7.5 min | modeled below: **FacePerception** | Each run begins with 20 s of recording before the stimuli start (no continuous HPI): 'Twenty seconds of data without continuous HPI were collected at the start of each run prior to beginning the stimulus program.' Whether participants had any instruction during it is not stated. |
| 3 | familiarity rating of each face, after the recording | modeled below: **FaceRecognition** | - |

**fMRI session.** The same face task in the scanner with the second set of 300 faces, nine runs, about three months from the M/EEG session. Not part of dataset on003645 and not modeled here.

**Order of the parts:** not stated. Methods, Participants: "The first 16 participants undertook the MEG experiment during their first visit, while the remaining 3" Methods, Participants: "undertook the MRI first." Methods, Participants: "All had a gap of approximately three months between their first and second visits."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | fMRI version of the face task | not modeled here | Different stimulus set and timing. MRI acquisition: '210 volumes were acquired in each of 9 runs' and 'The trial-timing during the functional runs was slightly different from the MEG experiment, in that 6 blocks of 20 s of fixation were interspersed after every 50 s of stimuli, in order to be able to estimate the BOLD response versus ‘baseline’.' The same visit also acquired a structural MPRAGE, Multi-Echo FLASH and a field map; the paper does not give the order of these and the functional runs, nor whether practice or a familiarity rating was run in this visit. On 13 participants a diffusion-weighted sequence was 'also acquired on a separate visit', a third, scan-only visit. |

## FacePerception

A photograph of a famous face, an unfamiliar face, or a scrambled face appears for about a second, followed by a white circle. On each image the participant presses one of two keys to say whether it looks more or less symmetric than average. Each image is shown twice, either straight away or after 5 to 15 other images.

**In the study:** The M/EEG session (the fMRI session of the paper ran the same task with another stimulus set and is not in this dataset).

**In the dataset:** [on003645](https://nemar.org/dataexplorer/detail?dataset_id=on003645) `FacePerception`

### Relation to the catalog

**New variant of [Face Processing Task](../tasks/hedtsk_face_processing.md).** Modeled as the catalog codes Face Processing: passive viewing with a cover job, because the paper says the judgment is there 'To ensure attention to each stimulus', is subjective, and yields 'no behavioral data of interest'. Other defensible readings for a reviewer: (1) respond_to_rule with rule_asks classify (more or less symmetric), competitor none, target_stimulus_rate frequent, instructed, fixed, discrete_trials, with image type and repetition as manipulations - this is what the participant literally does on every trial, and the experience_passively boundary ('No judgment or choice about what is presented is asked while it runs') is broken by a judgment about each image; (2) the first half of a memory game (implicit repetition effects, immediate vs delayed), which the paper's repeat design supports but which has no explicit test: the later rating asks about knowing the face before the experiment, not about seeing it in the session. Relation new_variant rather than variant: the design is event-related, not blocked, and combines two existing variants - hedvar_face_processing__familiar_vs_unfamiliar_faces (famous vs unfamiliar) and hedvar_face_processing__identity_adaptation (repeats interleaved trial by trial) - with a symmetry judgment where the catalog has repetition detection.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | **<a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a>** | Respond under a rule (differs) | inferred | Methods, Experimental design: "To ensure attention to each stimulus, participants were asked to press one of two keys with either their"<br>Methods, Experimental design: "The reason for using this task was because it can be performed equally well on face and non-face stimuli."<br>Methods, Experimental design: "Because this symmetry judgment is somewhat subjective however, there were no behavioral data of interest"<br>The measure is the brain's response to the face types and repeats; the judgment is there only to keep attention and has no right answer. Against: the game-type boundary says no judgment about what is presented is asked while it runs, and here one is asked on every image. See catalog_match.note. |
| Rule: *What is the player told to do while it runs?* | **<a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default)** | none (differs) | inferred | Methods, Experimental design: "Participants were told to fixate centrally throughout the experiment"<br>Methods, Experimental design: "To ensure attention to each stimulus, participants were asked to press one of two keys with either their left or right index finger"<br>Attention is what the fixation instruction and the cover job are said to secure. |
| Rule: *Is anything asked afterwards?* | **<a href="../tasks/vocabulary.html#rule-experience-passively-report-after-none">none</a>** | none (differs) | inferred | Nothing is asked after each image or run. The familiarity rating after the session is modeled as its own task, FaceRecognition. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The full text is silent on payment, reward and feedback. |
| Phases | none | none | inferred | Practice, then six runs of the same task; no learning or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Experimental design: "Stimuli were projected onto a screen approximately 1.3 m in front of the participant, subtending horizontal and vertical" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>** | pictures, faces (differs) | stated | Methods, Stimuli: "The face stimuli comprised two sets of 300 greyscale photographs, half from famous people and half from nonfamous people"<br>Methods, Stimuli: "These were scrambled by taking the 2D-Fourier transform of the faces, permuting the phase information, and then inverse-transforming back into the image space."<br>Methods, Stimuli: "These were scrambled by taking the 2D-Fourier transform of the faces, permuting the phase information, and then"<br>Methods, Stimuli: "inverse-transforming back into the image space."<br>Faces are stated. The scrambled faces are photographs whose phase was permuted so that nothing can be recognized, which abstract_patterns covers. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | social stimuli | stated | Methods, Stimuli: "The face stimuli comprised two sets of 300 greyscale photographs, half from famous people and half from nonfamous people (unknown to participants)" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Experimental design: "press one of two keys with either their left or right index finger"<br>task-FacePerception_events.json, HED: "(Press, Keyboard-key)" (source: dataset sidecar)<br>Methods, Experimental design: "Stimuli were projected onto a screen approximately 1.3 m in front of the participant"<br>The paper does not name the device, only keys, which keys_or_buttons covers; the HED of the dataset sidecar says a keyboard key. The display is a projector and screen, which computer_screen covers. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, blocked trials (differs) | inferred | Methods, Experimental design: "The interstimulus interval comprised a central white circle for 1,700 ms."<br>Methods, Experimental design: "or after 5–15 intervening stimuli (Delayed Repeats)"<br>Methods, Experimental design: "the critical stimulus (face or scrambled face) was superimposed for a random duration between 800 and 1,000 ms."<br>Fixed timing follows from the fixed interstimulus interval. Interleaved: immediate and delayed repeats of famous, unfamiliar and scrambled images are mixed in each run; the paper read does not describe the sequence beyond that. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | young adults (not compared) | stated | Methods, Participants: "19 people completed both MEG and MRI visits, of which 8 were female, and 11 were male, with an age range 23–37 years." |

### Settings and material

**Material:** Greyscale photographs of famous and nonfamous faces (300 per session, half each), and phase-scrambled versions cropped to a face-shaped mask, on a black background with a white fixation cross.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 | presentations of each image | stated | Methods, Experimental design: "Each image was presented twice, with the second presentation occurring either immediately after"<br>Methods, Experimental design: "(Immediate Repeats), or after 5–15 intervening stimuli (Delayed Repeats), with 50% of each type of repeat." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 7.5 (six runs) | min | stated | Methods, M/EEG acquisition: "Following the practice, stimuli were presented in six, 7.5 min runs." |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | keys | stated | Methods, Experimental design: "participants were asked to press one of two keys" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 880-889 analysed epochs (approximately 295 per image type) | trials in total over six runs | stated | Technical Validation, M/EEG sensor analysis: "Across participants, between 880 and 889 epochs were extracted (approximately 295 per condition)."<br>The value is for the 16-participant subset analysed. The paper gives no per-run count; about 150 per run would be an inference (about 900 / 6). |
| <a href="../tasks/vocabulary.html#setting-lag">lag</a> | 0 (Immediate Repeats) or 5-15 (Delayed Repeats) | intervening stimuli | stated | Methods, Experimental design: "(Immediate Repeats), or after 5–15 intervening stimuli (Delayed Repeats), with 50% of each type of repeat." |

### Combined games

- respond to rule, throughout. A symmetry judgment on every image: one key for 'more' and one for 'less symmetric' than average (key assignment counterbalanced). The paper gives its purpose as keeping attention, chose it because it does not depend on face category, and does not analyse it. As a game it is rule_asks classify with no correct answer. 'inserted' is also defensible, since the judgment sits inside each trial.
- hold state, throughout. Fixate centrally throughout; do not blink during the cross or the image, blink freely during the circle. Methods, Experimental design: 'Participants were told to fixate centrally throughout the experiment' and 'They were also instructed to try to not blink during the cross-hair or stimulus (but to blink freely during the circle).'

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Practice the symmetry judgment on 23 photographs not used later, until comfortable. | stated | Methods, Experimental design: "a practice session of 23 separate photos (not used in the main experiment). Participants continued this practice until they were comfortable with the task." |
| 2 | A white fixation cross appears for 400 to 600 ms; the participant fixates and tries not to blink. | stated | Methods, Experimental design: "The start of a trial was indicated by the appearance of a fixation cross for a random duration between 400 and 600 ms"<br>Methods, Experimental design: "They were also instructed to try to not blink during the cross-hair or stimulus" |
| 3 | A famous, unfamiliar or scrambled face appears behind the cross for 800 to 1000 ms. | stated | Methods, Experimental design: "after which the critical stimulus (face or scrambled face) was superimposed for a random duration between 800 and 1,000 ms"<br>Methods, Experimental design: "leaving 3 trial-types (conditions): Familiar (Famous) Faces, Unfamiliar (Nonfamous) Faces and Scrambled Faces." |
| 4 | The participant presses one of two keys: is the image more or less symmetric than average? | stated | Methods, Experimental design: "participants were asked to press one of two keys with either their left or right index finger"<br>Methods, Experimental design: "Their key-press was based on how symmetric they regarded each image" |
| 5 | A white circle is shown for 1700 ms, during which the participant may blink. | stated | Methods, Experimental design: "The interstimulus interval comprised a central white circle for 1,700 ms."<br>Methods, Experimental design: "to blink freely during the circle" |
| 6 | Each image is shown a second time, either on the next trial or after 5 to 15 other images; six runs of 7.5 min. | stated | Methods, Experimental design: "Each image was presented twice, with the second presentation occurring either immediately after (Immediate Repeats), or after 5–15 intervening stimuli (Delayed Repeats)"<br>Methods, M/EEG acquisition: "stimuli were presented in six, 7.5 min runs." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Image type: famous face, unfamiliar face, scrambled face | stated | Methods, Experimental design: "leaving 3 trial-types (conditions): Familiar (Famous) Faces, Unfamiliar (Nonfamous) Faces and Scrambled Faces." |
| Repetition: first presentation, immediate repeat, delayed repeat (5 to 15 images later) | stated | Methods, Experimental design: "Each image was presented twice, with the second presentation occurring either immediately after (Immediate Repeats), or after 5–15 intervening stimuli (Delayed Repeats), with 50% of each type of repeat."<br>Methods, Experimental design: "The reason for manipulating this repetition lag was because it has been shown to modulate repetition-related effects" |
| Key assignment for 'more symmetric': left or right index finger (counterbalanced across participants) | stated | Methods, Experimental design: "press one of two keys with either their left or right index finger (assignment counter-balanced across participants)" |

| Measurement | Basis | Evidence |
|---|---|---|
| MEG and EEG responses to each image | inferred | Methods, M/EEG acquisition: "Both the MEG and EEG were measured in a light magnetically shielded room using an Elekta Neuromag Vectorview 306 system"<br>Technical Validation, M/EEG sensor analysis: "Across participants, between 880 and 889 epochs were extracted (approximately 295 per condition)."<br>M/EEG was recorded during the task; a response to each image follows from the epoching by condition. |
| Response time of the symmetry key press (reported only as a mean; no other behavioral measure was of interest) | stated | Methods, Experimental design: "Because this symmetry judgment is somewhat subjective however, there were no behavioral data of interest (other than mean reaction times, which were typically 955 ms with a standard deviation 283 ms)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | catalog |  |
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition) | catalog | Linked to both variants this study combines. |
| [Familiarity](../processes/long_term_memory.md#hed-familiarity) | coder | Technical Validation, M/EEG sensor analysis: "(2) Familiar versus Unfamiliar faces"<br>Famous vs unfamiliar faces is a manipulation, and the paper analyses it as a planned comparison. The paper does not use the word familiarity for a process. |
| [Implicit memory](../processes/implicit_and_statistical_learning.md#hed-implicit-memory) | coder | Methods, Experimental design: "The reason for manipulating this repetition lag was because it has been shown to modulate repetition-related effects"<br>Immediate and delayed repeats with no memory instruction; the paper does not name implicit memory. |

### Participants and recording

**Participants:** n = 19. Paper, Methods, Participants: '19 people completed both MEG and MRI visits, of which 8 were female, and 11 were male, with an age range 23–37 years.' Dataset on003645 participants.tsv lists 18 (sub-002 onward); the README says 'Eighteen participants'. Which one is left out, and why, was not read.

**Recorded:** MEG, EEG, EOG (HEOG, VEOG), ECG, continuous head-position (HPI)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| combined_with | `cover_judgment` | A judgment made on every presented item only to keep the participant attending; it has no correct answer, is chosen to be unrelated to the manipulated factor, and is not analysed. combined_with respond_to_rule cannot say that the second job is about the same item, unscored, and a device rather than a measure. | Methods, Experimental design: "To ensure attention to each stimulus, participants were asked to press one of two keys with either their"<br>Methods, Experimental design: "The reason for using this task was because it can be performed equally well on face and non-face stimuli." |

### Game model limits

The participant judges every image as more or less symmetric than average, only to keep attention, and the judgment has no right answer. The model gives the game type Experience passively, whose boundary excludes a judgment about each item, and can only say the judgment as a combined game of responding under a rule (proposed value of combined_with: cover_judgment). That each image is shown twice, at once or after 5 to 15 others, is only in the procedure and the settings.

### Notes

First drafted from short verbatim fragments returned by a fetch tool; checked against the full text of the paper, read from the PDF on 2026-12-03. Structural MRI (used for source localisation) comes from the separate MRI visit, not from this session, so it is not listed under recording. Not stated in the paper: payment, feedback, any speed instruction, the number of trials per run (the total is given), how the three image types were ordered within a run, and the response device (keys; the dataset HED says keyboard). The game type is the hardest call: the catalog's experience_passively reading follows the paper's stated purpose, but its boundary text excludes a judgment about each item, so a reviewer may prefer respond_to_rule (see catalog_match.note). The repetition structure, which the design is about, can be said only as a manipulation and a setting. Timing: stimulus duration 800-1000 ms (random); between trials 2100-2300 ms (a central white circle for 1700, then a fixation cross for 400-600).

## FaceRecognition

The participant sees each of the 300 faces from the session again and presses one of three buttons: had not seen the face before the experiment, it looks familiar but they cannot say from where, or they know who it is.

**In the study:** After the M/EEG recording, in the same visit.

**In the dataset:** [on003645](https://nemar.org/dataexplorer/detail?dataset_id=on003645) `FaceRecognition`

### Relation to the catalog

**Unclear; compared with [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md).** No catalog task is a rating of pre-experimental familiarity with pictured people. Nearest: hedtsk_take_questionnaire (report_on_self, one response per item; here the items are faces, not text). hedtsk_remember_know shares the three-way known/familiar/unknown scale but is study_then_test about items studied in the session; this rating asks about knowing the face before the experiment ('they had not seen the face before the experiment'), so it is not a memory test of the session. Also defensible: experience_passively with report_after rating, folded into FacePerception, if the rating is taken as debriefing of the main task - the paper calls them 'debriefing data'. A reviewer might also choose new_task.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-report-on-self">Report on yourself</a> | Report on yourself | inferred | Methods, M/EEG acquisition: "used three buttons to indicate whether"<br>Methods, M/EEG acquisition: "(1) they had not seen the face before the experiment, (2) the face looked familiar, but they could not"<br>Methods, M/EEG acquisition: "remember from where, or (3) they knew the face, i.e. could remember definite fact about them, such as their job,"<br>Methods, M/EEG acquisition: "a movie they were in, their name etc."<br>The rating reports each person's own knowledge of the face before the experiment, which cannot be checked against a correct answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper is silent on payment or reward in what was read. |
| Phases | none | none | inferred | One pass through the 300 faces. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, M/EEG acquisition: "participants saw each of the 300 faces again" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>** | text (differs) | stated | Methods, Stimuli: "The face stimuli comprised two sets of 300 greyscale photographs, half from famous people and half from nonfamous people (unknown to participants)"<br>Methods, M/EEG acquisition: "participants saw each of the 300 faces again"<br>Scrambled faces are not rated. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | stated | Methods, Stimuli: "The face stimuli comprised two sets of 300 greyscale photographs, half from famous people and half from nonfamous people (unknown to participants)" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | assumed | Methods, M/EEG acquisition: "used three buttons"<br>The paper says only that three buttons were used, which keys_or_buttons covers. Where the faces were shown for the rating is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | self paced trials | assumed | The paper is silent on the timing of the rating. The dataset sidecar has a response_time column, which does not settle whether the next face waited for the answer. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | young adults (not compared) | stated | Methods, Participants: "with an age range 23–37 years." |

### Settings and material

**Material:** The 150 famous and 150 nonfamous face photographs of the M/EEG session.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 300 | faces rated | stated | Methods, M/EEG acquisition: "participants saw each of the 300 faces again" |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 3 | buttons | stated | Methods, M/EEG acquisition: "but now used three buttons to indicate whether" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the recording, each of the 300 faces of the session is shown again. | stated | Methods, M/EEG acquisition: "After the M/EEG acquisition, participants saw each of the 300 faces again" |
| 2 | The participant presses one of three buttons: 1, had not seen the face before the experiment; 2, it looks familiar but they cannot remember from where; 3, they know the face and can recall a fact about the person (job, a film, the name). | stated | Methods, M/EEG acquisition: "used three buttons to indicate whether (1) they had not seen the face before the experiment, (2) the face looked familiar, but they could not remember from where, or (3) they knew the face, i.e. could remember definite fact about them, such as their job, a movie they were in, their name etc." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Face set: famous, nonfamous (from FacePerception) | stated | Methods, M/EEG acquisition: "On average across participants, 73% of famous faces were given a rating of 2–3, and 86% of nonfamous faces were given a rating of 1." |

| Measurement | Basis | Evidence |
|---|---|---|
| Familiarity rating of each face (not known, familiar, known) | stated | Methods, M/EEG acquisition: "used three buttons to indicate whether (1) they had not seen the face before the experiment, (2) the face looked familiar, but they could not remember from where, or (3) they knew the face, i.e. could remember definite fact about them, such as their job, a movie they were in, their name etc." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Familiarity](../processes/long_term_memory.md#hed-familiarity) | authors | Methods, M/EEG acquisition: "These debriefing data could be used to further refine familiarity of each participant with each face" |
| [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition) | coder | Methods, M/EEG acquisition: "(3) they knew the face, i.e. could remember definite fact about them"<br>Level 3 asks whether the participant knows who the person is. |
| [Semantic memory](../processes/long_term_memory.md#hed-semantic-memory) | coder | Methods, M/EEG acquisition: "could remember definite fact about them, such as their job,"<br>Methods, M/EEG acquisition: "a movie they were in, their name etc." |

### Participants and recording

**Participants:** n = 19. Same participants as FacePerception; the dataset holds 18.

**Recorded:** behavior only (button presses)

### Game model limits

The game type Report on yourself has no rule answers, so the model does not say that each of the 300 faces is shown again and rated on three levels, as not seen before the experiment, looking familiar, or known by name; that is only in the procedure and the settings. The rating is about knowing the face before the experiment, not about seeing it in the session, so it is not a memory test.

### Notes

The sketch modeled this as study_then_test with a surprise retention interval. The paper's wording overturns that: level 1 is 'they had not seen the face before the experiment', so the rating is about knowing the person before the study, not about seeing the face in the session; every face rated had been seen twice in the session. Not stated in the paper: whether the participants were told about the rating in advance, its timing and display, payment. Methods, M/EEG acquisition: 'On average across participants, 73% of famous faces were given a rating of 2–3, and 86% of nonfamous faces were given a rating of 1.' The ratings 'were not used in the current validation'.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- FacePerception: 2 answers are still `assumed`
- FacePerception: 1 differences from the base form of hedtsk_face_processing
- FacePerception:   game_type: 'experience_passively', catalog 'respond_to_rule'
- FaceRecognition: 3 answers are still `assumed`
- FaceRecognition: 1 differences from the base form of hedtsk_take_questionnaire
- FaceRecognition:   facet stimulus_type: ['faces', 'pictures'], catalog ['text']
