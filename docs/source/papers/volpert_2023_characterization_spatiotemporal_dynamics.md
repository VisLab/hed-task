# Volpert et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Volpert, V., Xu, B., Tchechmedjiev, A., Harispe, S., Aksenov, A., Mesnildrey, Q., &amp; Beuter, A. (2023). Characterization of spatiotemporal dynamics in EEG data during picture naming with optical flow patterns. Mathematical Biosciences and Engineering, 20(6), 11429-11463.

**Paper:** DOI [10.3934/mbe.2023507](https://doi.org/10.3934/mbe.2023507); [full text read](https://doi.org/10.3934/mbe.2023507)

**Datasets:** NEMAR [on004554](https://nemar.org/dataexplorer/detail?dataset_id=on004554); OpenNeuro [ds004554](https://openneuro.org/datasets/ds004554)

**Model file:** `data/paper_models/volpert_2023_characterization_spatiotemporal_dynamics.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF. The Supplementary Materials the text refers to (A to D) are printed in the same PDF as its appendix, and Appendix A.1 is the only description of the task.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on004554 (OpenNeuro ds004554): participants and the three phases of each trial.
- **dataset sidecar** (dataset file; full text, 2026-12-04): task-picturenaming_events.json of dataset on004554 (OpenNeuro ds004554): column descriptions, including a response_time column; no HED and no levels.

## Session structure

**recording session.** An EEG recording of 270 picture-naming trials, with the participant's voice recorded, and a handedness questionnaire used to screen participants. The paper does not say how many sessions there were; one is modeled.

**Order of the parts:** not stated. Appendix A.2, Data preprocessing and analysis: "The raw signal from the 96 channels for all 270 trials were first epoched with duration 5.5 seconds" Appendix A.1, Data collection: "voice was recorded and synchronized with EEG (96 EEG channels with sampling frequency 1 kHz)." Appendix A.1, Data collection: "Inclusion criteria were normal (or corrected to normal) vision and hearing, and right-handedness as assessed by a handedness questionnaire [37]." The handedness questionnaire was used for inclusion, but when it was given relative to the recording is not stated, so the order of the parts is not stated. The paper does not mention practice, rest, blocks or breaks, or the order of the 70 control-word trials among the others.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | handedness questionnaire (screening) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Used for inclusion; when it was given is not stated. |
| 2 | picture naming | modeled below: **Picture naming task (dataset label picturenaming)** | 270 trials. |

## Picture naming task (dataset label picturenaming)

A black-and-white line drawing appears on a screen and, 1.5 s after it appears, a prompt tells the participant to say its name aloud; the voice is recorded. In 70 of the 270 trials the item to name is the same control word, chien (dog).

**In the study:** The only task of the study; its EEG is used to test properties of optical flow patterns derived from simulations.

**In the dataset:** [on004554](https://nemar.org/dataexplorer/detail?dataset_id=on004554) `picturenaming`

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** Naming is delayed to a prompt 1.5 s after the picture on every trial; the catalog lists a delayed go signal among the manipulations of the base form (response release), so this is not taken as a variant. One item recurs as a control word in 70 of 270 trials. The participants span ages 18-70.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Appendix A.1, Data collection: "Pictures for the task were taken from the Snodgrass &amp; Vanderwart black-and-white line drawing corpus [38]. Pictures were shown on a screen."<br>Section 4, Patterns during picture naming: "before picture onset (time 0, t0) to the start of the naming prompt at t0 + 1.5 s."<br>Each picture calls for one spoken response, its name, which depends only on the picture in front of the participant; nothing studied earlier is tested. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | assumed | The paper says only that the pictures were shown on a screen; it is silent on anything else in the display, so no distractor word, mask or competing feature is assumed. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | Fig. 7 caption: "Baseline ([-2 s, 0 s]) – period before onset of picture presentation"<br>The 2-s baseline is an analysis window; the paper is silent on what, if anything, is shown before the picture, so a fixation cross or alerting signal is neither stated nor excluded and the default none is taken. The naming prompt comes after the picture, so it is not a cue before the target; it is recorded in the procedure and settings. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | The name depends on the present picture alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Fig. 7 caption: "Denom ([1.5 s, 3 s]) – naming period."<br>Every trial has a naming period. The participant waits for the prompt before naming on every trial, which is a delay of the response, not a withheld response; no trials without naming are described. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | stated | Section 2.2, Spatiotemporal dynamics in EEG data: "In this section we will consider spatiotemporal dynamics of the EEG data during a picture-naming task for 16 human subjects."<br>Naming a picture is saying which object it is, by name. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | README.md, line 7: "Participants were required to name the pictures shown on a screen." (source: dataset readme)<br>The paper does not give the instructions; that participants were required to name the pictures implies they were told to. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Only one job, naming, is described for all 270 trials. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Section 3.3, Optical flow patterns in EEG data: "The EEG data for all 16 subjects and 270 trials are included in the analyses." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Every trial shows a picture to be named. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | README.md, line 7: "Participants were required to name the pictures shown on a screen." (source: dataset readme)<br>Fig. 7 caption: "Denom ([1.5 s, 3 s]) – naming period."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | README.md, line 7: "Participants were required to name the pictures shown on a screen." (source: dataset readme)<br>Fig. 7 caption: "Denom ([1.5 s, 3 s]) – naming period."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | README.md, line 7: "Participants were required to name the pictures shown on a screen." (source: dataset readme)<br>Fig. 7 caption: "Denom ([1.5 s, 3 s]) – naming period."<br>The answer is asked aloud on every trial, so the participant knew of it; the paper does not quote the instructions. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The name is said after a prompt 1.5 s after the picture appears. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper says nothing about payment, reward, feedback or an instruction to favour speed or accuracy. |
| Phases | none | none | inferred | No learning, transfer or calibration phase is described; the three intervals of a trial (baseline, after the picture, naming) are parts of each trial, not phases of the game. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Appendix A.1, Data collection: "Pictures were shown on a screen."<br>The form of the naming prompt is not described, so it adds no modality. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | pictures | stated | Appendix A.1, Data collection: "Pictures for the task were taken from the Snodgrass &amp; Vanderwart black-and-white line drawing corpus [38]." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | computer screen, microphone | inferred | Appendix A.1, Data collection: "Pictures were shown on a screen."<br>Appendix A.1, Data collection: "voice was recorded and synchronized with EEG (96 EEG channels with sampling frequency 1 kHz)."<br>The paper says only 'a screen'; that it is a computer screen is inferred from the timed, EEG-synchronized presentation. A recorded voice implies a microphone, which is not named. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | assumed | Fig. 7 caption: "Poststim ([0 s, 1.5 s]) – after picture was presented; Denom ([1.5 s, 3 s]) – naming period."<br>Section 3.3, Optical flow patterns in EEG data: "For each event trial, which lasted 5000 ms"<br>Within a trial the picture and the naming prompt come at fixed times, and one passage gives a fixed trial length. The interval between trials, and whether the participant starts each trial, are not stated, so the set pace across trials is assumed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Appendix A.1, Data collection: "Sixteen native French-speaking men aged 18–70 years participated in the Picture Naming Task study."<br>The age range 18-70 spans the three adult groups; the task was not adapted for any of them. |

### Settings and material

**Material:** Black-and-white line drawings from the Snodgrass and Vanderwart corpus, named in French; one item, chien (dog), recurs in 70 of the 270 trials.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 270 (70 with the control word, 200 with other words) | trials | stated | Section 4, Patterns during picture naming: "The 270 trials of picture naming were separated into two groups: a group of 70 trials with the single control word"<br>Section 4, Patterns during picture naming: "and another group with the remaining 200 trials with all other words." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A baseline period of 2 s precedes the picture; what is on the screen during it is not described. | stated | Fig. 7 caption: "Baseline ([-2 s, 0 s]) – period before onset of picture presentation" |
| 2 | A black-and-white line drawing appears on the screen. | stated | Fig. 4 caption: "An image appears on the screen at time 0."<br>Appendix A.1, Data collection: "Pictures for the task were taken from the Snodgrass &amp; Vanderwart black-and-white line drawing corpus [38]." |
| 3 | The participant waits; 1.5 s after the picture appears a naming prompt is given. | stated | Section 4, Patterns during picture naming: "before picture onset (time 0, t0) to the start of the naming prompt at t0 + 1.5 s."<br>Fig. 11 caption: "during visual stimulus but before naming (poststim), and during naming (denom)." |
| 4 | The participant says the name of the pictured object aloud during a naming period from 1.5 to 3 s; the voice is recorded. | stated | Fig. 7 caption: "Denom ([1.5 s, 3 s]) – naming period."<br>Appendix A.1, Data collection: "voice was recorded and synchronized with EEG (96 EEG channels with sampling frequency 1 kHz)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Word: the single control word chien (dog, 70 trials), other words (200 trials) | inferred | Section 4, Patterns during picture naming: "The 270 trials of picture naming were separated into two groups: a group of 70 trials with the single control word"<br>Section 4, Patterns during picture naming: "The results are similar for the other group of words containing the repetition of the control word."<br>The paper calls chien a control word and its trials a repetition, but does not say why it was repeated or how its trials were ordered among the others. |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of optical flow patterns (source, sink, saddle, spiral-in, spiral-out) over the trial, by frequency band and scalp zone | stated | Section 4, Patterns during picture naming: "The number of each type of patterns (i.e., source, sink, saddle, spiral-in, spiral-out) was analyzed for each of the 16 subjects by EEG signal frequency band (delta, theta, alpha, beta) and by cortical" |
| Proportion of time points at which the number of saddle patterns increases, in the baseline, after-picture and naming intervals | stated | Section 4, Patterns during picture naming: "gives the proportion of time points where the function Np(ti) is increasing." |
| Spatial overlap of the clusters of each pattern type | stated | Section 3.3, Optical flow patterns in EEG data: "Overall, as shown in Figure 8, source–sink–spiral cluster regions overlap with each other greatly, with median percentages around 60%, and hence have high spatial correlation." |
| Trial-averaged EEG (ERP) and global field power after picture onset | stated | Fig. 4 caption: "EEG signal time series averaged across all trials during naming (upper panel) in three healthy human subjects (S17, S05, S07)" |
| Response time per trial, a column of the dataset's events files; the paper does not report it | inferred | task-picturenaming_events.json, response_time, line 17: "Response time measued in seconds." (source: dataset sidecar)<br>Only a generic column description in the dataset sidecar mentions a response time; it does not show that the column holds values, and the paper has no response-time measure. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | authors | Title: "Characterization of spatiotemporal dynamics in EEG data during picture naming with optical flow patterns" |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | authors | Section 6, Conclusions: "Furthermore, we have documented the changes in spatiotemporal cortical patterns occurring at specific moments of a language task (naming task) performed by human subjects." |
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Fig. 4 caption: "Image recognition and processing is associated with the ERP increase in the first 300 ms." |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Section 4, Patterns during picture naming: "The second event interval (before naming) is characterized by a weak increase (or plateau) of the number of patterns which further decreases, likely due to anticipating vocal articulation."<br>The authors relate a change in the EEG patterns to the coming articulation of the name. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | catalog |  |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 16. Sixteen native French-speaking right-handed men aged 18-70 years, with normal or corrected vision and hearing and no history of neurological or psychiatric disorder, drug addiction or head trauma. The dataset README says 20 were recorded and the first four excluded for hardware failure.

**Recorded:** EEG (96 channels, 1 kHz), voice recording

### Notes

The paper is about an analysis method and describes the task only in Appendix A.1 and in figure captions. Not stated: what the naming prompt is or which sense it reaches; whether the picture stays on screen until or after the prompt; the time between trials and whether trials are self-started; the number of distinct pictures; why chien is repeated and how its 70 trials are ordered among the others; the instructions, any speed emphasis, practice, and payment; whether naming errors were scored. The paper analyzes no behavior; the dataset events carry a response_time column (task-picturenaming_events.json line 17). Inside the paper, one passage gives a trial as 5000 ms while Appendix A.2 epochs 5.5 s, and the ethics number is written Avis-2020-0901-3 in the main text and Avis-2020-09-01-3 in Appendix A.1. Dataset files compared with the paper: README.md line 5 says 20 subjects took part and the first four were excluded for hardware failure, while the paper (Appendix A.1) says sixteen men participated; README.md line 7 calls the events 'random pictures', while the paper says 70 of the 270 trials have the single control word chien; dataset_description.json line 13 names the task 'Forced Picture Naming Task', a word the paper does not use. The trial timing in README.md line 7 agrees with the paper. Timing: onset to onset 1.5 s, picture onset to naming prompt.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Picture naming task (dataset label picturenaming): 4 answers are still `assumed`
- Picture naming task (dataset label picturenaming): 0 differences from the base form of hedtsk_picture_naming
