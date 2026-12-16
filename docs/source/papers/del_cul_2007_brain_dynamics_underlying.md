# Del Cul et al. (2007)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Del Cul, A., Baillet, S., &amp; Dehaene, S. (2007). Brain dynamics underlying the nonlinear threshold for access to consciousness. PLoS Biology, 5(10), e260.

**Paper:** DOI [10.1371/journal.pbio.0050260](https://doi.org/10.1371/journal.pbio.0050260); [full text read](https://doi.org/10.1371/journal.pbio.0050260)

**Model file:** `data/paper_models/del_cul_2007_brain_dynamics_underlying.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF. The supporting figures S1-S3 are described only by their captions in the paper; they show results, not methods.

## Session structure

**EEG session.** One session with high-density EEG: an explanation of the task with a demonstration of the display sequence, a short training, then 592 trials of the masked-digit task, each trial ending with the comparison with 5 and the visibility rating.

**Order of the parts:** fixed. Materials and Methods, Design and procedure: "The experiment began with an explanation of the task and a visualization of the displays sequence. After a short training, the subject performed 592 randomly presented trials belonging to six different SOA conditions" The paper names the parts in this order; the trial types within the main task are randomly intermixed, but the parts of the session come in a fixed order. Breaks and blocks are not described.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | explanation of the task and a visualization of the display sequence | not modeled here | Not a game; instructions with a demonstration. |
| 2 | short training | not modeled here | Practice on the same task; its length and content are not stated. |
| 3 | masked digit task with numerical comparison and visibility rating | modeled below: **Masked digit: comparison with 5, then subjective visibility rating** | 592 trials: 64 at each of SOA 16, 33, 83 and 100 ms, 128 at each of SOA 50 and 66 ms, and 80 mask-only trials, in random order. |

## Masked digit: comparison with 5, then subjective visibility rating

A digit (1, 4, 6 or 9) flashes for 16 ms at one of four places around a fixation cross and is followed, after a delay of 16 to 100 ms, by a mask of four letters (M, M, E, E) around its place; on some trials only the mask appears. After a short wait the participant presses a key to say whether the digit was smaller or larger than 5, then moves a cursor along a bar from 'not seen' to 'maximal visibility' to say how well the digit was seen.

**In the study:** The only experiment of the paper: one task, run with EEG. On every trial two responses follow the same masked digit, an objective one (comparison with 5) and a subjective one (visibility rating); the rating is modeled as an inserted report_on_self game.

### Relation to the catalog

**New variant of [Sensory Masking Task](../tasks/hedtsk_sensory_masking.md).** A backward masking task (an alias of the catalog Sensory Masking Task, whose references include this paper) with the target-mask SOA varied in six small steps, but the objective response is a classification of the masked digit against 5 rather than detection, every trial adds a visibility rating, and mask-only trials are mixed in. No variant has the comparison or the rating; Pattern Masking at Threshold has a mask over the target's own place, which this mask does not cover.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Fig. 2 caption: "Following each such stimulus, subjects performed two consecutive tasks: (1) forced-choice comparison of the target numeral with the numeral 5 and (2) evaluation of subjective target visibility using a continuous scale labelled ‘‘not seen’’ at left and ‘‘maximal visibility’’ at right."<br>The objective task applies an instructed rule (smaller or larger than 5) to the stimulus just shown, and its answer can be scored, so it is Respond under a rule. The visibility rating has no correct answer and is a report on the participant's own perception; it is the second game of the trial, under combined_with. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-noise-or-mask">noise or mask</a> | noise or mask | stated | Materials and Methods, Design and procedure: "After a variable delay (SOA) between the onset of the prime and the onset of the target, a mask appeared at the target location (mask duration 250 ms). The mask was composed of four letters (two horizontally aligned M’s and two vertically aligned E’s) surrounding the target stimulus without superimposing or touching it."<br>A backward mask of four letters around the target's place degrades it. The letters surround the target without covering it, so the masking is by spatially adjacent contours, the metacontrast-like form of the catalog's base form rather than a pattern laid over the target. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and Methods, Design and procedure: "The trial began when four peripheral moving dots converged to a central cross that the subject had to fixate constantly. Then, the target stimulus was presented for 16 ms at a random position among the four dots"<br>The converging dots open the trial and bring the eyes to the fixation cross; they say nothing about where the digit will appear (its position is random among four) and no fixed foreperiod is given, so they are treated as the opening fixation display of the trial, not as a cue. They are described in the procedure. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Materials and Methods, Design and procedure: "the subject performed a forced-choice task of comparing the target numeral to the numeral 5, thus providing an objective measure of stimulus perception."<br>The digit is judged against the fixed number 5, which is part of the instructed rule; nothing from an earlier trial has to be held in mind. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Fig. 2 caption: "Following each such stimulus, subjects performed two consecutive tasks"<br>Both responses follow every stimulus. The paper does not say what the participant did for the comparison on mask-only trials, where there was no digit; visibility ratings were collected on those trials, and the comparison was presumably answered by guessing. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | inferred | Materials and Methods, Design and procedure: "The stimuli (the numerals 1, 4, 6, or 9) were presented on a black background at the center of the computer screen using E-Prime software."<br>Results, Behavioral Results: "Similarly, in the objective task, performance in comparing the target with the numeral 5 increased with SOA"<br>None of the four digits is 5, so comparing the digit with 5 means saying whether it is smaller or larger: the digit is put into one of two categories. compare is for a match with a reference or an earlier item, which this is not; the catalog's Numerical Flanker variant codes the same larger-or-smaller-than-5 judgment as classify. The paper does not spell out the two response categories. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and Methods, Design and procedure: "The experiment began with an explanation of the task and a visualization of the displays sequence." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Fig. 2 caption: "Following each such stimulus, subjects performed two consecutive tasks: (1) forced-choice comparison of the target numeral with the numeral 5 and (2) evaluation of subjective target visibility"<br>The same two questions, in the same order, follow every stimulus; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Fig. 2 caption: "On each trial, a target numeral (16 ms) was presented at one of four possible location, and followed by a letter mask (250 ms)."<br>One target and one mask per trial, then the responses. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Materials and Methods, Design and procedure: "the subject performed 592 randomly presented trials belonging to six different SOA conditions (64 trials for 16, 33, 83, and 100 ms; 128 for intermediate SOAs 50 and 66 ms, where pilot work led us to anticipate mixed seen and not-seen responses), and one ‘‘mask only’’ condition with no target (80 trials)."<br>The comparison is asked after every stimulus, and a digit is present on 512 of the 592 trials (about 86%), so the target is not rare. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or speed or accuracy emphasis for the comparison is mentioned. The rating was to be made without time pressure, which is not an emphasis on one of speed or accuracy. |
| Phases | none | none | inferred | The short training before the task is practice, placed in the session, not a phase of the game. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Materials and Methods, Design and procedure: "The stimuli (the numerals 1, 4, 6, or 9) were presented on a black background at the center of the computer screen using E-Prime software." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a>** | shapes (differs) | stated | Materials and Methods, Design and procedure: "The stimuli (the numerals 1, 4, 6, or 9)"<br>Materials and Methods, Design and procedure: "The mask was composed of four letters (two horizontally aligned M’s and two vertically aligned E’s)"<br>The targets are digits and the mask is made of letters. The converging dots that open the trial and the visibility scale (a bar with a cursor and two labels) are left out: the dots are the opening fixation display, and the scale belongs to the inserted rating. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Design and procedure: "presented on a black background at the center of the computer screen"<br>Materials and Methods, Design and procedure: "Subjects moved a cursor on the scale by pressing two designated keys on the answer box, and then validated their choice by pressing a third key."<br>The keys of the answer box are stated for the rating; the keys used for the comparison are not named, and are taken to be on the same box. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | inferred | Materials and Methods, Design and procedure: "Six conditions of SOAs were randomly intermixed across trials (16, 33, 50, 66, 83, and 100 ms)."<br>Materials and Methods, Design and procedure: "which participants were instructed to use in order to rate the visibility of the prime as finely and coherently as possible, without time pressure."<br>Materials and Methods, Design and procedure: "Then, the target stimulus was presented for 16 ms at a random position among the four dots"<br>Materials and Methods, Design and procedure: "a mask appeared at the target location (mask duration 250 ms)."<br>The SOA conditions and the mask-only condition are mixed at random within the run (stated). The rating is made without time pressure and ends with a validating key press, so the trial waits for the participant (inferred); no deadline is given for the comparison either. The catalog's base form has fixed_time_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Materials and Methods, Participants: "Twelve right-handed native French speakers took part in the experiment (7 women and 5 men; mean age: 23 y, ranging from 21 to 29 y)." |

### Settings and material

**Material:** Single digits (1, 4, 6, 9) flashed for 16 ms at one of four parafoveal places, each followed by a mask of four letters (two M's and two E's) placed around the digit's place, on a black background on a 60-Hz screen; a horizontal visibility scale with a cursor for the rating.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 1.4 above or below and 1.4 right or left of fixation | degrees of visual angle | stated | Materials and Methods, Design and procedure: "forming a virtual square around the fixation cross (1.4 degrees above or below and 1.4 degrees right or left of the fixation cross)." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 512 of 592 trials with a digit (about 86%); 80 mask-only trials | trials | inferred | Materials and Methods, Design and procedure: "(64 trials for 16, 33, 83, and 100 ms; 128 for intermediate SOAs 50 and 66 ms, where pilot work led us to anticipate mixed seen and not-seen responses), and one ‘‘mask only’’ condition with no target (80 trials)."<br>The share is computed from the trial counts: 4 x 64 + 2 x 128 = 512 target trials. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 592: 64 at each of SOA 16, 33, 83 and 100 ms, 128 at each of SOA 50 and 66 ms, 80 mask-only | trials | stated | Materials and Methods, Design and procedure: "the subject performed 592 randomly presented trials belonging to six different SOA conditions (64 trials for 16, 33, 83, and 100 ms; 128 for intermediate SOAs 50 and 66 ms, where pilot work led us to anticipate mixed seen and not-seen responses), and one ‘‘mask only’’ condition with no target (80 trials)." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 4 (the digits 1, 4, 6 and 9) | digits | stated | Materials and Methods, Design and procedure: "The stimuli (the numerals 1, 4, 6, or 9)" |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 (comparison with 5); 21 cursor positions on the visibility scale | response options | inferred | Materials and Methods, Design and procedure: "The cursor, a vertical rectangle (1.28 3 28), could take 21 contiguous positions on the scale"<br>Fig. 2 caption: "forced-choice comparison of the target numeral with the numeral 5"<br>The 21 positions are stated; two alternatives for the comparison (smaller or larger) follow from the digits used, none of which is 5. |

### Combined games

- report on self, inserted. After the comparison on every trial, including mask-only trials, the participant rates how visible the digit was on a horizontal bar labeled 'not seen' at left and 'maximal visibility' at right, moving a cursor that starts at a random place over 21 positions with two keys and confirming with a third, without time pressure. The rating has no correct answer; ratings above 25% of the scale are counted as seen, and the proportion of seen trials by SOA gives the subjective threshold.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Four dots move in from the edges of the screen and converge on a central cross, which the participant keeps the eyes on for the whole trial. | stated | Materials and Methods, Design and procedure: "The trial began when four peripheral moving dots converged to a central cross that the subject had to fixate constantly." |
| 2 | A digit (1, 4, 6 or 9) is shown for 16 ms at one of four places at the corners of a square around the cross, 1.4 degrees up or down and left or right; on mask-only trials a blank screen is shown for the same time instead. | stated | Materials and Methods, Design and procedure: "Then, the target stimulus was presented for 16 ms at a random position among the four dots, forming a virtual square around the fixation cross (1.4 degrees above or below and 1.4 degrees right or left of the fixation cross)."<br>Materials and Methods, Design and procedure: "In the mask-only condition, the target number was replaced by a blank screen with the same duration of 16 ms." |
| 3 | 16 to 100 ms after the digit appeared, a mask of four letters (two M's to its left and right, two E's above and below) appears around its place for 250 ms, without covering or touching it. | stated | Materials and Methods, Design and procedure: "a mask appeared at the target location (mask duration 250 ms). The mask was composed of four letters (two horizontally aligned M’s and two vertically aligned E’s) surrounding the target stimulus without superimposing or touching it."<br>The paper says the M's are aligned horizontally and the E's vertically; their exact places around the digit are read from that and from Fig. 2. |
| 4 | After a wait of 800 ms, the participant says with a key press whether the digit was smaller or larger than 5. | inferred | Materials and Methods, Design and procedure: "After a subsequent delay of 800 ms (during which ERPs could be recorded without interference), the subject performed a forced-choice task of comparing the target numeral to the numeral 5"<br>The comparison is stated; that the answer is smaller or larger and is given by key press is inferred from the digits used and from the answer box used for the rating. |
| 5 | The participant then rates the visibility of the digit by moving a cursor, which starts at a random place, along a horizontal bar labeled 'not seen' at left and 'maximal visibility' at right, with two keys, and confirms with a third key, without time pressure. | stated | Materials and Methods, Design and procedure: "Then, the subject evaluated the subjective visibility of the target on a continuous scale"<br>Materials and Methods, Design and procedure: "labeled ‘‘not seen’’ at left and ‘‘maximal visibility’’ at right, which participants were instructed to use in order to rate the visibility of the prime as finely and coherently as possible, without time pressure. Subjects moved a cursor on the scale by pressing two designated keys on the answer box, and then validated their choice by pressing a third key."<br>Materials and Methods, Design and procedure: "The initial cursor position was random." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target-mask SOA: 16, 33, 50, 66, 83, 100 ms | stated | Materials and Methods, Design and procedure: "Six conditions of SOAs were randomly intermixed across trials (16, 33, 50, 66, 83, and 100 ms)." |
| Target presence: digit and mask, mask only (the mask-only ERP is subtracted from the others to isolate the activity evoked by the digit) | stated | Materials and Methods, Design and procedure: "In the mask-only condition, the target number was replaced by a blank screen with the same duration of 16 ms."<br>Materials and Methods, ERP analysis: "(2) Subtraction of ERP evoked by the mask alone from each of the other target þ mask conditions." |
| Target place: one of four places, in the left or right visual field, above or below fixation (contralateral and ipsilateral ERPs are compared) | stated | Materials and Methods, Design and procedure: "the target stimulus was presented for 16 ms at a random position among the four dots"<br>Materials and Methods, ERP analysis: "An additional criterion differentiated contralateral and ipsilateral waveforms according to the hemifield of stimulus presentation (right or left)." |
| Target digit: 1, 4 (smaller than 5), 6, 9 (larger than 5) | inferred | Materials and Methods, Design and procedure: "The stimuli (the numerals 1, 4, 6, or 9)"<br>The digits are listed; the paper does not analyse the digit or its side of 5 as a factor. |

| Measurement | Basis | Evidence |
|---|---|---|
| Objective performance: percent correct in the comparison with 5 at each SOA, fitted with a sigmoid whose inflexion point is the objective threshold | stated | Materials and Methods, Behavioral data analysis: "For the objective measure, we calculated for each SOA and for each participant the performance in comparing the target with the numeral 5."<br>Materials and Methods, Behavioral data analysis: "threshold was defined as the SOA for which the sigmoid curve reached its inflexion point, i.e., parameter a4." |
| Subjective visibility: rating on a 0-100 scale; percentage of seen trials (rating above 25%) at each SOA, fitted with a sigmoid whose inflexion point is the subjective threshold | stated | Materials and Methods, Behavioral data analysis: "Thus, the value of 25% visibility was used as a cut-off between seen and not-seen trials. We then calculated for each SOA and each subject the percentage of seen trials (Figure 2C)." |
| Objective performance within four bins of the visibility scale, at each SOA | stated | Results, Behavioral Results: "We then computed the objective performance for the different SOA within each of these four subjective bins (Figure 2D)." |
| Peak amplitude and latency of mask-subtracted ERP components (target-evoked P1a, P1b, N1, N2, P3; mask-evoked N1 and N2) as a function of SOA, with a test of sigmoidal (nonlinear) increase | stated | Materials and Methods, ERP analysis: "For each component and for each hemifield of stimulus presentation, we calculated its maximal (for positive waveforms) or minimal (for negative waveforms) amplitude and the corresponding latency within a predefined time window."<br>Results, ERPs: "This nonlinear sigmoidal contrast was only significant for the P3, not for any of the earlier components (see Table 1)." |
| ERP difference between seen and not-seen trials at SOA 50 ms, and between not-seen trials and mask-only trials | stated | Materials and Methods, ERP analysis: "For the remaining nine subjects, a t-test comparing those two trial types was performed separately for each of the previously identified ERP components, and also a t-test contrasting target-present, not-seen trials with mask-only trials." |
| Cortical current density of reconstructed sources in regions of interest, over time, by SOA and by seen versus not seen | stated | Materials and Methods, ERP analysis: "Cortical current density mapping was obtained using a distributed model consisting of 10,000 current dipoles." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | authors | Title: "Brain Dynamics Underlying the Nonlinear Threshold for Access to Consciousness"<br>The paper is about the threshold at which a masked stimulus becomes consciously seen. |
| [Masking](../processes/awareness_agency_and_metacognition.md#hed-masking) | authors | Discussion, Target-Mask Interactions: "Masking must be caused by an interference of the mask on the brain activity induced by the target, but its locus remains debated" |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Attentional awareness](../processes/awareness_agency_and_metacognition.md#hed-attentional-awareness) | catalog |  |
| [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring) | coder | Results, Behavioral Results: "this transition affects a broad range of cognitive processes, including those leading to introspective reports as well as those leading to simple numerical decisions."<br>The visibility rating is an introspective report on one's own perception of the digit, compared by the authors with objective performance. |

### Participants and recording

**Participants:** n = 12. Twelve right-handed native French speakers (7 women, 5 men), mean age 23 years, range 21-29, with normal or corrected-to-normal vision. The objective data of one subject were lost through a hardware problem; one outlier was left out of the objective-subjective threshold correlation and the chance tests; three were left out of the seen versus not-seen analysis at SOA 50 ms.

**Recorded:** EEG (128-electrode geodesic sensor net, 250 Hz, vertex reference); ERPs and cortical source reconstruction

### Game model limits

The rule answers describe only the comparison with 5. The visibility rating, which gives the study its measure of what was seen, is an inserted Report on yourself, and that game type has no rule answers, so the model does not say that the rating is graded in 21 steps or that it is also given on trials with no digit; both are only in the note of the combined game and the procedure.

### Notes

Not stated in the paper: which keys gave the comparison answer and whether a prompt asked for it; any deadline for the comparison; what participants were told to do for the comparison when no digit was seen or there was none; feedback; the time from the converging dots to the digit and between trials; viewing distance and the sizes of the digits and mask letters; blocks and breaks; the length of the training; payment; whether the participants were told that some trials had no digit. The Methods call the target 'prime' twice ('between the onset of the prime and the onset of the target', 'rate the visibility of the prime'), apparently carried over from earlier work; the model reads both as the target digit. The Methods say four moving dots converge to the fixation cross, while the Fig. 2 caption says the gray dots in the figure were not presented; the model takes the dots to be an animation that ends at the cross. The sizes of the scale and cursor are garbled in the extracted text. Timing: stimulus duration 16 ms (target digit; a blank screen of the same duration on mask-only trials); stimulus duration 250 ms (mask); onset to onset 16, 33, 50, 66, 83 or 100 ms (target to mask); response held back 800 ms (before the comparison response).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Masked digit: comparison with 5, then subjective visibility rating: 2 answers are still `assumed`
- Masked digit: comparison with 5, then subjective visibility rating: 4 differences from the base form of hedtsk_sensory_masking
- Masked digit: comparison with 5, then subjective visibility rating:   rule rule_asks: 'classify', catalog 'detect'
- Masked digit: comparison with 5, then subjective visibility rating:   facet stimulus_type: ['letters', 'numbers'], catalog ['shapes']
- Masked digit: comparison with 5, then subjective visibility rating:   facet trial_structure: ['interleaved_trials', 'self_paced_trials'], catalog ['fixed_time_trials']
- Masked digit: comparison with 5, then subjective visibility rating:   combined_with: [('report_on_self', 'inserted')], catalog []
