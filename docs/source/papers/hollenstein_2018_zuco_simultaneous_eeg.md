# Hollenstein et al. (2018)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hollenstein, N., Rotsztejn, J., Troendle, M., Pedroni, A., Zhang, C., &amp; Langer, N. (2018). ZuCo, a simultaneous EEG and eye-tracking resource for natural sentence reading. Scientific Data, 5, 180291.

**Paper:** DOI [10.1038/sdata.2018.291](https://doi.org/10.1038/sdata.2018.291); [full text read](https://doi.org/10.1038/sdata.2018.291)

**Datasets:** NEMAR [nm000278](https://doi.org/10.82901/nemar.nm000278); OSF [q3zws](https://doi.org/10.17605/OSF.IO/Q3ZWS)

**Model file:** `data/paper_models/hollenstein_2018_zuco_simultaneous_eeg.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published Data Descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary information of the paper; the paper cites its Table S1 for the exact reading-time values. Not downloaded; the methods are in the paper.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset nm000278 (ZuCo 1.0 in BIDS): the task labels sr, nr and tsr and the recording systems.

**Tasks modeled:** Task 1: Normal reading (Sentiment) (dataset label sr), Task 2: Normal reading (Wikipedia) (dataset label nr), Task 3: Task-specific reading (Wikipedia) (dataset label tsr)

## Session structure

**session 1.** The first of two recording sessions of 2 to 3 hours, at the same time of day as the second. Task 2 is read first, then the first half of Task 1, each after a practice round and a 9-point eye-tracker calibration. Breaks with snacks and water are offered.

**Order of the parts:** fixed. Methods, Procedure: "Each participant read the entire reading material in two sessions of ... hours each (at the same time of day)." Methods, Procedure: "In the first session the participants completed Task 2, followed by the first half of Task 1. In the second session the participants completed Task 3, followed by the second half of Task 1. The sentences were presented to all subjects in identical order." Methods, Procedure: "Before each task, a practice round of ... sentences was displayed for the subject to get familiar with the task." Methods, Eye-tracking acquisition: "before each paradigm. Specifically, participants were asked to direct their gaze in turn to a dot presented at each of nine locations in a random order." Methods, Data acquisition: "The order of the reading paradigms was the same for all participants." The paper gives the same order of tasks and sentences for every participant.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eye-tracker calibration and practice round of 3 to 5 sentences | not modeled here | Before Task 2. |
| 2 | Task 2, normal reading of Wikipedia sentences | modeled below: **Task 2: Normal reading (Wikipedia) (dataset label nr)** | 300 sentences; re-calibration every 60 sentences. |
| 3 | eye-tracker calibration and practice round of 3 to 5 sentences | not modeled here | Before Task 1. |
| 4 | first half of Task 1, sentiment reading | modeled below: **Task 1: Normal reading (Sentiment) (dataset label sr)** | About 200 of the 400 sentences. |

**session 2.** The second recording session of 2 to 3 hours. Task 3 is read first, block by block, then the second half of Task 1.

**Order of the parts:** fixed. Methods, Procedure: "In the first session the participants completed Task 2, followed by the first half of Task 1. In the second session the participants completed Task 3, followed by the second half of Task 1. The sentences were presented to all subjects in identical order." Methods, Procedure: "Before each task, a practice round of ... sentences was displayed for the subject to get familiar with the task." Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences." The order of the relation blocks within Task 3 is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eye-tracker calibration and practice round | not modeled here | Before Task 3; each relation block also has its own definition and three practice sentences. |
| 2 | Task 3, task-specific reading for relations | modeled below: **Task 3: Task-specific reading (Wikipedia) (dataset label tsr)** | 407 sentences in nine relation blocks; re-calibration every 40 sentences. |
| 3 | eye-tracker calibration and practice round of 3 to 5 sentences | not modeled here | Before the second half of Task 1. Not stated whether the practice round was repeated for the second half; calibration before it is assumed. |
| 4 | second half of Task 1, sentiment reading | modeled below: **Task 1: Normal reading (Sentiment) (dataset label sr)** | The remaining sentences of the 400. |

**language assessment.** Every participant took the LexTALE test of English vocabulary, an unspeeded lexical decision test. When it was taken is not stated.

**Order of the parts:** not stated. Background &amp; Summary: "In addition, all subjects completed a standardized test to assess their vocabulary and language proficiency" Methods, Linguistic assessment: "an unspeeded lexical decision task, which is for intermediate to highly proficient language users." The paper does not say whether LexTALE was taken in one of the recording sessions or apart from them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | LexTALE (Lexical Test for Advanced Learners of English) | not modeled here; catalog task [Lexical Decision Task](../tasks/hedtsk_lexical_decision.md) | Unspeeded; scores per participant in Table 2. |

## Task 1: Normal reading (Sentiment) (dataset label sr)

Sentences from movie reviews - positive, negative or neutral - appear one at a time on the screen. The participant reads each at their own pace and presses a key to go on. After 47 of the 400 sentences a question asks them to rate the movie from 1 (very bad) to 5 (very good) on the strength of the sentence just read.

**In the study:** The first of the two normal reading tasks. Half of it was read at the end of each of the two sessions.

**In the dataset:** [nm000278](https://nemar.org/dataexplorer/detail?dataset_id=nm000278) `sr`

### Relation to the catalog

**New task.** Natural reading of whole sentences with eye tracking and occasional control questions. The nearest catalog record is hedvar_language_comprehension__eye_tracking_reading, but hedtsk_language_comprehension requires sentences with a temporary syntactic ambiguity, and none is manipulated here; hedtsk_language_comprehension reveals one word or phrase per key press. Recoded 2026-12-22 from experience_passively to respond_to_rule (provisional), because the rating is announced; the relation is still new_task. hedtsk_affective_stimulus_rating also asks for announced ratings of emotional material, but of every item, and the rating is what it studies.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Table 1: "Read the sentences, rating the quality of the movie based on the sentence read"<br>Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>The paper words the task as reading the sentences and rating the quality of the movie from the sentence read, so the participant knows of the rating, and an answer the participant was told about is the job (provisional). The rating depends only on the sentence just read and an instructed question, which is Respond under a rule. Until 2026-12-22 the entry was coded experience_passively, with the rating as a report afterwards. The rating is asked after 47 of the 400 sentences, the paper calls it a control condition, and the measure is the eye movements and EEG during reading, so the result may look forced. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>Nothing is said to compete with the rating. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>No cue is described; which sentences are rated is not known beforehand. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>The rating is about the sentence just read; nothing else is held in mind. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>Every question is answered. That only 47 of the 400 sentences are followed by one is said by the time of the answer, answer_when_probed. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-evaluate">evaluate</a> | inferred | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>Table 1: "Read the sentences, rating the quality of the movie based on the sentence read"<br>The participant is asked how they would rate the movie, from very bad to very good. The paper scores the rating against the label of the sentence, but the question as put to the participant asks for an opinion. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Table 1: "Read the sentences, rating the quality of the movie based on the sentence read"<br>Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>The same question is asked each time. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Task 1: Normal reading (Sentiment): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>One sentence at a time, ended by a key press. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | inferred | Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>47 of the 400 sentences call for the rating. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>Methods, Task 1: Normal reading (Sentiment): "The movie ratings in the control condition questions were answered with the numbers 1–5 (very bad - very good) on the control pad."<br>The rating of the movie is the only answer asked and is what the rule asks (evaluate). |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 5 | stated | Methods, Task 1: Normal reading (Sentiment): "The movie ratings in the control condition questions were answered with the numbers 1–5 (very bad - very good) on the control pad."<br>The numbers 1 to 5. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-when-probed">answer when probed</a> | inferred | Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>The rating is asked after 47 of the 400 sentences, at moments the participant cannot foresee, and not after every sentence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Table 1: "Read the sentences, rating the quality of the movie based on the sentence read"<br>The task as the paper words it asks for the rating. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Asked after 47 of the 400 sentences. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is said to be won or lost for performance; payment for taking part is not mentioned. Snacks and water offered during breaks do not depend on performance. |
| Phases | none | inferred | The practice round before the task and the eye-tracker calibrations are parts of the session, recorded under sessions; no learning, test or closed-loop phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Sentences are read on a screen; no sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Methods, Stimuli &amp; Experimental Design: "A maximum of 80 letters or 13 words were presented per line in all three tasks. Long sentences spanned multiple lines."<br>Whole sentences, up to several lines long, are shown at once. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a> | stated | Methods, Task 1: Normal reading (Sentiment): "In the first task, the subjects were presented with positive, negative or neutral sentences for normal reading to analyze the elicitation of emotions and opinions during reading."<br>Methods, Materials: "We randomly selected 400 very positive, very negative or neutral sentences (4% of the full treebank). The 400 selected sentences are comprised of 123 neutral, 137 negative and 140 positive sentences."<br>The sentences were chosen for their sentiment label: very positive, very negative or neutral. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | inferred | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Data acquisition: "Participants were seated at a distance of 68 cm from a 24-inch monitor"<br>Methods, Eye-tracking acquisition: "eye position and pupil size were recorded with an infrared video-based eye tracker"<br>README: "eye-tracking (EyeLink 1000, 500 Hz, left eye)" (source: dataset readme)<br>README: "Tasks: sr (Sentiment reading (task 1): reading movie-review sentences and rating sentiment.), nr (Normal reading (task 2): naturalistic reading of Wikipedia sentences.), tsr (Task-specific reading (task 3): reading Wikipedia sentences while annotating specific semantic relations.)" (source: dataset readme)<br>The paper calls the response device a control pad with number keys, and the on-screen instructions it quotes say keyboard; keys_or_buttons covers either. The eye tracker records gaze throughout and is the main source of the word-level reading measures; the dataset README adds that the left eye was tracked. The README's task labels (sr, nr, tsr) are the ones used in the task labels here. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | stated | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Task 1: Normal reading (Sentiment): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>The participant moves on to the next sentence with a key press. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "Data were recorded from 12 healthy adults, all native English speakers (originating from Canada, USA, UK or Australia). The study included 5 female and 7 male subjects, all right-handed, of ages between 22 and 54 years."<br>Ages 22 to 54, mean 38 (Table 2). |

### Settings and material

**Material:** 400 single sentences from movie reviews in the Stanford Sentiment Treebank (140 positive, 137 negative, 123 neutral), 17.7 words long on average, shown whole in black Arial on a light grey background.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 400 sentences (about 200 in each session), 47 of them followed by a rating | sentences | stated | Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences."<br>Methods, Procedure: "In the first session the participants completed Task 2, followed by the first half of Task 1. In the second session the participants completed Task 3, followed by the second half of Task 1. The sentences were presented to all subjects in identical order." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The task is explained orally, then by instructions on the screen; the participant presses 6 to start. | stated | Methods, Task 1: Normal reading (Sentiment): "The task was explained to the subject orally, followed by instructions on the screen"<br>Methods, Task 1: Normal reading (Sentiment): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task." |
| 2 | A practice round of a few sentences comes first. | stated | Methods, Procedure: "Before each task, a practice round of ... sentences was displayed for the subject to get familiar with the task." |
| 3 | A whole sentence appears at the same place on the screen; the participant reads it at their own pace. | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Methods, Stimuli &amp; Experimental Design: "The subjects read each sentence at their own speed, i.e. the reader determines him/herself for how long each word is fixated and which word to fixate next." |
| 4 | The participant presses 1 on the control pad to go on to the next sentence. | stated | Methods, Task 1: Normal reading (Sentiment): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading." |
| 5 | After some sentences, a question asks how they would rate the movie on the strength of the previous sentence, and they press a number from 1 (very bad) to 5 (very good). | stated | Methods, Task 1: Normal reading (Sentiment): "Based on the previous sentence, how would you rate this movie?"<br>Methods, Task 1: Normal reading (Sentiment): "The movie ratings in the control condition questions were answered with the numbers 1–5 (very bad - very good) on the control pad."<br>Methods, Task 1: Normal reading (Sentiment): "As a control condition, the subjects had to rate the quality of the described movies in 47 of the 400 sentences." |
| 6 | The eye tracker is re-calibrated every 60 sentences. | stated | Methods, Procedure: "The eye-tracking device was re-calibrated in blocks of 60 sentences (approx. every ... minutes) for the first two tasks of normal reading and after every 40 sentences in the third task." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sentence sentiment: positive, negative, neutral | stated | Methods, Materials: "We randomly selected 400 very positive, very negative or neutral sentences (4% of the full treebank). The 400 selected sentences are comprised of 123 neutral, 137 negative and 140 positive sentences."<br>Methods, Task 1: Normal reading (Sentiment): "In the first task, the subjects were presented with positive, negative or neutral sentences for normal reading to analyze the elicitation of emotions and opinions during reading." |

| Measurement | Basis | Evidence |
|---|---|---|
| Word-level eye-tracking measures: first fixation duration, single fixation duration, gaze duration, total reading time, go-past time, number of fixations, and pupil size for each | stated | Methods, Eye-tracking preprocessing and feature extraction: "we have extracted the following eye-tracking features in MATLAB"<br>Methods, Eye-tracking preprocessing and feature extraction: "For each of these eye-tracking features we have additionally computed the pupil size. Furthermore, we have extracted the number of fixations and mean pupil size for each word and sentence." |
| EEG band power (theta1 to gamma2) in the time window of each eye-tracking measure, and per sentence | stated | Methods, EEG preprocessing steps and feature extraction: "Thus, for each eye-tracking feature we computed the corresponding EEG feature in each frequency band. Furthermore, we have extracted EEG features based on sentence-level by calculating the power in each frequency band." |
| Fixation-related potentials to first-pass fixations | stated | Technical Validation, Fixation-related potentials: "As a first validation step, fixation-related potentials (FRPs) were extracted." |
| Reading speed: mean seconds per sentence | stated | Methods, Stimuli &amp; Experimental Design: "Table 2 shows the average reading speed, i.e. the average number of seconds a subject spends per sentence, reported for each task." |
| Omission rate and skipping proportion of words | stated | Technical Validation, Eye-tracking: "The omission rate is defined as the percentage of words that is not fixated in sentence." |
| Agreement of the movie ratings with the treebank sentiment labels (percent) | stated | Methods, Task 1: Normal reading (Sentiment): "The average response accuracy compared to the original labels of the Stanford Sentiment Treebank is 79.53%"<br>Methods, Linguistic assessment: "These scores are the percentages of correctly answered control questions in the respective task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | authors | Title: "a simultaneous EEG and eye-tracking resource for natural sentence reading"<br>The resource is built for studying natural sentence reading. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | authors | Abstract: "Moreover, this dataset is useful for advancing research into the human reading and language understanding process at the level of brain activity and eye-movement." |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | coder | The participant must understand each sentence well enough to judge the movie it describes. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | coder | The sentiment of the sentence has to be taken from its meaning. |

### Participants and recording

**Participants:** n = 12. 12 healthy adults, native English speakers from Canada, USA, UK or Australia; 5 female and 7 male, all right-handed, aged 22 to 54 (mean 38). LexTALE scores 77.5% to 100%.

**Recorded:** EEG (128 channels, EGI Geodesic Hydrocel, 500 Hz), eye tracking (EyeLink 1000 Plus, 500 Hz, eye position and pupil size)

### Game model limits

The game model describes the rating, which is asked after only 47 of the 400 sentences, while the study measures the reading of all of them. The rules do not say that the rating is a check on attention, and they say only through the time of the answer that most sentences call for no answer.

### Notes

Not stated: how the 47 rated sentences were chosen or where they fell; whether the sentiment classes were mixed or grouped in the fixed order; feedback, payment, and any speed or accuracy emphasis. The paper calls the response device a control pad, the quoted instructions say keyboard. Table 1 words the instruction as rating every sentence, the text says 47 of 400 were rated. Ratings were scored against the treebank labels, which have three classes against a five-point scale; how the scale was mapped is not stated.

## Task 2: Normal reading (Wikipedia) (dataset label nr)

Sentences about notable people from Wikipedia appear one at a time. The participant reads each at their own pace and presses a key to go on. After 68 of the 300 sentences a multiple-choice question about the sentence just read is answered with the number keys.

**In the study:** The second normal reading task, read first in session 1. It is the passive-reading comparison for Task 3, which uses the same kind of sentences.

**In the dataset:** [nm000278](https://nemar.org/dataexplorer/detail?dataset_id=nm000278) `nr`

### Relation to the catalog

**New task.** Same form as Task 1 with neutral factual sentences and multiple-choice comprehension questions. The nearest catalog record is hedvar_language_comprehension__eye_tracking_reading, but no syntactic ambiguity is manipulated. Recoded 2026-12-18 from experience_passively, with the question as a report afterwards, to study_then_test (provisional).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | inferred | Background &amp; Summary: "In all tasks, the text understanding was tested by specific questions."<br>Methods, Task 2: Normal reading (Wikipedia), Participant instructions: "Who was his childhood hero? 1) Superman 2) Spiderman 3) Batman"<br>Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Methods, Stimuli &amp; Experimental Design: "Although the reading material was of the same type, in Task 2 passive reading was recorded, while in Task 3 the subjects had to search for a specific relation type."<br>Provisional ruling of 2026-12-18: reading material and then answering questions about its content is study_then_test when the participant knows the questions are coming. The paper says that in all tasks the understanding was tested by questions, and the on-screen instructions show an example multiple-choice question about a sentence, so the participant knows that questions come; a question follows 68 of the 300 sentences. Before this ruling the entry was coded experience_passively, with the question as a report afterwards. The paper calls the reading passive and the questions a control condition, and only about one sentence in four is followed by a question, so the result may look forced. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Each sentence is read once, and a question follows some of them; nothing is read again. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The question follows the sentence it is about; the paper describes no other job between the two. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The sentence is read first and its question, when there is one, follows it; sentences with a question and sentences without alternate through the run. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The question is about the previous sentence, so the sentence is held for seconds. The test is announced (see game_type). |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The material is single sentences, each a unit read once and asked about on its own; items is the closest value and fits a sentence as a single item. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia), Participant instructions: "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>The participant is told to read the sentences; nothing is cued to be forgotten. That questions come is shown by the example question on the instruction screen, not by a statement to remember. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | inferred | Methods, Task 2: Normal reading (Wikipedia), Participant instructions: "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>The participant only reads each sentence at their own pace and presses a key to go on. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a> (nearest value) | inferred | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Methods, Task 2: Normal reading (Wikipedia), Participant instructions: "Who was his childhood hero? 1) Superman 2) Spiderman 3) Batman"<br>A multiple-choice question about the content of the previous sentence, answered with a number key (the example has three answers). forced_choice is the nearest value: the alternatives are answers about the content, not studied items. See not_in_vocabulary. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Table 1: "1) singer 2) actress 3) director"<br>Methods, Task 2: Normal reading (Wikipedia): "1) Superman 2) Spiderman 3) Batman"<br>Multiple-choice questions about the sentence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 3 | inferred | Table 1: "1) singer 2) actress 3) director"<br>Methods, Task 2: Normal reading (Wikipedia): "1) Superman 2) Spiderman 3) Batman"<br>Both examples the paper gives have three answers; the number is not stated for all questions. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The question is about the sentence before it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Table 1: "Read the sentences, answer control questions"<br>The task as the paper words it asks for the answers. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Asked after 68 of the 300 sentences. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is said to be won or lost for performance; payment for taking part is not mentioned. Snacks and water offered during breaks do not depend on performance. |
| Phases | none | inferred | The practice round before the task and the eye-tracker calibrations are parts of the session, recorded under sessions; no learning, test or closed-loop phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Sentences are read on a screen; no sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Methods, Stimuli &amp; Experimental Design: "A maximum of 80 letters or 13 words were presented per line in all three tasks. Long sentences spanned multiple lines."<br>Whole sentences, up to several lines long, are shown at once. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | inferred | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Data acquisition: "Participants were seated at a distance of 68 cm from a 24-inch monitor"<br>Methods, Eye-tracking acquisition: "eye position and pupil size were recorded with an infrared video-based eye tracker"<br>README: "eye-tracking (EyeLink 1000, 500 Hz, left eye)" (source: dataset readme)<br>README: "Tasks: sr (Sentiment reading (task 1): reading movie-review sentences and rating sentiment.), nr (Normal reading (task 2): naturalistic reading of Wikipedia sentences.), tsr (Task-specific reading (task 3): reading Wikipedia sentences while annotating specific semantic relations.)" (source: dataset readme)<br>The paper calls the response device a control pad with number keys, and the on-screen instructions it quotes say keyboard; keys_or_buttons covers either. The eye tracker records gaze throughout and is the main source of the word-level reading measures; the dataset README adds that the left eye was tracked. The README's task labels (sr, nr, tsr) are the ones used in the task labels here. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | stated | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Task 2: Normal reading (Wikipedia): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task."<br>The participant moves on to the next sentence with a key press. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "Data were recorded from 12 healthy adults, all native English speakers (originating from Canada, USA, UK or Australia). The study included 5 female and 7 male subjects, all right-handed, of ages between 22 and 54 years."<br>Ages 22 to 54, mean 38 (Table 2). |

### Settings and material

**Material:** 300 sentences about notable people from the Wikipedia relation extraction corpus, each containing a labeled relation such as nationality or job title, 21.3 words long on average, shown whole.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 300 sentences, 68 of them followed by a question | sentences | stated | Methods, Task 2: Normal reading (Wikipedia): "In the second task, the subjects were presented with sentences that contained semantic relations. The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Methods, Materials: "Of these sentences, 300 were used in the normal ... reading tasks and 407 in the task-specific task"<br>Table 3 |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The task is explained orally, then by instructions on the screen; the participant presses 6 to start. | stated | Methods, Task 2: Normal reading (Wikipedia): "The task was explained to the subjects orally, followed by instructions on the screen"<br>Methods, Task 2: Normal reading (Wikipedia): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task." |
| 2 | A practice round of a few sentences comes first. | stated | Methods, Procedure: "Before each task, a practice round of ... sentences was displayed for the subject to get familiar with the task." |
| 3 | A whole sentence appears at the same place on the screen; the participant reads it at their own pace. | stated | Methods, Task 2: Normal reading (Wikipedia): "The sentences were presented to the subject in the same manner as in Task 1. The numbers on the control pad were used to choose the answers of the control questions."<br>Methods, Stimuli &amp; Experimental Design: "The subjects read each sentence at their own speed, i.e. the reader determines him/herself for how long each word is fixated and which word to fixate next." |
| 4 | The participant presses 1 to go on to the next sentence. | stated | Methods, Task 2: Normal reading (Wikipedia): "Please read the following sentences. After you read each sentence, press 1 to continue. Press 6 to start the task." |
| 5 | After some sentences, a multiple-choice question about the sentence appears and the participant presses the number of the answer. | stated | Methods, Task 2: Normal reading (Wikipedia): "In the second task, the subjects were presented with sentences that contained semantic relations. The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Methods, Task 2: Normal reading (Wikipedia): "The sentences were presented to the subject in the same manner as in Task 1. The numbers on the control pad were used to choose the answers of the control questions."<br>Methods, Task 2: Normal reading (Wikipedia): "Please press the corresponding number on the keyboard." |
| 6 | The eye tracker is re-calibrated every 60 sentences. | stated | Methods, Procedure: "The eye-tracking device was re-calibrated in blocks of 60 sentences (approx. every ... minutes) for the first two tasks of normal reading and after every 40 sentences in the third task." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task; the relation type contained in each sentence varies but is not a planned condition | inferred | Methods, Task 2: Normal reading (Wikipedia): "In the second task, the subjects were presented with sentences that contained semantic relations. The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>The paper describes no condition within Task 2; it is compared as a whole with Task 3. |

| Measurement | Basis | Evidence |
|---|---|---|
| Word-level eye-tracking measures: first fixation duration, single fixation duration, gaze duration, total reading time, go-past time, number of fixations, and pupil size for each | stated | Methods, Eye-tracking preprocessing and feature extraction: "we have extracted the following eye-tracking features in MATLAB"<br>Methods, Eye-tracking preprocessing and feature extraction: "For each of these eye-tracking features we have additionally computed the pupil size. Furthermore, we have extracted the number of fixations and mean pupil size for each word and sentence." |
| EEG band power (theta1 to gamma2) in the time window of each eye-tracking measure, and per sentence | stated | Methods, EEG preprocessing steps and feature extraction: "Thus, for each eye-tracking feature we computed the corresponding EEG feature in each frequency band. Furthermore, we have extracted EEG features based on sentence-level by calculating the power in each frequency band." |
| Fixation-related potentials to first-pass fixations | stated | Technical Validation, Fixation-related potentials: "As a first validation step, fixation-related potentials (FRPs) were extracted." |
| Reading speed: mean seconds per sentence | stated | Methods, Stimuli &amp; Experimental Design: "Table 2 shows the average reading speed, i.e. the average number of seconds a subject spends per sentence, reported for each task." |
| Omission rate and skipping proportion of words | stated | Technical Validation, Eye-tracking: "The omission rate is defined as the percentage of words that is not fixated in sentence." |
| Accuracy on the comprehension questions | stated | Methods, Task 2: Normal reading (Wikipedia): "The average response accuracy is 87.96%"<br>Methods, Linguistic assessment: "These scores are the percentages of correctly answered control questions in the respective task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | authors | Title: "a simultaneous EEG and eye-tracking resource for natural sentence reading" |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | authors | Abstract: "Moreover, this dataset is useful for advancing research into the human reading and language understanding process at the level of brain activity and eye-movement." |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | coder | The comprehension questions ask about the content of the sentence. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | coder | The sentences carry semantic relations between entities. |

### Participants and recording

**Participants:** n = 12. 12 healthy adults, native English speakers from Canada, USA, UK or Australia; 5 female and 7 male, all right-handed, aged 22 to 54 (mean 38). LexTALE scores 77.5% to 100%.

**Recorded:** EEG (128 channels, EGI Geodesic Hydrocel, 500 Hz), eye tracking (EyeLink 1000 Plus, 500 Hz, eye position and pupil size)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule test_form | `content_question` | The test is a question about the content of the material (what happened, who did what), with open, yes/no or multiple-choice answers, and not a choice of the studied item or a judgment of whether an item was studied. | Methods, Task 2: Normal reading (Wikipedia): "The control condition for this task consisted of multiple-choice questions about the content of the previous sentence (68 sentences were followed by a question)."<br>Multiple-choice questions about the content of the sentence just read. |

### Game model limits

The questions follow only 68 of the 300 sentences and the paper calls them a control condition; the rules cannot say that the test is sparse and runs through the reading, and the test is a question about content, said only as the nearest value forced_choice. That questions come is shown by the instruction screen and a general statement, not by a sentence telling the participant to remember.

### Notes

Not stated: how the 68 questioned sentences were chosen, the number of answer options for every question (both examples have three), feedback, payment. The Materials section says 650 sentences were selected for normal reading and that 300 were used; Table 3 also gives 300 for Task 2, and the Task 2 section gives only the 68 questioned sentences. 48 sentences appear in both Task 2 and Task 3.

## Task 3: Task-specific reading (Wikipedia) (dataset label tsr)

Sentences about notable people from Wikipedia appear one at a time, in blocks that each go with one relation type, such as award or political affiliation. A block starts with a definition of the relation and three practice sentences. Under each sentence a question asks whether it contains that relation, and the participant presses 1 for yes or 2 for no.

**In the study:** The task-specific reading task, read first in session 2. It uses the same kind of sentences as Task 2 so that reading with a relation in mind can be compared with passive reading.

**In the dataset:** [nm000278](https://nemar.org/dataexplorer/detail?dataset_id=nm000278) `tsr`

### Relation to the catalog

**New task.** Reading natural sentences to detect a given semantic relation, with a yes or no answer for every sentence. No catalog task matches its procedure; the reading side is closest to hedvar_language_comprehension__eye_tracking_reading.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Note that the control question in the bottom right was presented for each sentence."<br>Every sentence calls for a yes-or-no answer that follows from the sentence and the relation given for the block, and that can be checked against the corpus label; nothing studied earlier is needed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | assumed | Nothing is described that favours the wrong answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>No cue comes before each sentence. The relation is set for the whole block by a definition screen and named again in the question shown with each sentence; that change between blocks is recorded under manipulations. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "Note that the control question in the bottom right was presented for each sentence."<br>The relation to look for is kept in mind but is also named on the screen with each sentence; the sentence is not compared with an earlier item. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | stated | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>A yes or no answer is given for every sentence. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | stated | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Does this sentence contain the award relation? [1] = Yes, [2] = No"<br>The participant says whether the relation is present in the sentence. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Methods, Task 3: Task-specific reading (Wikipedia): "While reading the following sentences please watch out for the relation between a person or their work and the award they/it received or were nominated for."<br>Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>Each block starts with a definition of the relation. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>Methods, Task 3: Task-specific reading (Wikipedia): "While reading the following sentences please watch out for the relation between a person or their work and the award they/it received or were nominated for."<br>The participant does the same thing throughout: says whether the sentence contains the relation named for the block. Which relation it is changes from block to block, nine relation types in all, and a definition screen at the start of each block says which applies. That is a change of the target under the same rule, not a rule change, and it is recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>One sentence at a time, each ended by the answer. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>The relation was absent from 72 of 407 sentences, so a yes is called for on about 82 percent of them. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Task 3: Task-specific reading (Wikipedia): "Does this sentence contain the award relation? [1] = Yes, [2] = No"<br>Yes or no. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Task 3: Task-specific reading (Wikipedia): "Does this sentence contain the award relation? [1] = Yes, [2] = No" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Note that the control question in the bottom right was presented for each sentence."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Task 3: Task-specific reading (Wikipedia): "Please read the following sentences. After you read each sentence, answer the question below. Press 6 when you are ready."<br>The instructions on the screen ask for the answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is said to be won or lost for performance; payment for taking part is not mentioned. Snacks and water offered during breaks do not depend on performance. |
| Phases | none | inferred | The practice round before the task and the eye-tracker calibrations are parts of the session, recorded under sessions; no learning, test or closed-loop phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Sentences are read on a screen; no sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimuli &amp; Experimental Design: "During all three tasks, the sentences were presented one at a time at the same position on the screen."<br>Methods, Stimuli &amp; Experimental Design: "A maximum of 80 letters or 13 words were presented per line in all three tasks. Long sentences spanned multiple lines."<br>Whole sentences, up to several lines long, are shown at once. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a> | inferred | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Data acquisition: "Participants were seated at a distance of 68 cm from a 24-inch monitor"<br>Methods, Eye-tracking acquisition: "eye position and pupil size were recorded with an infrared video-based eye tracker"<br>README: "eye-tracking (EyeLink 1000, 500 Hz, left eye)" (source: dataset readme)<br>README: "Tasks: sr (Sentiment reading (task 1): reading movie-review sentences and rating sentiment.), nr (Normal reading (task 2): naturalistic reading of Wikipedia sentences.), tsr (Task-specific reading (task 3): reading Wikipedia sentences while annotating specific semantic relations.)" (source: dataset readme)<br>The paper calls the response device a control pad with number keys, and the on-screen instructions it quotes say keyboard; keys_or_buttons covers either. The eye tracker records gaze throughout and is the main source of the word-level reading measures; the dataset README adds that the left eye was tracked. The README's task labels (sr, nr, tsr) are the ones used in the task labels here. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | stated | Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>Each answer moves on to the next sentence; each relation type has its own block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "Data were recorded from 12 healthy adults, all native English speakers (originating from Canada, USA, UK or Australia). The study included 5 female and 7 male subjects, all right-handed, of ages between 22 and 54 years."<br>Ages 22 to 54, mean 38 (Table 2). |

### Settings and material

**Material:** 407 sentences about notable people from the Wikipedia relation extraction corpus, about 40 for each of nine relation types (award, education, employer, founder, job_title, nationality, political_affiliation, visited, wife), 20.1 words long on average; 72 lack the relation of their block.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 407 sentences, about 40 per relation type | sentences | stated | Methods, Materials: "reading tasks and 407 in the task-specific task (see Table 3). Note that 48 sentences are duplicates and appear in both tasks."<br>Methods, Materials: "For the task-specific relation extraction reading we selected approximately 40 sentences of each of the following relation types: award, education, employer, founder, job_title, nationality, political_affiliation, visited and wife." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 335 of 407 (about 82%) | sentences containing the relation | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences."<br>407 sentences minus the 72 without the relation. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 40 | sentences per relation block | inferred | Methods, Materials: "For the task-specific relation extraction reading we selected approximately 40 sentences of each of the following relation types: award, education, employer, founder, job_title, nationality, political_affiliation, visited and wife."<br>Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>Blocks are of one relation and about 40 sentences were selected per relation; the block length itself is not stated. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The task is explained orally, then by instructions on the screen. | stated | Methods, Task 3: Task-specific reading (Wikipedia): "The task was explained to the subjects orally, followed by instructions on the screen."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Please read the following sentences. After you read each sentence, answer the question below. Press 6 when you are ready." |
| 2 | Each block starts with a screen defining its relation type, then a practice round of three sample sentences. | stated | Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences."<br>Methods, Task 3: Task-specific reading (Wikipedia): "While reading the following sentences please watch out for the relation between a person or their work and the award they/it received or were nominated for." |
| 3 | A whole sentence appears with a question below it asking whether the sentence contains the block's relation; the participant reads at their own pace. | stated | Methods, Task 3: Task-specific reading (Wikipedia): "Note that the control question in the bottom right was presented for each sentence."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Does this sentence contain the award relation? [1] = Yes, [2] = No"<br>Methods, Stimuli &amp; Experimental Design: "The subjects read each sentence at their own speed, i.e. the reader determines him/herself for how long each word is fixated and which word to fixate next." |
| 4 | The participant presses 1 for yes or 2 for no, which moves on to the next sentence. | inferred | Methods, Task 3: Task-specific reading (Wikipedia): "Does this sentence contain the award relation? [1] = Yes, [2] = No"<br>Methods, Stimuli &amp; Experimental Design: "In all three tasks the subjects used a control pad to switch to the next sentence and to answer the control questions, which allowed for natural reading."<br>Methods, Task 3: Task-specific reading (Wikipedia): "Please read the following sentences. After you read each sentence, answer the question below. Press 6 when you are ready."<br>The question is shown with every sentence and the Task 3 instructions give no separate continue key, unlike the press 1 to continue of Tasks 1 and 2, so the answer most likely advances the display; the paper does not say so. |
| 5 | The eye tracker is re-calibrated every 40 sentences. | stated | Methods, Procedure: "The eye-tracking device was re-calibrated in blocks of 60 sentences (approx. every ... minutes) for the first two tasks of normal reading and after every 40 sentences in the third task." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Relation type of the block: award, education, employer, founder, job_title, nationality, political_affiliation, visited, wife | stated | Methods, Materials: "For the task-specific relation extraction reading we selected approximately 40 sentences of each of the following relation types: award, education, employer, founder, job_title, nationality, political_affiliation, visited and wife."<br>Methods, Task 3: Task-specific reading (Wikipedia): "The sentences were presented in blocks of the same relations, so the subjects would know which relation to look for without having to read the questions. Each of these blocks had a separate practice round with a definition of the relations and three sample sentences." |
| Relation: present, absent (72 sentences) | stated | Methods, Task 3: Task-specific reading (Wikipedia): "As a control condition, the subjects had to report for each sentence whether a specific relation was present in the sentence or not. The relation was not present in 72 sentences." |
| Reading goal, across tasks: passive reading (Task 2), reading for a relation (Task 3) | stated | Methods, Task 3: Task-specific reading (Wikipedia): "This allows us to compare the EEG and eye-tracking signals during normal reading to reading with a specific relation in mind."<br>Methods, Stimuli &amp; Experimental Design: "Although the reading material was of the same type, in Task 2 passive reading was recorded, while in Task 3 the subjects had to search for a specific relation type." |

| Measurement | Basis | Evidence |
|---|---|---|
| Word-level eye-tracking measures: first fixation duration, single fixation duration, gaze duration, total reading time, go-past time, number of fixations, and pupil size for each | stated | Methods, Eye-tracking preprocessing and feature extraction: "we have extracted the following eye-tracking features in MATLAB"<br>Methods, Eye-tracking preprocessing and feature extraction: "For each of these eye-tracking features we have additionally computed the pupil size. Furthermore, we have extracted the number of fixations and mean pupil size for each word and sentence." |
| EEG band power (theta1 to gamma2) in the time window of each eye-tracking measure, and per sentence | stated | Methods, EEG preprocessing steps and feature extraction: "Thus, for each eye-tracking feature we computed the corresponding EEG feature in each frequency band. Furthermore, we have extracted EEG features based on sentence-level by calculating the power in each frequency band." |
| Fixation-related potentials to first-pass fixations | stated | Technical Validation, Fixation-related potentials: "As a first validation step, fixation-related potentials (FRPs) were extracted." |
| Reading speed: mean seconds per sentence | stated | Methods, Stimuli &amp; Experimental Design: "Table 2 shows the average reading speed, i.e. the average number of seconds a subject spends per sentence, reported for each task." |
| Omission rate and skipping proportion of words | stated | Technical Validation, Eye-tracking: "The omission rate is defined as the percentage of words that is not fixated in sentence." |
| Accuracy of the yes or no answers | stated | Methods, Task 3: Task-specific reading (Wikipedia): "The average response accuracy on this control condition is 93.16%"<br>Methods, Linguistic assessment: "These scores are the percentages of correctly answered control questions in the respective task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | authors | Title: "a simultaneous EEG and eye-tracking resource for natural sentence reading" |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | coder | Methods, Task 3: Task-specific reading (Wikipedia): "Thus, the task-specific reading lead to shorter passes because the goal was merely to recognize a relation in the text, but not necessarily to process the whole meaning of the sentences."<br>The answer depends on recognizing a semantic relation between the entities of the sentence. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | coder | Methods, Stimuli &amp; Experimental Design: "Although the reading material was of the same type, in Task 2 passive reading was recorded, while in Task 3 the subjects had to search for a specific relation type."<br>The participant searches the sentence for one relation type and, by the authors' account, need not process the whole meaning. |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | coder | Methods, Stimuli &amp; Experimental Design: "Thus, the task-specific reading lead to shorter passes because the goal was merely to recognize a relation in the text, but not necessarily to process the whole meaning of the sentences."<br>Judging whether a relation holds between two entities requires parsing at least the clause that holds them, though the authors note the whole meaning of the sentence need not be processed. |

### Participants and recording

**Participants:** n = 12. 12 healthy adults, native English speakers from Canada, USA, UK or Australia; 5 female and 7 male, all right-handed, aged 22 to 54 (mean 38). LexTALE scores 77.5% to 100%.

**Recorded:** EEG (128 channels, EGI Geodesic Hydrocel, 500 Hz), eye tracking (EyeLink 1000 Plus, 500 Hz, eye position and pupil size)

### Notes

Not stated: the order of the relation blocks, how many sentences each block held exactly, whether the three practice sentences per block are among the 407, feedback, payment, and any speed or accuracy emphasis. 48 sentences also appear in Task 2. The dataset README describes the task as annotating relations, which agrees with the paper.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Task 1: Normal reading (Sentiment) (dataset label sr): 2 answers are still `assumed`
- Task 2: Normal reading (Wikipedia) (dataset label nr): 2 answers are still `assumed`
- Task 2: Normal reading (Wikipedia) (dataset label nr): 1 answers use the nearest value
- Task 3: Task-specific reading (Wikipedia) (dataset label tsr): 3 answers are still `assumed`
