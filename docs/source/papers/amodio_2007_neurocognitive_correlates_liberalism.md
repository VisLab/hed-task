# Amodio et al. (2007)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Amodio, D. M., Jost, J. T., Master, S. L., &amp; Yee, C. M. (2007). Neurocognitive correlates of liberalism and conservatism. Nature Neuroscience, 10(10), 1246-1247.

**Paper:** DOI [10.1038/nn1979](https://doi.org/10.1038/nn1979); [full text read](https://doi.org/10.1038/nn1979)

**Model file:** `data/paper_models/amodio_2007_neurocognitive_correlates_liberalism.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published brief communication (2 pages); full text extracted from the PDF of the advance online publication, which carries no volume or page numbers.
- **supplement** (supplement; full text, 2026-12-08): Supplementary materials (6 pages): Supplementary Figure 1 and the Supplementary Methods (procedure, political attitudes questionnaire, EEG recording, the Go/No-Go task, ERP processing, source localization); full text extracted from the PDF.

## Session structure

**laboratory session.** One laboratory visit. On arrival the participant gives consent and fills in, in private, a set of personality and attitude questionnaires that holds the political orientation item, and seals them in an envelope. After being fitted with the EEG cap, the participant sits in a dimly lit, sound-proofed room about one meter from a monitor; baseline recordings are taken, then the Go/No-Go task (500 trials, about 15 minutes, with a two-minute break halfway). The participant is then debriefed and paid or given credit.

**Order of the parts:** fixed. Supplementary Methods, Procedure: "Upon arrival to the laboratory, participants provided their informed consent and were prepared for physiological recording." (source: supplement) Supplementary Methods, Procedure: "The experimenter explained that, following baseline recordings, the participant would complete a simple computer task." (source: supplement) Supplementary Methods, Political attitudes questionnaire: "A measure of political attitudes was embedded in a larger set of personality and attitudes surveys completed at the every beginning of the experimental session." (source: supplement) Supplementary Methods, Go/No-Go task: "Participants received a two-minute break halfway through the task, which took approximately 15 minutes to complete. Following completion of the task, participants were debriefed, thanked, paid or awarded credit, and dismissed." (source: supplement) The supplement places the questionnaires at the very beginning, then the baseline recordings, then the task, then the debriefing, so the order is fixed. What the baseline recordings were (eyes open or closed, how long) is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | set of personality and attitude questionnaires, completed in private, holding the single political orientation item (-5 extremely liberal to +5 extremely conservative); a report of voting in the 2004 presidential election is analyzed for some participants | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At the very beginning of the session, before the EEG preparation as described; the other questionnaires are not named. |
| 2 | baseline EEG recordings | not modeled here | Content and length not stated, so no catalog task is named. |
| 3 | Go/No-Go task with letters M and W | modeled below: **Go/No-Go task** | 500 trials, about 15 minutes, two-minute break halfway. |

## Go/No-Go task

A fixation point appears, then the letter M or W flashes in the middle of the screen. The participant presses a key on a keyboard on the lap within half a second when the go letter appears (80% of trials) and does nothing when the other letter appears (20%); 'Too slow!' follows a late response and 'Incorrect' an error.

**In the study:** The only experiment and the only task of the letter. Its measures are correlated with each participant's self-reported political orientation.

### Relation to the catalog

**Base form of [Go/No-Go Task](../tasks/hedtsk_go_no_go.md).** The standard 80:20 letter Go/No-Go (after Nieuwenhuis et al., 2003) with a 500-ms deadline and messages after slow or wrong responses; the deadline and the stimulus type are manipulations the catalog lists, and the feedback and speed emphasis do not change the job. What is not textbook is outside the task: performance is correlated with a political orientation rating.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | stated | Supplementary Methods, Go/No-Go task: "Half of the participants were instructed to make a “Go” response when they saw “M” but to make no response when they saw “W”" (source: supplement)<br>Each letter is answered by the instructed rule (go letter: press; no-go letter: no press), and the answer depends only on the letter in view. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Supplementary Methods, Go/No-Go task: "On each trial of the Go/No–Go task, either the letter “M” or “W” was presented in the center of a computer monitor screen" (source: supplement)<br>A single letter is shown with no flankers, prime or mask. The pull to press on no-go trials comes from the frequent go trials, which response_demand and target_probability record, not from a competing stimulus. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Supplementary Methods, Go/No-Go task: "Each trial began with a fixation point, presented for 500 ms. The target then appeared for 100 ms, followed by a blank screen." (source: supplement)<br>Only a fixation point precedes the letter; it says nothing about the coming trial beyond that it starts each trial at a fixed time. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | The response depends on the letter in view; nothing is compared with an earlier item. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Supplementary Methods, Go/No-Go task: "Half of the participants were instructed to make a “Go” response when they saw “M” but to make no response when they saw “W”" (source: supplement) |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | inferred | The participant sorts each letter into go or no-go. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Supplementary Methods, Go/No-Go task: "Half of the participants were instructed to make a “Go” response when they saw “M” but to make no response when they saw “W”" (source: supplement) |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Supplementary Methods, Go/No-Go task: "the remaining participants completed a version in which “W” was the Go stimulus and “M” was the No–Go stimulus; assignment to either version of the task was random." (source: supplement)<br>Each participant has one assignment of go and no-go letters for the whole task; the swap is between participants, not within the task. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Supplementary Methods, Go/No-Go task: "Each trial began with a fixation point, presented for 500 ms." (source: supplement) |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials, of which 80% consisted of the Go stimulus and 20% consisted of the No–Go stimulus." (source: supplement)<br>The press is called for on most trials; the rule definition puts Go/No-Go under frequent with withhold_on_some. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructed-emphasis">instructed emphasis</a>** | instructions only (differs) | inferred | Supplementary Methods, Go/No-Go task: "Participants were instructed to respond within 500 ms of target onset. A “Too slow!” warning message appeared after responses that exceeded this deadline" (source: supplement)<br>Main text, paragraph 2: "participants must quickly respond to a frequently presented Go stimulus, such that the ‘Go’ response becomes habitual."<br>The instruction sets a 500-ms deadline from target onset and a warning follows a late response, which puts speed first so that the go response becomes habitual. The warning and the error message tell the participant how the trial went and are feedback, not an outcome. Payment or course credit is for taking part and is not a motivator. |
| Phases | none | none | inferred | The two halves of the task, separated by a break, are the same task; no practice or other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Supplementary Methods, Go/No-Go task: "either the letter “M” or “W” was presented in the center of a computer monitor screen" (source: supplement)<br>The letters and the feedback messages are shown on the monitor; no sound is described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | letters (differs) | stated | Supplementary Methods, Go/No-Go task: "either the letter “M” or “W” was presented" (source: supplement)<br>Supplementary Methods, Go/No-Go task: "A “Too slow!” warning message appeared after responses that exceeded this deadline, and “Incorrect” feedback was given after erroneous responses." (source: supplement)<br>The go and no-go items are single letters. The feedback is given as written messages, which text covers (as in other models with written feedback); the paper does not say outright that the messages were shown on the screen, but there is no other display. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Supplementary Methods, Go/No-Go task: "Responses were registered on a computer keyboard placed in the participants’ laps." (source: supplement)<br>Supplementary Methods, Procedure: "approximately one meter from a computer monitor." (source: supplement)<br>Which key was pressed is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials, deadline trials (differs) | inferred | Supplementary Methods, Go/No-Go task: "Each trial began with a fixation point, presented for 500 ms. The target then appeared for 100 ms, followed by a blank screen. Participants were instructed to respond within 500 ms of target onset." (source: supplement)<br>Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials, of which 80% consisted of the Go stimulus and 20% consisted of the No–Go stimulus." (source: supplement)<br>Supplementary Methods, Go/No-Go task: "Participants were instructed to respond within 500 ms of target onset." (source: supplement)<br>No-go trials cannot wait for a response, so the program sets the pace. Go and no-go letters are mixed within the task; the order (random or fixed) is not stated. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Supplementary Methods, Go/No-Go task: "A “Too slow!” warning message appeared after responses that exceeded this deadline, and “Incorrect” feedback was given after erroneous responses." (source: supplement)<br>A message follows each late or wrong response, so each trial's outcome is shown: a message means it went wrong and no message means it went right. That only failures get a message is said in the notes. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Main text, paragraph 3: "we recorded electroencephalographs from 43 right-handed subjects (63% female)"<br>Supplementary Methods, Go/No-Go task: "participants were debriefed, thanked, paid or awarded credit, and dismissed." (source: supplement)<br>No ages are given. Course credit as an alternative to payment points to university students, and 21 of them reported voting in the 2004 presidential election, so most were at least 18 then; young_adults is the nearest reading but the age range is not stated. |

### Settings and material

**Material:** Two capital letters, M and W, one of them the go letter and the other the no-go letter, shown singly in the center of a monitor, with the written messages 'Too slow!' and 'Incorrect' as feedback.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 80 go, 20 no-go | % of trials | stated | Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials, of which 80% consisted of the Go stimulus and 20% consisted of the No–Go stimulus." (source: supplement) |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 500, in two halves with a two-minute break between | trials | stated | Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials" (source: supplement)<br>Supplementary Methods, Go/No-Go task: "Participants received a two-minute break halfway through the task" (source: supplement) |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 1 (a single go response) | responses | inferred | Supplementary Methods, Go/No-Go task: "to make a “Go” response when they saw “M” but to make no response when they saw “W”" (source: supplement)<br>There is one response, made or withheld. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 2 (the letters M and W) | letters | stated | Supplementary Methods, Go/No-Go task: "either the letter “M” or “W” was presented" (source: supplement) |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 15 for the whole task, break included | minutes | stated | Supplementary Methods, Go/No-Go task: "the task, which took approximately 15 minutes to complete." (source: supplement)<br>Whether the 15 minutes include the break is not said; the value takes the sentence as written. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told which letter is the go letter (M or W, assigned at random) and to press a key on the keyboard on the lap within 500 ms when it appears, and not to press when the other letter appears. | stated | Supplementary Methods, Go/No-Go task: "Half of the participants were instructed to make a “Go” response when they saw “M” but to make no response when they saw “W”; the remaining participants completed a version in which “W” was the Go stimulus and “M” was the No–Go stimulus; assignment to either version of the task was random." (source: supplement)<br>Supplementary Methods, Go/No-Go task: "Responses were registered on a computer keyboard placed in the participants’ laps." (source: supplement) |
| 2 | Each trial opens with a fixation point for 500 ms. | stated | Supplementary Methods, Go/No-Go task: "Each trial began with a fixation point, presented for 500 ms." (source: supplement) |
| 3 | The letter M or W appears in the center of the screen for 100 ms, then the screen goes blank; on 80% of trials it is the go letter, on 20% the no-go letter. | stated | Supplementary Methods, Go/No-Go task: "The target then appeared for 100 ms, followed by a blank screen." (source: supplement)<br>Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials, of which 80% consisted of the Go stimulus and 20% consisted of the No–Go stimulus." (source: supplement) |
| 4 | The participant presses the key for the go letter and withholds the press for the no-go letter. | stated | Supplementary Methods, Go/No-Go task: "to make a “Go” response when they saw “M” but to make no response when they saw “W”" (source: supplement) |
| 5 | 'Too slow!' appears after a response later than 500 ms, and 'Incorrect' after an error (in practice a press on a no-go trial, or presumably a missed go letter). | stated | Supplementary Methods, Go/No-Go task: "A “Too slow!” warning message appeared after responses that exceeded this deadline, and “Incorrect” feedback was given after erroneous responses." (source: supplement)<br>That a press on a no-go trial counts as an erroneous response follows from the rule; whether an omission on a go trial also drew 'Incorrect' is not stated. |
| 6 | After 250 trials the participant has a two-minute break, then completes the remaining 250 trials. | inferred | Supplementary Methods, Go/No-Go task: "Participants received a two-minute break halfway through the task" (source: supplement)<br>Halfway through 500 trials is after 250. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Trial type (within subjects): go letter (80%), no-go letter (20%) | stated | Supplementary Methods, Go/No-Go task: "The task consisted of 500 trials, of which 80% consisted of the Go stimulus and 20% consisted of the No–Go stimulus." (source: supplement) |
| Go letter (between subjects, random assignment, a counterbalancing factor): M go and W no-go, or W go and M no-go | stated | Supplementary Methods, Go/No-Go task: "the remaining participants completed a version in which “W” was the Go stimulus and “M” was the No–Go stimulus; assignment to either version of the task was random." (source: supplement) |
| Political orientation (measured, not manipulated; a continuous individual difference): self-rating from -5 extremely liberal to +5 extremely conservative, correlated with the task measures | stated | Main text, paragraph 3: "Subjects reported their political attitudes confidentially on a –5 (extremely liberal) to +5 (extremely conservative) scale."<br>Main text, page 2, paragraph 1: "Relationships between political orientation and these neurocognitive indices were examined using correlation analyses (two-tailed)."<br>The comparison of interest is between participants along this scale; Fig. 1b splits them into liberal and conservative for display only. |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy (error rate) on no-go trials (commission errors) and on go trials | stated | Supplementary Methods, Go/No-Go task: "participants made a significantly higher percentage of errors on No–Go trials (M = 39%, SD = .16) than on Go trials" (source: supplement)<br>Main text, page 2, paragraph 3: "stronger liberalism was correlated with greater accuracy on No-Go trials (r(41) ¼ 0.30, P o 0.05)." |
| Error-related negativity (ERN): peak negative deflection from -50 to 150 ms around the response at FCz, on incorrect responses to no-go letters (1-15 Hz, baseline -400 to -50 ms) | stated | Supplementary Methods, ERP processing, ERN: "The ERN was scored as the peak negative deflection occurring between –50 and 150 ms, relative to response onset, at the frontocentral scalp site (Fcz), as in previous research." (source: supplement)<br>Supplementary Methods, ERP processing, ERN: "The ERN component refers to the average amplitude associated with incorrect “Go” responses on “No–Go” trials." (source: supplement) |
| No-Go N2: peak negative deflection from 200 to 400 ms after the letter at Cz, on correctly withheld no-go trials | stated | Supplementary Methods, ERP processing, N2: "The N2 was scored as the peak negative deflection occurring between 200 and 400 ms, relative to target onset, at the vertex site (Cz), where it is typically maximal." (source: supplement)<br>Supplementary Methods, ERP processing, N2: "The No–Go N2 component refers to the average N2 amplitude associated with correct “No–Go” responses." (source: supplement) |
| ERPs on correct go trials scored in the same windows as the ERN and the No-Go N2, as a comparison | stated | Main text, page 2, paragraph 2: "ERPs associated with correct Go responses, scored to correspond to the ERN and No-Go N2, were not related to political orientation" |
| Source of the ERN and the No-Go N2: single equivalent current dipole fitted at the peak of the grand-average difference wave (no-go minus correct go) | stated | Supplementary Methods, Source localization: "A single equivalent current dipole model was estimated from the peak of the ERP wave, for both the ERN" (source: supplement)<br>Supplementary Methods, Source localization: "Difference waveforms were then averaged across subjects for localization analyses." (source: supplement) |
| Self-rated political orientation (one item, -5 to +5) from the questionnaire before the task, and reported vote in the 2004 presidential election | stated | Supplementary Methods, Political attitudes questionnaire: "The critical political orientation item asked participants to indicate their political orientation on a scale ranging from Extremely Liberal (–5) to Extremely Conservative (+5), with neutral corresponding to 0." (source: supplement)<br>Main text, paragraph 3: "Among participants in the present study who reported voting in the 2004 presidential election, a more liberal (versus conservative) ideological orientation strongly predicted voting for John Kerry versus George Bush"<br>Measured outside the task, in the questionnaire part of the session. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | authors | Main text, paragraph 2: "Behavioral research suggests that psychological differences between conservatives and liberals map onto the widely-studied self-regulatory"<br>Main text, paragraph 2: "Conflict monitoring is a general mechanism for detecting when one’s habitual response tendency is mismatched with responses required by the current situation"<br>The ERN and the No-Go N2 are taken as indices of conflict monitoring in the anterior cingulate. |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | authors | Main text, paragraph 2: "Hence, a No-Go stimulus conflicts with the prepotent Go response tendency." |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Main text, page 2, paragraph 2: "liberalism (versus conservatism) was associated with significantly greater conflict-related neural activity when response inhibition was required" |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 43. 43 right-handed subjects (63% female); ages not given. Paid or awarded course credit. 21 reported voting in the 2004 presidential election (from the degrees of freedom of the voting correlation).

**Recorded:** EEG (29 scalp sites, 10-10 system, left-earlobe reference, re-referenced offline to averaged earlobes; 500 Hz; 0.1-100 Hz), Vertical and horizontal EOG

### Notes

Not stated in the paper or the supplement: participants' ages, which key was pressed and with which hand, whether there was practice, the length of the blank screen after the letter (so the time between letters), the order of go and no-go trials (random or constrained), whether a missed go letter drew the 'Incorrect' message, how long the feedback messages stayed on the screen, what the baseline recordings were, which other questionnaires were in the set, and the amount of payment. Feedback is given only after failures (a late response or an error); a correct trial is followed by no message. The participant is not told that political orientation is of interest, and the experimenters were blind to it; the questionnaires were sealed in envelopes until the end of the study. 21 is inferred from r(21) for the voting correlation. The main-text note that the ERN 'peaks at approximately 50 ms following an incorrect behavioral response' and the supplement's scoring window (-50 to 150 ms) agree. The extracted main text renders the equals and less-than signs of the statistics as other characters (for example 'r(41) ¼ 0.59, P o 0.001'); quotations keep them as extracted. The supplement's reference 3 gives the Nieuwenhuis et al. citation differently from the main text's reference 7 (volume 16, page 805 against volume 3, pages 17-26); this does not affect the model. Timing: stimulus duration 100 ms; response deadline 500 ms from target onset; between trials 500 ms fixation point opening each trial, plus the blank screen after the letter, whose length is not stated.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Go/No-Go task: 3 differences from the base form of hedtsk_go_no_go
- Go/No-Go task:   motivator incentive: ['instructed_emphasis'], catalog ['instructions_only']
- Go/No-Go task:   facet stimulus_type: ['letters', 'text'], catalog ['letters']
- Go/No-Go task:   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
