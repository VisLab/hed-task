# Kaifosh et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Kaifosh, P., Reardon, T. R., &amp; CTRL-labs at Reality Labs. (2025). A generic non-invasive neuromotor interface for human-computer interaction. Nature, 645, 702-711.

**Paper:** DOI [10.1038/s41586-025-09255-w](https://doi.org/10.1038/s41586-025-09255-w); [full text read](https://doi.org/10.1038/s41586-025-09255-w)

**Datasets:** NEMAR [nm000105](https://nemar.org/dataexplorer/detail?dataset_id=nm000105); NEMAR [nm000106](https://nemar.org/dataexplorer/detail?dataset_id=nm000106); NEMAR [nm000107](https://nemar.org/dataexplorer/detail?dataset_id=nm000107)

**Model file:** `data/paper_models/kaifosh_2025_generic_non_invasive.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper, with its Methods, Extended Data figure captions and reporting summary; full text extracted from the PDF.
- **dataset readme nm000105** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000105 (discrete gestures): gesture list, recording protocol, events.
- **dataset sidecar nm000105** (dataset file; full text, 2026-12-09): task-discretegestures_events.json of NEMAR dataset nm000105: the levels of the value column.
- **dataset readme nm000106** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000106 (handwriting): recording protocol and session length.
- **dataset sidecar nm000106** (dataset file; full text, 2026-12-09): task-handwriting_events.json of NEMAR dataset nm000106: event values, prompt_text, stage_name and posture columns.
- **dataset readme nm000107** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000107 (wrist): recording protocol.

**Tasks modeled:** Discrete-gesture data collection (dataset label discretegestures), Handwriting data collection (dataset label handwriting), Wrist cursor control (dataset label wrist)

## Session structure

**discrete-gesture data-collection session.** One visit to a data-collection facility of about 2-3 h including rests and briefing. The participant is measured, fitted with a wristband of the right size on the dominant wrist, given an introduction and a demonstration of correct and incorrect movements, then performs stages of prompted gestures in different arm and hand postures, some stages of self-paced gesture sequences and some of null gestures or null behaviours. Between sessions within a day the band is taken off and put back on.

**Order of the parts:** not stated. Methods, Collection at scale: "All of the participants received general coaching in the form of a study introduction, in-person demonstration of the correct and incorrect movements, and general supervision of participant compliance by research assistants. Study sessions lasted around 2–3 h (including rests and briefing)." Fig. 1 caption: "Between sessions within a single day, the participants remove and slightly reposition the sEMG wristband to enable generalization across different recording positions." The paper does not say in what order the posture, self-paced and null stages came. Whether the participants of this corpus also did the other two tasks on the same visit is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | introduction and demonstration of the movements | not modeled here | In person, by research assistants. |
| 2 | discrete-gesture stages | modeled below: **Discrete-gesture data collection (dataset label discretegestures)** | Several stages; the dataset README gives 16 stage boundaries per session. |

**handwriting data-collection session.** Short blocks in which the participant writes prompted letters, numbers, words, strings or phrases with the fingers held together as if holding a pen, in one of three postures per block. About 1 h 15 min of data per participant on average, over several sessions.

**Order of the parts:** randomized. Methods, Handwriting corpus: "Each block was performed in one of three randomly chosen postures: seated writing on a surface, seated writing on their leg as the surface or standing writing on their leg." Methods, Handwriting corpus: "Each participant contributed varying amounts of data, but approximately 1 h and 15 min each on average." The posture of each block was chosen at random; the items within a block were randomly selected.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | handwriting blocks | modeled below: **Handwriting data collection (dataset label handwriting)** | The dataset README gives about 11 min and 96 phrases per session and about 7 sessions per participant. |

**wrist data-collection session.** An open-loop stage of centre-out wrist movements following a moving cursor, a calibration stage, then a closed-loop stage in which the participant's wrist angles, tracked by motion capture, move a cursor: a cursor-to-target task in horizontal, vertical and 2D blocks, then a smooth pursuit task. 96 of the 162 participants recorded two sessions.

**Order of the parts:** fixed. Methods, Wrist corpus: "Each session consisted of an open-loop stage, a calibration stage and a closed-loop stage, in which the participants controlled a cursor that determined its position from these two wrist angles." Methods, Wrist corpus: "These three configurations were presented in this order in a block structure." Methods, Wrist corpus: "Finally, in the smooth pursuit task" The stages are listed in this order and the target configurations were run in a set order, with the smooth pursuit task last. That the open-loop stage came first is read from the order of the listing.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | open-loop centre-out wrist movements following a visual prompt | not modeled here | 40 movements, 5 in each of 8 directions, in pseudorandom order. A Make a movement game, not modeled as its own entry: see the notes of the wrist task. |
| 2 | calibration and closed-loop cursor control | modeled below: **Wrist cursor control (dataset label wrist)** | Cursor-to-target blocks (horizontal, vertical, 2D; 100 trials each), then four 1-min smooth pursuit trials. |

## Discrete-gesture data collection (dataset label discretegestures)

The participant wears an sEMG band on the dominant wrist and watches gesture prompts scroll from right to left across a laptop screen. When a prompt reaches a line, the participant makes that gesture: an index or middle finger pinch (held until the bar ends), a thumb tap, or a thumb swipe left, right, up or down, in different arm and hand postures.

**In the study:** Training-data collection for the discrete-gesture decoder (corpus of 4,900 participants; 100 released as nm000105). The closed-loop grid navigation task used to evaluate the decoder was run on 24 other, naive participants and is not in the dataset; it is not modeled here.

**In the dataset:** [nm000105](https://nemar.org/dataexplorer/detail?dataset_id=nm000105) `discretegestures`

### Relation to the catalog

**New task.** The catalog's Make a movement tasks are finger tapping, mirror tracing and motor sequence learning. None is a stream of cued, varied hand gestures timed to a scrolling prompt; finger tapping repeats one tap, and motor sequence learning repeats a fixed sequence to be learned.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Results, Scalable sEMG recording platform: "During the discrete-gesture detection task, a prompter instructed participants to perform nine distinct gestures with a randomized order and intergesture interval."<br>Methods, Prompted study design: "All of our tasks were framed as supervised machine learning problems."<br>Each prompt names the gesture to make, so nothing is decided or judged; the gestures themselves and the muscle activity that goes with them are what is recorded, to train a decoder. That is Make a movement. It is not Respond under a rule, whose point is the answer to a stimulus, since no answer is scored here. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-gesture-or-posture">gesture or posture</a> | inferred | Each movement is one of a set of gestures defined by their form: a pinch, a thumb tap, a thumb swipe; the pinches are held. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-externally-paced">externally paced</a> | stated | Extended Data Fig. 4 caption, d: "Prompts scroll from the right of the screen to the left. Participants were instructed to perform each gesture when the corresponding prompt reached the indicator line (highlighted with an arrow)"<br>Extended Data Fig. 4 caption, d: "Participants were instructed to release held gestures when the indicator line reached the end of the rectangle."<br>The scrolling prompter is a running prompt: it sets when each gesture is made and, for a hold, when it is released, so the participant does not move at their own speed. The rate need not be steady for the value to apply. In about one stage in ten the participant made short sequences at their own pace, which would be self_paced; the rule takes one value, and the prompted stages are the bulk. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | inferred | The prompt says which gesture to make each time. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Discrete-gesture corpus: "These combinations usually included the full set of trained gestures but, in some stages, were restricted to specific subsets (for example, pinches only, thumb swipes only)."<br>Methods, Discrete-gesture corpus: "In around 10% of stages, instead of prompting specific timing, the participants were asked to complete sequences of 3–5 gestures at their own pace."<br>Extended Data Fig. 4 caption, d: "Gestures were separated by blank intervals in which no gesture was to be performed."<br>Results, Scalable sEMG recording platform: "a prompter instructed participants to perform nine distinct gestures with a randomized order and intergesture interval."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). In most stages the prompts come as an unbroken scrolling stream, timed by the program, with no trials (continuous_recording). In about one stage in ten the participant makes short sequences at their own pace (self_paced_trials); this is inferred, since the paper does not say how the next sequence was started or whether the program waited for each to be done. Gesture subsets and postures are held for a stage (blocked_trials). |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participant experience: "The participants were financially compensated for their time participating in the study."<br>Payment was for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | inferred | The data collection is open loop: no decoder acts on the signals during it, and no learning, test or calibration phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Extended Data Fig. 4 caption, d: "Prompts scroll from the right of the screen to the left." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | inferred | Extended Data Fig. 4 caption, d: "A series of gestures to be performed are depicted, with colours and labels corresponding to the gesture type."<br>Extended Data Fig. 4 caption, d: "either instantaneous gestures such as finger pinches or thumb swipes that are depicted as single lines, or held gestures such as index and middle holds that are depicted as solid bars."<br>Fig. 1 caption, d: "with prompt timings above (for example, ‘middle’ indicates middle pinch, and the green left arrow indicates a leftward thumb swipe)"<br>The prompts are coloured lines and bars (shapes), which the caption of Extended Data Fig. 4 states, with labels whose form it does not give. That the labels are words such as middle for a pinch and arrows (symbols) for a swipe is inferred from the annotation above the EMG traces in Fig. 1d, which probably mirrors the prompter but is not the prompter screen. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Results, Scalable sEMG recording platform: "In all cases, the participants wore sEMG bands on their dominant-side wrist and were prompted to perform actions using custom software run on laptops (Fig. 1c)."<br>The prompts are shown on a laptop screen. The gestures are not made on any input device: the sEMG wristband records them, and it is listed under recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Methods, Discrete-gesture corpus: "These combinations usually included the full set of trained gestures but, in some stages, were restricted to specific subsets (for example, pinches only, thumb swipes only)."<br>Methods, Discrete-gesture corpus: "In around 10% of stages, instead of prompting specific timing, the participants were asked to complete sequences of 3–5 gestures at their own pace."<br>Extended Data Fig. 4 caption, d: "Gestures were separated by blank intervals in which no gesture was to be performed."<br>Results, Scalable sEMG recording platform: "a prompter instructed participants to perform nine distinct gestures with a randomized order and intergesture interval."<br>In most stages the prompts come as an unbroken scrolling stream, timed by the program, with no trials (continuous_recording). In about one stage in ten the participant makes short sequences at their own pace (self_paced_trials); this is inferred, since the paper does not say how the next sequence was started or whether the program waited for each to be done. Gesture subsets and postures are held for a stage (blocked_trials). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Extended Data Fig. 3 caption: "Histograms of anthropometric characteristics of all participants (n = 11,236)"<br>The participants are adults recruited from the public; the ages are only in a histogram whose values did not survive the text extraction, so the age groups are assumed. No patient group. |

### Settings and material

**Material:** Coloured lines (instantaneous gestures) and bars (held gestures) with word or arrow labels, scrolling from right to left towards an indicator line on a laptop screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 9 | gestures | stated | Methods, Discrete-gesture corpus: "there were nine prompted gestures: index and middle finger presses and releases, thumb tap and thumb left/right/up/down swipes."<br>A press and its release are counted as two of the nine gestures. |
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 3-5 | gestures per self-paced sequence | stated | Methods, Discrete-gesture corpus: "the participants were asked to complete sequences of 3–5 gestures at their own pace." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | about 9-13% each, given that a gesture occurs; gestures in about 6% of samples | - | stated | Methods, Discrete-gesture corpus: "On average, gestures occur in around 6% of samples. The gestures were unevenly distributed, with thumb gestures being more frequent. Given that an event has occurred, individual gesture probabilities range from around 9% to 13%." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 2-3 | h, including rests and briefing | stated | Methods, Collection at scale: "Study sessions lasted around 2–3 h (including rests and briefing)."<br>Said of all studies, not of this task alone. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant's wrist is measured and a wristband of the right size is put on the dominant wrist; research assistants introduce the study and demonstrate correct and incorrect movements. | stated | Methods, Collection at scale: "Next, we fitted them with an appropriately sized band to collect sEMG data"<br>Methods, Collection at scale: "All of the participants received general coaching in the form of a study introduction, in-person demonstration of the correct and incorrect movements, and general supervision of participant compliance by research assistants." |
| 2 | In front of a laptop, the participant holds the hand and arm in the posture set for the stage (hand in front, palm in, out or up, hand in lap, arm hanging, forearm turned inward), or moves the arm while gesturing. | stated | Methods, Discrete-gesture corpus: "During data collection for these stages, the participants were asked to hold their hand and arm in one of a range of postures (hand in front, palm facing in/out/up, hand in lap, arm hanging by side, forearm pronated inwards) or to translate/rotate their arms while completing gestures." |
| 3 | Gesture prompts scroll from right to left; when a prompt reaches the indicator line the participant makes that gesture: a pinch, a thumb tap or a thumb swipe at once, or an index or middle pinch held until the line reaches the end of the bar, then released. | stated | Extended Data Fig. 4 caption, d: "Participants were instructed to perform each gesture when the corresponding prompt reached the indicator line (highlighted with an arrow)"<br>Extended Data Fig. 4 caption, d: "Participants were instructed to release held gestures when the indicator line reached the end of the rectangle." |
| 4 | In about one stage in ten, sequences of 3 to 5 gestures are made at the participant's own pace instead. | stated | Methods, Discrete-gesture corpus: "In around 10% of stages, instead of prompting specific timing, the participants were asked to complete sequences of 3–5 gestures at their own pace." |
| 5 | In other stages the participant makes timed null gestures (snaps, flicks) or longer null behaviours such as typing on a keyboard. | stated | Methods, Discrete-gesture corpus: "About one-third of the training corpus was composed of a range of null data in which participants were either asked to generate specifically timed null gestures (such as snaps, flicks) or to engage in more loosely prompted longer-form null behaviours (such as typing on a keyboard)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Gesture: index press, index release, middle press, middle release, thumb tap, thumb swipe left, right, up, down | stated | Methods, Discrete-gesture corpus: "there were nine prompted gestures: index and middle finger presses and releases, thumb tap and thumb left/right/up/down swipes." |
| Posture: hand in front, palm in, palm out, palm up, hand in lap, arm hanging by the side, forearm pronated, arm moving | stated | Methods, Discrete-gesture corpus: "hand in front, palm facing in/out/up, hand in lap, arm hanging by side, forearm pronated inwards) or to translate/rotate their arms while completing gestures." |
| Gesture set of the stage: all gestures, pinches only, thumb swipes only | stated | Methods, Discrete-gesture corpus: "These combinations usually included the full set of trained gestures but, in some stages, were restricted to specific subsets (for example, pinches only, thumb swipes only)." |
| Timing: prompted at set times, self-paced sequences | stated | Methods, Discrete-gesture corpus: "In around 10% of stages, instead of prompting specific timing, the participants were asked to complete sequences of 3–5 gestures at their own pace." |
| Null data: timed null gestures, loosely prompted null behaviours | stated | Methods, Discrete-gesture corpus: "asked to generate specifically timed null gestures (such as snaps, flicks) or to engage in more loosely prompted longer-form null behaviours (such as typing on a keyboard)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at the wrist (16 channels) during each prompted gesture, labelled with the prompt | stated | Results, Scalable sEMG recording platform: "During data collection, we recorded both sEMG activity and the timestamps of labels on the prompter using a real-time processing engine." |
| Time of each gesture, inferred after the fact from the EMG by aligning it to the prompt times | stated | Results, Scalable sEMG recording platform: "To precisely align prompter labels to actual gesture times, which may vary due to a participant’s reaction time or compliance, we developed a time-alignment algorithm that enabled post hoc inference of gesture event times (Methods)." |
| Offline classification error of decoders trained on the recordings, on held-out participants | stated | Methods, Discrete gestures: "we evaluated model performance with the classification error rate (CLER)"<br>A measure of the decoder, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Small finger pinches, taps and thumb swipes are the whole task. |
| [Motor timing](../processes/motor_preparation_timing_and_execution.md#hed-motor-timing) | coder | Each gesture is to be made when the scrolling prompt reaches the line, and holds are released when the bar ends. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The gesture and its timing are read from the scrolling visual prompts. |

### Participants and recording

**Participants:** n = 4900. Training corpus of 4,900 participants recruited for anthropometric and demographic diversity; 100 of them, randomly selected, are released as nm000105.

**Recorded:** Surface EMG at the dominant wrist (sEMG-RD, 16 bipolar channels, 2 kHz), Webcam video of the hand and wrist

### Game model limits

The rule answers say that a cued gesture is made when a running prompt calls for it, and do not show the self-paced sequences of about one stage in ten. They do not say that some gestures are held for the length of a bar while others are brief. The varied arm and hand postures, which are the main design factor for the decoder, appear only as a manipulation.

### Notes

The paper does not give the intergesture intervals, the scrolling speed, the number of stages or gestures per session, the order of the stages, or the length of the holds; the dataset README gives 16 stage boundaries per session. Ages are only in a histogram (Extended Data Fig. 3) and are not readable in the text. The closed-loop grid navigation task (24 naive participants, a cartoon character moved by thumb swipes, activation gestures prompted by coloured shapes) is reported in the paper but is not in nm000105 and is not modeled. Where the dataset files differ from the paper: README.md line 44-59 lists the nine gestures as four thumb swipes, four pinches (index, middle, ring and pinky to thumb) and a thumb tap, while the paper lists index and middle presses and releases, a thumb tap and four thumb swipes (the events sidecar, task-discretegestures_events.json line 17-25, agrees with the paper); README.md line 64 says the cue scrolls left to right, while the paper says the prompts scroll from right to left; README.md line 207 says age, sex and handedness were not collected, while the paper reports self-reported age, handedness and gender for all participants (Extended Data Fig. 3) - participants.tsv has n/a in every column, so they were collected but not released. Timing: between trials randomized; values not given.

## Handwriting data collection (dataset label handwriting)

The participant wears an sEMG band on the dominant wrist, holds the fingers together as if holding a pen, and writes the letters, numbers, words, strings or phrases shown on a laptop screen, without a pen, on a table or on their leg, seated or standing.

**In the study:** Training-data collection for the handwriting decoder (corpus of 6,627 participants; 100 released as nm000106). The closed-loop text-entry task used to evaluate the decoder was run on 20 other, naive participants and is not in the dataset; it is not modeled here.

**In the dataset:** [nm000106](https://nemar.org/dataexplorer/detail?dataset_id=nm000106) `handwriting`

### Relation to the catalog

**New task.** No catalog task has the participant copy prompted text by handwriting. Mirror tracing traces a figure, and the language tasks that produce words (verbal fluency) generate them rather than copy them.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Results, Scalable sEMG recording platform: "During the handwriting task, the participants were prompted to hold their fingers together (as if holding an imaginary writing implement) and ‘write’ the prompted text."<br>The writing movements are really made and are what is recorded, to train a decoder; the text to write is given, so nothing is worked out or judged. That is Make a movement. It is not Imagine performing an action: only the pen is imaginary, the hand moves. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-traced-path">traced path</a> | inferred | Writing is a continuous movement along the shapes of the letters. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a> | inferred | The prompt appears and the participant writes it at their own speed. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | inferred | The text shown says what to write. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | assumed | The default, written when the rule became a rule of every game (2026-12-31); not yet checked against the paper. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participant experience: "The participants were financially compensated for their time participating in the study."<br>Payment was for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | inferred | The data collection is open loop: no decoder acts on the signals during it, and no learning, test or calibration phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Fig. 1 caption, c: "In the handwriting task, the participants wrote words presented on the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | stated | Methods, Handwriting corpus: "the participants were prompted to write a series of randomly selected items, including letters, numbers, words, random alphanumeric strings or phrases (Extended Data Fig. 4f,g)."<br>Methods, Handwriting corpus: "In explicit space prompting, prompts with a right dash character would be presented after each word, instructing the participants to perform a right swipe with their index finger that would later be remapped to a space."<br>Phrases are text; the dash that calls for a swipe in place of a space is a symbol. Punctuation also appears in the prompts (Extended Data Fig. 4g). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-touch-surface">touch surface</a> | stated | Results, Scalable sEMG recording platform: "were prompted to perform actions using custom software run on laptops (Fig. 1c)."<br>Methods, Handwriting corpus: "for a subset of participants, handwriting was performed with a Sensel Morph touch surface device."<br>The prompts are on a laptop screen. Most participants wrote on a table or on their leg with no device; a subset wrote on a Sensel Morph touch surface, which registered the touches. The sEMG wristband is a recording device and is listed under recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Methods, Generic sEMG decoder baselines, Handwriting: "reflecting the latency for a participant to initiate writing after a prompt appeared and to advance to the next prompt once complete."<br>Methods, Handwriting corpus: "Each block was performed in one of three randomly chosen postures"<br>The passage on the writing-speed baseline, which used the phrases part of this data collection, says the participant moves on to the next prompt once done, so each prompt lasts as long as the writing. The posture is held for a block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Extended Data Fig. 3 caption: "Histograms of anthropometric characteristics of all participants (n = 11,236)"<br>The participants are adults recruited from the public; the ages are only in a histogram whose values did not survive the text extraction, so the age groups are assumed. No patient group. |

### Settings and material

**Material:** Prompts on a laptop screen, from single characters to full sentences: letters, numbers, punctuation, words, random alphanumeric strings and phrases from Simple English Wikipedia, a dialogue dataset and Reddit, sometimes with a dash after each word that calls for an index-finger swipe in place of a space.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 96 per session | prompts | stated | Recording Protocol: "5. Prompts per session: 96 phrases" (source: dataset readme nm000106)<br>From the dataset README only; the paper gives no count. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | short; length not given | - | stated | Methods, Handwriting corpus: "The data were collected in short blocks"<br>The paper says only that the blocks were short. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 11 min of recording per session (dataset README); about 1 h 15 min of data per participant over several sessions (paper); visits of 2-3 h including rests and briefing (paper) | - | stated | Recording Protocol: "4. Session duration: ~11 minutes" (source: dataset readme nm000106)<br>Methods, Handwriting corpus: "Each participant contributed varying amounts of data, but approximately 1 h and 15 min each on average."<br>Methods, Collection at scale: "Study sessions lasted around 2–3 h (including rests and briefing)."<br>The 11 min per session is from the dataset README only. The 2-3 h visit length is said of all studies, not of this task alone. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant's wrist is measured and a wristband of the right size is put on the dominant wrist; research assistants introduce the study and demonstrate correct and incorrect movements. | stated | Methods, Collection at scale: "All of the participants received general coaching in the form of a study introduction, in-person demonstration of the correct and incorrect movements, and general supervision of participant compliance by research assistants." |
| 2 | Each block is done in one posture: seated writing on a table, seated writing on the leg, or standing writing on the leg. | stated | Methods, Handwriting corpus: "Each block was performed in one of three randomly chosen postures: seated writing on a surface, seated writing on their leg as the surface or standing writing on their leg." |
| 3 | A prompt appears on the screen; with the fingers held together as if holding a pen, the participant writes it without a pen. | stated | Results, Scalable sEMG recording platform: "During the handwriting task, the participants were prompted to hold their fingers together (as if holding an imaginary writing implement) and ‘write’ the prompted text."<br>Extended Data Fig. 4 caption, f: "The screen instructed the participant to write “how was your day” with their hand on the surface of the table, while seated." |
| 4 | Between words the participant either moves on as when writing with a pen, or, when a dash follows each word, swipes the index finger to the right to mark the space. | stated | Methods, Handwriting corpus: "In implicit space prompting, the participants advance from one word to the next naturally as with pen and paper writing. In explicit space prompting, prompts with a right dash character would be presented after each word, instructing the participants to perform a right swipe with their index finger that would later be remapped to a space." |
| 5 | When the prompt is written the participant moves on to the next one. | inferred | Methods, Generic sEMG decoder baselines, Handwriting: "reflecting the latency for a participant to initiate writing after a prompt appeared and to advance to the next prompt once complete."<br>Said of the phrases part of this data collection, used as a baseline; how the participant advanced is not stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item type: letters, numbers, words, random alphanumeric strings, phrases | stated | Methods, Handwriting corpus: "including letters, numbers, words, random alphanumeric strings or phrases" |
| Space prompting: implicit, explicit (index swipe) | stated | Methods, Handwriting corpus: "The participants were prompted with spaces inserted both implicitly and explicitly between words." |
| Posture: seated on a surface, seated on the leg, standing on the leg | stated | Methods, Handwriting corpus: "seated writing on a surface, seated writing on their leg as the surface or standing writing on their leg." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at the wrist (16 channels) while each prompt is written, labelled with the prompt text | stated | Methods, Generic sEMG decoder modelling, Related deep learning architectures and approaches: "As we similarly had pairs of sEMG recordings and transcriptions without precise temporal alignment, we also used CTC to train our models." |
| Writing speed in words per minute, from first touch to last lift-off, for participants writing on the touch surface | stated | Methods, Generic sEMG decoder baselines, Handwriting: "This device was used to measure the time taken to write a prompt, by using the time elapsed between the first touch on and last lift off the surface over the duration of the prompt."<br>Used for 75 participants as the speed baseline for the decoder. |
| Offline character error rate of decoders trained on the recordings, on held-out participants | stated | Methods, Handwriting: "For evaluating the model’s offline performance for each user, we used the WPM and CER aggregated over all prompts collected for that user"<br>A measure of the decoder, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Handwriting movements of the fingers and wrist are the whole task. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | Each prompt is read before it is written. |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | coder | Words and phrases are produced in writing, although copied rather than composed. |

### Participants and recording

**Participants:** n = 6627. Training corpus of 6,627 participants recruited for anthropometric and demographic diversity; 100 of them, randomly selected, are released as nm000106.

**Recorded:** Surface EMG at the dominant wrist (sEMG-RD, 16 bipolar channels, 2 kHz), Touch positions on a Sensel Morph surface, for a subset of participants

### Game model limits

The rule answers say that a cued text is written at the participant's own speed. They do not say that the writing is done without a pen, with the fingers held as if holding one, on a table or on the leg, which no device value covers for most participants.

### Notes

The paper does not say how the participant moved from one prompt to the next, how long a block was, how many prompts a session held, or whether the writing was paced; the dataset README gives about 11 min and 96 phrases per session and about 7 sessions per participant. Ages are only in a histogram (Extended Data Fig. 3). The paper's own figures for the released handwriting data differ: the Data availability section gives 126 h of handwriting data among 1,060 recordings, the reporting summary 16 hours among 300 recordings. The closed-loop text-entry task (20 naive participants writing five-word phrases with the decoder's output shown live and a keyboard to delete and submit) is reported but not in nm000106 and is not modeled. Where the dataset files differ from the paper: README.md line 5, 7 and 13 call the task imagined handwriting or air-writing without any physical writing surface, and line 32 says the text is written in air, while the paper has the participant really write, on a table or on the leg; task-handwriting_events.json line 27-28 gives posture values such as palm_down and angled, while the paper names the three postures as seated on a surface, seated on the leg and standing on the leg.

## Wrist cursor control (dataset label wrist)

Holding the hand in a loose fist like a laser pointer, the participant moves the wrist to steer a cursor whose position follows the wrist angles measured by motion capture. In the main part, one target at a time in a row, a column or a 5 x 5 grid lights up, and the participant brings the cursor to it and keeps it there for half a second; at the end, the participant follows a smoothly moving target for a minute at a time.

**In the study:** Training-data collection for the wrist-angle decoder (corpus of 162 participants, 96 with two sessions; 100 released as nm000107). The cursor is driven by the wrist angles from motion capture, not by a decoder. The closed-loop horizontal cursor task driven by the sEMG decoder was run on 17 other, naive participants and is not in the dataset; it is not modeled here.

**In the dataset:** [nm000107](https://nemar.org/dataexplorer/detail?dataset_id=nm000107) `wrist`

### Relation to the catalog

**New task.** The catalog has no Keep control task; no cursor-to-target or pursuit tracking task is in it. Mirror tracing, the nearest movement task, traces a fixed figure.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-keep-control">Keep control</a> | inferred | Methods, Wrist corpus: "In the cursor-to-target task, the participants were prompted to move the cursor to one of the equally sized rectangular targets presented on the screen."<br>Methods, Wrist corpus: "Finally, in the smooth pursuit task, the participants were instructed to move the cursor to follow a moving target on the screen as closely as possible (Extended Data Fig. 4c)."<br>As presented to the participant, the job is to steer a cursor with the wrist, without a break, to a target or after a moving target; what to do next depends on where the cursor is now. That is Keep control. The wrist movements and the EMG that goes with them are what the study keeps, which would suggest Make a movement, but the movement is not set in advance: it is whatever brings the cursor to the target. |
| Rule: *What does the player keep under control?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-thing-cursor">cursor</a> | stated | Fig. 1 caption, c: "In the wrist task, the participants controlled a cursor using wrist movements tracked in real time with motion capture." |
| Rule: *How many things, or quantities of one thing, does the player control at once?* | <a href="../tasks/vocabulary.html#rule-keep-control-controlled-dimensions-several">several</a> | stated | Methods, Wrist corpus: "and then respectively mapped to the horizontal and vertical position of a cursor on the screen, in real-time (60 Hz)."<br>Methods, Wrist corpus: "Three different target configurations were used: horizontal (10 targets presented side-by-side along the horizontal axis, with the cursor confined to this axis; Extended Data Fig. 7a), vertical (10 targets presented one on top of the other along the vertical axis, with the cursor confined to this axis) and 2D (25 targets presented in a 5 × 5 square grid; Extended Data Fig. 4b)."<br>Two wrist angles move the cursor horizontally and vertically, and the 2D grid block and the smooth pursuit task use both. In the horizontal and vertical blocks the cursor is confined to one axis, so those blocks alone would be one; the rule takes one value for the task. |
| Rule: *What makes keeping control hard?* | <a href="../tasks/vocabulary.html#rule-keep-control-challenge-reach-target">reach target</a> | stated | Methods, Wrist corpus: "During each trial, one of the targets was highlighted, and the participant was instructed to move the cursor towards that target. The target was acquired when the cursor remained within the target for 500 ms."<br>The cursor-to-target task takes 300 trials and is the one whose acquisition times the paper reports, as the baseline for the decoder. The smooth pursuit task (four 1-min trials) has the challenge moving_target; it is described in the procedure. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | assumed | The default, written when the rule became a rule of every game (2026-12-31); not yet checked against the paper. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | stated | Methods, Wrist corpus: "In the closed-loop stage, the participants were asked to perform two tasks to the best of their abilities: a cursor-to-target task and a smooth pursuit task."<br>The participants were asked to do their best; payment was for taking part, which is not a motivator. |
| Phases | <a href="../tasks/vocabulary.html#phase-calibration">calibration</a>, <a href="../tasks/vocabulary.html#phase-closed-loop-use">closed loop use</a> | stated | Methods, Wrist corpus: "In both tasks, the flexion-extension and radial-ulnar deviation wrist angles were normalized by their range of motion (measured in a calibration stage), centred by the neutral position (measured by prompting the user to hold a neutral wrist angle), and then respectively mapped to the horizontal and vertical position of a cursor on the screen, in real-time (60 Hz)."<br>A calibration stage measures the range of motion and the neutral wrist angle, which set up the mapping from wrist angle to cursor; in the closed-loop stage that mapping moves the cursor from the participant's tracked wrist angles as they change. The open-loop stage that comes before is a separate session part. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Wrist corpus: "the participants were prompted to move the cursor to one of the equally sized rectangular targets presented on the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | Extended Data Fig. 4 caption, b: "In this task the participant was prompted to move the cursor to a highlighted target (light blue rectangle in panel labelled t0)."<br>Fig. 3 caption, a: "the participants control a cursor (red circle) to acquire a target (green rectangle) in a row of possible targets (grey rectangles)."<br>The targets are rectangles and the cursor a circle. The Fig. 3 caption describes the same game as run with the decoder; the corpus version (Extended Data Fig. 4b) uses a red cursor and light blue targets. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a> | stated | Methods, Wrist corpus: "Each of these rigid bodies had three retroreflective markers attached, which together defined a 3D plane that was tracked in 3D in real time (60 Hz) with &lt;1 mm resolution using 18–30 PrimeX 13 W cameras (OptiTrack)."<br>Motion capture of markers on the hand and the wristband gives the wrist angles that move the cursor on the laptop screen. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | stated | Methods, Wrist corpus: "Once a target was acquired, the rectangular target disappeared, and one of the remaining targets was prompted, initiating the next trial, in a random sequence."<br>Methods, Wrist corpus: "Each trial consisted of a 1-min random target trajectory"<br>Methods, Wrist corpus: "These three configurations were presented in this order in a block structure."<br>A cursor-to-target trial lasts until the target is acquired; a smooth pursuit trial lasts a set minute. Target configuration and gain are held for a block or half-block. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | stated | Extended Data Fig. 4 caption, b: "When the cursor (red) landed on the target, a short timer began, marked by the black fill of the cursor and black border of the target region (panel t3)."<br>The cursor shows the wrist angles all the time, and its fill shows the hold timer running. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Extended Data Fig. 3 caption: "Histograms of anthropometric characteristics of all participants (n = 11,236)"<br>The participants are adults recruited from the public; the ages are only in a histogram whose values did not survive the text extraction, so the age groups are assumed. No patient group. |

### Settings and material

**Material:** A cursor (a circle) on a laptop screen, moved by the tracked wrist angles, and rectangular targets in a row, a column or a 5 x 5 grid, one highlighted at a time; for smooth pursuit, a target moving along a smooth random path.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 10 (horizontal and vertical), 25 (2D grid) | targets | stated | Methods, Wrist corpus: "horizontal (10 targets presented side-by-side along the horizontal axis"<br>Methods, Wrist corpus: "2D (25 targets presented in a 5 × 5 square grid; Extended Data Fig. 4b)." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | 500 | ms with the cursor inside the target to acquire it | stated | Methods, Wrist corpus: "The target was acquired when the cursor remained within the target for 500 ms."<br>The trial ends, and the next target is prompted, only when the cursor has stayed in the target this long. |
| <a href="../tasks/vocabulary.html#setting-movement-amplitude">movement amplitude</a> | gain 2.0 (half the range of motion reaches the edge) or 4.0 (a quarter) | pixels per normalized radian | stated | Methods, Wrist corpus: "To encourage both small and large wrist movements, two different gains were used: gx = 2.0 pixels per normalized radian (half of range of motion) and gx = 4.0 pixels per normalized radian (quarter of range of motion)."<br>The gain sets how far the wrist must turn to move the cursor a given distance. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 100 per target configuration (300 in all; 50 at each gain per configuration); 4 smooth pursuit trials | trials | stated | Methods, Wrist corpus: "In the horizontal target configuration block, the participants had to acquire all 10 horizontal targets, and repeat this 10 times, for a total of 100 trials."<br>Methods, Wrist corpus: "the 2D target configuration block consisted of 4 repetitions (for a total of 100 trials), with the first 2 performed with the lower cursor gain and the last 2 with the higher cursor gain."<br>Methods, Wrist corpus: "The participants performed a total of four trials, the first two of which were performed with the lower cursor gain and the last two with the higher cursor gain." |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 0.1-0.25 | Hz, sinusoids combined into the pursuit target's path | stated | Methods, Wrist corpus: "generated by taking a random combination of 0.1 Hz to 0.25 Hz sinusoids (with randomly sampled phases) along the horizontal and vertical axes." |
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 60 | Hz | stated | Methods, Wrist corpus: "mapped to the horizontal and vertical position of a cursor on the screen, in real-time (60 Hz)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 2-3 h per visit (all studies); 2 sessions for 96 of 162 participants | - | stated | Methods, Collection at scale: "Study sessions lasted around 2–3 h (including rests and briefing)."<br>Methods, Wrist corpus: "from 162 participants, 96 of whom recorded 2 sessions" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant wears the sEMG band on the dominant wrist, with motion-capture markers on the back of the hand and on the band, and holds the hand in a loose fist in front of the body, thumb on top, elbow at about 90 degrees, throughout. | stated | Methods, Wrist corpus: "we placed two light (16 g) 3D printed rigid bodies on the back of the hand and on the digital compute capsule of the sEMG-RD."<br>Methods, Wrist corpus: "Throughout all stages, the participants were instructed to keep their hand in a ‘laser pointer’ posture, with a loose fist in front of the body, thumb on top and elbow at approximately 90°." |
| 2 | Calibration: the range of motion of the wrist is measured, and the participant is prompted to hold a neutral wrist angle. | stated | Methods, Wrist corpus: "normalized by their range of motion (measured in a calibration stage), centred by the neutral position (measured by prompting the user to hold a neutral wrist angle)"<br>How the range of motion was measured in the corpus is not stated. |
| 3 | Cursor-to-target: one target is highlighted; the participant moves the wrist to bring the cursor into it and keep it there for 500 ms, while the cursor's fill shows the timer. The target then disappears and another of the remaining targets is highlighted, in random order, until all are acquired; then a new set appears. | stated | Methods, Wrist corpus: "During each trial, one of the targets was highlighted, and the participant was instructed to move the cursor towards that target. The target was acquired when the cursor remained within the target for 500 ms. Once a target was acquired, the rectangular target disappeared, and one of the remaining targets was prompted, initiating the next trial, in a random sequence. Once all of the targets were acquired, a new set of targets was presented." |
| 4 | The cursor-to-target blocks run in order: a row of 10 targets (cursor confined to the horizontal), a column of 10 (vertical), then a 5 x 5 grid; each block is 100 trials, the first half at the lower gain and the second at the higher. | stated | Methods, Wrist corpus: "These three configurations were presented in this order in a block structure."<br>Methods, Wrist corpus: "The first 5 repetitions (50 trials) were performed with the lower cursor gain and the last 5 repetitions (50 trials) were performed with the higher cursor gain." |
| 5 | Smooth pursuit: the participant keeps the cursor as close as possible to a target moving along a smooth random path for 1 min; four trials, two at each gain. | stated | Methods, Wrist corpus: "Finally, in the smooth pursuit task, the participants were instructed to move the cursor to follow a moving target on the screen as closely as possible (Extended Data Fig. 4c)."<br>Methods, Wrist corpus: "The participants performed a total of four trials, the first two of which were performed with the lower cursor gain and the last two with the higher cursor gain." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target configuration: horizontal row of 10, vertical column of 10, 5 x 5 grid | stated | Methods, Wrist corpus: "Three different target configurations were used" |
| Cursor gain: 2.0, 4.0 pixels per normalized radian | stated | Methods, Wrist corpus: "two different gains were used: gx = 2.0 pixels per normalized radian (half of range of motion) and gx = 4.0 pixels per normalized radian (quarter of range of motion)." |
| Task: cursor-to-target, smooth pursuit | stated | Methods, Wrist corpus: "a cursor-to-target task and a smooth pursuit task." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at the wrist (16 channels) with the flexion-extension wrist angle from motion capture | stated | Methods, Wrist corpus: "The wrist decoder training corpus included simultaneous recordings of sEMG and ground truth flexion-extension wrist angle (measured with motion capture)"<br>Methods, Wrist corpus: "Only the flexionextension angle was used for training and evaluating wrist decoders." |
| Target acquisition time (trial duration minus the 500 ms hold) and dial-in time, in the horizontal block at the lower gain | stated | Methods, Generic sEMG decoder baselines, Wrist: "For our baseline, we use the cursor-to-target task with the horizontal target configuration and a gain of 2.0"<br>Methods, Online evaluation, Wrist: "In other words, the acquisition time is the trial duration minus the 500 ms hold time."<br>Computed on the first session of the 162 corpus participants as the motion-capture baseline for the decoder. |
| Offline error of decoders that predict wrist-angle velocity from the EMG, on held-out participants | stated | Methods, Wrist: "To train wrist decoders, we trained a neural network to predict instantaneous flexion-extension wrist angle velocities measured by motion capture"<br>A measure of the decoder, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Small, graded wrist movements place the cursor. |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Each new target calls for a wrist movement of a new direction and size. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The cursor, the highlighted target and the moving pursuit target are followed by eye. |

### Participants and recording

**Participants:** n = 162. Training corpus of 162 participants, 96 of whom recorded two sessions; 100 of them, randomly selected, are released as nm000107.

**Recorded:** Surface EMG at the dominant wrist (sEMG-RD, 16 bipolar channels, 2 kHz), Motion capture of the wrist angles (OptiTrack, 60 Hz)

### Game model limits

The rules take one value each, so the model says only roughly that the cursor moves in two directions (two of the four parts confine it to one axis) and that the challenge is reaching a target (the smooth pursuit trials are moving_target). The open-loop stage that opens each session, 40 centre-out wrist movements following a moving cursor, is a Make a movement game and is listed only as a session part.

### Notes

The paper does not say how the range of motion was measured in the corpus sessions (for the online study it was rapid wrist flexions and extensions), how long the calibration took, whether there was practice, or the size of the targets. The cursor in these recordings follows the motion-capture wrist angles, not a decoder; the paper excluded the vertical block from decoder training because the flexion-extension angle hardly changed in it. The closed-loop horizontal cursor task driven by the sEMG decoder (17 naive participants, 50 trials per block, a trackpad baseline) is reported but is not in nm000107 and is not modeled. Where the dataset files differ from the paper: README.md line 7 describes the task as 1D continuous cursor control via wrist flexion/extension, line 33 as controlling the horizontal cursor position, and line 98 says extension to 2D control was not demonstrated, while the paper's corpus sessions map both wrist angles to a cursor that moves in two dimensions (a 5 x 5 grid and a 2D pursuit) and include an open-loop centre-out stage in eight directions; the README describes the decoder evaluation rather than the data in the set. Timing: stimulus duration 1 min per smooth pursuit trial.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Discrete-gesture data collection (dataset label discretegestures): 1 answers are still `assumed`
- Handwriting data collection (dataset label handwriting): 2 answers are still `assumed`
- Wrist cursor control (dataset label wrist): 2 answers are still `assumed`
