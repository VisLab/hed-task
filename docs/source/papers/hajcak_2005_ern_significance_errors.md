# Hajcak et al. (2005)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hajcak, G., Moser, J. S., Yeung, N., &amp; Simons, R. F. (2005). On the ERN and the significance of errors. Psychophysiology, 42(2), 151-160.

**Paper:** DOI [10.1111/j.1469-8986.2005.00270.x](https://doi.org/10.1111/j.1469-8986.2005.00270.x); [full text read](https://doi.org/10.1111/j.1469-8986.2005.00270.x)

**Model file:** `data/paper_models/hajcak_2005_ern_significance_errors.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF.

**Tasks modeled:** Arrowhead flanker task with 5- or 100-point cues, Arrowhead flanker task under evaluation and control conditions

## Session structure

**Experiment 1 session.** One EEG session of about 40 min: sensors and instructions, two practice blocks, then 12 blocks of the cued flanker task, each started by the participant.

**Order of the parts:** fixed. Experiment 1, Methods, Procedure: "After a brief description of the experiment, EEG sensors were attached and the participants were given detailed task instructions." Experiment 1, Methods, Procedure: "They were then given two blocks of 48 practice trials during which both speed and accuracy were emphasized." Experiment 1, Methods, Procedure: "the experiment commenced and consisted of 12 blocks of 48 trials (576 total trials) with each block initiated by the participants at their own pace." Experiment 1, Methods, Procedure: "The entire procedure lasted approximately 40 min." The parts follow one another in the order the procedure gives.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | EEG setup and task instructions | not modeled here | - |
| 2 | practice of the flanker task | not modeled here | 2 blocks of 48 trials, speed and accuracy emphasized. |
| 3 | cued flanker task | modeled below: **Arrowhead flanker task with 5- or 100-point cues** | 12 blocks of 48 trials. |

**Experiment 2 session.** One EEG session with other participants: setup and practice as in Experiment 1, then the flanker task in the evaluation and the control condition, about 20 min each with a 5-min break between; order counterbalanced.

**Order of the parts:** counterbalanced. Experiment 2, Method, Procedures: "All procedures for this experiment were identical to those described in Experiment 1, except that participants received 12 blocks of 48 trials (576 trials) in each of the two experimental conditions (1152 total trials)." Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first." Half the participants did the control condition first. Setup and practice are taken from Experiment 1, which the paper says the procedure followed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | EEG setup, instructions and practice | not modeled here | Inferred from Experiment 1. |
| 2 | flanker task, first condition (evaluation or control) | modeled below: **Arrowhead flanker task under evaluation and control conditions** | 12 blocks of 48 trials, about 20 min. |
| 3 | break | not modeled here | 5 min. |
| 4 | flanker task, second condition (the other one) | modeled below: **Arrowhead flanker task under evaluation and control conditions** | 12 blocks of 48 trials, about 20 min; if control, told no evaluation will take place. |
| 5 | false feedback: told they performed above average | not modeled here | At the conclusion of the experiment. |

## Arrowhead flanker task with 5- or 100-point cues

Before each trial a '5' or a '100' on the screen says how many points the trial is worth. A row of five arrowheads then appears for 200 ms and the participant clicks the left or right mouse button for the direction of the centre arrowhead, ignoring the four around it. The participant is told that points earned by being fast and accurate will be converted to money; in fact pay did not depend on performance.

**In the study:** Experiment 1

### Relation to the catalog

**New variant of [Eriksen Flanker Task](../tasks/hedtsk_eriksen_flanker.md).** The arrow flanker of the base form, with a cue before each trial giving its point value (5 or 100) and points said to be paid as money. No flanker variant has a per-trial incentive cue.

The model differs from the base form on 9 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>Each trial is answered by applying an instructed rule (button for the direction of the centre arrowhead) to the display in front of the participant. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a> | neighbouring items | stated | Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads"<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The four flanking arrowheads point the same way as the centre one on congruent trials and the other way on incongruent trials, so they call for the other response. |
| Rule: *Does a cue come before the target?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-incentive-cue">incentive cue</a>** | none (differs) | stated | Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial."<br>Experiment 1, introduction: "participants performed an arrowhead version of a flanker task in which each trial was preceded by either a"<br>A 5 or 100 shown before the arrowheads says how many points the coming trial is worth: a cue of what can be won on the trial. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The response depends only on the arrowhead on the screen. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>A left or right button press is asked for on every trial; no trial calls for holding back. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The participant says which way the centre arrowhead points. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The same direction-to-button rule holds throughout; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Experiment 1, Methods, Task: "The cue remained on the screen for 2 s, and the imperative stimulus appeared between 200 and 800 ms following cue offset and remained on the screen for 200 ms."<br>Each trial is one display followed by a pause. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>Every trial calls for the main response. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a>** | instructions only (differs) | stated | Experiment 1, introduction: "Participants were instructed to earn as many points as possible and were told that points would be converted to money at the conclusion of the experiment."<br>Experiment 1, Methods, Procedure: "Although there was no explicit RT deadline during the actual experiment, participants were instructed that they could earn points during the actual experiment if they were both fast and accurate."<br>Points, said to be converted to money, are earned on each trial. |
| Motivator: *Can the player gain, lose, or both?* | **<a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a>** | none (differs) | inferred | Experiment 1, Methods, Procedure: "Although there was no explicit RT deadline during the actual experiment, participants were instructed that they could earn points during the actual experiment if they were both fast and accurate."<br>Points can only be earned; no loss of points is described. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | **<a href="../tasks/vocabulary.html#motivator-earned-by-performance">performance</a>** | none (differs) | stated | Experiment 1, Methods, Procedure: "Although there was no explicit RT deadline during the actual experiment, participants were instructed that they could earn points during the actual experiment if they were both fast and accurate."<br>As presented to the participant, points are earned by responding fast and accurately. |
| Motivator: *What is the outcome?* | **<a href="../tasks/vocabulary.html#motivator-what-money">money</a>** | none (differs) | stated | Experiment 1, Methods, Procedure: "Participants were told to earn as many points as possible and that points would be converted to money at the conclusion of the experiment."<br>The tally is points, but the participant is told the points will be converted to money, so the outcome as presented is money; the value `points` is for a tally with no stated value outside the game. |
| Motivator: *Is the outcome real?* | **<a href="../tasks/vocabulary.html#motivator-real-paid">paid</a>** | none (differs) | stated | Experiment 1, Methods, Participants: "Participants were told that they could earn bonus money based on their performance, but, in fact, performance was unrelated to subject remuneration."<br>Experiment 1, Methods, Participants: "All participants received $5 for their participation."<br>The participant is told the points will be paid as money, so the outcome as presented is `paid`; the motivators are answered as the task is presented to the player. That every participant in fact received the same 5 dollars whatever the performance is recorded under the facet deception, not here. |
| Phases | none | none | inferred | Experiment 1, Methods, Procedure: "They were then given two blocks of 48 practice trials during which both speed and accuracy were emphasized."<br>Two practice blocks come before the task but are practice of the same game, not a phase with a different job. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Experiment 1, Methods, Task: "Arrowheads were presented in white font against a black background, and were positioned in the center of the screen." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>** | symbols (differs) | stated | Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads"<br>Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial."<br>The task material is arrowheads (symbols); the cue is a number giving the point value of the trial (value_amounts). The fixation mark is left out. |
| Facet: Deception | no value fits | open (not compared) | stated | Experiment 1, Methods, Participants: "Participants were told that they could earn bonus money based on their performance, but, in fact, performance was unrelated to subject remuneration."<br>Experiment 1, Methods, Procedure: "Participants were told to earn as many points as possible and that points would be converted to money at the conclusion of the experiment."<br>The participant is told that points earned by fast and accurate responding will be converted to bonus money, but pay was the same for everyone. This is a false belief about what rides on performance, not about a result shown (`result`), a partner (`partner`) or the purpose of the task (`purpose`), so no value fits. The gap is named in not_in_vocabulary. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>Experiment 1, Methods, Task: "Arrowheads were presented in white font against a black background, and were positioned in the center of the screen."<br>The responses are the left and right buttons of a mouse; the arrowheads are shown on a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | stated | Experiment 1, Methods, Task: "The cue remained on the screen for 2 s, and the imperative stimulus appeared between 200 and 800 ms following cue offset and remained on the screen for 200 ms."<br>Experiment 1, Methods, Task: "The interval between the offset of the imperative stimulus and the onset of the following cue varied between 1700 and 2300 ms."<br>Experiment 1, Methods, Task: "The stimuli were presented randomly such that 50% of trials were congruent."<br>The program sets the timing of cue, arrowheads and interval whatever the participant does; 5- and 100-point trials and congruent and incongruent trials are mixed at random within blocks. Blocks start when the participant is ready, but trials within a block do not wait. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Experiment 1, Methods, Participants: "Twenty-two undergraduate students (21 women) in an upper level psychology class participated in the current experiment for extra credit."<br>Undergraduate students; no ages are given. |

### Settings and material

**Material:** Rows of five white arrowheads on a black background (left- or right-pointing centre arrowhead with flankers pointing the same or the other way), about 1.3 by 9.2 degrees of visual angle, each preceded by a fixation mark and by a '5' or '100' point cue.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | 5 or 100 | points per trial | stated | Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % congruent trials | stated | Experiment 1, Methods, Task: "The stimuli were presented randomly such that 50% of trials were congruent." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5 | arrowheads per display | stated | Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads" |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | mouse buttons | stated | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 576 in 12 blocks of 48, after 2 practice blocks of 48 | trials | stated | Experiment 1, Methods, Procedure: "the experiment commenced and consisted of 12 blocks of 48 trials (576 total trials) with each block initiated by the participants at their own pace."<br>Experiment 1, Methods, Procedure: "They were then given two blocks of 48 practice trials during which both speed and accuracy were emphasized." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 40 | min (whole procedure) | stated | Experiment 1, Methods, Procedure: "The entire procedure lasted approximately 40 min." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | EEG sensors are attached and the participant gets detailed instructions: earn as many points as possible, points come from responding fast and accurately, and points will be converted to money. | stated | Experiment 1, Methods, Procedure: "After a brief description of the experiment, EEG sensors were attached and the participants were given detailed task instructions."<br>Experiment 1, Methods, Procedure: "Participants were told to earn as many points as possible and that points would be converted to money at the conclusion of the experiment."<br>Experiment 1, Methods, Procedure: "Although there was no explicit RT deadline during the actual experiment, participants were instructed that they could earn points during the actual experiment if they were both fast and accurate." |
| 2 | Two practice blocks of 48 trials are run, with speed and accuracy both emphasized. | stated | Experiment 1, Methods, Procedure: "They were then given two blocks of 48 practice trials during which both speed and accuracy were emphasized." |
| 3 | Each block of 48 trials starts when the participant is ready. | stated | Experiment 1, Methods, Procedure: "the experiment commenced and consisted of 12 blocks of 48 trials (576 total trials) with each block initiated by the participants at their own pace." |
| 4 | A '5' or '100' appears for 2 s, saying how many points the coming trial is worth. | stated | Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial."<br>Experiment 1, Methods, Task: "The cue remained on the screen for 2 s, and the imperative stimulus appeared between 200 and 800 ms following cue offset and remained on the screen for 200 ms." |
| 5 | After 200 to 800 ms a fixation mark appears and then five arrowheads in the centre of the screen for 200 ms. | stated | Experiment 1, Methods, Task: "The cue remained on the screen for 2 s, and the imperative stimulus appeared between 200 and 800 ms following cue offset and remained on the screen for 200 ms."<br>Experiment 1, Methods, Task: "A fixation mark (1) was presented just prior to the onset of each stimulus." |
| 6 | The participant clicks the left or right mouse button for the direction of the centre arrowhead. | stated | Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead." |
| 7 | The next cue comes 1700 to 2300 ms after the arrowheads go off; no feedback is described. | stated | Experiment 1, Methods, Task: "The interval between the offset of the imperative stimulus and the onset of the following cue varied between 1700 and 2300 ms." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Trial value: 5 points, 100 points (cued before each trial, random order) | stated | Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial."<br>Abstract: "In Experiment 1, low and high monetary value errors were compared to evaluate the effect of trial value on the ERN." |
| Flanker congruency: congruent, incongruent (50% each, random order) | stated | Experiment 1, Methods, Task: "The stimuli were presented randomly such that 50% of trials were congruent." |

| Measurement | Basis | Evidence |
|---|---|---|
| Reaction time on correct and error trials, and on congruent and incongruent correct trials | stated | Experiment 1, Results, Behavioral Measures: "Table 1 also presents the RTs for both congruent and incongruent correct trials." |
| Number of errors and accuracy (percent correct) | stated | Experiment 1, Results, Behavioral Measures: "Because the number of rejected trials could vary between conditions, the number of errors and percentage correct are not redundant behavioral measures, and both are reported." |
| ERN and CRN: mean voltage 0-100 ms after the response at Fz, Cz and Pz, baseline 100 ms before the response | stated | Experiment 1, Methods, Psychophysiological Recording, Data Reduction, and Analysis: "Both the ERN and CRN were then defined as the average voltage in the window from 0 to 100 ms post-response." |
| Difference wave of 100-point minus 5-point errors | stated | Figure 2 caption: "Figure 2. Difference waveforms at Fz, Cz, and Pz for 100-point minus 5-point errors (top) and evaluation-control errors (bottom)." |
| Stimulus-locked P300: most positive peak 300-600 ms after arrowhead onset, on correct congruent and incongruent trials | stated | Experiment 1, Methods, Psychophysiological Recording, Data Reduction, and Analysis: "The P300 was defined in the averaged ERP of each participant as the most positive peak in a 300–600-ms window following stimulus onset, relative to the first data point as a baseline." |
| Principal components analysis of the response-locked ERP (footnote 1, not reported in detail) | stated | Experiment 1, footnote 1: "we performed a principal components analysis (PCA) to further examine this issue." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Abstract: "To examine whether the ERN is sensitive to the value of errors, the motivational significance of errors was manipulated in two experiments."<br>The ERN is the measure the study is about, and the paper treats it as the signal of error detection and its sensitivity to the value of errors. |
| [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring) | authors | Introduction: "the ERN and CRN are potentially similar medial frontal negativities that are related to evaluative functions during response monitoring."<br>The paper frames the ERN and CRN as response monitoring of one's own performance. |
| [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation) | coder | Experiment 1, Methods, Task: "cue indicating the point value of the upcoming trial."<br>The point cue before each trial predicts what can be won; the paper does not analyse the response to the cue. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 22. Twenty-two undergraduate students (21 women) in an upper level psychology class, for extra credit and 5 dollars; 2 were excluded for near perfect performance, leaving 20. Ages not given.

**Recorded:** EEG (Fz, Cz, Pz, mastoids; tin electrodes, referenced to Cz, re-referenced to averaged mastoids, 200 Hz), EOG (vertical, above and below the right eye)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet deception | `stakes` | The participant is misled about what rides on performance: an outcome or consequence said to follow from how they do that does not follow (a bonus that is not paid, an evaluation that is not carried out, as in Experiment 2 of this paper). Differs from `result`, which is about what the participant is shown as the result. No candidate in the register. | Experiment 1, Methods, Participants: "Participants were told that they could earn bonus money based on their performance, but, in fact, performance was unrelated to subject remuneration." |

### Game model limits

The participant is told that points become money, and in fact everyone is paid the same. The motivators are answered as the task is presented, so they show a paid, performance-based reward; that it was not paid can only be said by a proposed value of the facet deception (stakes), which the vocabulary does not have.

### Notes

Not stated: how points were scored (what counted as fast enough), whether points or a score were ever shown, the share of 5- and 100-point trials, the response hand, the participants' ages, and the exact fixation mark (the extracted text shows '(1)'). The arrowhead strings in the extracted text are garbled ('ooooo' for the left-pointing displays). The text says the Experiment 1 difference wave subtracts correct from error averages, while the Figure 2 caption says 100-point minus 5-point errors; the measurement follows the caption. The 2 participants with near perfect performance were dropped because they made too few errors for an ERN average. Timing: stimulus duration 2000 ms (point cue); stimulus duration 200 ms (arrowheads); between stimuli 200-800 ms, from cue offset to arrowhead onset; between trials 1700-2300 ms, from arrowhead offset to the next cue; response deadline none.

## Arrowhead flanker task under evaluation and control conditions

The same arrowhead flanker task with no point cues, done twice, about 20 min each. In the evaluation condition a male research assistant sits half a metre away at a laptop said to receive the participant's speed and accuracy and to compare them with other students; in the control condition he is absent and the participant is only encouraged to be fast and accurate. No evaluation actually took place, and at the end every participant was told they had performed above average.

**In the study:** Experiment 2 (different participants)

### Relation to the catalog

**Base form of [Eriksen Flanker Task](../tasks/hedtsk_eriksen_flanker.md).** The arrow flanker of the base form, run once under a staged social evaluation (an observer said to judge and compare performance) and once without. No flanker variant has an evaluation condition.

The model differs from the base form on 7 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The task is the flanker task of Experiment 1: an instructed rule applied to the display. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a> | neighbouring items | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads"<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The four flanking arrowheads point the same way as the centre one on congruent trials and the other way on incongruent trials, so they call for the other response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | stated | Experiment 2, introduction: "In this experiment, participants again performed the arrowhead version of the flanker task; in this case, however, there were no cues indicating points that could be earned."<br>There were no cues before the arrowheads in this experiment. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The response depends only on the arrowhead on the screen. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>A left or right button press is asked for on every trial; no trial calls for holding back. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The participant says which way the centre arrowhead points. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>The same direction-to-button rule holds throughout; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "The cue remained on the screen for 2 s, and the imperative stimulus appeared between 200 and 800 ms following cue offset and remained on the screen for 200 ms."<br>Each trial is one display followed by a pause. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>Every trial calls for the main response. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a>, <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a>** | instructions only (differs) | stated | Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>Experiment 2, Method, Procedures: "Participants were also told that they would receive feedback about how they compared to others at the completion of the study."<br>Experiment 2, Method, Procedures: "During the control condition, the evaluator was not present in the room and the participant was simply encouraged to be both fast and accurate."<br>In the evaluation condition the participant performs for a social outcome: an evaluator compares their speed and accuracy with other students' and they are promised feedback on how they compared. In the control condition nothing rides on performance and the participant is only encouraged to be fast and accurate. Both values are listed because the task is run in both conditions. |
| Motivator: *Can the player gain, lose, or both?* | **<a href="../tasks/vocabulary.html#motivator-sign-both">both</a>** | none (differs) | inferred | Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>A comparison with other students can come out better or worse, so the social outcome can be favourable or unfavourable. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | **<a href="../tasks/vocabulary.html#motivator-earned-by-performance">performance</a>** | none (differs) | stated | Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>As presented, the evaluation is of the speed and accuracy of the participant's performance. |
| Motivator: *What is the outcome?* | **<a href="../tasks/vocabulary.html#motivator-what-social">social</a>** | none (differs) | stated | Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>Experiment 2, Method, Procedures: "In the evaluation condition, participants performed the flanker task seated approximately 0.5 m from a male research assistant."<br>Being judged by an observer and compared with peers is a social outcome. The register candidate cand_what__competition (a score against other players) is close but the participant does not compete with anyone present. |
| Motivator: *Is the outcome real?* | **<a href="../tasks/vocabulary.html#motivator-real-paid">paid</a>** | none (differs) | stated | Experiment 2, Method, Procedures: "However, no actual evaluation was performed; at the conclusion of the experiment, all participants were told that they performed above average."<br>The promised feedback was delivered at the end (every participant was told they performed above average); that it was not based on performance is recorded under deception. |
| Phases | none | none | inferred | Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first."<br>The two conditions are two runs of the same game with different stakes, not phases with different jobs. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "Arrowheads were presented in white font against a black background, and were positioned in the center of the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | symbols | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads"<br>Arrowheads; there are no point cues in this experiment. The fixation mark is left out. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-being-observed">being observed</a> | open (not compared) | stated | Experiment 2, Method, Procedures: "In the evaluation condition, participants performed the flanker task seated approximately 0.5 m from a male research assistant."<br>Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>In the evaluation condition an evaluator sits near the participant and is said to judge their performance. He does not take part in the task, so `social_interaction` is not listed. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a> (nearest value) | open (not compared) | stated | Experiment 2, Method, Procedures: "However, no actual evaluation was performed; at the conclusion of the experiment, all participants were told that they performed above average."<br>Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>The comparison with others given at the end is arranged (everyone is told they performed above average) and presented as the participant's own result, which is `result`. The main false belief, that an evaluator is receiving and judging the performance online, is about what rides on performance and has no value, so the fit is nearest. `partner` was considered: the research assistant is real and present, but he is not presented as a partner in the task. The gap is named in not_in_vocabulary. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead."<br>Experiment 1, Methods, Task: "Arrowheads were presented in white font against a black background, and were positioned in the center of the screen."<br>The responses are the left and right buttons of a mouse; the arrowheads are shown on a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | stated | Experiment 2, Method, Task: "cues in this experiment, the interval between offset of the imperative stimulus and the following imperative stimulus varied between 1700 and 2300 ms."<br>Experiment 2, Method, Procedures: "All procedures for this experiment were identical to those described in Experiment 1, except that participants received 12 blocks of 48 trials (576 trials) in each of the two experimental conditions (1152 total trials)."<br>Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first."<br>Experiment 1, Methods, Procedure: "Although there was no explicit RT deadline during the actual experiment, participants were instructed that they could earn points during the actual experiment if they were both fast and accurate."<br>The program sets the timing; the evaluation and control conditions are each run as their own set of 12 blocks; congruent and incongruent trials are mixed within blocks (from Experiment 1). |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | open (not compared) | stated | Experiment 2, Method, Procedures: "Participants were also told that they would receive feedback about how they compared to others at the completion of the study."<br>Experiment 2, Method, Procedures: "However, no actual evaluation was performed; at the conclusion of the experiment, all participants were told that they performed above average."<br>A summary of how the participant compared with others is given at the end of the study, the same for everyone. No trial feedback is described. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Experiment 2, Method, Participants: "Nineteen undergraduate students (12 men) were recruited through the University of Delaware Psychology Department subject pool to participate in the current study."<br>Undergraduate students; no ages are given. |

### Settings and material

**Material:** Rows of five white arrowheads on a black background, as in Experiment 1, without point cues.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % congruent trials | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "The stimuli were presented randomly such that 50% of trials were congruent."<br>From the task of Experiment 1. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5 | arrowheads per display | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "Throughout the task, participants were shown sets of five arrowheads" |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | mouse buttons | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 1, Methods, Task: "were instructed to press the left or right mouse button in accordance with the direction of the center arrowhead." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 576 in 12 blocks of 48 per condition (1152 in all) | trials | stated | Experiment 2, Method, Procedures: "All procedures for this experiment were identical to those described in Experiment 1, except that participants received 12 blocks of 48 trials (576 trials) in each of the two experimental conditions (1152 total trials)."<br>Practice is not mentioned for this experiment; if procedures were identical, two practice blocks of 48 came first. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 20 | min per condition | stated | Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | EEG sensors are attached and the participant is instructed and practises as in Experiment 1. | inferred | Experiment 2, Method, Procedures: "All procedures for this experiment were identical to those described in Experiment 1, except that participants received 12 blocks of 48 trials (576 trials) in each of the two experimental conditions (1152 total trials)."<br>Experiment 1, Methods, Procedure: "After a brief description of the experiment, EEG sensors were attached and the participants were given detailed task instructions."<br>Experiment 1, Methods, Procedure: "They were then given two blocks of 48 practice trials during which both speed and accuracy were emphasized."<br>The paper says all procedures were identical to Experiment 1 apart from the trial numbers and the conditions; practice is not mentioned for this experiment. |
| 2 | Evaluation condition: a male research assistant sits about 0.5 m away at a desk with a laptop connected to the participant's computer. The participant is told he receives their speed and accuracy throughout and compares them with other University of Delaware students, and that they will hear at the end how they compared. | stated | Experiment 2, Method, Procedures: "In the evaluation condition, participants performed the flanker task seated approximately 0.5 m from a male research assistant."<br>Experiment 2, Method, Procedures: "The evaluator was seated at a desk with a laptop computer that was connected to the participant’s computer."<br>Experiment 2, Method, Procedures: "Participants were told that the evaluator would receive information about the speed and accuracy of their performance throughout the task, and would compare their performance to that of other University of Delaware students who had completed the task before."<br>Experiment 2, Method, Procedures: "Participants were also told that they would receive feedback about how they compared to others at the completion of the study." |
| 3 | Control condition: the evaluator is out of the room and the participant is encouraged to be fast and accurate; when this condition comes second the participant is told that no formal evaluation will take place. | stated | Experiment 2, Method, Procedures: "During the control condition, the evaluator was not present in the room and the participant was simply encouraged to be both fast and accurate."<br>Experiment 2, Method, Procedures: "If the control condition was second, the participant was told explicitly that no formal performance evaluation would take place." |
| 4 | In each condition, 12 blocks of 48 trials: a fixation mark and five arrowheads for 200 ms, a left or right mouse click for the centre arrowhead, and 1700 to 2300 ms to the next arrowheads. | stated | Experiment 2, Method, Procedures: "All procedures for this experiment were identical to those described in Experiment 1, except that participants received 12 blocks of 48 trials (576 trials) in each of the two experimental conditions (1152 total trials)."<br>Experiment 2, Method, Task: "cues in this experiment, the interval between offset of the imperative stimulus and the following imperative stimulus varied between 1700 and 2300 ms."<br>Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment." |
| 5 | A 5-min break separates the two conditions, whose order is counterbalanced across participants. | stated | Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first." |
| 6 | At the end every participant is told they performed above average; no evaluation was done. | stated | Experiment 2, Method, Procedures: "However, no actual evaluation was performed; at the conclusion of the experiment, all participants were told that they performed above average." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Condition: evaluation (observer present, performance said to be judged and compared), control (no observer, no evaluation); within participants, in separate halves | stated | Experiment 2, introduction: "During the evaluation condition, the participants were told that their performance was being evaluated online by a research assistant, and that the research assistant would compare the participant’s performance to other students who had performed the task."<br>Experiment 2, Method, Procedures: "During the control condition, the evaluator was not present in the room and the participant was simply encouraged to be both fast and accurate." |
| Condition order: control first (9 participants), evaluation first (the others) | stated | Experiment 2, Method, Procedures: "Each condition lasted approximately 20 min and a 5-min break was taken between conditions; the order of conditions was counterbalanced between participants such that half the participants (9) performed the task in the control condition first."<br>A counterbalancing factor, not analysed in the paper. |
| Flanker congruency: congruent, incongruent | inferred | Experiment 2, Method, Task: "The arrowhead version of a flanker task described in Experiment 1 was also utilized for this experiment."<br>Experiment 2, Method, Procedures: "Table 2 also presents the RTs for both congruent and incongruent correct trials."<br>Congruency is not restated for this experiment but the task is that of Experiment 1 and the results compare congruent and incongruent trials. |

| Measurement | Basis | Evidence |
|---|---|---|
| Reaction time on correct and error trials, and on congruent and incongruent correct trials | stated | Experiment 2, Results, Behavioral Measures: "Table 2 also presents the RTs for both congruent and incongruent correct trials." |
| Number of errors and error rate | stated | Experiment 2, Results, Behavioral Measures: "Subjects did not differ in terms of either the total number of errors, F(1,17) 5 2.94, p&gt;.10, or average error rate between conditions" |
| ERN and CRN: mean voltage 0-100 ms after the response at Fz, Cz and Pz | stated | Experiment 2, Method, Psychophysiological Recording, Data Reduction, and Analysis: "All psychophysiological recording, data reduction, and data analysis procedures for this study were identical to those utilized in Experiment 1."<br>Experiment 1, Methods, Psychophysiological Recording, Data Reduction, and Analysis: "Both the ERN and CRN were then defined as the average voltage in the window from 0 to 100 ms post-response." |
| Difference wave of evaluation minus control errors | stated | Experiment 2, Results, Response-Locked ERPs: "Difference waves were computed by subtracting ERP averages obtained on error trials in the control condition from ERP averages obtained on error trials in the evaluation condition" |
| Stimulus-locked P300 on correct congruent and incongruent trials | stated | Experiment 2, Method, Psychophysiological Recording, Data Reduction, and Analysis: "All psychophysiological recording, data reduction, and data analysis procedures for this study were identical to those utilized in Experiment 1."<br>Experiment 1, Methods, Psychophysiological Recording, Data Reduction, and Analysis: "The P300 was defined in the averaged ERP of each participant as the most positive peak in a 300–600-ms window following stimulus onset, relative to the first data point as a baseline." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Abstract: "In Experiment 2, subjects performed a flanker task both while their performance was being evaluated and during a control condition."<br>The ERN under evaluation is the measure of interest. |
| [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring) | authors | Introduction: "the ERN and CRN are potentially similar medial frontal negativities that are related to evaluative functions during response monitoring."<br>The paper frames the ERN and CRN as response monitoring. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 19. Nineteen undergraduate students (12 men) from the University of Delaware Psychology Department subject pool, for course credit; 1 lost to a technical malfunction, leaving 18. Not the participants of Experiment 1. Ages not given.

**Recorded:** EEG (Fz, Cz, Pz, mastoids; as in Experiment 1), EOG (vertical; as in Experiment 1)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet deception | `stakes` | The participant is misled about what rides on performance: here, that an observer receives and judges their speed and accuracy and compares it with other students, when no evaluation is done. The class also takes in a performance bonus that is not paid (Experiment 1 of this paper). No candidate in the register. | Experiment 2, Method, Procedures: "However, no actual evaluation was performed; at the conclusion of the experiment, all participants were told that they performed above average." |

### Game model limits

One entry covers both the evaluation and the control condition, so the incentive lists two values and the model does not say which condition each belongs to. That no evaluation was in fact carried out can only be said by a proposed value of the facet deception (stakes), which the vocabulary does not have.

### Notes

Not stated for this experiment: practice trials, instructions beyond those for the two conditions, the stimulus timing (taken from Experiment 1), the participants' ages, whether participants believed the evaluation, and how the evaluator behaved during the task. The behavioral results of Experiment 2 speak of 'Trial Value' and F(1,19) for the congruency analysis, apparently carried over from Experiment 1. Timing: stimulus duration 200 ms (arrowheads); between trials 1700-2300 ms, from arrowhead offset to the next arrowhead onset; response deadline none.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Arrowhead flanker task with 5- or 100-point cues: 1 answers are still `assumed`
- Arrowhead flanker task with 5- or 100-point cues: 1 answers have no value that fits
- Arrowhead flanker task with 5- or 100-point cues: 9 differences from the base form of hedtsk_eriksen_flanker
- Arrowhead flanker task with 5- or 100-point cues:   rule cue: 'incentive_cue', catalog 'none'
- Arrowhead flanker task with 5- or 100-point cues:   motivator incentive: ['outcome'], catalog ['instructions_only']
- Arrowhead flanker task with 5- or 100-point cues:   motivator sign: ['gain'], catalog []
- Arrowhead flanker task with 5- or 100-point cues:   motivator earned_by: ['performance'], catalog []
- Arrowhead flanker task with 5- or 100-point cues:   motivator what: ['money'], catalog []
- Arrowhead flanker task with 5- or 100-point cues:   motivator real: ['paid'], catalog []
- Arrowhead flanker task with 5- or 100-point cues:   facet stimulus_type: ['symbols', 'value_amounts'], catalog ['symbols']
- Arrowhead flanker task with 5- or 100-point cues:   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Arrowhead flanker task with 5- or 100-point cues:   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
- Arrowhead flanker task under evaluation and control conditions: 1 answers use the nearest value
- Arrowhead flanker task under evaluation and control conditions: 7 differences from the base form of hedtsk_eriksen_flanker
- Arrowhead flanker task under evaluation and control conditions:   motivator incentive: ['instructions_only', 'outcome'], catalog ['instructions_only']
- Arrowhead flanker task under evaluation and control conditions:   motivator sign: ['both'], catalog []
- Arrowhead flanker task under evaluation and control conditions:   motivator earned_by: ['performance'], catalog []
- Arrowhead flanker task under evaluation and control conditions:   motivator what: ['social'], catalog []
- Arrowhead flanker task under evaluation and control conditions:   motivator real: ['paid'], catalog []
- Arrowhead flanker task under evaluation and control conditions:   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'keys_or_buttons']
- Arrowhead flanker task under evaluation and control conditions:   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
