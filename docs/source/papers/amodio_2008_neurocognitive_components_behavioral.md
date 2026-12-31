# Amodio et al. (2008)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Amodio, D. M., Master, S. L., Yee, C. M., &amp; Taylor, S. E. (2008). Neurocognitive components of the behavioral inhibition and activation systems: Implications for theories of self-regulation. Psychophysiology, 45(1), 11-19.

**Paper:** DOI [10.1111/j.1469-8986.2007.00609.x](https://doi.org/10.1111/j.1469-8986.2007.00609.x); [full text read](https://doi.org/10.1111/j.1469-8986.2007.00609.x)

**Model file:** `data/paper_models/amodio_2008_neurocognitive_components_behavioral.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF.

**Tasks modeled:** Baseline EEG assessment (resting EEG, eyes open and closed), Go/No-Go task

## Session structure

**laboratory session.** One individual session of about 2 h: consent and electrode preparation, the baseline EEG, then the Go/No-Go task, then debriefing and payment. The BIS/BAS questionnaire was also completed; the paper does not say when.

**Order of the parts:** fixed. Method, Participants and Procedure: "The experimenter explained that baseline EEG recordings would be made, after which the participant would complete a computer task while EEG was recorded." Method, Participants and Procedure: "Each session lasted approximately 2 h." Go/No-Go task: "Following task completion, participants were debriefed, paid, thanked, and dismissed." Method, BIS/BAS questionnaire: "BIS and BAS were assessed using Carver and White’s (1994) questionnaire, with BIS items (7) and BAS items (13) intermixed." The experimenter's explanation puts the baseline recording before the computer task. Within the baseline the order of eye states was counterbalanced, which is recorded in that task's manipulations. The place of the questionnaire is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | informed consent and preparation for EEG recording | not modeled here | - |
| 2 | baseline EEG, eyes open and closed | modeled below: **Baseline EEG assessment (resting EEG, eyes open and closed)** | Eight 1-min intervals. |
| 3 | Go/No-Go task | modeled below: **Go/No-Go task** | Practice, then 500 trials with a 2-min break halfway; about 15 min. |
| 4 | BIS/BAS questionnaire (Carver &amp; White, 1994; 7 BIS and 13 BAS items intermixed) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Position in the session not stated. |
| 5 | debriefing and payment | not modeled here | - |

## Baseline EEG assessment (resting EEG, eyes open and closed)

The participant sits in a comfortable chair in a dim, soundproofed room for eight 1-min recordings, four with the eyes open and four with the eyes closed, told over an intercom by the experimenter in the next room when to open or close the eyes.

**In the study:** The single study of the paper; the baseline recording made before the Go/No-Go task.

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest in eight 1-min intervals of alternating instructed eye state (four open, four closed, counterbalanced) instead of one block of minutes; the catalog lists eye state as a manipulation but has no variant for the short alternating-block protocol used for frontal asymmetry.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair."<br>Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants."<br>The participant only keeps the eyes open or closed while the EEG is recorded; nothing calls for a response. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair."<br>Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each 1-min interval is an unbroken recording; each interval has one eye state, so the conditions are run in blocks. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Method, Participants and Procedure: "Forty-eight undergraduate students or recent graduates (32 women, 16 men) participated individually in exchange for $30 or for extra course credit."<br>The $30 or course credit is payment for taking part, not an outcome of play. Nothing in the task is won or lost. |
| Phases | none | none | inferred | Eight intervals of one kind of job; no learning or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | inferred | Method, Baseline EEG assessment: "Instructions were given via intercom by the experimenter from the adjacent room."<br>The instruction to open or close the eyes for each interval comes as speech over the intercom. What the monitor showed during eyes-open intervals is not stated. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | open (not compared) | inferred | Method, Baseline EEG assessment: "Instructions were given via intercom by the experimenter from the adjacent room."<br>Spoken instructions that say which eye state to hold in each interval are cues for the interval; spoken language longer than a word is text. The exact wording is not given. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a> | open (not compared) | inferred | Method, Baseline EEG assessment: "Instructions were given via intercom by the experimenter from the adjacent room."<br>An intercom from the adjacent room plays through a speaker in the participant's room; the paper does not describe the device further. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | open (not compared) | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair."<br>Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants."<br>Each 1-min interval is an unbroken recording; each interval has one eye state, so the conditions are run in blocks. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Method, Participants and Procedure: "Forty-eight undergraduate students or recent graduates (32 women, 16 men) participated individually in exchange for $30 or for extra course credit."<br>Undergraduates or recent graduates are college-age; ages are not given. |

### Settings and material

**Material:** No task stimuli; spoken instructions over an intercom say when to open and close the eyes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 | min per interval | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 4 eyes open, 4 eyes closed (8 intervals) | intervals | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair."<br>Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the electrodes are fitted, the participant sits in a comfortable chair in a dim, soundproofed room about 1 m from a computer monitor; the experimenter is in the adjacent room. | stated | Method, Participants and Procedure: "The participant was seated in a dimly lit, soundproofed room in a comfortable chair, approximately 1 m from a computer monitor."<br>Method, Baseline EEG assessment: "Instructions were given via intercom by the experimenter from the adjacent room." |
| 2 | Over the intercom the experimenter tells the participant to open or to close the eyes, and EEG is recorded for 1 min. | stated | Method, Baseline EEG assessment: "Eight 1-min intervals of EEG were recorded as participants sat in a comfortable chair."<br>Method, Baseline EEG assessment: "Instructions were given via intercom by the experimenter from the adjacent room." |
| 3 | This is done eight times, four with the eyes open and four closed, in an order counterbalanced across participants. | stated | Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open (4 x 1 min), closed (4 x 1 min); order counterbalanced across participants | stated | Method, Baseline EEG assessment: "Participants were instructed to keep their eyes open for four intervals and closed for four intervals, in an order that was counterbalanced across participants." |

| Measurement | Basis | Evidence |
|---|---|---|
| Frontal alpha asymmetry: ln alpha power (8-13 Hz) at F4 minus F3, from FFT of artifact-free 2048-ms Hamming-windowed epochs overlapped 75%, averaged within each 1-min interval | stated | EEG and ERP Processing, Frontal asymmetry assessment: "Because alpha power is inversely related to cortical activity (Lindsley &amp; Wicke, 1974), total power within the alpha frequency range (8–13 Hz) was obtained for analysis."<br>EEG and ERP Processing, Frontal asymmetry assessment: "Our measure of frontal asymmetry was quantified as the difference between activity at F4 and F3, positioned over the right and left dorsolateral regions of the prefrontal cortex, respectively." |
| Parietal (P6-P5), temporal (T8-T7) and occipital (O2-O1) alpha asymmetry, for discriminant validity | stated | EEG and ERP Processing, Frontal asymmetry assessment: "We also computed asymmetry scores corresponding to parietal (P6–P5), temporal (T8–T7), and occipital (O2–O1) regions to obtain discriminant validity in analyses of cortical asymmetry." |
| Total frontal alpha power | stated | Discussion, footnote 1: "We conducted additional analyses to examine the relationship between total frontal alpha power and BAS" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | authors | Introduction, Overview and Hypotheses: "We expected that BAS would be associated with baseline frontal cortical asymmetry, as measured using EEG."<br>The authors take resting frontal asymmetry as an index of approach orientation, which they relate to BAS. |
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |

### Participants and recording

**Participants:** n = 48. Forty-eight undergraduate students or recent graduates (32 women, 16 men), tested individually, paid $30 or given extra course credit. Eight were excluded (4 for EEG artifact, 2 for not following task instructions, 2 as outliers), leaving 40 in the analyses (the t tests have 39 degrees of freedom). Age and handedness are not given.

**Recorded:** EEG (28 scalp sites of the 10-10 system, Ag/AgCl electrodes in a stretch-lycra cap, left-earlobe reference, re-referenced off-line to average earlobes; 0.1-100 Hz, 1000 Hz, Neuroscan Synamps), Vertical and horizontal EOG

### Game model limits

The whole task is Hold a state, which has no rule answers, so the model does not say that the eyes are open for four 1-minute intervals and closed for four, in a counterbalanced order, on the experimenter's instruction over the intercom; that is only in the procedure and the settings.

### Notes

Eye state, the main design choice of this recording, has no rule in hold_state and is recorded under manipulations (the register has cand_census__not_a_game__eye_state). Not stated: the wording of the instructions, whether anything was on the monitor or a fixation point was to be looked at during eyes-open intervals, whether the intervals were separated by pauses, and how the counterbalanced orders were formed. The paper does not say whether the eyes-open and eyes-closed intervals were analysed separately or pooled into one asymmetry score.

## Go/No-Go task

A fixation point appears, then the letter M or W flashes for 100 ms. The participant presses a key on a keyboard in the lap as fast as possible for one letter (80% of trials) and does nothing for the other (20%), within 500 ms; late responses bring a 'Too slow!' message and errors bring feedback.

**In the study:** The single study of the paper; the computer task recorded after the baseline EEG.

### Relation to the catalog

**Base form of [Go/No-Go Task](../tasks/hedtsk_go_no_go.md).** The textbook letter Go/No-Go (80:20, letters M and W, after Nieuwenhuis et al. 2003) with a 500-ms deadline. The computed differences - interleaved trials, text in the stimuli, trial feedback after errors and late responses - are ordinary features the catalog's base form leaves unrecorded, not a different procedure.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Each letter is answered under an instructed rule (press for one letter, withhold for the other); nothing studied earlier is needed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Go/No-Go task: "On each trial of the Go/No-Go task, either the letter ‘‘M’’ or ‘‘W’’ was presented in the center of a computer monitor screen"<br>A single letter is shown; nothing next to it or within it calls for another response. The pull to respond on no-go trials comes from the frequency of go trials, which response_demand and target_probability record. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Go/No-Go task: "Each trial began with a fixation point that was presented for 500 ms in the center of the screen."<br>Only a fixation point comes before the letter, the same on every trial; it says nothing about the coming trial, and a fixation mark that opens a trial counts as part of it. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>The response depends on the letter shown alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials." |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | inferred | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>The participant decides which of two letters is shown and responds or withholds accordingly; this is a classification of the letter. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Go/No-Go task: "Assignment to task version was random."<br>Each participant has one letter-to-response assignment for the whole task; the paper describes no swap. The other assignment is given to other participants, not changed within a session. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Go/No-Go task: "On each trial of the Go/No-Go task, either the letter ‘‘M’’ or ‘‘W’’ was presented in the center of a computer monitor screen"<br>Go/No-Go task: "The intertrial interval was 1 s." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials."<br>The go response is called for on 80% of trials; by the note to the rule, Go/No-Go is frequent with withhold_on_some. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>A press or no press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>The participants were instructed when to press. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructed-emphasis">instructed emphasis</a>** | instructions only (differs) | inferred | Method, Go/No-Go task: "Participants were instructed to respond within 500 ms of target onset. This deadline was used to preclude deliberative response control and to elicit response errors."<br>Method, Go/No-Go task: "Although responses were recorded up to 1 s, a ‘‘Too slow!’’ warning message appeared following responses that exceeded the 500-ms deadline."<br>Method, Participants and Procedure: "Forty-eight undergraduate students or recent graduates (32 women, 16 men) participated individually in exchange for $30 or for extra course credit."<br>The instruction sets a 500-ms deadline from target onset, which the paper says was used to preclude deliberate control and to elicit errors, and a warning follows a late response; this puts speed first. The warning and the error message tell the participant how the trial went and are feedback, not an outcome. The $30 or course credit is payment for taking part and is not a motivator. It is the same task, read the same way, as in the model of Amodio et al. (2007). |
| Phases | none | none | inferred | Go/No-Go task: "Feedback on correct responses was provided during practice trials, but not critical trials."<br>Practice trials come before the 500 critical trials, but practice is not one of the phases of the vocabulary (no relation is learned and later tested); it is in the procedure. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Go/No-Go task: "On each trial of the Go/No-Go task, either the letter ‘‘M’’ or ‘‘W’’ was presented in the center of a computer monitor screen"<br>The letters and the feedback messages are on the screen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | letters (differs) | stated | Go/No-Go task: "On each trial of the Go/No-Go task, either the letter ‘‘M’’ or ‘‘W’’ was presented in the center of a computer monitor screen"<br>Go/No-Go task: "Although responses were recorded up to 1 s, a ‘‘Too slow!’’ warning message appeared following responses that exceeded the 500-ms deadline."<br>The stimuli are the letters M and W. The 'Too slow!' warning after late responses is a short written message, which text covers; the form of the error feedback is not stated. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Go/No-Go task: "Responses were registered on a computer keyboard placed in the participant’s lap."<br>Method, Participants and Procedure: "The participant was seated in a dimly lit, soundproofed room in a comfortable chair, approximately 1 m from a computer monitor." |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials, deadline trials (differs) | inferred | Go/No-Go task: "The intertrial interval was 1 s."<br>Go/No-Go task: "Although responses were recorded up to 1 s, a ‘‘Too slow!’’ warning message appeared following responses that exceeded the 500-ms deadline."<br>Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials."<br>Go/No-Go task: "Participants were instructed to respond within 500 ms of target onset."<br>Go/No-Go task: "trial began with a fixation point that was presented for 500 ms in the center of the screen."<br>The trial moves on after a fixed recording window and intertrial interval whether or not the participant responds. Go and no-go trials are mixed within the run; the paper does not say how they were ordered (random or pseudo-random). A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Go/No-Go task: "Although responses were recorded up to 1 s, a ‘‘Too slow!’’ warning message appeared following responses that exceeded the 500-ms deadline."<br>Go/No-Go task: "Feedback was also given following error responses."<br>Go/No-Go task: "Feedback on correct responses was provided during practice trials, but not critical trials."<br>In the critical trials feedback follows only errors and responses later than 500 ms; a correct, timely trial gets none, so its absence tells the participant the trial was right. Correct responses also got feedback during practice. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Method, Participants and Procedure: "Forty-eight undergraduate students or recent graduates (32 women, 16 men) participated individually in exchange for $30 or for extra course credit."<br>Undergraduates or recent graduates are college-age; ages are not given. |

### Settings and material

**Material:** The capital letters M and W, one per trial, at the center of a computer screen after a fixation point; text feedback after late or wrong responses.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 500 (two halves with a 2-min break), plus practice trials of unstated number | trials | stated | Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials."<br>Go/No-Go task: "Participants received a 2-min break halfway through the task, and the entire task took approximately 15 min to complete."<br>Go/No-Go task: "Feedback on correct responses was provided during practice trials, but not critical trials." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 80 go / 20 no-go | % of trials | stated | Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials."<br>The design sets how often the go and the no-go letter appear; the catalog records this ratio as target_probability. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 2 (M and W) | letters | stated | Go/No-Go task: "On each trial of the Go/No-Go task, either the letter ‘‘M’’ or ‘‘W’’ was presented in the center of a computer monitor screen" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 15 (the whole task, including the break) | min | stated | Go/No-Go task: "Participants received a 2-min break halfway through the task, and the entire task took approximately 15 min to complete." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dim, soundproofed room about 1 m from a monitor, with a keyboard on the lap; one of the letters M and W, assigned at random, is the go letter. | stated | Method, Participants and Procedure: "The participant was seated in a dimly lit, soundproofed room in a comfortable chair, approximately 1 m from a computer monitor."<br>Go/No-Go task: "Responses were registered on a computer keyboard placed in the participant’s lap."<br>Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Go/No-Go task: "Assignment to task version was random." |
| 2 | Practice trials come first, with feedback on correct responses as well as on errors. | stated | Go/No-Go task: "Feedback on correct responses was provided during practice trials, but not critical trials." |
| 3 | Each trial opens with a fixation point for 500 ms at the center of the screen. | stated | Go/No-Go task: "Each trial began with a fixation point that was presented for 500 ms in the center of the screen." |
| 4 | The letter appears for 100 ms, then the screen goes blank. | stated | Go/No-Go task: "The target then appeared for 100 ms, followed by a blank screen." |
| 5 | For the go letter the participant presses a key within 500 ms of its onset; for the no-go letter the participant makes no response. | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Go/No-Go task: "Participants were instructed to respond within 500 ms of target onset." |
| 6 | A response later than 500 ms brings a 'Too slow!' message; an error brings feedback. The feedback is shown for 1 s. Correct responses get no feedback in the critical trials. | stated | Go/No-Go task: "Although responses were recorded up to 1 s, a ‘‘Too slow!’’ warning message appeared following responses that exceeded the 500-ms deadline."<br>Go/No-Go task: "Feedback was also given following error responses."<br>Go/No-Go task: "Feedback on correct responses was provided during practice trials, but not critical trials."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Figure 1. Schematic diagram illustrating sample stimuli in the Go/No-Go task."<br>The 1 s length of the feedback is from Figure 1. |
| 7 | A blank screen follows for 1 s (the paper's intertrial interval), then the fixation point of the next trial; 500 trials, 80% go and 20% no-go, with a 2-min break halfway (about 15 min). | stated | Go/No-Go task: "The intertrial interval was 1 s."<br>Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials."<br>Go/No-Go task: "Participants received a 2-min break halfway through the task, and the entire task took approximately 15 min to complete."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Figure 1. Schematic diagram illustrating sample stimuli in the Go/No-Go task."<br>Figure 1 shows the sequence: fixation point 500 ms, letter 100 ms, response, feedback for 1 s (only after a slow or wrong response), blank screen 1 s. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Trial type: go (80%), no-go (20%) | stated | Go/No-Go task: "The task included 500 trials: 80% Go trials and 20% No-Go trials." |
| Go letter, between participants: M (W is no-go), W (M is no-go), assigned at random | stated | Go/No-Go task: "Half of the participants were instructed to make a ‘‘Go’’ response (button press on keyboard) when they saw ‘‘M’’ but to make no response when they saw"<br>Go/No-Go task: "Assignment to task version was random." |
| Response outcome, sorted after the fact: correct, incorrect (errors on no-go trials are compared with correct no-go trials for the ERN) | stated | EEG and ERP Processing, No-Go N2 and ERN: "Epochs associated with correct and incorrect trials were averaged separately as a function of trial type."<br>Not a manipulation the design sets; the ERP contrasts use it. |

| Measurement | Basis | Evidence |
|---|---|---|
| Error rate on go trials (omissions) and on no-go trials (commission errors) | stated | Results, Behavioral Analyses: "Participants made significantly more response errors on No-Go trials" |
| No-Go N2: peak negativity 200-400 ms after the letter at Cz, on correct no-go trials (go-trial N2 for comparison) | stated | EEG and ERP Processing, No-Go N2 and ERN: "the N2 was scored as the peak negative deflection (in mV) occurring between 200 and 400 ms after target onset at the vertex (Cz)"<br>The 'mV' is the extraction's rendering of microvolts. |
| ERN: peak negativity from -50 to 150 ms around the response at Fcz, on incorrect no-go responses (correct responses for comparison) | stated | EEG and ERP Processing, No-Go N2 and ERN: "The ERN was scored as the peak negative deflection occurring between À 50 and 150 ms, relative to response, at the frontocentral scalp site (Fcz)" |
| Dipole source of the No-Go N2 and ERN peaks | stated | Results, Preliminary Analyses: "A single equivalent current dipole model of the N2 peak (270 ms poststimulus) placed the neural generator of the No-Go N2 component in the ACC" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | authors | Introduction, Overview and Hypotheses: "We predicted that BIS would be associated with conflictrelated activity of the ACC, as assessed using event-related potential (ERP) measures during the Go/No-Go task." |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Introduction, Overview and Hypotheses: "it was important to use a behavioral task that required the abrogation of a prepotent response tendency." |
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Introduction, Overview and Hypotheses: "In the context of the Go/ No-Go task, the ERN reflects a reaction to the execution of an unintended behavioral response."<br>The ERN is measured as the response to an error. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 48. Forty-eight undergraduate students or recent graduates (32 women, 16 men), tested individually, paid $30 or given extra course credit. Eight were excluded (4 for EEG artifact, 2 for not following task instructions, 2 as outliers), leaving 40 in the analyses (the t tests have 39 degrees of freedom). Age and handedness are not given.

**Recorded:** EEG (28 scalp sites of the 10-10 system, Ag/AgCl electrodes in a stretch-lycra cap, left-earlobe reference, re-referenced off-line to average earlobes; 0.1-100 Hz, 1000 Hz, Neuroscan Synamps), Vertical and horizontal EOG

### Notes

The task measures are related to the BIS and BAS scores of the Carver and White (1994) questionnaire, which is not modeled as a task; the paper does not say when it was filled in. Not stated: how many practice trials, what the error feedback looked like, how go and no-go trials were ordered, whether the 1-s intertrial interval includes the fixation point, the letter size, and any instruction on speed or accuracy beyond the 500-ms deadline. Go response times are not reported. Two participants were excluded for not following task instructions, without detail. Timing: stimulus duration 100 ms (letter); stimulus duration 500 ms (fixation point opening each trial); stimulus duration 1 s (feedback, shown only after a slow or wrong response); response deadline 500 ms from target onset (responses recorded up to 1000); between trials 1.5 s (a blank screen of 1, then the 500 ms fixation point).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Baseline EEG assessment (resting EEG, eyes open and closed): 0 differences from the base form of hedtsk_rest
- Go/No-Go task: 3 differences from the base form of hedtsk_go_no_go
- Go/No-Go task:   motivator incentive: ['instructed_emphasis'], catalog ['instructions_only']
- Go/No-Go task:   facet stimulus_type: ['letters', 'text'], catalog ['letters']
- Go/No-Go task:   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
