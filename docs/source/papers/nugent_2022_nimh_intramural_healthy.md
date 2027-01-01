# Nugent et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Nugent, A. C., Thomas, A. G., Mahoney, M., Gibbons, A., Smith, J. T., Charles, A. J., Shaw, J. S., Stout, J. D., Namyst, A. M., Basavaraj, A., Earl, E., Riddle, T., Snow, J., Japee, S., Pavletic, A. J., Sinclair, S., Roopchansingh, V., Bandettini, P. A., &amp; Chung, J. (2022). The NIMH intramural healthy volunteer dataset: A comprehensive MEG, MRI, and behavioral resource. Scientific Data, 9, 518.

**Paper:** DOI [10.1038/s41597-022-01623-9](https://doi.org/10.1038/s41597-022-01623-9); [full text read](https://doi.org/10.1038/s41597-022-01623-9)

**Datasets:** NEMAR [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752); OpenNeuro [ds005752](https://openneuro.org/datasets/ds005752)

**Model file:** `data/paper_models/nugent_2022_nimh_intramural_healthy.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary information of the paper; Supplemental Table 3 gives the number of trials per condition and the timing of each MEG task. Not available as text.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on005752 (OpenNeuro ds005752, release 2), read whole; it lists the MEG task names.
- **dataset description** (dataset file; full text, 2026-12-09): dataset_description.json of dataset on005752, read whole.
- **dataset participants** (dataset file; fragments, 2026-12-09): participants.tsv and participants.json of dataset on005752: the column definitions, the row count, and the count and ages of participants with MEG.

**Tasks modeled:** Artifact recording (dataset label artifact), Modified Hariri Hammer task (dataset label haririhammer), Modified Sternberg task (dataset label sternberg), Somatosensory task (dataset label airpuff), Go/no-go task (dataset label gonogo), Three-stimulus oddball task (dataset label oddball), Naturalistic viewing task (dataset label movie), Eyes-closed resting state (MEG)

## Session structure

**online screening.** Self-report screening questionnaires on the study website: demographics, clinical history, WHODAS 2.0, DSM-5 cross-cutting symptom measures, AUDIT, Edinburgh Handedness Inventory, perceived health.

**Order of the parts:** not stated. Methods, Recruitment and online screening: "The questionnaires include demographics, clinical history including medications, disability status (WHODAS 2.0), mental health symptoms (modified DSM-5 Self-Rated Level 1 Cross-Cutting Symptom Measure), substance use survey (DSM-5 Level 2), alcohol use (AUDIT), handedness (Edinburgh Handedness Inventory), and perceived health ratings." Not modeled: no task label of the dataset belongs to it.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | screening questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |

**in-person assessment.** Clinical evaluation: SCID-5 interview, BDI-II and BAI questionnaires, KBIT-2 intelligence test, medical history and examination, blood and urine tests; FIGS and ACEs were added later.

**Order of the parts:** not stated. Methods, In-person assessments: "The mental health evaluation consists of a psychiatric diagnostic interview (Structured Clinical Interview for DSM-5 Disorders (SCID-5), along with self-report surveys of mood (Beck Depression Inventory-II (BD-II) and anxiety (Beck Anxiety Inventory, BAI) symptoms." Methods, In-person assessments: "There are three subtests, including verbal knowledge, riddles, and matrices." Not modeled: no task label of the dataset belongs to it.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | SCID-5 diagnostic interview | not modeled here | Administered by a clinician. |
| 2 | BDI-II and BAI (later GAD-7 and PHQ-9), FIGS, ACEs | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | The paper names the BDI-II, BAI, FIGS and ACEs; the replacement of the BDI-II and BAI by the GAD-7 and PHQ-9 comes from the dataset README (release 2), not from the paper. |
| 3 | KBIT-2 (verbal knowledge, riddles, matrices) | not modeled here | 20-30 minutes, given by a trained examiner. |
| 4 | medical examination, blood and urine samples | not modeled here | - |

**MRI visit.** Optional MRI scan (structural, DTI, ASL, eyes-open resting-state fMRI), and on the same visit four tasks of the NIH Toolbox Cognition Battery.

**Order of the parts:** not stated. Methods, MRI Scan: "The four tasks asses attention and executive functioning (Flanker Inhibitory Control and Attention Task), executive functioning (Dimensional Change Card Sort Task), episodic memory (Picture Sequence Memory Task), and working memory (List Sorting Working Memory Task)." Not modeled: the NEMAR dataset labels are those of the MEG recordings only; the NIH Toolbox scores are in a phenotype file.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eyes-open resting-state fMRI | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | - |
| 2 | NIH Toolbox Flanker Inhibitory Control and Attention Task | not modeled here; catalog task [Eriksen Flanker Task](../tasks/hedtsk_eriksen_flanker.md) | - |
| 3 | NIH Toolbox Dimensional Change Card Sort, Picture Sequence Memory and List Sorting Working Memory tasks | not modeled here | - |

**MEG session.** Optional MEG session in two halves with a break for setting up stimulus equipment between them. Artifact recording first; then the Hariri Hammer and Sternberg tasks with the resting state between them, in counterbalanced order; then the somatosensory task, then the go/no-go and oddball tasks in counterbalanced order with the film between them.

**Order of the parts:** counterbalanced. Methods, MEG recording: "Prior to any of the tasks, a brief" Methods, MEG recording: "The first half of the MEG session consists of a modified Hariri Hammer task, a modified Sternberg task, and a resting state acquisition. The order is counterbalanced across subjects, with either the Hariri Hammer or Sternberg occurring first or last, and the resting state acquisition always acquired between the two tasks." Methods, MEG recording: "Following the somatosensory task, participants perform either a go/no-go task or a three-stimulus oddball task. Order is counterbalanced across participants, and a naturalistic viewing task is always performed between the two." Methods, MEG recording: "The MEG battery is divided into two parts, with additional participant/equipment set-up in between." The artifact recording, the resting state, the somatosensory task and the film have fixed places; the two pairs of tasks around them are counterbalanced across participants.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | artifact recording | modeled below: **Artifact recording (dataset label artifact)** | Always first. |
| 2 | Hariri Hammer task | modeled below: **Modified Hariri Hammer task (dataset label haririhammer)** | First or third, counterbalanced with the Sternberg task. |
| 3 | eyes-closed resting state | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 6 minutes, eyes closed and still; always between the Hariri Hammer and the Sternberg tasks. No dataset label of the list given for on005752 names it. |
| 4 | Sternberg task | modeled below: **Modified Sternberg task (dataset label sternberg)** | First or third, counterbalanced with the Hariri Hammer task. |
| 5 | break to set up stimulus equipment | not modeled here | - |
| 6 | somatosensory task | modeled below: **Somatosensory task (dataset label airpuff)** | First task of the second half. |
| 7 | go/no-go task | modeled below: **Go/no-go task (dataset label gonogo)** | Before or after the film, counterbalanced with the oddball task. |
| 8 | naturalistic viewing | modeled below: **Naturalistic viewing task (dataset label movie)** | Always between the go/no-go and the oddball tasks. |
| 9 | three-stimulus oddball | modeled below: **Three-stimulus oddball task (dataset label oddball)** | Before or after the film, counterbalanced with the go/no-go task. |

## Artifact recording (dataset label artifact)

An instruction on the screen asks the participant to blink, to move the eyes left and right, to move them up and down, to clench the jaw, to swallow, and to take a deep breath, so that the recording holds a sample of each artifact.

**In the study:** MEG session; recorded first, before any of the tasks.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `artifact`

### Relation to the catalog

**New task.** The catalog has no task for a recording of instructed artifacts (blinks, eye movements, muscle and swallowing artifacts) made to build artifact removal. Finger tapping is the nearest Make-a-movement task, but its movement is the object of study.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-make-movement">Make movement</a> | inferred | Methods, MEG recording: "Participants were asked to blink, move their eyes, breathe deeply, clench their jaw, and swallow."<br>Technical Validation, MEG data: "These recordings can potentially be used to generate automated or semi-automated artifact detection and/or removal algorithms."<br>The participant makes movements on instruction, and the recording made while they are made is the point of the run: it is meant for building artifact detection and removal. Nothing is judged or chosen, so it is Make movement. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-make-movement-movement-repeated-movement">repeated movement</a> (default) | inferred | Table 5: "Please blink your eyes."<br>Table 5: "Please move your eyes left and right."<br>Each instruction names one simple movement - a blink, an eye movement back and forth, a jaw clench, a swallow, a deep breath - and the eye-movement instructions ask for movement to and fro. How many times each was made is not stated (it may be in Supplemental Table 3, not read). |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-make-movement-pacing-cued-start">cued start</a> | inferred | Table 5: "Please blink your eyes."<br>An onscreen instruction starts each kind of movement; nothing is said about a beat or about speed, so the participant moves at their own pace once asked. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-make-movement-selection-cued">cued</a> | stated | Table 5: "Please blink your eyes."<br>Table 5: "Please move your eyes up and down."<br>Table 5: "Please clench your jaw."<br>Table 5: "Please swallow."<br>Table 5: "Please take a deep breath."<br>The onscreen instruction says which movement to make. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, MEG recording: "Participants were asked to blink, move their eyes, breathe deeply, clench their jaw, and swallow."<br>Table 5: "Please blink your eyes."<br>Each instruction on the screen asks for one kind of movement and is one trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward or payment for the run is mentioned. |
| Phases | none | inferred | The run is a series of instructed movements with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Table 5: "Onscreen Instruction: “Please blink your eyes.”"<br>Table 5 says the instructions are given onscreen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Table 5: "Please move your eyes left and right."<br>The only thing presented is the written instruction that says which movement to make. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation"<br>The onscreen instructions are projected; no response device is used, since the movements themselves are recorded by the MEG. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Table 5: "Please blink your eyes."<br>Each instruction asks for one kind of movement, so each movement is made in its own stretch of the run. How long each stretch was is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** Six onscreen instructions, one for each movement: blink, eyes left and right, eyes up and down, clench the jaw, swallow, take a deep breath.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before any of the tasks of the MEG session, the participant is asked to produce artifacts. | stated | Methods, MEG recording: "Participants were asked to blink, move their eyes, breathe deeply, clench their jaw, and swallow." |
| 2 | An instruction on the screen asks for one movement at a time: blink; move the eyes left and right; move them up and down; clench the jaw; swallow; take a deep breath. | stated | Table 5: "Please blink your eyes."<br>Table 5: "Please move your eyes left and right."<br>Table 5: "Please move your eyes up and down."<br>Table 5: "Please clench your jaw."<br>Table 5: "Please swallow."<br>Table 5: "Please take a deep breath." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Movement: blink, horizontal eye movement, vertical eye movement, jaw clench, swallow, deep breath | stated | Table 5: "Please blink your eyes."<br>Table 5: "Please move your eyes up and down."<br>Table 5: "Please take a deep breath." |

| Measurement | Basis | Evidence |
|---|---|---|
| MEG signal during each kind of movement, as a template of that artifact | stated | Technical Validation, MEG data: "These recordings can potentially be used to generate automated or semi-automated artifact detection and/or removal algorithms." |

### Participants and recording

**Participants:** n = 67. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 67 artifact recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Game model limits

The game model says that movements are made on cue, but not that the run exists to record artifacts rather than to study the movements; the movements differ in kind (eye, jaw, swallowing, breathing), which the single value repeated_movement does not show.

### Notes

The paper calls this a brief artifact recording and gives the onscreen instructions in Table 5; it does not give how long each instruction stayed up, how many times each movement was made, or whether the order of instructions was fixed (Supplemental Table 3, not read, may give the timing). The label name matches the paper. Differences between the dataset files and the paper, for the whole dataset: the dataset is release 2 (dataset_description.json line 53 names OpenNeuro ds005752 v2.1.0; the paper cites ds004215); participants.tsv has 1859 participants, 115 with MEG (README.md line 17 also gives 1859), where the paper has 1,090 and 67; README.md line 184 lists the MEG task names airpuff, artifact, gonogo, haririhammer, movie, oddball and sternberg, with no name for the MEG resting state the paper lists in Table 4 and without airpuffAltVer; README.md line 27 says some participants have 6-minute empty-room data, where the paper gives 100 s.

## Modified Hariri Hammer task (dataset label haririhammer)

A face is shown alone in the centre, then a fixation cross, then two faces side by side; the participant presses the left or the right button for the face that shows the same emotion as the first. Some trials use shapes instead of faces.

**In the study:** MEG session, first half: counterbalanced with the Sternberg task, the resting-state recording always between them.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `haririhammer`

### Relation to the catalog

**Base form of [Delayed Match-to-Sample Task](../tasks/hedtsk_delayed_match_to_sample.md).** Delayed match-to-sample with emotional faces matched on their emotion, and shape trials as a control. The undelayed original Hariri task would be the Expression Matching variant of Facial Emotion Recognition (hedvar_face_processing__expression_matching); the delay added here makes it a memory game.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | inferred | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>In the original Hariri task the target and the choices are on the screen together, which would be Respond based on rules. Here the target face is shown first and taken away, and the choice comes after a delay with a fixation cross, so the target's emotion has to be held over the delay and then tested by a choice between two faces: Study, then be tested, as in delayed match-to-sample. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Each target is shown once and followed by one choice. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Only a fixation cross fills the delay. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair." |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | inferred | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>The paper calls the delay small; its length is in Supplemental Table 3, not read. Within a trial it can only be seconds or less. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items">items</a> (default) | items | inferred | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>One face (or shape) is studied per trial. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | assumed | The instructions are not given; there is only one target per trial, so all of it is to be kept. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>The target face is only shown; no response to it is described. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-forced-choice">forced choice</a> (nearest value) | forced choice | stated | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>The participant chooses one of two faces, the one whose emotion matches the target's. forced_choice is defined as picking the studied item back from alternatives; here the match is on the emotion, and the paper does not say whether either probe face is the target face itself, so the value is only the nearest. The proposed value is in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Each target with its pair of probes is one trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>One of the two probe faces is chosen. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | open | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>The two faces come after the target and a delay. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward or payment for the task is mentioned; Table 5 marks correct and incorrect matches, but feedback to the participant is not described. |
| Phases | none | none | inferred | No phase beyond the run of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | pictures, abstract patterns (differs) | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>Faces are the main material. Table 5 also marks shape targets and shape probes, which the text does not describe; they are taken to be the shape-matching control trials of the Hariri task. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="../tasks/vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a> | open (not compared) | stated | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>The faces show emotions (Table 5: happy and sad), and the match is to be made on the emotion, so the job is about the emotion. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair."<br>The stimuli are human faces. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation"<br>Table 5 marks a left and a right response button; the faces are projected. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | assumed | Methods, MEG recording: "In Supplemental Table 3, we give the number of trials per condition and timing for each task, with a summary of the tasks presented here."<br>The paper gives a timing for each task in Supplemental Table 3 (not read), which suggests that the program sets the pace; whether face and shape trials are blocked or mixed is not known. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** Photographs of faces showing happy or sad expressions, male and female, and shapes for control trials.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A target face is shown alone in the centre of the screen. | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair." |
| 2 | A fixation cross follows for a short delay. | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair." |
| 3 | Two probe faces are shown together in the centre. | stated | Methods, MEG recording: "We further adapted the task by temporally separating the target and match stimuli with a small delay and fixation cross. The target face is presented first alone, centrally, followed by a fixation cross, and then the two (probe) faces presented centrally as a pair." |
| 4 | The participant presses the left or the right button for the probe face whose emotion matches the target's. | inferred | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>The rule to match the emotion is stated for the original task, which the paper says was only changed by separating target and probes in time; the left and right buttons are from Table 5. |
| 5 | On some trials a shape is the target and shapes are the probes. | inferred | Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button"<br>Only Table 5 shows shape trials; that the shape is matched the same way is inferred. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Material: faces, shapes | stated | Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button" |
| Emotion of the target face: happy, sad | stated | Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button" |
| Sex of the face: male, female | stated | Table 5: "Shape target Shape probe Face target Face target – Happy emotion Face target – Sad emotion Male face stimulus Female face stimulus Face probe Face probe – Happy emotion match Face probe – Sad emotion match Correct match Incorrect match Left response button Right response button" |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy of the match | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |
| Reaction time of the choice | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |
| MEG evoked response to the single target face, and its trial-to-trial variation | stated | Methods, MEG recording: "The delay was incorporated to isolate the evoked response to a single emotional face."<br>Methods, MEG recording: "This change allows studies investigating whether the trial-to-trial variation in the magnitude or duration of the response to the first face affects the reaction time or accuracy of the choice, and whether this relationship is modulated by emotion." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition) | coder | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above."<br>The match is made on the emotion of the faces. |
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | coder | Methods, MEG recording: "The delay was incorporated to isolate the evoked response to a single emotional face."<br>The response to a single face is what the delay isolates. |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Recognition](../processes/long_term_memory.md#hed-recognition) | catalog |  |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | catalog |  |
| [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory) | catalog |  |

### Participants and recording

**Participants:** n = 65. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 65 Hariri Hammer recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule test_form | `match_on_attribute` | Pick, from a set of alternatives, the one that shares a stated attribute with the studied item - its emotion, its category, its colour - where the alternatives need not include the studied item itself. Defined by matching on an attribute across different items, as against picking the studied item back (forced_choice). A delayed conceptual match-to-sample, in which a picture is matched to another member of its category, would fall in it. No candidate in data/vocabulary_candidates.json is the same idea. | Methods, MEG recording: "The original task presents three faces in a triangle, with the target stimuli on the top and match stimuli below. The participant is required to select from the two faces on the bottom to match the emotion of the target stimuli above." |

### Game model limits

The test is a choice of the face that matches the target's emotion, which the value forced_choice (pick the studied item back) says only roughly (proposed value of the rule test_form: match_on_attribute). The shape control trials, which Table 5 shows, are not described by the game model beyond the stimulus type.

### Notes

Not stated in the paper: the number of trials, the timing of target, delay and probes (Supplemental Table 3, not read), whether the probe faces are other identities than the target, whether face and shape trials are blocked or mixed, the instructions, and any feedback. The emotions (happy, sad), the face sex, the shape trials and the left and right buttons are known only from the marker list of Table 5. The paper says some early recordings had trigger problems for this task, corrected from the PsychoPy logs.

## Modified Sternberg task (dataset label sternberg)

A string of four or six letters is shown all at once; after it a single letter appears and the participant presses the left or the right button to say whether that letter was in the string.

**In the study:** MEG session, first half: counterbalanced with the Hariri Hammer task, the resting-state recording always between them.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `sternberg`

### Relation to the catalog

**Base form of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** The memory set is shown all at once rather than one item at a time, to save time; the catalog's inclusion test does not require serial presentation, and no rule records it.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Methods, MEG recording: "The Sternberg task was developed as a probe of working memory"<br>Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>A set of letters is studied and a single probe is then judged as in the set or not. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>Each string is followed by one probe (Table 5). |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | assumed | The paper describes a delay only for the original version and does not say what is shown between the string and the probe in this one. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>Table 5 marks the string and the probe following it as separate events. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | inferred | Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>The probe follows the string within the trial; the timing is in Supplemental Table 3, not read. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items">items</a> (default) | items | stated | Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings."<br>Letters, each one an item. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | assumed | The instructions are not given; all letters of the string can be probed. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Methods, MEG recording: "The version used here presents the series in its entirety, rather than sequentially, in order to reduce the time required to complete the task."<br>The string is only shown. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-old-new">old new</a> | old new | stated | Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press" |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, MEG recording: "The version used here presents the series in its entirety, rather than sequentially, in order to reduce the time required to complete the task."<br>Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings."<br>Each letter string with its probe is one trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>The probe was in the string or not. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | inferred | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>In the string or not. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>The test comes after the material it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward or payment for the task is mentioned. |
| Phases | none | none | inferred | No phase beyond the run of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Methods, MEG recording: "The version used here presents the series in its entirety, rather than sequentially, in order to reduce the time required to complete the task."<br>Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation"<br>The strings are shown on the projected screen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>** | numbers (differs) | stated | Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>Table 5: "Right button press"<br>Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation"<br>Left and right button presses are marked; the display is projected. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | assumed | Methods, MEG recording: "In Supplemental Table 3, we give the number of trials per condition and timing for each task, with a summary of the tasks presented here."<br>The paper gives a timing for each task in Supplemental Table 3 (not read), which suggests that the program sets the pace; whether the four- and six-letter conditions are blocked or mixed is not known. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** Strings of four or six letters, and single probe letters.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 or 6 | letters in the string | stated | Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A string of four or six letters is shown all at once. | stated | Methods, MEG recording: "The version used here presents the series in its entirety, rather than sequentially, in order to reduce the time required to complete the task."<br>Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings." |
| 2 | A single probe letter follows. | stated | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press" |
| 3 | The participant presses the left or the right button to say whether the probe was in the string. | inferred | Methods, MEG recording: "The original version sequentially presents a series of digits or letters, and after a delay, presents a single digit or letter, and the participant is asked to indicate whether the letter or digit appeared in the series."<br>Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press"<br>The in-or-out judgment is stated for the original version; the two buttons are from Table 5. Which button means which is not stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Set size: 4 letters, 6 letters | stated | Methods, MEG recording: "We present two conditions: four-letter strings and six-letter strings." |
| Probe: in the string, not in the string | stated | Table 5: "4 character stimulus string 6 character stimulus string Probe following 4 character stimulus Probe following 6 character stimulus Probe character in preceding character string Probe character not in preceding character string Left button press" |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |
| Reaction time | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Methods, MEG recording: "The Sternberg task was developed as a probe of working memory" |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 65. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 65 Sternberg recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Game model limits

The game model does not say that the memory set is shown all at once rather than item by item; no rule or setting records the mode of presentation of the set.

### Notes

Not stated in the paper: the number of trials, the string duration, the delay before the probe and what fills it (Supplemental Table 3, not read), which button means in the set, the instructions, and any feedback. The probe types and the two buttons are known from the marker list of Table 5. The paper says some early recordings had trigger problems for this task, corrected from the PsychoPy logs.

## Somatosensory task (dataset label airpuff)

Brief touches are delivered to the right index finger by air pressure on a thin membrane; 15% of the expected touches are left out. No response is described.

**In the study:** MEG session, second half: the first task after the break to set up the stimulus equipment.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `airpuff`

### Relation to the catalog

**New task.** The catalog has no task for passive somatosensory stimulation, with or without omitted stimuli.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted."<br>Stimuli are delivered and the measure is the response to them and to their omission; no judgment, choice or response by the participant is described. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what the participant was told during the run. Attend is the default; it would be none if the participant was given no instruction about the touches. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted."<br>Each touch, given or left out, is one item that the program delivers at its own time. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward or payment for the task is mentioned, and what the participant was asked to do is not stated. |
| Phases | none | inferred | No phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-tactile">tactile</a> | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pressure">pressure</a> | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>Table 5: "Airpuff stimulus trigger Missing stimulus trigger"<br>A brief pneumatic touch, which the facet's definition of pressure covers (an air puff). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>A pneumatic device pressing a membrane on the finger applies the stimulus. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | inferred | Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted."<br>The program delivers or omits each stimulus at its own times; nothing waits for the participant. The interval between stimuli is in Supplemental Table 3, not read. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** Brief pneumatic touches on the right index finger, with 15% of them omitted.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | right index finger | - | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 15 | % of expected stimuli omitted (the rare event) | stated | Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After a break to set up the stimulus equipment, a membrane driven by air pressure is placed on the right index finger. | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane." |
| 2 | Brief touches are delivered one after another; 15% of the expected touches are left out. | stated | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Event: touch delivered, touch omitted | stated | Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted."<br>Table 5: "Airpuff stimulus trigger Missing stimulus trigger" |

| Measurement | Basis | Evidence |
|---|---|---|
| MEG response to the touch | stated | Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted." |
| MEG response at the time of an omitted touch (expectation of the stimulus) | stated | Methods, MEG recording: "In order to measure both the response to the stimulus as well as the expectation of the stimulus, 15% of all stimuli are omitted." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder | Methods, MEG recording: "Following a brief break to set up stimulus delivery equipment, participants receive a somatosensory task. A brief tactile stimulus is delivered to the right index finger using pneumatic pressure on a thin flexible membrane."<br>A touch on the finger is delivered and the response to it recorded. |

### Participants and recording

**Participants:** n = 64. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 64 somatosensory recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Notes

Not stated in the paper: the instruction to the participant (whether to attend, to ignore, or to watch something), the number of stimuli, the interval between them and whether it varied, the stimulus duration and pressure (Supplemental Table 3, not read), and whether the participant could hear the device. The dataset also has a label airpuffAltVer, which neither the paper nor the mirrored dataset files describe; it is listed under tasks_not_modeled.

## Go/no-go task (dataset label gonogo)

Outlines of shapes appear one after another in quick succession; the participant presses a button for every shape unless it has an X in the middle.

**In the study:** MEG session, second half: counterbalanced with the oddball task, the naturalistic viewing task always between them.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `gonogo`

### Relation to the catalog

**Base form of [Go/No-Go Task](../tasks/hedtsk_go_no_go.md).** Shape outlines replace the catalog's example letters; stimulus type is one of the catalog's listed manipulations of the base form.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Each shape is answered by a press or held back by an instructed rule that depends only on the shape in view. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Nothing besides the habit of pressing competes with the response; that habit is said by response_demand. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | No cue before the shapes is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>The decision depends only on the shape in view. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>No press when there is an X in the middle. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | classify | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Each shape is sorted into go (no X) or no-go (an X in the middle). |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>The participants are told the rule. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | No change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>The shapes come rapidly, but each is answered or withheld on its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | assumed | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>The rule to respond to every shape unless it has an X makes go the usual case, but the share of no-go trials is not given in the text (Supplemental Table 3, not read). |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Button press response"<br>A press or no press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Button press response" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Button press response"<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Button press response"<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward or payment for the task is mentioned. |
| Phases | none | none | inferred | No phase beyond the run of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>** | letters (differs) | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Outlines of shapes; the no-go mark is an X in the middle of the shape, written as a letter in the paper. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Table 5: "Button press response"<br>Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation" |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>** | fixed time trials, deadline trials (differs) | inferred | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>The shapes are presented rapidly by the program, so the run does not wait for the participant. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** Outlines of shapes, some with an X in the middle.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Outlines of shapes are shown one at a time in quick succession. | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an" |
| 2 | The participant presses a button for every shape that has no X in the middle and holds back when it has one. | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Button press response" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus: go (no X), no-go (X in the middle) | stated | Methods, MEG recording: "participants are rapidly presented outlines of shapes, and respond to every shape unless there is an"<br>Table 5: "Go stimulus with correct response* Go stimulus with incorrect response* No-go stimulus with correct response* No-go stimulus with incorrect response*" |

| Measurement | Basis | Evidence |
|---|---|---|
| Correct and incorrect responses to go and no-go stimuli (hits, misses, correct rejections, false alarms) | stated | Table 5: "Go stimulus with correct response* Go stimulus with incorrect response* No-go stimulus with correct response* No-go stimulus with incorrect response*"<br>Table 5: "For the go/no-go task, markers were used to encode trials with correct or incorrect responses." |
| Reaction time | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 64. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 64 go/no-go recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Notes

Not stated in the paper: the share of no-go trials, the number of trials, the stimulus duration and the time between shapes (Supplemental Table 3, not read), which shapes were used, the instructions, and any feedback. The paper refers to an earlier MEG go/no-go (Vidal et al., 2012) as the model for this one.

## Three-stimulus oddball task (dataset label oddball)

The participant hears a stream of sounds: a common 1 kHz tone, a rare higher 1.5 kHz tone, and a burst of white noise; they press a button only for the high tone.

**In the study:** MEG session, second half: counterbalanced with the go/no-go task, the naturalistic viewing task always between them.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `oddball`

### Relation to the catalog

**Base form of [Oddball Task](../tasks/hedtsk_oddball.md).** Classic three-stimulus oddball: one white noise as the rare non-target. The nearest variant, the Three-Stimulus Novelty Oddball (hedvar_oddball__three_stimulus_novelty_oddball), uses varied novel sounds as the third event; a single repeated white noise is not that.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>Each sound is answered by a press or not under an instructed rule that depends only on the sound. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | No competing feature or item is described; the white noise is a rare non-target, said under the manipulations. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | No cue before the sounds is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The high tone is identified by its own pitch. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>A press is made only for the target; standards and noise get none. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The participant signals each occurrence of the target tone. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | No change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>Each sound is a separate event answered or not on its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The target is the higher-pitched rare tone. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>A press or no press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The participants are asked to press for the target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward or payment for the task is mentioned. |
| Phases | none | none | inferred | No phase beyond the run of trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-noise">noise</a> | open (not compared) | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>Table 5: "Standard (1 kHz tone) Target (1.5 kHz tone) Distractor (White noise) Response" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | open (not compared) | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The device that played the sounds (earphones or tubes, as is usual in MEG) is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The sounds come in a preset order set by the program. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** A 1 kHz standard tone, a 1.5 kHz target tone, and a white-noise distractor.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 1 (standard), 1.5 (target) | kHz (tones) | stated | Table 5: "Standard (1 kHz tone) Target (1.5 kHz tone) Distractor (White noise) Response" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Standard tones, rare high tones and white-noise bursts are played one after another, in one of four randomized orders. | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone." |
| 2 | The participant presses a button for each high-pitched rare tone and does nothing for the others. | stated | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sound: standard (1 kHz tone), target (1.5 kHz tone), distractor (white noise) | stated | Table 5: "Standard (1 kHz tone) Target (1.5 kHz tone) Distractor (White noise) Response" |

| Measurement | Basis | Evidence |
|---|---|---|
| Correct and incorrect responses | stated | Table 5: "Standard (1 kHz tone) Target (1.5 kHz tone) Distractor (White noise) Response"<br>Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |
| Reaction time to targets | stated | Methods, MEG recording: "Accuracy and reaction time can be calculated from the marker timing files for all tasks." |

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
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | coder | Methods, MEG recording: "The three-stimulus oddball consists of three stimuli presented in one of four randomized orders. There is a standard tone, a higher-pitched rare tone, and a white noise stimulus; participants are asked to respond via button press to the high-pitched rare tone."<br>The target is told from the standard by its pitch. |

### Participants and recording

**Participants:** n = 63. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 63 three-stimulus oddball recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Notes

Not stated in the paper: the probabilities of standard, target and noise, the number of stimuli, the interval between them, the sound level and how the sounds were delivered (Supplemental Table 3, not read), and what the four randomized orders are. The tone frequencies are from Table 5 only.

## Naturalistic viewing task (dataset label movie)

The participant watches the 9-minute short film Growth by Sil van der Woerd, with sound but no dialogue, from start to end.

**In the study:** MEG session, second half: always between the go/no-go and the oddball tasks.

**In the dataset:** [on005752](https://nemar.org/dataexplorer/detail?dataset_id=on005752) `movie`

### Relation to the catalog

**New task.** No catalog task is free viewing of a film with no judgment and no report.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film"<br>Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)."<br>A film is shown and nothing is asked about it during or after, so it is taken in without a judgment or a choice. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film"<br>The paper calls it a naturalistic viewing task but does not give the instruction; watching the film is the default, attend. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)."<br>The film plays through from start to end, and nothing in it marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward or payment for the task is mentioned. |
| Phases | none | inferred | The film is shown once with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)."<br>The film has a picture and audio. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a> | stated | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Preprocessing methods: "A ProPixx projector was used for all visual presentation"<br>The film is projected; the device that played the audio is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** The short film Growth by Sil van der Woerd, about 9 minutes, with audio and no dialogue, shown without its credits.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 9 | min | stated | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant watches the whole film, with its sound, apart from the credits. | stated | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film"<br>Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)." |
| 2 | After the session the participant receives the film's credits on paper. | stated | Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)." |

| Measurement | Basis | Evidence |
|---|---|---|
| MEG during film viewing, aligned to the start of the film | stated | Table 5: "Marks beginning of film presentation." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | Methods, MEG recording: "The naturalistic viewing task consists of the approximately 9-minute short film"<br>A film is watched. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Methods, MEG recording: "The film contains audio, but no dialogue, and is presented in its entirety (excluding the credits, which were distributed on paper to all participants after the session)."<br>The film has audio. |

### Participants and recording

**Participants:** n = 63. Healthy research volunteers of the NIMH Research Volunteer study who chose the optional MEG session; 67 had MEG in the first release (ages 20-64, 46 female, 21 male), and Table 4 gives 63 naturalistic viewing recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Notes

Not stated in the paper: the instruction to the participant, the screen size and sound delivery, and any question about the film. The film's emotional content is not described, so no emotional aspect is coded.

## Eyes-closed resting state (MEG)

The participant keeps the eyes closed and stays still for 6 minutes while MEG is recorded, with no other instruction.

**In the study:** MEG session, first half, always between the Hariri Hammer and the Sternberg tasks.

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes closed, 6 minutes, between two tasks.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Methods, MEG task battery: "The resting state scan is 6 minutes in duration, and participants are given no specific instructions other than to close their eyes and remain still."<br>The only instruction is to close the eyes and remain still, and nothing is presented or answered; keeping that state is the whole job, which is Hold state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, MEG task battery: "The resting state scan is 6 minutes in duration, and participants are given no specific instructions other than to close their eyes and remain still."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during rest; the paper mentions no reward. |
| Phases | none | none | inferred | Methods, MEG task battery: "The resting state scan is 6 minutes in duration, and participants are given no specific instructions other than to close their eyes and remain still."<br>One unbroken 6-minute recording; no phase of the vocabulary applies. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Table 1, MEG row: "11.97 20–64 68.66% 31.34%"<br>The MEG participants were 20 to 64 years old (mean about 34), which spans the young adult, adult and older adult ranges; the paper gives the range for the MEG group as a whole, not per task. |

### Settings and material

**Material:** None; eyes closed.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6 | min | stated | Methods, MEG task battery: "The resting state scan is 6 minutes in duration, and participants are given no specific instructions other than to close their eyes and remain still." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Between the Hariri Hammer task and the Sternberg task, the participant closes the eyes and stays still for 6 minutes, with no other instruction. | stated | Methods, MEG task battery: "The first half of the MEG session consists of a modified Hariri Hammer task, a modified Sternberg task, and a resting state acquisition. The order is counterbalanced across subjects, with either the Hariri Hammer or Sternberg occurring first or last, and the resting state acquisition always acquired between the two tasks."<br>Methods, MEG task battery: "The resting state scan is 6 minutes in duration, and participants are given no specific instructions other than to close their eyes and remain still." |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting MEG (no analysis in this paper) | stated | Table 4<br>Table 4 lists the recording among the MEG recordings; the paper describes the data and does not analyse them. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 67. Healthy research volunteers who chose the optional MEG session; Table 4 gives 67 eyes-closed resting-state recordings.

**Recorded:** MEG (275-channel CTF system, 1200 Hz)

### Notes

No task label of dataset on005752 names this recording (the labels are airpuff, airpuffAltVer, artifact, gonogo, haririhammer, movie, oddball and sternberg), so dataset_tasks is empty. Not stated: whether the lights were dimmed. The eyes-open resting-state fMRI of the MRI visit is a separate recording and is not modeled here.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Artifact recording (dataset label artifact): 1 answers are still `assumed`
- Modified Hariri Hammer task (dataset label haririhammer): 3 answers are still `assumed`
- Modified Hariri Hammer task (dataset label haririhammer): 1 answers use the nearest value
- Modified Hariri Hammer task (dataset label haririhammer): 1 differences from the base form of hedtsk_delayed_match_to_sample
- Modified Hariri Hammer task (dataset label haririhammer):   facet stimulus_type: ['faces', 'shapes'], catalog ['abstract_patterns', 'pictures']
- Modified Sternberg task (dataset label sternberg): 4 answers are still `assumed`
- Modified Sternberg task (dataset label sternberg): 1 differences from the base form of hedtsk_sternberg_item_recognition
- Modified Sternberg task (dataset label sternberg):   facet stimulus_type: ['letters'], catalog ['numbers']
- Somatosensory task (dataset label airpuff): 2 answers are still `assumed`
- Go/no-go task (dataset label gonogo): 2 answers are still `assumed`
- Go/no-go task (dataset label gonogo): 2 differences from the base form of hedtsk_go_no_go
- Go/no-go task (dataset label gonogo):   facet stimulus_type: ['letters', 'shapes'], catalog ['letters']
- Go/no-go task (dataset label gonogo):   facet trial_structure: ['fixed_time_trials'], catalog ['deadline_trials', 'fixed_time_trials']
- Three-stimulus oddball task (dataset label oddball): 1 answers are still `assumed`
- Three-stimulus oddball task (dataset label oddball): 0 differences from the base form of hedtsk_oddball
- Naturalistic viewing task (dataset label movie): 2 answers are still `assumed`
- Eyes-closed resting state (MEG): 1 answers are still `assumed`
- Eyes-closed resting state (MEG): 0 differences from the base form of hedtsk_rest
- Eyes-closed resting state (MEG): no session places this task
