# Sivakumar et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Sivakumar, V., Seely, J., Du, A., Bittner, S. R., Berenzweig, A., Bolarinwa, A., Gramfort, A., &amp; Mandel, M. I. (2024). emg2qwerty: A large dataset with baselines for touch typing using surface electromyography. Advances in Neural Information Processing Systems 37 (NeurIPS 2024), Datasets and Benchmarks Track.

**Paper:** DOI [10.52202/079017-2899](https://doi.org/10.52202/079017-2899); [full text read](https://doi.org/10.52202/079017-2899)

**Datasets:** NEMAR [nm000104](https://nemar.org/dataexplorer/detail?dataset_id=nm000104)

**Model file:** `data/paper_models/sivakumar_2024_emg2qwerty_large_dataset.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published NeurIPS 2024 Datasets and Benchmarks paper with its datasheet and appendices; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000104: participants, hardware, recording setup and session protocol.
- **dataset sidecar** (dataset file; full text, 2026-12-09): task-typing_events.json of NEMAR dataset nm000104: the keystroke and prompt event values.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of NEMAR dataset nm000104: 108 rows, age and sex all n/a.

## Session structure

**screening.** Before inclusion, a self-report of touch-typing ability and then a typing test.

**Order of the parts:** fixed. Section 4, Data Collection Setup: "Data collection participants were initially screened for their touch typing ability via self-reporting. Those reported as being able to type without looking at the keyboard and achieve the correct finger to key mapping at least about 90% of the time subsequently took part in a typing test, and only those meeting adequate typing speed and accuracy levels were included in the study." Only those who reported the skill took the test.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | self-report of touch-typing ability | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Form of the self-report not stated. |
| 2 | typing test of speed and accuracy | not modeled here | Not described; thresholds not given. |

**typing session.** The participant puts on a wristband on each wrist and types prompted text for 9.5 to 47.5 minutes; the bands are taken off at the end. Each participant did 1 to 18 such sessions, 10 on average.

**Order of the parts:** fixed. Section 4, Data Collection Setup: "Participants partake in a few sessions of typing prompted text after donning two sEMG-RDs, one per wrist." Section 4, Data Collection Setup: "Between sessions, the bands were doffed and donned to include realistic variability in electrode placement and therefore the recorded signals." The bands go on before the typing; the session is one task.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | putting on the two sEMG wristbands | not modeled here | - |
| 2 | typing prompted text | modeled below: **Touch typing of prompted text (dataset label typing)** | 9.5 to 47.5 min, depending on typing speed. |

## Touch typing of prompted text (dataset label typing)

Wearing an sEMG wristband on each wrist, the participant touch-types the text shown to them - random dictionary words and sentences from Wikipedia, in lower case with basic punctuation - on a physical keyboard, correcting typos with backspace as they like.

**In the study:** Data collection for the emg2qwerty dataset: 1,135 sessions from 108 participants, released as NEMAR nm000104.

**In the dataset:** [nm000104](https://nemar.org/dataexplorer/detail?dataset_id=nm000104) `typing`

### Relation to the catalog

**New task.** No catalog task has the participant copy-type prompted text. Motor sequence learning, the nearest, repeats one short fixed finger sequence to be learned as fast as possible; here the text changes from prompt to prompt and the typing is a skill already learned.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>Section 3, Related Work: "In contrast, we present non-invasive sEMG recordings of the natural, rapidly time-varying task of typing on a keyboard."<br>The text to type is given, so nothing is decided, judged or worked out; the key presses and the muscle activity that makes them are what is recorded, to train a decoder. That is Make a movement. Typing errors are not scored as part of the task. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-sequence">sequence</a> | inferred | Section 4, Data Collection Setup: "A keylogger records the typed characters, together with key-down and key-up timestamps, as ground-truth."<br>Typing a text is an ordered series of different key presses, which the definition of sequence names. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a> | inferred | Section 4, Data Collection Setup: "Session duration varied from 9.5 to 47.5 minutes depending on the typing speed of the participant"<br>Each prompt starts the typing of its text, and the participant types it at their own speed: the session length depends on the participant's typing speed, so the amount of text is set and the rate is not. No beat or instruction to type as fast as possible is mentioned. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | stated | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>The prompted text says which keys to press. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>Each prompted text, a run of words or a sentence, is one trial, typed before the next one; the paper does not say how one prompt gives way to the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Appendix A, Collection Process: "External participants were compensated pursuant to their agreement with their employer, a vendor company that Meta engaged to recruit and hire study participants."<br>Payment was for taking part, through the participants' employer, which is not a motivator; nothing is won or lost in the task, and no emphasis on speed or accuracy is mentioned. |
| Phases | none | inferred | The collection is open loop: no decoder acts during typing, and no learning, test or calibration phase is described. Several sessions per participant are repeats of the same task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>value, Levels: ""prompt": "Text prompt displayed to participant"" (source: dataset sidecar)<br>The paper says only that the participant is prompted with text; a written text prompt is seen, and the events sidecar says the prompt is displayed. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Section 4, Data Collection Setup: "The text prompts consist of words sampled randomly from a dictionary as well as sentences sampled from English Wikipedia (after filtering out offensive terms), and are processed to only contain lower-case and basic punctuation characters."<br>Random dictionary words are words; Wikipedia sentences are text. The basic punctuation is part of the text. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>Section 4, sEMG-RD Hardware: "Data are digitized on the sEMG-RD and streamed via Bluetooth to the laptop that the subject is simultaneously typing on."<br>The keyboard is stated. That the prompts appear on the screen of the laptop the participant types on is inferred: the paper names the laptop but not where the prompt is shown. The sEMG wristbands record and are listed under recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | inferred | Section 4, Data Collection Setup: "Session duration varied from 9.5 to 47.5 minutes depending on the typing speed of the participant"<br>Each prompt is typed at the participant's own speed and the session length follows the typing speed, so the run waits for the participant. How the participant moves from one prompt to the next is not stated. There are no blocks of conditions. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Appendix A, Collection Process: "External participants were compensated pursuant to their agreement with their employer"<br>External participants were hired through a vendor company, and all were screened typists taking part by informed consent; no ages are given in the paper and participants.tsv has n/a for every age, so the adult age groups are assumed. No patient group. |

### Settings and material

**Material:** Text prompts of random dictionary words and of sentences from English Wikipedia, filtered for offensive terms and reduced to lower case and basic punctuation, typed on an Apple Magic Keyboard (US English).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 9.5 to 47.5 min per session (mean 18.0); 1 to 18 sessions per participant (mean 10) | - | stated | Section 4, Data Collection Setup: "Session duration varied from 9.5 to 47.5 minutes depending on the typing speed of the participant"<br>Section 3, Related Work: "with 108 subjects and an average of 10 sessions per subject"<br>Table 2<br>The mean session length and the range of sessions per participant are from Table 2. The datasheet in Appendix A gives a session as 10 to 45 minutes. |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | self-reported correct finger-to-key mapping at least about 90% of the time without looking at the keyboard, then adequate speed and accuracy on a typing test (levels not given) | - | stated | Section 4, Data Collection Setup: "Data collection participants were initially screened for their touch typing ability via self-reporting. Those reported as being able to type without looking at the keyboard and achieve the correct finger to key mapping at least about 90% of the time subsequently took part in a typing test, and only those meeting adequate typing speed and accuracy levels were included in the study."<br>A participant was kept only above a level of typing skill, which is a performance criterion acting on inclusion. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the study, the person reports whether they can type without looking at the keyboard with the right finger on the right key about 90% of the time; those who can take a typing test, and only those with adequate speed and accuracy go on. | stated | Section 4, Data Collection Setup: "Data collection participants were initially screened for their touch typing ability via self-reporting. Those reported as being able to type without looking at the keyboard and achieve the correct finger to key mapping at least about 90% of the time subsequently took part in a typing test, and only those meeting adequate typing speed and accuracy levels were included in the study." |
| 2 | The participant puts on two sEMG wristbands, one on each wrist. | stated | Section 4, Data Collection Setup: "Participants partake in a few sessions of typing prompted text after donning two sEMG-RDs, one per wrist." |
| 3 | Text is shown, a run of random words or a sentence, and the participant touch-types it on the keyboard at their own speed. | inferred | Section 4, Data Collection Setup: "During each session, the participant is prompted with a sequence of text that they type on an Apple Magic Keyboard (US English)."<br>Section 4, Data Collection Setup: "The text prompts consist of words sampled randomly from a dictionary as well as sentences sampled from English Wikipedia (after filtering out offensive terms), and are processed to only contain lower-case and basic punctuation characters."<br>Section 4, Data Collection Setup: "Session duration varied from 9.5 to 47.5 minutes depending on the typing speed of the participant"<br>The paper says the text is prompted, not how; a prompt to be typed must be read, so it is taken to be shown. That the participant types at their own speed follows from session length depending on typing speed. |
| 4 | The participant may use backspace freely to correct typos. | stated | Section 4, Data Collection Setup: "Participants are allowed to freely use the backspace key to correct for typos." |
| 5 | The participant goes on through a sequence of prompts until the session ends, after 9.5 to 47.5 minutes. | stated | Section 4, Data Collection Setup: "Session duration varied from 9.5 to 47.5 minutes depending on the typing speed of the participant" |
| 6 | Between sessions the wristbands are taken off and put back on. | stated | Section 4, Data Collection Setup: "Between sessions, the bands were doffed and donned to include realistic variability in electrode placement and therefore the recorded signals." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Prompt type: random dictionary words, Wikipedia sentences | stated | Section 4, Data Collection Setup: "The text prompts consist of words sampled randomly from a dictionary as well as sentences sampled from English Wikipedia (after filtering out offensive terms), and are processed to only contain lower-case and basic punctuation characters." |
| Band placement: wristbands taken off and put back on between sessions, so that electrode placement varies from session to session | stated | Section 4, Data Collection Setup: "Between sessions, the bands were doffed and donned to include realistic variability in electrode placement and therefore the recorded signals." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at both wrists, 32 channels (16 per wristband) at 2 kHz, throughout the typing | stated | Section 4, sEMG-RD Hardware: "Each sEMG-RD has 16 differential electrode pairs utilizing dry gold-plated electrodes. Signals are sampled at 2 kHz" |
| The typed characters with key-down and key-up times, from a keylogger | stated | Section 4, Data Collection Setup: "A keylogger records the typed characters, together with key-down and key-up timestamps, as ground-truth." |
| Typing rate in keys per minute, per participant | stated | Table 2 |
| Character error rate of decoders trained on the recordings, for 8 held-out participants | stated | Section 4, Metric: "We measure the predictive power of the models in terms of Character Error Rate (CER), which we define as the Levenshtein edit-distance between the predicted and the ground-truth sequences of keystrokes, normalized by the length of the ground-truth sequence."<br>A measure of the decoder, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Finger movements on the keys are the whole task. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | Each prompt is read before and while it is typed. |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Section 5.1, Model Architecture: "the sEMG of a keystroke is affected by the characters typed immediately before and after it due to various preparatory behaviors."<br>The paper notes that the muscle activity of a keystroke carries preparation for the next ones. |

### Participants and recording

**Participants:** n = 108. 108 touch typists screened by self-report and a typing test; external participants were employees of a vendor company engaged by Meta (the paper does not say how many were external); 1,135 sessions, 1 to 18 per participant.

**Recorded:** Surface EMG at both wrists (two sEMG-RD wristbands, 16 differential channels each, 2 kHz), Keylogger: typed characters with key-down and key-up times

### Game model limits

The rule answers say that cued text is typed as a series of key presses at the participant's own speed. They do not say that the participants were selected for touch-typing skill, nor that the wristbands were put on afresh for each session on purpose to vary the recording.

### Notes

The paper does not say where the prompts were shown (a laptop screen is inferred), whether the typed characters were echoed on screen, how many prompts a session held, how long one prompt was, how the participant moved to the next prompt, the threshold of the typing test, or the participants' ages. It gives session length as 9.5 to 47.5 minutes in Section 4 and Table 2 but as 10 to 45 minutes in the datasheet (Appendix A). Where the dataset files differ from the paper: README.md line 28 gives the screening as touch typists with more than 90% correct finger-to-key mapping, while the paper has a self-report of at least about 90% followed by a typing test of speed and accuracy; README.md line 235 says age, sex and handedness were not collected, while the paper says only that the metadata were de-identified; README.md line 27 says handedness is marked n/a, but participants.tsv has only age and sex columns.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Touch typing of prompted text (dataset label typing): 2 answers are still `assumed`
