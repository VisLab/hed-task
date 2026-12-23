# Miltner et al. (1999)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Miltner, W. H. R., Braun, C., Arnold, M., Witte, H., &amp; Taub, E. (1999). Coherence of gamma-band EEG activity as a basis for associative learning. Nature, 397(6718), 434-436.

**Paper:** DOI [10.1038/17126](https://doi.org/10.1038/17126); [full text read](https://doi.org/10.1038/17126)

**Model file:** `data/paper_models/miltner_1999_coherence_gamma_band.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published letter (Nature 397, 434-436); full text extracted from the PDF. Its pages also carry the start of another article, which was ignored. No supplement exists in the source folder.

**Tasks modeled:** Pain threshold determination (method of limits), Differential classical conditioning with colored room lights and painful shock

## Session structure

**test session.** One session of about 3 h in a sound-attenuated, electrically shielded chamber: pain threshold determination, a colour-preference questionnaire, the acquisition phase and the extinction phase, with the questionnaire repeated during and after each phase.

**Order of the parts:** fixed. Methods: "They were paid for the test session, which took ,3 h." Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities." Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." The paper places the threshold before the training phase and extinction after acquisition. Whether the first questionnaire came before or after the threshold determination is not stated, and the handedness test may have been given at recruitment.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Edinburgh handedness inventory | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Used to establish right-handedness; when it was given is not stated. |
| 2 | pain threshold determination | modeled below: **Pain threshold determination (method of limits)** | Before the training phase; sets the shock at 40% above threshold. |
| 3 | colour-preference questionnaire (baseline) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Before acquisition; the later administrations are in the list of answers of the conditioning task. |
| 4 | acquisition and extinction | modeled below: **Differential classical conditioning with colored room lights and painful shock** | 120 acquisition trials, then 80 extinction trials; questionnaire during and at the end of each phase. |

## Pain threshold determination (method of limits)

Brief electrical pulses of rising and then falling strength are given to the skin, and after each one the participant says how painful it was on a scale from 1 (not painful at all) to 12 (unbearably painful). The current rated 5 is taken as the participant's pain threshold.

**In the study:** The only experiment of the paper; run before the conditioning (training) phase in the same session, to set the shock intensity for each participant.

### Relation to the catalog

**New task.** The catalog has no task for rating graded painful stimuli to set a threshold; the nearest kind is hedtsk_take_questionnaire (answer_questionnaire), which rates printed items, not stimuli. Here it serves only to set the shock intensity for the conditioning. Recoded 2026-12-17 from report_on_self to assess_own_state; the relation is still new_task. Recoded 2026-12-18 from assess_own_state to respond_to_rule with rule_asks estimate (provisional); the relation is still new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities."<br>The participant is given brief electrical pulses, one at a time, and judges how painful each pulse was on a scale from 1 to 12. The pulse is a stimulus the experimenter delivers and the instructed judgment is applied to the pulse, so the game is Respond under a rule, and the judgment is of a magnitude, so the rule asks the participant to estimate. Provisional ruling of 2026-12-18: a rating of the sensation caused by a stimulus delivered on that trial (how painful, how loud, how bright, how visible) is an estimate; Assess your own state is for a state not tied to one delivered stimulus. The paper words the answer as a judgment of pain intensity and calls the procedure a threshold determination by the method of limits. From 2026-12-17 to 2026-12-18 the entry was coded Assess your own state. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Nothing competes with the judgment. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Nothing is said to come before a pulse. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Each pulse is judged against the scale; the paper does not say that a pulse is compared with an earlier one. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Methods, Training: "The mean stimulation current of all trials for pain-threshold determination with an intensity rating of 5 was adopted as the pain threshold."<br>That every pulse was rated is inferred from the threshold being a mean over the trials rated 5. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a> | stated | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>The participant judges how strong the pain of each pulse was, a magnitude of the sensation the pulse caused, in twelve ordered steps. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>The participant is told what to judge. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>One judgment is asked of every pulse. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Training: "The mean stimulation current of all trials for pain-threshold determination with an intensity rating of 5 was adopted as the pain threshold."<br>Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities."<br>The paper speaks of trials; each pulse of 10 ms is a trial of a rising or falling series. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Every pulse is judged, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Twelve numbered steps with words at both ends. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 12 | stated | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>The scale has to be explained before it can be used, so the participant knew of the rating. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Nothing is won or lost by the ratings; the stimuli are the material to be rated, not an outcome of anything the participant does. Payment for the session is not a motivator. |
| Phases | none | inferred | One run of ascending and descending series; no learning phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-somatic">somatic</a> | stated | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities."<br>Electrical stimulation of the skin is somatic. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pain">pain</a> | inferred | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities."<br>Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>The intensities rated are those of the intracutaneous electrical stimulus; the series runs up into the painful range, since the threshold is defined by a rating of 5 on a scale that reaches unbearable pain. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | inferred | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>The stimuli are applied through electrodes on the skin. How the rating was given (spoken, keys, paper) is not stated, so no response device is listed. |
| Facet: Trial structure | no value fits | stated | Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities."<br>Intensity is stepped up in one series and down in the next (method of limits), three pairs of series. This is not adaptive_trials, which tracks performance in a staircase, and fixed_time_trials or self_paced_trials would only say the pacing, which is not stated. No value says a series of graded intensities run in one direction; see not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Main text, paragraph 3 (design): "The subjects were 16 (9 female) healthy, right-handed (Edinburgh test of handedness13) student volunteers, aged between 22 and 36 years."<br>Ages 22 to 36 span the young-adult and adult ranges. |

### Settings and material

**Material:** Intracutaneous electrical pulses of 10 ms at a series of rising and falling currents, rated for pain on a 1-12 scale.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 3 pairs of ascending and descending series | series | stated | Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities." |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | mid-volar tip of the third digit, dominant or non-dominant hand | - | assumed | Main text, paragraph 3 (design): "delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>The site is given only for the shock in conditioning. The paper does not say where the threshold stimuli were applied; the same finger is assumed. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Electrical pulses are given at rising strength (an ascending series), then at falling strength (a descending series); three such pairs of series are run. | stated | Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities." |
| 2 | After each pulse the participant rates how painful it was, from 1 (not painful at all) to 12 (unbearably painful). | inferred | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>The paper says intensity was judged on the scale; that each pulse was rated is inferred from the threshold being computed over all trials rated 5. |
| 3 | The mean current of all pulses rated 5 is taken as the pain threshold, and the shock for the conditioning is set 40% above it. | stated | Methods, Training: "The mean stimulation current of all trials for pain-threshold determination with an intensity rating of 5 was adopted as the pain threshold."<br>Methods, Training: "Electrical stimulation intensity was set 40% above the physical value of the pain threshold." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus current: stepped in ascending and descending series | stated | Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities." |

| Measurement | Basis | Evidence |
|---|---|---|
| Pain intensity rating of each stimulus (1-12) | stated | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)." |
| Pain threshold: mean current of the stimuli rated 5 | stated | Methods, Training: "The mean stimulation current of all trials for pain-threshold determination with an intensity rating of 5 was adopted as the pain threshold." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder | Methods, Training: "Pain intensity was judged on a scale from 1 (not painful at all) to 12 (unbearably painful)."<br>Rating the painfulness of an electrical stimulus requires perceiving its intensity on the skin. |

### Participants and recording

**Participants:** n = 16. 16 healthy right-handed student volunteers (9 female), aged 22-36 years; shock to the dominant hand for 8 and to the non-dominant hand for 8.

**Recorded:** None stated for this part; EEG may have been running but is not analysed.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet trial_structure | `graded_intensity_series` | Stimulus intensity is stepped in fixed order in one direction per series (ascending or descending), each stimulus judged, until or through a criterion level; the method of limits. It differs from adaptive_trials, where each step depends on the last response (staircase). Another task in the class: an audiometric hearing threshold by ascending and descending tone series. The paper model yucel_2015_specificity_hemodynamic_brain has the same idea as ascending_series; no candidate in data/vocabulary_candidates.json names it. | Methods, Training: "Pain threshold was determined before the training phase by the method of limits using three pairs of ascending and descending series of stimulus intensities." |

### Game model limits

The rule answers do not say that the electrical pulses are stepped up in one series and down in the next, three pairs of series in all; that is only in the procedure and the settings. The vocabulary has no trial structure for a series of graded intensities run in one direction (proposed value of the facet trial_structure: graded_intensity_series).

### Notes

Not stated: the step size and range of the currents, how each series started and stopped, whether pulses were applied to the same finger as the later shock, how the rating was given, whether EEG was recorded, and the instructions. That every pulse was rated is inferred. Timing: stimulus duration 10 ms.

## Differential classical conditioning with colored room lights and painful shock

The participant sits in a reclining chair, eyes open, while the room is lit for 3 s at a time in red or green. In acquisition one colour (CS+) ends with a brief painful shock to the tip of the middle finger and the other colour (CS-) never does; in extinction both colours come without shock. Now and then the participant fills in a questionnaire on how much they like each colour.

**In the study:** The only experiment of the paper: an acquisition phase of 120 trials followed by an extinction phase of 80 trials, with colour-preference questionnaires before, during and after each. Between subjects, the shock went to the dominant hand (8) or the non-dominant hand (8).

### Relation to the catalog

**New variant of [Pavlovian Conditioning Task](../tasks/hedtsk_pavlovian_conditioning.md).** The procedure is the catalog's: a CS+ paired with shock, a CS- never paired, acquisition then extinction. What differs is the material and its delivery (coloured room light instead of a shape on a screen) and the added colour-preference ratings, not the procedure. The relation is new_variant since 2026-12-22 (provisional; base_form before): the ratings are an answer the base form does not ask for. The three computed differences are the stimulus type (lights for shapes), the device (no screen) and interleaved_trials, which every differential CS+/CS- design has and the catalog record leaves out.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-undergo-conditioning">Undergo conditioning</a> | Undergo conditioning | inferred | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>Methods: "The subjects sat in a reclining chair and were asked to keep their arms relaxed on arm rests and their eyes open."<br>A room light of one colour (CS+) ends with a painful shock and a light of the other colour (CS-) never does; the participant sits with the eyes open and does nothing to get or avoid the shock, and the reaction measured is the EEG. A cue paired with an unpleasant event whatever the participant does is Undergo conditioning (provisional ruling of 2026-12-17), and the catalog already codes Pavlovian Conditioning so. The colour-preference questionnaire is an extra answer and does not change the game. The earlier choice, experience_passively, is the game for a reaction measured with nothing paired to an event that matters in itself. |
| Rule: *What goes with the event?* | <a href="../tasks/vocabulary.html#rule-undergo-conditioning-what-is-paired-cue-against-control">cue against control</a> (default) | cue against control | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>One colour is followed by the shock and the other colour never is. |
| Rule: *Is the player told which cue is followed by the event?* | <a href="../tasks/vocabulary.html#rule-undergo-conditioning-link-told-not-told">not told</a> (default) | not told | assumed | Methods: "Before participation, subjects were informed about all aspects of the experiment in accordance with the Helsinki Convention on human experimentation, and all signed an informed consent."<br>The paper says only that the subjects were informed about all aspects of the experiment; it does not say that they were told which colour goes with the shock. The default, not told, was taken. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a>** | not asked (differs) | assumed | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction."<br>How much the participant likes each colour of light, a rating with no correct answer. The paper calls it preference data from a questionnaire and does not describe the scale. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | not compared | inferred | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction."<br>The questionnaire comes during and at the end of each phase, after the lights it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a> | not compared | inferred | Methods: "Before participation, subjects were informed about all aspects of the experiment in accordance with the Helsinki Convention on human experimentation, and all signed an informed consent."<br>Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction."<br>The participants were informed about the experiment; the paper does not say whether the questionnaire was named. They had filled it in once before acquisition. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: note | How much the participant likes the two colours of light, asked during and at the end of acquisition and of extinction. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | outcome | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>A painful shock is delivered after the CS+ in acquisition. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-loss">loss</a> | loss | stated | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>The only outcome is a painful stimulus. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-nothing">nothing</a> | nothing | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>The shock follows from which colour appears; the participant does nothing to bring it on or avoid it. |
| Motivator: *What is the outcome?* | <a href="../tasks/vocabulary.html#motivator-what-aversive">aversive</a> | aversive | stated | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS." |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | paid | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>The shock is delivered. |
| Phases | <a href="../tasks/vocabulary.html#phase-acquisition">acquisition</a>, <a href="../tasks/vocabulary.html#phase-extinction">extinction</a> | acquisition, extinction | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-somatic">somatic</a> | visual, somatic | stated | Main text, paragraph 3 (design): "a room-illuminating light of 3-s duration and of one colour (CS+), either red or green"<br>Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-lights">lights</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pain">pain</a>** | electrical, shapes (differs) | stated | Main text, paragraph 3 (design): "a room-illuminating light of 3-s duration and of one colour (CS+), either red or green"<br>Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>The CSs are the room lit in one colour, a light with no form of its own that comes on for 3 s; the UCS is a painful intracutaneous electrical stimulus. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a> | emotion induction | inferred | Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>Methods, Preference for colours of CS+ and CS-: "CS+ was perceived as most aversive during training, whereas during extinction the difference in preference for CS+ over CS- had almost disappeared."<br>The painful shock makes the CS+ a threat cue; the paper reports that the CS+ colour was perceived as most aversive during training. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-light-source">light source</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a>** | computer screen, stimulator (differs) | inferred | Main text, paragraph 3 (design): "a room-illuminating light of 3-s duration and of one colour (CS+), either red or green"<br>Methods, Training: "Intracutaneous electrical stimuli22 (10-ms duration) were used as painful UCS."<br>The CS is a coloured light that illuminates the room (light_source), and the shock is applied through electrodes on the finger (stimulator). How the questionnaire was answered is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>Main text, paragraph 3 (design): "The intertrial interval was 4 s."<br>Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order."<br>Each trial is a 3-s light with a fixed 4-s interval and no response; CS+ and CS- trials are mixed in random order within each phase. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Main text, paragraph 3 (design): "The subjects were 16 (9 female) healthy, right-handed (Edinburgh test of handedness13) student volunteers, aged between 22 and 36 years."<br>Ages 22 to 36 span the young-adult and adult ranges. |

### Settings and material

**Material:** Room illumination in red or green for 3 s (one colour the CS+, the other the CS-), and a 10-ms painful intracutaneous electrical shock to the tip of the middle finger as the UCS.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 in acquisition (60 CS+ with shock, 60 CS-); 80 in extinction (40 CS+, 40 CS-, no shock) | trials | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." |
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | 100% of CS+ trials in acquisition; 0% in extinction | chance of shock after CS+ | inferred | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order."<br>All 60 CS+ trials of acquisition are described as followed by shock, and no extinction trial has one; the CS- never has one. |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % CS+ trials in each phase | stated | Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 40% above each participant's pain threshold | shock current | stated | Methods, Training: "Electrical stimulation intensity was set 40% above the physical value of the pain threshold." |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | mid-volar tip of the third digit, dominant hand (8 subjects) or non-dominant hand (8 subjects) | - | stated | Main text, paragraph 3 (design): "delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 3 | h (whole test session) | stated | Methods: "They were paid for the test session, which took ,3 h." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a reclining chair in a sound-attenuated, shielded chamber, arms relaxed on the arm rests and eyes open. | stated | Methods: "The experiment was carried out in a sound-retarded, electrically shielded chamber."<br>Methods: "The subjects sat in a reclining chair and were asked to keep their arms relaxed on arm rests and their eyes open." |
| 2 | Before acquisition the participant rates their preference for the two colours (red and green) by questionnaire. | stated | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." |
| 3 | Acquisition: 120 trials in random order. On 60 the room is lit for 3 s in the CS+ colour and a painful shock is given to the tip of the middle finger at the end of the light; on the other 60 the room is lit for 3 s in the other colour with no shock. The interval between trials is 4 s. | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)."<br>Main text, paragraph 3 (design): "The intertrial interval was 4 s." |
| 4 | The colour-preference questionnaire is given again during and at the end of acquisition. | stated | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." |
| 5 | Extinction: 80 trials in random order, 40 CS+ and 40 CS-, none with shock. | stated | Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." |
| 6 | The colour-preference questionnaire is given during and at the end of extinction. | stated | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Conditioned stimulus: CS+ (followed by shock in acquisition), CS- (never followed by shock) | stated | Main text, paragraph 3 (design): "In the associative-learning phase of the experiment, there were 60 trials in which a room-illuminating light of 3-s duration and of one colour (CS+), either red or green, was accompanied at its termination by an electric shock (an unconditioned stimulus (UCS)) delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit."<br>Main text, paragraph 3 (design): "These trials were interspersed randomly with 60 trials in which a light of the alternate colour was presented for 3 s without noxious stimulation (CS-)." |
| Phase: acquisition (CS+ reinforced), extinction (no shock) | stated | Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order." |
| Hand receiving the shock (between subjects): dominant (8), non-dominant (8) | stated | Main text, paragraph 3 (design): "delivered to either the dominant (8 subjects) or the nondominant (8 subjects) mid-volar tip of the third digit." |
| Colour of the CS+ (counterbalanced across subjects): red, green | stated | Main text, paragraph 3 (design): "The colour of CS+ was counterbalanced across subjects." |
| Time of the colour-preference questionnaire: before, during and end of acquisition; during and end of extinction | stated | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." |

| Measurement | Basis | Evidence |
|---|---|---|
| Gamma-band (37-43 Hz) coherence between electrode pairs over visual, somatosensory and motor cortex, by time-varying autoregressive modelling, in a window 1250-1500 ms after light onset and in the window just before shock onset (2750-3000 ms) | stated | Methods, Data analysis: "Coherence was computed separately in the bandwidth 37±43 Hz (refs 2, 19), for the delta (0.6±3.5 Hz), theta (3.6±7.5 Hz), alpha 1 (7.6±10 Hz) and alpha 2 (10.1±12.5 Hz) frequency bands, and for additional bands between 30 and 36 Hz, 43 and 48 Hz, and 80 to 100 Hz"<br>Methods, Data analysis: "the window just before shock onset (that is, 2,750±3,000 ms after stimulus onset)"<br>Methods, Data analysis: "Resulting CSD waveforms were then submitted to a method of coherence analysis involving time-varying autoregressive modelling of multivariate time series based on Kalman ®ltering15,27±28." |
| Coherence in the delta, theta, alpha 1, alpha 2, 30-36 Hz, 43-48 Hz and 80-100 Hz bands in the same windows | stated | Methods, Data analysis: "Coherence was computed separately in the bandwidth 37±43 Hz (refs 2, 19), for the delta (0.6±3.5 Hz), theta (3.6±7.5 Hz), alpha 1 (7.6±10 Hz) and alpha 2 (10.1±12.5 Hz) frequency bands, and for additional bands between 30 and 36 Hz, 43 and 48 Hz, and 80 to 100 Hz" |
| Gamma abundance (37-43 Hz) over the trial | stated | Methods, Data analysis: "Gamma abundance was also calculated for the frequency band studied in refs 2, 6 (37±43 Hz)." |
| Contingent negative variation (CS+ minus CS-) before the shock | stated | Main text, CNV paragraph: "The contingent negative variation (CNV), which is generally considered representative of an increase in neuronal excitability"<br>Fig. 2 caption: "A CNV (upward de¯ection of wave) developed at each of these electrode sites in the period before UCS presentation during CS+ but not CS-" |
| Colour preference for the CS+ and CS- colours by questionnaire | stated | Methods, Preference for colours of CS+ and CS-: "Data on colour preference were obtained by questionnaire for the two colours (red and green) assigned randomly to CS+ and CS- before, during, and at the end of acquisition and during and at the end of extinction." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning) | authors | Abstract paragraph: "We show here that increased gammaband activity is also involved in associative learning."<br>Methods, Preference for colours of CS+ and CS-: "indicating that learning of the association between colour and electric shock had taken place."<br>The authors present the procedure as associative learning of colour and shock. |
| [Pavlovian conditioning](../processes/associative_learning_and_reinforcement.md#hed-pavlovian-conditioning) | authors | Main text, discussion: "Our study, which is based on a previous classical conditioning/"<br>The authors call the design a classical conditioning study. |
| [Extinction](../processes/associative_learning_and_reinforcement.md#hed-extinction) | catalog | Main text, paragraph 3 (design): "After the 120 acquisition trials, an extinction series of 80 trials was given in which 40 CS+ stimuli without electric shock and 40 CS- stimuli were given in random order."<br>Main text, page 2: "the last ®ve trails of the 80-trial extinction period (during which the shock was never presented)"<br>An extinction phase is run and analysed. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The CSs are distinguished only by colour. |
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder | The UCS is a somatic stimulus whose cortical representation is the target of the coherence analysis. |
| [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation) | catalog |  |

### Participants and recording

**Participants:** n = 16. 16 healthy right-handed student volunteers (9 female), aged 22-36 years; shock to the dominant hand for 8 and to the non-dominant hand for 8.

**Recorded:** EEG (31 Ag/AgCl scalp electrodes, extended 10-20 system, plus left and right earlobes; Cz reference; 200 Hz), EOG (vertical and horizontal)

### Game model limits

The model does not say how the colour-preference questionnaire is answered or when it is given within a phase.

### Notes

One experiment; all subjects did both phases. Not stated: what the subjects were told about the colours and the shock (they were informed about all aspects of the experiment, which may include the contingency), the luminance of the lights, whether the 4-s intertrial interval runs from light offset, how and when within a phase the 'during' questionnaires were given, how the questionnaire was answered and what its items were, and whether there was practice or habituation. The colour-preference analysis reports F(1, 18) and F(4, 72), error degrees of freedom that imply 19 subjects, and the gamma-abundance test reports F(5, 55), which implies 12, against the 16 stated (the CNV tests, F(1, 15), fit 16). The shock hand is a between-subjects factor (8 per group), so each coherence map rests on 8 subjects. Timing: stimulus duration 3 s (each colored light, CS+ and CS-); stimulus duration 10 ms (the shock); onset to onset 3000 ms (light onset to shock onset); between trials 4 s. Answers asked besides the conditioning: a colour-preference questionnaire for the two colours (red and green) was filled in before, during and at the end of acquisition and during and at the end of extinction. The later ones are in the list of answers; the first is a part of the session.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Pain threshold determination (method of limits): 1 answers have no value that fits
- Differential classical conditioning with colored room lights and painful shock: answer 1: options is empty; the form 'ordered_scale' has a number of them
- Differential classical conditioning with colored room lights and painful shock: 2 answers are still `assumed`
- Differential classical conditioning with colored room lights and painful shock: 4 differences from the base form of hedtsk_pavlovian_conditioning
- Differential classical conditioning with colored room lights and painful shock:   extra_answer opinion_of_item(answer_later): asked, catalog 'not asked'
- Differential classical conditioning with colored room lights and painful shock:   facet stimulus_type: ['electrical', 'lights', 'pain'], catalog ['electrical', 'shapes']
- Differential classical conditioning with colored room lights and painful shock:   facet task_io_device: ['light_source', 'stimulator'], catalog ['computer_screen', 'stimulator']
- Differential classical conditioning with colored room lights and painful shock:   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
