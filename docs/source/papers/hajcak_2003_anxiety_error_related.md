# Hajcak et al. (2003)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hajcak, G., McDonald, N., &amp; Simons, R. F. (2003). Anxiety and error-related brain activity. Biological Psychology, 64(1-2), 77-90.

**Paper:** DOI [10.1016/S0301-0511(03)00103-0](https://doi.org/10.1016/S0301-0511(03)00103-0); [full text read](https://doi.org/10.1016/S0301-0511(03)00103-0)

**Model file:** `data/paper_models/hajcak_2003_anxiety_error_related.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF.

## Session structure

**screening in class.** Students of an introductory psychology class fill in the Penn State Worry Questionnaire and a combined snake and spider fear questionnaire; the subjects of the three groups are chosen from the rank order of the scores.

**Order of the parts:** not stated. Method, 2.1 Subjects: "Undergraduate students in an introductory psychology class completed the Penn State Worry Questionnaire (PSWQ; Meyer et al., 1990) and a combined version of the Snake (SNAQ) and Spider (SPQ) Anxiety Questionnaires (Klorman et al., 1974)." Method, 2.1 Subjects: "Subjects were rank-ordered on the bases of their scores on the PSWQ and modified SPQ/SNAQ." The paper does not say in which order the two questionnaires were given, or how long before the laboratory session.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Penn State Worry Questionnaire (16 items) and modified snake and spider questionnaire (25 true-false items) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Given in class to 393 students; not recorded. |

**laboratory session.** A brief description of the experiment, electrode placement, detailed task instructions, two practice blocks and then 24 blocks of the task with EEG.

**Order of the parts:** fixed. Method, 2.3 Procedure: "After a brief description of the experiment, EEG/EOG sensor electrodes were attached and the subject was given detailed task instructions." Method, 2.3 Procedure: "Following two practice blocks, the subjects received 24 blocks of 48 trials (1152 total trials) with each block initiated by the subject."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice | not modeled here | Two blocks of 24 trials of the same task. |
| 2 | modified Stroop task | modeled below: **Modified Stroop task (Gehring et al., 2000 version)** | 24 blocks of 48 trials, each block started by the subject. |

## Modified Stroop task (Gehring et al., 2000 version)

The words red, green and blue appear one at a time in red or green font. The participant clicks the left or right mouse button for the font color, ignoring what the word says, as quickly and accurately as possible.

**In the study:** The only task of the study, run once by three groups of undergraduates selected by questionnaire scores (worry, phobic, non-anxious control).

### Relation to the catalog

**Base form of [Stroop Task](../tasks/hedtsk_stroop.md).** A manual color-word Stroop: the font color is reported by button press, one button per color, which is the button-press version. The computed differences are the mouse (its buttons are the response keys; the 2026-12-08 device rule names it mouse) and interleaved trials, which the version leaves unsaid rather than excludes; the third word, blue, never a font color, is a stimulus detail. Run as in the catalog version "Manual (Button-Press) Stroop" (hedvar_stroop__manual_button_press_stroop).

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Introduction, last paragraph: "task was to respond to the color of the word stimuli with a button press as quickly and accurately as possible."<br>Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>Each word is answered by applying an instructed color-to-button rule to the word on the screen. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | stated | Introduction, last paragraph: "presented in either a congruent color (red) or an incongruent color (green)."<br>Introduction, last paragraph: "task was to respond to the color of the word stimuli with a button press as quickly and accurately as possible."<br>The font color is judged and the color word, which can name the other response color, is to be ignored. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Method, 2.2 Task: "A fixation mark (+) was presented below the stimuli, prior to each word."<br>Only a fixation mark comes before each word; it says nothing about the coming word beyond its arrival at a varying interval, and a fixation mark is not counted as a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>The response depends on the font color of the word on the screen. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>Every word is answered with one of the two mouse buttons; no trial calls for withholding. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | classify | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>The participant reports which of two font colors the word has. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Method, 2.3 Procedure: "In one condition, the subjects were told to press the left button on the mouse when the color word was written in red, and the right mouse button when the word was written in green." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Method, 2.3 Procedure: "In the other condition, counter-balanced across subjects, the correspondence between mouse button and word color was reversed."<br>The color-to-button mapping is reversed for half of the subjects, which is counterbalancing between subjects, not a change during play. The paper does not describe any change of mapping within a subject's session. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Method, 2.3 Procedure: "Word stimuli were presented for 200 ms at random intervals between 2000 and 2400 ms." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>Every word calls for a color response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | open | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>Method, 2.3 Procedure: "In one condition, the subjects were told to press the left button on the mouse when the color word was written in red, and the right mouse button when the word was written in green."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | stated | Method, 2.3 Procedure: "The subjects were told to place equal emphasis on speed and accuracy in their responses."<br>Method, 2.1 Subjects: "All subjects received course credit for their participation and the experimenter was blind to group membership until data reduction was complete."<br>Equal emphasis on speed and accuracy is the ordinary instruction, not an instructed emphasis. Course credit is payment for taking part, not a motivator. Nothing is won or lost in the task. |
| Phases | none | none | inferred | Method, 2.3 Procedure: "Following two practice blocks, the subjects received 24 blocks of 48 trials (1152 total trials) with each block initiated by the subject."<br>Practice is followed by the same task; there is no learning, extinction or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | words | stated | Introduction, last paragraph: "Specifically, we used the Gehring et al. (2000) modified Stroop in which subjects were shown color words such as"<br>Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background."<br>Color words in a colored font; the fixation mark is left out. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | computer screen, microphone (differs) | stated | Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background."<br>Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>The response is a click of the left or right mouse button; under the decision of 2026-12-08 a mouse used only for its buttons is mouse. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | inferred | Method, 2.3 Procedure: "Word stimuli were presented for 200 ms at random intervals between 2000 and 2400 ms."<br>Method, 2.3 Procedure: "Following two practice blocks, the subjects received 24 blocks of 48 trials (1152 total trials) with each block initiated by the subject."<br>Words come at random intervals of 2000-2400 ms set by the program, so the pace does not wait for the response. Congruent and incongruent words are taken to be mixed within each block because no blocking by trial type is described; the paper does not say so. The subject starts each block, but within a block the trials are program-paced, so self_paced_trials is not given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, 2.1 Subjects: "Undergraduate students in an introductory psychology class completed the Penn State Worry Questionnaire (PSWQ; Meyer et al., 1990) and a combined version of the Snake (SNAQ) and Spider (SPQ) Anxiety Questionnaires (Klorman et al., 1974)."<br>Method, 2.1 Subjects, footnote 1: "no formal clinical assessment was attempted."<br>Undergraduate students; ages are not given. The worry and phobic groups were chosen by questionnaire score, not by a diagnosis, and no clinical assessment was made, so patients is not given. |

### Settings and material

**Material:** The color words red, green and blue in red or green font on a black background, about 3 degrees wide, with a fixation cross below.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 1152, in 24 blocks of 48, after 2 practice blocks of 24 | trials | stated | Method, 2.3 Procedure: "Following two practice blocks, the subjects received 24 blocks of 48 trials (1152 total trials) with each block initiated by the subject."<br>Method, 2.3 Procedure: "Each subject was seated 0.5 m directly in front of the computer monitor and given two blocks of 24 practice trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 6 (3 words x 2 font colors) | word-color combinations | inferred | Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background."<br>Three words (red, green, blue) in two font colors (red, green) give six combinations; the paper does not say how often each was shown. |
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | about 3 | degrees of visual angle | stated | Method, 2.2 Task: "Each word occupied approximately 3 degrees of visual angle." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits 0.5 m from a computer monitor with a black background and holds a mouse. | stated | Method, 2.3 Procedure: "Each subject was seated 0.5 m directly in front of the computer monitor and given two blocks of 24 practice trials."<br>Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background." |
| 2 | The participant is told which mouse button goes with which font color (left for red and right for green, or the reverse, counterbalanced across subjects) and to place equal emphasis on speed and accuracy. | stated | Method, 2.3 Procedure: "In one condition, the subjects were told to press the left button on the mouse when the color word was written in red, and the right mouse button when the word was written in green."<br>Method, 2.3 Procedure: "In the other condition, counter-balanced across subjects, the correspondence between mouse button and word color was reversed."<br>Method, 2.3 Procedure: "The subjects were told to place equal emphasis on speed and accuracy in their responses." |
| 3 | Two practice blocks of 24 trials are run. | stated | Method, 2.3 Procedure: "Each subject was seated 0.5 m directly in front of the computer monitor and given two blocks of 24 practice trials." |
| 4 | Before each word a fixation mark (+) appears, below where the word will be. | stated | Method, 2.2 Task: "A fixation mark (+) was presented below the stimuli, prior to each word." |
| 5 | One of the words red, green or blue appears for 200 ms in red or green font, about 3 degrees wide. | stated | Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background."<br>Method, 2.2 Task: "Each word occupied approximately 3 degrees of visual angle."<br>Method, 2.3 Procedure: "Word stimuli were presented for 200 ms at random intervals between 2000 and 2400 ms." |
| 6 | The participant presses the mouse button that goes with the font color, ignoring what the word says. | stated | Method, 2.2 Task: "The subjects were instructed to press the right or left mouse button in response to the color of the words."<br>Introduction, last paragraph: "task was to respond to the color of the word stimuli with a button press as quickly and accurately as possible." |
| 7 | The next word follows after a random interval of 2000 to 2400 ms; the participant starts each of the 24 blocks of 48 trials. | stated | Method, 2.3 Procedure: "Word stimuli were presented for 200 ms at random intervals between 2000 and 2400 ms."<br>Method, 2.3 Procedure: "Following two practice blocks, the subjects received 24 blocks of 48 trials (1152 total trials) with each block initiated by the subject." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Group (between subjects): worry (high PSWQ, n = 24), phobic (high snake and spider fear, n = 20), non-anxious control (low on both, n = 23) | stated | Method, 2.1 Subjects: "Twenty-four subjects (10 male, 14 female) from the top the PSWQ distribution comprised the worry group"<br>Method, 2.1 Subjects: "20 subjects (9 male, 11 female) from the top of the modified SPQ/SNAQ distribution comprised the phobic group"<br>Method, 2.1 Subjects: "23 subjects (12 male, 11 female) who scored in the bottom of both distributions comprised the control group" |
| Word-color congruency: congruent, incongruent (the word blue, never a font color, is neither) | stated | Introduction, last paragraph: "presented in either a congruent color (red) or an incongruent color (green)."<br>Method, 2.2 Task: "presented either in red or green font on a computer monitor using a black background."<br>The paper does not analyse congruency; it is a property of the stimuli. |
| Response outcome: error, correct (all correct trials, or correct trials matched to the errors on reaction time) | stated | Method, 2.4 Psychophysiological recording, data reduction and analysis: "The first set of ERPs involved the comparison of errors to all correct trials; the second set of ERPs involved the comparison of errors to a sub-set of reaction-time matched correct trials."<br>Trial type is set by the participant's response, not by the design; it is the main within-subject factor of the analyses. |
| Color-to-button mapping (counterbalanced between subjects): left for red and right for green, or the reverse | stated | Method, 2.3 Procedure: "In one condition, the subjects were told to press the left button on the mouse when the color word was written in red, and the right mouse button when the word was written in green."<br>Method, 2.3 Procedure: "In the other condition, counter-balanced across subjects, the correspondence between mouse button and word color was reversed." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERN (and the corresponding negativity on correct trials): most negative peak 0-150 ms after the response at Fz, Cz and Pz, relative to a 100 ms pre-response baseline | stated | Method, 2.4 Psychophysiological recording, data reduction and analysis: "The ERN was then defined as the most negative peak occurring in a window from 0 to 150 ms post-response."<br>Results, 3.2 ERN - all trials: "suggesting that ERN activity was generally enhanced in the worry group following both correct and error responses." |
| Reaction time on error and correct trials | stated | Results, 3.1 Performance measures: "Subjects tended to have faster RTs for errors than for correct responses" |
| Accuracy: number of errors and percent correct | stated | Results, 3.1 Performance measures: "Because the number of rejected trials varied between subjects, the number of errors and percentage correct are not redundant statistics, and both are reported." |
| Post-error slowing: reaction time after errors compared with reaction time after RT-matched correct trials, and accuracy after each | stated | Results, 3.1 Performance measures: "we calculated the average reaction time for trials that followed an error and compared this RT to the average RT for trials that followed correct trials matched to the error trials on the basis of reaction time." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Abstract: "Error-related negativity (ERN/Ne) is a component of the event-related brain potential (ERP) associated with monitoring action and detecting errors." |
| [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring) | authors | Abstract: "Error-related negativity (ERN/Ne) is a component of the event-related brain potential (ERP) associated with monitoring action and detecting errors."<br>The authors describe the ERN as an index of monitoring one's own action. |
| [Error correction](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-correction) | authors | Results, 3.1 Performance measures: "The analysis of these data confirmed that trials subsequent to error trials were associated with slower RTs"<br>Post-error slowing is measured and discussed as compensatory slowing. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | catalog |  |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | catalog |  |

### Participants and recording

**Participants:** n = 67. Undergraduate students in an introductory psychology class, selected from a screened sample of 393: worry group 24 (10 male, 14 female), phobic group 20 (9 male, 11 female), non-anxious control group 23 (12 male, 11 female). Ages not given. Course credit.

**Recorded:** EEG (Fz, Cz, Pz, mastoids; 200 samples per second, 0.05-35 Hz), vertical EOG

### Notes

Not stated in the paper: the proportions of congruent, incongruent and blue-word trials and how the six word-color combinations were ordered; whether the 2000-2400 ms intervals run onset to onset; any response deadline (trials with reaction times outside 200-800 ms were dropped only in the analysis, and data were collected for 1500 ms after each word); whether feedback was given; the ages of the subjects; how long the session lasted. The procedure says two practice blocks were given and then describes 'one condition' and 'the other condition' of the button mapping, 'counter-balanced across subjects'; this is read as a between-subjects mapping, though it could mean each subject practised both mappings. The introduction defines controls as below the mean on both questionnaires, the Method as the bottom of both distributions. The issue number 1-2 in the citation is not in the extracted text, which gives volume 64, pages 77-90. No dataset was consulted. Timing: stimulus duration 200 ms; between trials 2000-2400 ms, random.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Modified Stroop task (Gehring et al., 2000 version): 2 answers are still `assumed`
- Modified Stroop task (Gehring et al., 2000 version): 2 differences from the base form of hedtsk_stroop
- Modified Stroop task (Gehring et al., 2000 version):   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'microphone']
- Modified Stroop task (Gehring et al., 2000 version):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
