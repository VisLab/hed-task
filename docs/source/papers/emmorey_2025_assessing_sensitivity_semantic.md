# Emmorey et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Emmorey, K., Akers, E. M., Martinez, P. M., Midgley, K. J., &amp; Holcomb, P. J. (2025). Assessing sensitivity to semantic and syntactic information in deaf readers: An ERP study. Neuropsychologia, 215, 109171.

**Paper:** DOI [10.1016/j.neuropsychologia.2025.109171](https://doi.org/10.1016/j.neuropsychologia.2025.109171); [full text read](https://doi.org/10.1016/j.neuropsychologia.2025.109171)

**Datasets:** NEMAR [on005296](https://nemar.org/dataexplorer/detail?dataset_id=on005296); OpenNeuro [ds005296](https://openneuro.org/datasets/ds005296)

**Model file:** `data/paper_models/emmorey_2025_assessing_sensitivity_semantic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published paper; full text extracted from the PDF, and the page with the trial figure. The paper names no supplement.

## Session structure

**study session.** Tests of reading and vocabulary (and of ASL for the deaf participants), and an EEG recording of one task: seven practice trials, then 180 sentences judged one by one with breaks the participant ends.

**Order of the parts:** not stated. Methods 2.1, Participants: "Participants were given three different reading assessments to mea­ sure their English proficiency" Methods 2.3, Procedure: "There were seven practice trials" Methods 2.3, Procedure: "were told they could blink during the purple cross and during their self-paced breaks" The paper does not say whether the tests came before or after the EEG recording, or on another day. Within the recording the practice is taken to come first.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice trials | not modeled here | Seven sentences of the kinds used in the task, left out of the analyses. |
| 2 | sentence acceptability judgment | modeled below: **Sentence acceptability judgment (semantic, agreement, double and word order violations)** | 180 sentences with self-paced breaks; the number of breaks is not stated. |
| 3 | English vocabulary and reading tests (PPVT-IV, Woodcock-Johnson IV Passage Comprehension and Reading Fluency) | not modeled here | Named only; the paper does not describe what the participant does in them. Their place in the session is not stated. |
| 4 | test of ASL proficiency (American Sign Language Reproduction Test, ASL-SRT, extended version, 35 sentences) | not modeled here | Deaf participants only, and one of them did not take it. Named only. Its place in the session is not stated. |

## Sentence acceptability judgment (semantic, agreement, double and word order violations)

The participant reads a sentence shown one word at a time, waits for an orange question mark, and presses one button if the sentence was well formed and made sense or another if it was not acceptable. Some sentences hold a verb that does not fit the meaning, a verb that does not agree with its subject, both, or two words in the wrong order.

**In the study:** The only experiment and the only task recorded with EEG.

**In the dataset:** [on005296](https://nemar.org/dataexplorer/detail?dataset_id=on005296) `sentencesemanticandsyntacticviolations`

### Relation to the catalog

**Variant "Acceptability Judgment" of [Acceptability Judgment Task](../tasks/hedtsk_acceptability_judgment.md).** Each sentence is judged acceptable or not with one of two buttons, as in the variant. Here the sentence comes a word at a time at a fixed rate, the answer waits for a question mark, and the main measures are ERPs at the violating word and at the last word. The variant Speed-Accuracy Tradeoff also has a response signal, but there the delay of the signal is varied; here it is constant.

The model differs from that variant on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods 2.3, Procedure: "Participants performed a sentence acceptability judgment task at the orange question mark prompt after each sentence."<br>Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>The participant applies an instructed standard to each sentence and gives one of two answers. The knowledge of English that the judgment uses is not material studied earlier in the experiment. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Nothing on the screen favours the other answer: a violation is what the judgment is about, not something to be ignored. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods 2.3, Procedure: "Each trial started with a white fixation cross for 500ms indicating that the sentence was about to be displayed and was followed by a 400ms blank screen interval"<br>Methods 2.3, Procedure: "After the sentence was fully presented a 1000ms blank screen appeared followed by an orange question mark indicating"<br>Nothing before the sentence says what it will be or what to do with it. The paper says the cross indicates that the sentence is about to come, which the words of alerting_cue would also cover; it is read as the fixation mark that opens every trial in the same way, because it is never left out or varied; the question mark comes after the sentence, not before it. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods 2.3, Procedure: "Participants performed a sentence acceptability judgment task at the orange question mark prompt after each sentence."<br>Methods 2.3, Procedure: "After the sentence was fully presented a 1000ms blank screen appeared followed by an orange question mark indicating"<br>The sentence is not compared with another item. Its words are gone when the answer is given, so the sentence or the judgment has to be kept for a moment, but that is within one item. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods 2.3, Procedure: "Participants performed a sentence acceptability judgment task at the orange question mark prompt after each sentence."<br>Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>One of two buttons is pressed after every sentence. That the press must wait for the question mark is named under not_in_vocabulary. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | classify | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>The sentence is put into one of two classes, acceptable or not. The answers are scored as right or wrong, so this is not an opinion (evaluate). Detect, whether a violation is there, comes close, but the instruction names two classes of sentence and not a target. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Methods 2.3, Procedure: "Participants were given an example of a sentence with a verb agreement violation, a semantic violation, and a word order violation."<br>The participant is told what makes a sentence acceptable and is shown examples of what does not. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Methods 2.2, Sentence stimuli: "Participants saw a total of six sentence types"<br>The same judgment is asked of all six sentence types, and no change of rule is described. The button for each answer differs between participants, not within one. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods 2.3, Procedure: "Each trial started with a white fixation cross for 500ms indicating that the sentence was about to be displayed and was followed by a 400ms blank screen interval"<br>Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>The item judged is the sentence, and each sentence has its own start and end. The words within a sentence follow one another at a fixed rate without an answer to each, but they are the parts of one item. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods 2.3, Procedure: "Participants performed a sentence acceptability judgment task at the orange question mark prompt after each sentence."<br>Every sentence is answered by its class, so every trial holds the stimulus that calls for the main response. The share of sentences with a violation is given as a setting. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>One of two allowed answers, acceptable or not acceptable. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods 2.3, Procedure: "Participants performed a sentence acceptability judgment task at the orange question mark prompt after each sentence."<br>The answer follows each sentence, after a blank of one second. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>The instructions say what is judged and how to answer, and there is practice. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The answer is held back until a question mark appears. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods 2.3, Procedure: "Participants were asked to respond as quickly and accurately as possible."<br>Methods 2.1, Participants: "All participants were monetarily compensated for their participation."<br>Nothing is won or lost by the answers; the pay is for taking part. Speed and accuracy are asked for together. |
| Phases | none | none | inferred | All 180 sentences belong to one kind of trial, and no learning or test phase is described. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | visual, auditory (differs) | stated | Methods 2.3, Procedure: "The words were presented at the center of the screen in white on a black background" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>** | text, words (differs) | stated | Methods 2.3, Procedure: "Stimuli were presented in an RSVP fashion, where one word was displayed at a time."<br>Methods 2.3, Procedure: "After the sentence was fully presented a 1000ms blank screen appeared followed by an orange question mark indicating"<br>Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>The material is sentences, shown a word at a time; the words are parts of a sentence and not items of their own, so the value words is not added. The question mark is a cue that says when to respond. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Methods 2.3, Procedure: "The stimuli were presented on a 24-inch LCD monitor"<br>The buttons are those of a gamepad, which is a device of its own in the vocabulary. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | self paced trials (differs) | inferred | Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>Methods 2.2, Sentence stimuli: "Participants saw a total of six sentence types"<br>Methods 2.2, Sentence stimuli: "Materials were arranged into eight different lists"<br>Discussion: "the addition of word order violations decreased the saliency of these violations"<br>The words run at a set pace, but the trial waits for the answer, with no limit described. That the sentence types were mixed within a list is inferred: the paper describes lists that hold all types and no blocks by type, and its remark that one type made another less noticeable presumes that they were met together, but it does not state the order. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-bilinguals">bilinguals</a> (nearest value) | not a catalog facet | stated | Methods 2.1, Participants: "hearing monolingual English speakers, with a mean age of 32.0 years (SD = 9.4; range = 20–58 years)"<br>Methods 2.1, Participants: "participants were deaf ASL signers, with a mean age of 33.1 years (SD = 7.3; range = 18–53 years)"<br>Discussion: "deaf ASL signers for whom English is their L2"<br>Abstract: "We conclude that reading strategies for skilled deaf readers who are bilingual in ASL differ from hearing monolingual readers with similar reading skills."<br>Methods 2.1, Participants: "All participants reported no neurological or reading disorders."<br>The ages are stated. The authors call the deaf readers bilingual and the hearing readers monolingual. No value says that half of the participants are deaf, which is why they were chosen; patients is not used, because the paper does not treat deafness as an illness and no participant reported a neurological or reading disorder. |

### Settings and material

**Material:** English sentences of 6 to 12 words shown one word at a time in white on black: 120 from an earlier study (well formed, or with a verb that breaks the meaning, the agreement with the subject, or both) and 60 new ones (well formed, or with two words after the verb swapped).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 180 | sentences | stated | Methods 2.2, Sentence stimuli: "the participants saw the same total number of sentences (N = 180)"<br>Seven practice trials come on top. |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 1/3 well formed (60 of 180); 1/6 for each of the four violation types (30 of 180) | share of sentences | inferred | Methods 2.2, Sentence stimuli: "to balance the number of each violation type seen by participants (semantic, agree­ ment, double, and word order; n = 30 each)"<br>Methods 2.2, Sentence stimuli: "Participants saw a total of six sentence types"<br>Four violation types of 30 make 120 sentences, which leaves 60 well-formed ones of 180. The setting is used for the share of a trial type that the design sets. |
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 1.25 | words/s | inferred | Methods 2.3, Procedure: "Each word was displayed for 600ms with a 200ms blank screen ISI."<br>A word every 800 ms: 600 ms of word and 200 ms of blank. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told how to judge the sentences, is given an example of an agreement, a semantic and a word order violation, and does seven practice trials. | stated | Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Methods 2.3, Procedure: "There were seven practice trials that contained two examples of well-formed sentences, two examples of agreement violations, and one example of semantic, double, and word order violations." |
| 2 | A white cross appears at the center of the screen to say that a sentence is about to come, followed by a blank screen. | stated | Methods 2.3, Procedure: "Each trial started with a white fixation cross for 500ms indicating that the sentence was about to be displayed and was followed by a 400ms blank screen interval" |
| 3 | The sentence is shown one word at a time at the center of the screen, at a fixed pace. | stated | Methods 2.3, Procedure: "Stimuli were presented in an RSVP fashion, where one word was displayed at a time."<br>Methods 2.3, Procedure: "Each word was displayed for 600ms with a 200ms blank screen ISI." |
| 4 | After a blank screen an orange question mark appears, and the participant presses one gamepad button if the sentence was well formed and made sense and another if it was not acceptable, as quickly and accurately as possible. | stated | Methods 2.3, Procedure: "After the sentence was fully presented a 1000ms blank screen appeared followed by an orange question mark indicating"<br>Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>Methods 2.3, Procedure: "They were instructed to respond with one button on a gamepad if the sentence was well formed and made sense and with a second button if the sentence was not acceptable."<br>Methods 2.3, Procedure: "Participants were asked to respond as quickly and accurately as possible." |
| 5 | After a blank screen a purple cross says that blinking is allowed before the next sentence; the participant is asked to limit blinks and movements while the words are shown. | stated | Methods 2.3, Procedure: "After a 1-second blank screen, a 1000ms purple cross appeared to indicate it was permissible to blink before the start of the next trial"<br>Methods 2.4, Data acquisition and analysis: "To avoid artifacts participants were asked to limit their body and eye movements during the presentation of the RSVP sentences" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Verb of the sentence: correct, semantic violation, verb agreement violation, or both (double violation) | stated | Methods 2.2, Sentence stimuli: "1) Control, well-formed sentences (for contrast with types 2–4); 2) Sentences with a semantic violation; 3) Sentences with a verb agreement violation; 4) Sentences with both a semantic and an agreement violation (double violation)"<br>Methods 2.2, Sentence stimuli: "For sentence types 1–4, this was the matrix verb of the sentence." |
| Order of the words after the verb: correct or swapped (word order violation) | stated | Methods 2.2, Sentence stimuli: "a phrase structure violation was created by reversing the order of the words that followed the verb" |
| Group (between participants): deaf ASL signers or hearing monolingual readers with similar reading comprehension | stated | Introduction 1.1: "to groups of deaf and hearing readers who had similar reading comprehension abilities" |

| Measurement | Basis | Evidence |
|---|---|---|
| N400 amplitude (350 to 550 ms) at the critical word | stated | Methods 2.4, Data acquisition and analysis: "We measured the N400 amplitude between 350 and 550ms and the P600 amplitude between 600 and 900ms for all critical word conditions, as well as the N400 amplitude for the sentence final words." |
| P600 amplitude (600 to 900 ms) at the critical word | stated | Methods 2.4, Data acquisition and analysis: "the P600 amplitude between 600 and 900ms for all critical word conditions" |
| N400 amplitude at the last word of the sentence | stated | Methods 2.4, Data acquisition and analysis: "as well as the N400 amplitude for the sentence final words" |
| Accuracy of the acceptability judgment, as percent correct and as d-prime for each violation type | stated | Results 3.1: "To analyze accuracy, we calculated d’ scores."<br>Results 3.1: "The accuracy (percent correct) for each condition for each group is given in Table 3." |
| Correlation of the ERP effects and of d-prime with the reading comprehension score | stated | Methods 2.4, Data acquisition and analysis: "We corre­ lated the amplitudes of these ERP components with participants’ WJ passage comprehension scores" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Discussion: "indicating similar sensitivity to semantic violations during “wrap-up” processes"<br>The N400 to a verb that does not fit the meaning is read as sensitivity to semantic information. |
| [Syntactic parsing](../processes/language_comprehension_and_production.md#hed-syntactic-parsing) | authors | Discussion: "skilled deaf readers are sensitive to the syntactic structure of English sentences"<br>The P600 to agreement and word order violations is read as sensitivity to syntax. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | authors | Introduction 1.1: "whether observed neural dif­ ferences stem from differences in reading proficiency or from deaf-specific differences in reading processes" |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | catalog | Linked to the matched variant; the authors speak of integration at the level of the sentence. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | catalog | Linked to the base form of the matched task. |

### Participants and recording

**Participants:** n = 62. 31 deaf ASL signers (mean age 33.1 years, range 18-53; 18 native and 11 early signers, two exposed to a contact form of signing before age 5) and 31 hearing monolingual English speakers (mean age 32.0 years, range 20-58), after four of 66 were excluded. The groups did not differ significantly in English proficiency.

**Recorded:** EEG from a 29-channel cap with tin electrodes, sampled at 500 Hz; loose electrodes under the left eye, beside the right eye and behind each ear

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule response_release | `go_signal` | When the answer may be given: the player knows what is asked while the item is shown but holds the answer back until a signal, here a question mark one second after the last word. The time of the press is then not the time of the judgment. The idea is in the candidates file as cand_respond_based_on_rules__response_release__go_signal and cand_respond_based_on_rules__response_demand__respond_on_go_signal. | Methods 2.3, Procedure: "After the sentence was fully presented a 1000ms blank screen appeared followed by an orange question mark indicating"<br>Methods 2.3, Procedure: "that a response was needed. The trial ended after the participant made their response."<br>The rule response_demand asks only whether the player ever holds back altogether, and the rule cue covers only what comes before the target. The catalog's Acceptability Judgment does not say whether the answer waits for a signal; its variation Speed-Accuracy Tradeoff has a response signal, and no rule there says so either. |
| facet population | `people_with_sensory_loss` | People who are deaf or hard of hearing, or blind or with low vision, tested for that reason and not as patients. | Methods 2.1, Participants: "participants were deaf ASL signers"<br>The two groups of the study differ in this, and neither patients nor bilinguals says it. |

### Game model limits

The model does not say that the main measure is the brain response to one word inside the sentence, before any answer is given. That the answer must wait for a question mark has no rule and is only in the note of the answer. That the sentence comes a word at a time, so the participant can neither look back nor set the pace, is only in the presentation rate and the procedure. No population value says that half of the participants are deaf.

### Notes

Timing: a white fixation cross for 500 ms and a 400 ms blank screen; each word for 600 ms with a 200 ms blank screen ISI; a 1000 ms blank screen after the sentence, then the question mark until the response; a 1-second blank screen, then a purple cross for 1000 ms. The trial figure (Fig. 1, page 4) shows the same order but leaves out the blank after the first cross and the blank before the purple cross; the text is followed. Table 2 numbers the word order control as type 5 and the word order violation as type 6; the text numbers them the other way round. Each participant saw one of eight lists and no sentence frame twice. The button for each answer was counterbalanced across participants. Not stated: the order of the sentence types within a list, the number and length of blocks and breaks, a response deadline, feedback, whether the instructions were given in ASL, the order of the tests and the recording, and response times.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Sentence acceptability judgment (semantic, agreement, double and word order violations): not_in_vocabulary name 'response_release' is not a rule of respond_based_on_rules
- Sentence acceptability judgment (semantic, agreement, double and word order violations): 2 answers are still `assumed`
- Sentence acceptability judgment (semantic, agreement, double and word order violations): 1 answers use the nearest value
- Sentence acceptability judgment (semantic, agreement, double and word order violations): 4 differences from hedvar_acceptability_judgment__original_form
- Sentence acceptability judgment (semantic, agreement, double and word order violations):   facet stimulus_modality: ['visual'], catalog ['auditory', 'visual']
- Sentence acceptability judgment (semantic, agreement, double and word order violations):   facet stimulus_type: ['symbols', 'text'], catalog ['text', 'words']
- Sentence acceptability judgment (semantic, agreement, double and word order violations):   facet task_io_device: ['computer_screen', 'handheld_controller'], catalog ['computer_screen', 'keys_or_buttons']
- Sentence acceptability judgment (semantic, agreement, double and word order violations):   facet trial_structure: ['interleaved_trials', 'self_paced_trials'], catalog ['self_paced_trials']
