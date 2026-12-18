# Inzlicht et al. (2009)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Inzlicht, M., McGregor, I., Hirsh, J. B., &amp; Nash, K. (2009). Neural markers of religious conviction. Psychological Science, 20(3), 385-392.

**Paper:** DOI [10.1111/j.1467-9280.2009.02305.x](https://doi.org/10.1111/j.1467-9280.2009.02305.x); [full text read](https://doi.org/10.1111/j.1467-9280.2009.02305.x)

**Model file:** `data/paper_models/inzlicht_2009_neural_markers_religious.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published article; full text extracted from the PDF (8 pages). No supplement file was available; the paper does not mention one.

**Tasks modeled:** Stroop task, Study 1, Stroop task, Study 2

## Session structure

**Study 1 session.** Each participant completed four self-report scales and did the Stroop task while EEG was recorded. The order is not stated.

**Order of the parts:** not stated. Study 1, Method, Measures: "Participants completed scales measuring their need for cognitive closure" Study 1, Method, Measures: "They also completed the Religious Zeal scale (McGregor et al., 2008), which assesses ardent religious conviction." Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word." The paper lists the measures and the task but not their order, or whether they were done in one visit.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Need for Cognitive Closure scale, BIS/BAS scales, Rosenberg self-esteem scale and Religious Zeal scale | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | When they were completed relative to the Stroop task is not stated. |
| 2 | Stroop task with EEG (one practice block, then 5 blocks of 36 trials) | modeled below: **Stroop task, Study 1** | - |

**Study 2 session.** Each participant gave two single-item ratings, took the Wonderlic IQ Test and the Big Five Inventory, and did the Stroop task while EEG was recorded. The order is not stated.

**Order of the parts:** not stated. Study 2, Method, Measures and Recording: "Participants completed a single-item measure of belief in God (reverse-scored scale ranging from 1, certain God exists, to 5, certain God does not exist), as well as a single-item measure of political conservatism" Study 2, Method, Measures and Recording: "They also completed the Wonderlic IQ Test (Wonderlic, 1983; M 5 21.86, SD 5 5.77) and the Big Five Inventory" Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." The paper lists the measures and the task but not their order, or whether they were done in one visit.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Single-item belief in God and political conservatism ratings, and the Big Five Inventory | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | When they were completed relative to the Stroop task is not stated. |
| 2 | Wonderlic IQ Test (Wonderlic Personnel Test), a timed test of cognitive ability | not modeled here | No catalog task is this test. When it was taken is not stated. |
| 3 | Stroop task with EEG (10 blocks of 48 trials) | modeled below: **Stroop task, Study 2** | - |

## Stroop task, Study 1

A color word flashes for 200 ms in a color that matches it or not; the participant presses the button of the matching color on a response box within 800 ms, ignoring what the word says. Two thirds of the words are congruent. Five blocks of 36 trials after a practice block.

**In the study:** Study 1: Religious zeal

### Relation to the catalog

**Base form of [Stroop Task](../tasks/hedtsk_stroop.md).** The paper calls it a standard color-naming Stroop task; the color is reported on colored buttons of a response box, which is the manual (button-press) version. It has no neutral trials and two thirds of the trials are congruent, which are settings. The one computed difference, interleaved_trials, only says that congruent and incongruent trials are mixed within blocks, which the catalog record leaves unsaid rather than excludes. Run as in the catalog version "Manual (Button-Press) Stroop" (hedvar_stroop__manual_button_press_stroop).

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Each word calls for one response under an instructed rule, and the answer depends only on the word in front of the participant. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The word names a color; on incongruent trials it names a color other than the font color, which is the one to be reported. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Each trial is a fixation cross followed by the word; the fixation cross is the same on every trial and gives no information about the word, so no cue is coded. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The button depends only on the font color of the word on the screen; nothing from earlier trials is needed. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant is told to respond to each word. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant reports a feature of the word, its font color, by pressing the button of that color. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant is told to press the button whose color matches the font color. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>One instruction is described for the whole task; no change of rule or mapping is mentioned. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Each trial has its own fixation cross, word and response window. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Every word calls for a color response; there are no rare targets. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Study 1, Method, Participants: "Twenty-eight right-handed participants (18 females, 10 males) from the University of Toronto Scarborough subject pool participated in Study 1 for course credit (mean age 5 20.93 years, SD 5 3.94)."<br>Course credit is payment for taking part, not something won in the task. No reward, feedback or speed or accuracy emphasis is described, so the participant plays because asked to. |
| Phases | none | none | inferred | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>The practice block before the test blocks is not a phase in the sense of the vocabulary (nothing learned is later tested); it is listed in the procedure. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The words are shown in a font color, so they are seen; nothing auditory is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | words | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>The stimuli are color words. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>** | computer screen, microphone (differs) | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Responses are presses of colored buttons on a response box, which is keys_or_buttons. The display is not described; a fixation cross and a word shown for set times in milliseconds imply a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>The word is shown for 200 ms with a response window of at most 800 ms, so the program sets the pace. Each block holds both congruent and incongruent trials, so the conditions are mixed within blocks; their order within a block is not stated. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Study 1, Method, Participants: "Twenty-eight right-handed participants (18 females, 10 males) from the University of Toronto Scarborough subject pool participated in Study 1 for course credit (mean age 5 20.93 years, SD 5 3.94)."<br>Undergraduates from a subject pool with a mean age of 20.93 (SD 3.94) years. |

### Settings and material

**Material:** Color words printed in a font color that matches or does not match the word.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 2/3 congruent (24 congruent, 12 incongruent per block) | proportion of trials per block | stated | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 180, in 5 blocks of 36, after one practice block | trials | stated | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>The length of the practice block is not stated. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | One practice block comes before the test blocks. | stated | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials." |
| 2 | A fixation cross is shown for 500 ms. | stated | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms." |
| 3 | A color word appears for 200 ms, printed in a color that either matches the word or does not. | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms." |
| 4 | Within at most 800 ms the participant presses the button of the response box whose color matches the font color of the word. | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms." |
| 5 | Five blocks of 36 trials, 24 congruent and 12 incongruent in each. | stated | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Word-color congruency: congruent (word names its font color), incongruent (word names another color); 2/3 congruent, mixed within blocks | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Error-related negativity (ERN) on error trials: mean minimum deflection from 50 ms before to 150 ms after the response at Cz, baseline 400 to 200 ms before the key press | stated | Study 1, Electrophysiological Recording and Processing: "The ERN was quantified as the mean minimum deflection between 50 ms before and 150 ms after response at the central midline electrode (Cz)."<br>Study 1, Electrophysiological Recording and Processing: "The average voltage occurring 400 to 200 ms before the key press was used for baseline correction." |
| Response-locked ERP on correct trials, compared with the error-trial ERP | stated | Study 1, Electrophysiological Recording and Processing: "Event-related potentials for correct and incorrect trials were averaged across participants and grand-averaged within their respective conditions."<br>Study 1, Results and Discussion: "In contrast, neural activity following correct responses was not associated with religious zeal (prep &lt; .60)." |
| Dipole source location of the ERN | stated | Study 1, Results and Discussion: "Dipole source localization confirmed that the ERNs were generated in an area approximately consistent with the ACC" |
| Errors on incongruent trials and on congruent trials | stated | Study 1, Results and Discussion: "Results also indicated that greater religious zeal was correlated with greater accuracy on the incongruent trials"<br>Study 1, Results and Discussion: "In contrast, zeal was unrelated to errors on the congruent trials (prep &lt; .70)." |
| Stroop incongruency effect: response time on incongruent minus congruent trials | stated | Study 1, Results and Discussion: "Religious zeal was also correlated with the Stroop incongruency effect (reaction time on incongruent trials minus reaction time on congruent trials)" |
| Correlation across participants of ERN amplitude, error rate and the incongruency effect with self-reported religious zeal, also as partial correlations controlling for need for cognitive closure, behavioral inhibition, behavioral activation and self-esteem | stated | Overview of the current studies: "We measured the amplitude of each participant’s ERN during the Stroop task and correlated these values with participants’ selfreported religious zeal (Study 1) and self-reported belief in God (Study 2)."<br>Study 1, Results and Discussion: "Results revealed that greater religious zeal was correlated with less ERN activity (more positive activity) following Stroop errors" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Overview of the current studies: "reflects the preconscious monitoring of error, conflict, and uncertainty localized to the ACC"<br>The ERN, the main measure, is described as reflecting the monitoring of error. |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | authors | Overview of the current studies: "reflects the preconscious monitoring of error, conflict, and uncertainty localized to the ACC"<br>The same passage names the monitoring of conflict. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | catalog |  |

### Participants and recording

**Participants:** n = 28. Twenty-eight right-handed undergraduates (18 females, 10 males), mean age 20.93 (SD 3.94), from a university subject pool, for course credit; 39% Christian, 21% Muslim, 14% Hindu, 11% Buddhist, 15% other including nonreligious.

**Recorded:** EEG (32 Ag/AgCl sintered electrodes in a stretch Lycra cap, ASA hardware, 512 Hz, average-ear reference, forehead ground; filtered 1-15 Hz, corrected for vertical EOG)

### Notes

Not stated in the paper: the colors and color words used and how many, the font, size and letter case of the words, the display and viewing distance, the button layout and whether the color-to-button mapping was counterbalanced, the order of trials within a block, whether the 800-ms window runs from word onset, whether a trial ends at the response, any blank interval between trials, the instruction about speed and accuracy, any feedback, the length of the practice block, breaks between blocks, and when the questionnaires were filled in relative to the task. The fixation cross is printed in the extracted text as a '1' in typographic quotes, presumably a '+' lost in extraction. The equals sign is printed as '5' throughout the extracted text (for example 'mean age 5 20.93'). No dataset or supplement was used. Timing: stimulus duration 200 ms; response deadline 800 ms (maximum response window); between trials 500 ms (fixation cross) plus any time left after the response.

## Stroop task, Study 2

A color word flashes for 200 ms in a color that matches it or not; the participant presses the button of the matching color on a response box within 800 ms, ignoring what the word says. Two thirds of the words are congruent. Ten blocks of 48 trials.

**In the study:** Study 2: Belief in God

### Relation to the catalog

**Base form of [Stroop Task](../tasks/hedtsk_stroop.md).** The paper calls it a standard color-naming Stroop task; the color is reported on colored buttons of a response box, which is the manual (button-press) version. It has no neutral trials and two thirds of the trials are congruent, which are settings. The one computed difference, interleaved_trials, only says that congruent and incongruent trials are mixed within blocks, which the catalog record leaves unsaid rather than excludes. Run as in the catalog version "Manual (Button-Press) Stroop" (hedvar_stroop__manual_button_press_stroop).

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Each word calls for one response under an instructed rule, and the answer depends only on the word in front of the participant. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>The word names a color; on incongruent trials it names a color other than the font color, which is the one to be reported. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>Each trial is a fixation cross followed by the word; the fixation cross is the same on every trial and gives no information about the word, so no cue is coded. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The button depends only on the font color of the word on the screen; nothing from earlier trials is needed. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant is told to respond to each word. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant reports a feature of the word, its font color, by pressing the button of that color. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The participant is told to press the button whose color matches the font color. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>One instruction is described for the whole task; no change of rule or mapping is mentioned. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Each trial has its own fixation cross, word and response window. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Every word calls for a color response; there are no rare targets. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Study 2, Method, Participants: "Twenty-two right-handed participants (13 females, 9 males) from the University of Toronto Scarborough subject pool participated in Study 2 for course credit (mean age 5 19.00 years, SD 5 1.41)."<br>Course credit is payment for taking part, not something won in the task. No reward, feedback or speed or accuracy emphasis is described, so the participant plays because asked to. |
| Phases | none | none | inferred | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>The practice block before the test blocks is not a phase in the sense of the vocabulary (nothing learned is later tested); it is listed in the procedure. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>The words are shown in a font color, so they are seen; nothing auditory is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | words | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>The stimuli are color words. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>** | computer screen, microphone (differs) | inferred | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Responses are presses of colored buttons on a response box, which is keys_or_buttons. The display is not described; a fixation cross and a word shown for set times in milliseconds imply a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>The word is shown for 200 ms with a response window of at most 800 ms, so the program sets the pace. Each block holds both congruent and incongruent trials, so the conditions are mixed within blocks; their order within a block is not stated. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Study 2, Method, Participants: "Twenty-two right-handed participants (13 females, 9 males) from the University of Toronto Scarborough subject pool participated in Study 2 for course credit (mean age 5 19.00 years, SD 5 1.41)."<br>Undergraduates from a subject pool with a mean age of 19.00 (SD 1.41) years. |

### Settings and material

**Material:** Color words printed in a font color that matches or does not match the word.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 2/3 congruent (32 congruent, 16 incongruent per block) | proportion of trials per block | stated | Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 480, in 10 blocks of 48 | trials | stated | Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>Whether Study 2 also had a practice block is not said; the paper says only that the task was the same as in Study 1 apart from the blocks. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The task is the Stroop task of Study 1; whether a practice block came first is not restated. | inferred | Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference."<br>Study 2 is said to use the same Stroop task as Study 1 except for the number and size of the blocks. |
| 2 | A fixation cross is shown for 500 ms. | stated | Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |
| 3 | A color word appears for 200 ms, printed in a color that either matches the word or does not. | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |
| 4 | Within at most 800 ms the participant presses the button of the response box whose color matches the font color of the word. | stated | Study 1, Method, Stroop task: "Participants were instructed to respond to each stimulus using a response box, pressing the colored button that corresponded to the font color of the stimulus word."<br>Study 1, Method, Stroop task: "On each trial, a fixation cross (‘‘1’’) appeared for 500 ms, and then the stimulus word appeared for 200 ms; the maximum response window was 800 ms."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |
| 5 | Ten blocks of 48 trials, 32 congruent and 16 incongruent in each. | stated | Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Word-color congruency: congruent (word names its font color), incongruent (word names another color); 2/3 congruent, mixed within blocks | stated | Study 1, Method, Stroop task: "Participants completed a standard color-naming Stroop task, which consisted of a series of color words, each presented in a color that either matched (congruent) or mismatched (incongruent) the semantic meaning of the word."<br>Study 1, Method, Stroop task: "Following one practice block, each participant completed five blocks, each containing 24 congruent and 12 incongruent trials."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |

| Measurement | Basis | Evidence |
|---|---|---|
| Error-related negativity (ERN) on error trials: mean minimum deflection from 50 ms before to 150 ms after the response at Cz, baseline 400 to 200 ms before the key press | stated | Study 1, Electrophysiological Recording and Processing: "The ERN was quantified as the mean minimum deflection between 50 ms before and 150 ms after response at the central midline electrode (Cz)."<br>Study 1, Electrophysiological Recording and Processing: "The average voltage occurring 400 to 200 ms before the key press was used for baseline correction."<br>Study 2, Method, Measures and Recording: "The EEG measurement parameters and Stroop task were the same as in Study 1 with the exception that the Stroop task consisted of 10 blocks containing 48 trials each (32 congruent and 16 incongruent) and the EEG used an average electrode reference." |
| Response-locked ERP on correct trials, compared with the error-trial ERP | stated | Study 1, Electrophysiological Recording and Processing: "Event-related potentials for correct and incorrect trials were averaged across participants and grand-averaged within their respective conditions."<br>Study 2, Results and Discussion: "but was unrelated to neural activity following correct responses (prep &lt; .84)." |
| Dipole source location of the ERN | stated | Study 2, Results and Discussion: "Dipole source localization confirmed that the ERNs were generated in an area approximately consistent with the ACC" |
| Errors on incongruent trials | stated | Study 2, Results and Discussion: "Finally, the stronger participants’ belief in God, the fewer errors they made on incongruent trials" |
| Stroop incongruency effect: response time on incongruent minus congruent trials | stated | Table 3<br>Table 3 lists the incongruency effect among the measures of Study 2. |
| Correlation across participants of ERN amplitude, error rate and the incongruency effect with self-reported belief in God, also as partial correlations controlling for conservatism, IQ and the Big Five | stated | Overview of the current studies: "We measured the amplitude of each participant’s ERN during the Stroop task and correlated these values with participants’ selfreported religious zeal (Study 1) and self-reported belief in God (Study 2)."<br>Study 2, Results and Discussion: "Much as in Study 1, results revealed that greater belief in God was correlated with less ERN activity (more positive activity) following Stroop errors" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection) | authors | Overview of the current studies: "reflects the preconscious monitoring of error, conflict, and uncertainty localized to the ACC"<br>The ERN, the main measure, is described as reflecting the monitoring of error. |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | authors | Overview of the current studies: "reflects the preconscious monitoring of error, conflict, and uncertainty localized to the ACC"<br>The same passage names the monitoring of conflict. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | catalog |  |

### Participants and recording

**Participants:** n = 22. Twenty-two right-handed undergraduates (13 females, 9 males), mean age 19.00 (SD 1.41), from a university subject pool, for course credit; 33% East Asian, 33% South Asian, 28% Caucasian, 6% other. Religious affiliation not recorded.

**Recorded:** EEG (as in Study 1: 32 Ag/AgCl electrodes, 512 Hz, filtered 1-15 Hz; average electrode reference instead of average-ear)

### Notes

Study 2 is described only by its differences from Study 1: 10 blocks of 48 trials (32 congruent, 16 incongruent) and an average electrode reference; everything else is taken from the Study 1 description, as the paper says. Not stated in the paper: the colors and color words used and how many, the font, size and letter case of the words, the display and viewing distance, the button layout and whether the color-to-button mapping was counterbalanced, the order of trials within a block, whether the 800-ms window runs from word onset, whether a trial ends at the response, any blank interval between trials, the instruction about speed and accuracy, any feedback, the length of the practice block, breaks between blocks, and when the questionnaires were filled in relative to the task. The fixation cross is printed in the extracted text as a '1' in typographic quotes, presumably a '+' lost in extraction. The equals sign is printed as '5' throughout the extracted text (for example 'mean age 5 20.93'). No dataset or supplement was used. Timing: stimulus duration 200 ms; response deadline 800 ms (maximum response window); between trials 500 ms (fixation cross) plus any time left after the response.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Stroop task, Study 1: 1 answers are still `assumed`
- Stroop task, Study 1: 2 differences from the base form of hedtsk_stroop
- Stroop task, Study 1:   facet task_io_device: ['computer_screen', 'keys_or_buttons'], catalog ['computer_screen', 'microphone']
- Stroop task, Study 1:   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Stroop task, Study 2: 1 answers are still `assumed`
- Stroop task, Study 2: 2 differences from the base form of hedtsk_stroop
- Stroop task, Study 2:   facet task_io_device: ['computer_screen', 'keys_or_buttons'], catalog ['computer_screen', 'microphone']
- Stroop task, Study 2:   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
