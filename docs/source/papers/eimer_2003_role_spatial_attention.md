# Eimer et al. (2003)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Eimer, M., Holmes, A., &amp; McGlone, F. P. (2003). The role of spatial attention in the processing of facial expression: An ERP study of rapid brain responses to six basic emotions. Cognitive, Affective, &amp; Behavioral Neuroscience, 3(2), 97-110.

**Paper:** DOI [10.3758/CABN.3.2.97](https://doi.org/10.3758/CABN.3.2.97); [full text read](https://doi.org/10.3758/CABN.3.2.97)

**Model file:** `data/paper_models/eimer_2003_role_spatial_attention.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF with pdftotext.

**Tasks modeled:** Emotion task, Lines task

## Session structure

**recording session.** One EEG session of 24 blocks of 80 trials: 12 successive blocks of the emotion task and 12 successive blocks of the lines task. Half the participants did the emotion task first, half the lines task first. Within each half, the six block types (one per emotion, each twice) came in a random order per participant.

**Order of the parts:** counterbalanced. Method, Procedure: "The experiment consisted of 24 experimental blocks, each containing 80 trials." Method, Procedure: "Seven participants performed the emotion task prior to the lines task, and this order was reversed for the other 7 participants." Method, Procedure: "The order in which these blocks were presented was randomized for each participant." The order of the two halves was counterbalanced across participants (7 and 7). Practice blocks and breaks are not mentioned.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | emotion task, 12 blocks | modeled below: **Emotion task** | First half for 7 participants, second half for the other 7. |
| 2 | lines task, 12 blocks | modeled below: **Lines task** | First half for 7 participants, second half for the other 7. |

## Emotion task

Two identical faces appear briefly left and right of fixation, with two small lines near fixation. The participant presses a left-hand or right-hand button to say whether the faces show an emotional or a neutral expression, ignoring the lines.

**In the study:** The only experiment; one of its two halves (12 blocks). Physically identical displays to the lines task.

### Relation to the catalog

**New variant of [Face Processing Task](../tasks/hedtsk_face_processing.md).** The faces of six basic emotions from the Ekman and Friesen set are classified, but only as emotional or neutral, with one emotion per block against neutral faces and two irrelevant lines in every display. None of the catalog variants (dynamic, in context, matching, ratings) is this binary emotional-versus-neutral detection.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>Each display is classified under an instructed rule, with no material studied earlier. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Method, Procedure: "Long and short lines, which were irrelevant in these blocks, appeared randomly and with equal probability to the left and right of fixation."<br>The lines in the display are irrelevant to the emotion judgment and are not mapped to the response keys in this half, so nothing in the display calls for the other response. The two faces are identical and placed symmetrically, so they favour neither hand. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Nothing is shown before the display except the fixation cross, which is always present. |
| Rule: *Is something held in mind to compare against?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default)** | held in mind (differs) | inferred | The answer depends only on the display in front of the participant. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | stated | Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>A response is asked on every trial. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | stated | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>The face pair is placed in one of two categories, emotional or neutral. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | stated | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>The rule is the same for all 12 blocks of this half; the other rule belongs to the other half and is modeled as the other task. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>One display per trial, shown for 300 ms. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default)** | rare (differs) | inferred | Every display calls for one of two responses; neither is a rare target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | stated | Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>The ordinary 'as fast and accurately as possible'; no reward is mentioned. |
| Phases | none | none | inferred | One test-like run of 12 blocks; no learning, transfer or other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Method, Stimuli: "All stimuli were presented on a computer screen in front of a black background." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | pictures, faces (differs) | stated | Method, Procedure: "On each trial, two identical faces were presented together with two line stimuli in front of a black background (Figure 1, bottom)."<br>Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>Method, Stimuli: "Each display also contained a pair of gray vertical lines (0.1º width), and each line was either short (0.4º) or slightly longer (0.5º)."<br>Each display holds two identical face photographs and two vertical lines. The lines are simple drawn forms, which shapes covers. The faces are listed in both tasks because they are material of every display, whether judged or ignored. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="../tasks/vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a> | open (not compared) | stated | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>The faces show six basic emotions or a neutral expression, and the participant's job is to say whether the expression is emotional or neutral. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | social stimuli | inferred | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>The faces depict people. Nothing about the people is judged in either task, so explicit_social_task is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Method, Stimuli: "All stimuli were presented on a computer screen in front of a black background."<br>Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>Responses are left-hand or right-hand button presses; the paper does not describe the button device further. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, blocked trials (differs) | inferred | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>Method, Procedure: "Emotional expression was varied across blocks, with angry, disgusted, fearful, happy, sad, and surprised faces each shown in two blocks."<br>Method, Procedure: "In 40 trials per block, emotional faces were presented; in the other randomly intermingled 40 trials, facial expression was neutral."<br>Displays follow one another at a fixed 2000 ms interval, so the program sets the pace. The emotion shown (anger, disgust, fear, happiness, sadness, surprise) is a block condition, and emotional and neutral trials are randomly mixed within a block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Method, Participants: "so 14 participants (7 female and 7 male; 18–54 years old; average age, 29.6 years) remained in the sample."<br>Ages 18 to 54, mean 29.6; healthy volunteers, no patient group. |

### Settings and material

**Material:** Ekman and Friesen photographs of 10 individuals with an angry, disgusted, fearful, happy, sad, surprised or neutral expression, shown as an identical pair left and right of fixation, with two gray vertical lines (0.4 or 0.5 deg long) near fixation, on a black background.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 2.2 | deg (faces, fixation to face centre) | stated | Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)." |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 0.4 | deg (lines) | stated | Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 per block, 12 blocks (960 in this task) | trials | stated | Method, Procedure: "The experiment consisted of 24 experimental blocks, each containing 80 trials."<br>Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>960 is 12 blocks of 80. |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | responses (left hand, right hand) | stated | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % of trials in a block with emotional faces | stated | Method, Procedure: "In 40 trials per block, emotional faces were presented; in the other randomly intermingled 40 trials, facial expression was neutral."<br>The share of emotional-face trials is set by the design: 40 of 80 in each block. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 70 (10 individuals x 7 expressions) | face photographs | stated | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A white fixation cross stays at the centre of the screen throughout; the participant keeps the eyes on it during each block. | stated | Method, Stimuli: "A white fixation cross was continuously present at the center of the screen."<br>Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial." |
| 2 | Each trial, a display appears for 300 ms: two identical photographs of one face, 2.2 deg left and right of fixation, and two short gray vertical lines just left and right of fixation (0.4 deg), each line short or slightly longer. | stated | Method, Procedure: "On each trial, two identical faces were presented together with two line stimuli in front of a black background (Figure 1, bottom)."<br>Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)."<br>Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>Method, Stimuli: "Each display also contained a pair of gray vertical lines (0.1º width), and each line was either short (0.4º) or slightly longer (0.5º)." |
| 3 | The participant presses a left-hand or right-hand button to say whether the faces show an emotional or a neutral expression, as fast and accurately as possible; the lines are ignored. | stated | Method, Procedure: "In 12 successive blocks, participants had to indicate with a lefthand or right-hand buttonpress whether the face pair presented on any given trial showed an emotional or neutral expression (emotion task)."<br>Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>Introduction: "The other half of the experiment (emotion task) was physically identical to the lines task, but participants now had to decide on each trial whether facial expression was emotional or neutral. Here, lines could be entirely ignored." |
| 4 | The next display comes 2000 ms later. | stated | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec." |
| 5 | Each block of 80 trials pairs one emotion with neutral faces, 40 trials each in random order; each of the six emotions has two blocks, in a random order per participant. | stated | Method, Procedure: "In 40 trials per block, emotional faces were presented; in the other randomly intermingled 40 trials, facial expression was neutral."<br>Method, Procedure: "Emotional expression was varied across blocks, with angry, disgusted, fearful, happy, sad, and surprised faces each shown in two blocks."<br>Method, Procedure: "The order in which these blocks were presented was randomized for each participant." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Face valence: emotional, neutral (within block, random) | stated | Method, Procedure: "In 40 trials per block, emotional faces were presented; in the other randomly intermingled 40 trials, facial expression was neutral." |
| Block type (the emotion shown in the block): angry, disgusted, fearful, happy, sad, surprised | stated | Method, Procedure: "Emotional expression was varied across blocks, with angry, disgusted, fearful, happy, sad, and surprised faces each shown in two blocks." |
| Task (between halves, compared with the lines task): emotion task, lines task | stated | Method, ERP procedures and data analysis: "Separate averages were computed for the emotion task and the lines task, for all combinations of block type (experimental blocks including angry vs. disgusted vs. fearful vs. happy vs. sad vs. surprised faces) and valence (emotional vs. neutral faces), resulting in 24 average waveforms for each electrode and participant." |
| Block position: first or second block of a given emotion (post hoc analysis) | stated | Discussion: "These data were then analyzed with the additional factor of block position (first vs. second block containing a specific emotional facial expression)." |
| Response mapping of valence to hand: counterbalanced across participants | stated | Method, Procedure: "The mapping of emotional valence to response hand was counterbalanced across participants." |
| Line pair (irrelevant here): identical, different, at random | stated | Method, Procedure: "Long and short lines, which were irrelevant in these blocks, appeared randomly and with equal probability to the left and right of fixation." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time of correct responses | stated | Method, ERP procedures and data analysis: "Reaction times (RTs) were measured on each trial."<br>Method, ERP procedures and data analysis: "For keypress responses, repeated measures ANOVAs were performed on the latencies of correct responses and on error rates, separately for the emotion task and the lines task, for the factors block type and valence." |
| Error rate | stated | Method, ERP procedures and data analysis: "For keypress responses, repeated measures ANOVAs were performed on the latencies of correct responses and on error rates, separately for the emotion task and the lines task, for the factors block type and valence." |
| ERP mean amplitude of the N170 at T5 and T6, 160-200 ms | stated | Method, ERP procedures and data analysis: "The first set of analyses was based on mean amplitudes obtained at lateral posterior electrodes T5 and T6 (where the N170 is maximal) within a time window centered on the mean latency of the facespecific posterior N170 component (160–200 msec poststimulus)." |
| ERP mean amplitudes in five windows (120-155, 160-215, 220-315, 320-495, 500-700 ms) at frontal, central, parietal, lateral temporal and lateral occipital sites | stated | Method, ERP procedures and data analysis: "The second set of analyses was based on mean amplitude values computed within five successive poststimulus time windows" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition) | authors | Abstract: "In one half of the experiment, the task was to discriminate emotional and neutral facial expressions."<br>The task is the discrimination of emotional from neutral expressions. |
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Introduction: "Another aim in the present study was to investigate whether early stages in the perceptual encoding of face stimuli are affected by emotional facial expression." |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | authors | Title: "The role of spatial attention in the processing of facial expression"<br>Attention is directed to the faces in this half and away from them in the other. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | catalog |  |
| [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception) | catalog |  |

### Participants and recording

**Participants:** n = 14. Fifteen participants took part; one was excluded for excessive eye blinks, leaving 14 (7 female, 7 male; 18-54 years, mean 29.6; one left-handed by self-report). The same participants did both tasks.

**Recorded:** EEG (23 scalp electrodes, linked-earlobe reference), horizontal EOG

### Notes

Not stated: practice, feedback, breaks between blocks, whether the participant was told which emotion a block held, the response deadline (missed responses were under 3% of trials), the button device, and whether the 2000 ms interval is onset to onset. The two faces of a pair are identical; the paper does not say how the 10 individuals were distributed over the 40 emotional and 40 neutral trials of a block. Results report t(14) and Fs(1,14) in two places although 14 participants were analysed (13 degrees of freedom elsewhere). Timing: stimulus duration 300 ms; between trials 2000 ms.

## Lines task

The same displays of two faces and two small lines appear. The participant attends to the two lines near fixation and presses a left-hand or right-hand button to say whether they are the same length or different, ignoring the faces.

**In the study:** The only experiment; the other of its two halves (12 blocks). Physically identical displays to the emotion task.

### Relation to the catalog

**New task.** The catalog has no task of judging whether two lines are the same length, nor a task whose point is emotional faces shown while attention is held on another judgment. Facial Emotion Recognition is the task this one is the attention-away control for, but its inclusion test requires the emotion to be identified, which is not done here.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)."<br>Each display is judged under an instructed rule, with no material studied earlier. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)."<br>The faces are task irrelevant and are not mapped to any response in this half: an emotional face does not favour 'same' or 'different'. They are bilateral and identical, so they favour neither hand. Their presence as ignored material is the point of the design, but it is not a competitor of the response in the sense of this rule; see the notes. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Nothing is shown before the display except the fixation cross, which is always present. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | The two lines are compared with each other in the same display; nothing is held in memory from an earlier trial. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | stated | Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>A response is asked on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a> | stated | Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)."<br>The participant says whether the two lines match in length or not, a same-different comparison in which each line is the reference for the other. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Method, Procedure: "In the other 12 successive blocks, participants were instructed to direct their attention to the pair of lines presented close to fixation" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | stated | Method, Procedure: "In the other 12 successive blocks, participants were instructed to direct their attention to the pair of lines presented close to fixation"<br>The rule is the same for all 12 blocks of this half; the other rule belongs to the other half and is modeled as the other task. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>One display per trial, shown for 300 ms. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Every display calls for one of two responses; neither is a rare target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | stated | Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>The ordinary 'as fast and accurately as possible'; no reward is mentioned. |
| Phases | none | inferred | One test-like run of 12 blocks; no learning, transfer or other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Method, Stimuli: "All stimuli were presented on a computer screen in front of a black background." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | Method, Procedure: "On each trial, two identical faces were presented together with two line stimuli in front of a black background (Figure 1, bottom)."<br>Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>Method, Stimuli: "Each display also contained a pair of gray vertical lines (0.1º width), and each line was either short (0.4º) or slightly longer (0.5º)."<br>Each display holds two identical face photographs and two vertical lines. The lines are simple drawn forms, which shapes covers. The faces are listed in both tasks because they are material of every display, whether judged or ignored. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a> | stated | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)."<br>The displays hold the same emotional and neutral faces, but the faces are to be ignored; the job is about the lines, so explicit_emotion_task is not listed. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | inferred | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)."<br>The faces depict people. Nothing about the people is judged in either task, so explicit_social_task is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Method, Stimuli: "All stimuli were presented on a computer screen in front of a black background."<br>Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)."<br>Responses are left-hand or right-hand button presses; the paper does not describe the button device further. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)."<br>Method, Procedure: "Again, short and long lines appeared randomly and equiprobably on the left or right side."<br>Displays follow one another at a fixed 2000 ms interval, so the program sets the pace. The emotion shown (anger, disgust, fear, happiness, sadness, surprise) is a block condition, and emotional and neutral trials are randomly mixed within a block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Method, Participants: "so 14 participants (7 female and 7 male; 18–54 years old; average age, 29.6 years) remained in the sample."<br>Ages 18 to 54, mean 29.6; healthy volunteers, no patient group. |

### Settings and material

**Material:** The same displays as the emotion task: an identical pair of Ekman and Friesen face photographs (emotional or neutral) left and right of fixation and two gray vertical lines, each 0.4 or 0.5 deg long, close to fixation, on a black background.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 2.2 | deg (faces, fixation to face centre) | stated | Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)." |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 0.4 | deg (lines) | stated | Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 per block, 12 blocks (960 in this task) | trials | stated | Method, Procedure: "The experiment consisted of 24 experimental blocks, each containing 80 trials."<br>Method, Procedure: "In the other 12 successive blocks, participants were instructed to direct their attention to the pair of lines presented close to fixation"<br>960 is 12 blocks of 80. |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | responses (left hand, right hand) | stated | Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % of trials in a block with emotional faces | stated | Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)."<br>The share of emotional-face trials is set by the design: 40 of 80 in each block. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 70 (10 individuals x 7 expressions) | face photographs | stated | Method, Stimuli: "Facial expression was angry, disgusted, fearful, happy, sad, surprised, or neutral, resulting in a total of 70 different face stimuli (see Figure 1, top panel, for examples)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | 0.4 vs 0.5 | deg line length (short vs long) | stated | Method, Stimuli: "Each display also contained a pair of gray vertical lines (0.1º width), and each line was either short (0.4º) or slightly longer (0.5º)." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | about 50 | % of trials with identical lines | inferred | Method, Procedure: "Again, short and long lines appeared randomly and equiprobably on the left or right side."<br>Short and long lines appear randomly and with equal probability on each side; if the two sides are drawn independently, half of the pairs are identical. The paper does not give the share of identical pairs. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A white fixation cross stays at the centre of the screen throughout; the participant keeps the eyes on it during each block. | stated | Method, Stimuli: "A white fixation cross was continuously present at the center of the screen."<br>Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial." |
| 2 | Each trial, a display appears for 300 ms: two identical photographs of one face, 2.2 deg left and right of fixation, and two short gray vertical lines just left and right of fixation (0.4 deg), each line short or slightly longer. | stated | Method, Procedure: "On each trial, two identical faces were presented together with two line stimuli in front of a black background (Figure 1, bottom)."<br>Method, Procedure: "Faces were located 2.2 º to the left and right of fixation (measured as the distance between the fixation cross and the center of each face stimulus), and the bilateral lines were presented close to the fixation cross (0.4º eccentricity)."<br>Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec."<br>Method, Stimuli: "Each display also contained a pair of gray vertical lines (0.1º width), and each line was either short (0.4º) or slightly longer (0.5º)." |
| 3 | The participant attends to the two lines and presses a left-hand or right-hand button to say whether they differ in length or are identical, as fast and accurately as possible; the faces are ignored. | stated | Method, Procedure: "In the other 12 successive blocks, participants were instructed to direct their attention to the pair of lines presented close to fixation"<br>Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)."<br>Method, Procedure: "Participants were instructed to keep their gaze directed at the central fixation cross throughout each block and to respond as fast and accurately as possible on each trial."<br>Introduction: "Participants had to monitor a pair of vertical lines presented bilaterally close to fixation (Figure 1, bottom panel) in order to decide on each trial whether the two lines were identical or differed in length. Faces had to be entirely ignored." |
| 4 | The next display comes 2000 ms later. | stated | Method, Procedure: "All stimuli were presented simultaneously for 300 msec, and the interval between two successive stimulus presentations was 2,000 msec." |
| 5 | Each block of 80 trials holds 40 trials with faces of one emotion and 40 with neutral faces; each of the six emotions has two blocks, in a random order per participant. | stated | Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)."<br>Method, Procedure: "The order in which these blocks were presented was again randomized for each participant." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Line pair (target type): identical, different | stated | Method, ERP procedures and data analysis: "In the analysis of behavioral performance in the lines task, the additional factor of target type (identical lines vs. different lines) was included." |
| Face valence of the ignored faces: emotional, neutral | stated | Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)." |
| Block type (the emotion of the ignored faces): angry, disgusted, fearful, happy, sad, surprised | stated | Method, Procedure: "Faces, which were now task irrelevant, were emotional on 40 trials and neutral on the other 40 trials, with emotional expression varied across blocks (two blocks each with angry, disgusted, fearful, happy, sad, and surprised faces)." |
| Task (between halves, compared with the emotion task): emotion task, lines task | stated | Method, ERP procedures and data analysis: "Separate averages were computed for the emotion task and the lines task, for all combinations of block type (experimental blocks including angry vs. disgusted vs. fearful vs. happy vs. sad vs. surprised faces) and valence (emotional vs. neutral faces), resulting in 24 average waveforms for each electrode and participant." |
| Block position: first or second block of a given emotion (post hoc analysis) | stated | Discussion: "These data were then analyzed with the additional factor of block position (first vs. second block containing a specific emotional facial expression)." |
| Response mapping of line length to hand: counterbalanced across participants | stated | Method, Procedure: "The mapping of line length to response hand was counterbalanced across participants." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time of correct responses | stated | Method, ERP procedures and data analysis: "Reaction times (RTs) were measured on each trial."<br>Method, ERP procedures and data analysis: "For keypress responses, repeated measures ANOVAs were performed on the latencies of correct responses and on error rates, separately for the emotion task and the lines task, for the factors block type and valence." |
| Error rate, by target type | stated | Method, ERP procedures and data analysis: "For keypress responses, repeated measures ANOVAs were performed on the latencies of correct responses and on error rates, separately for the emotion task and the lines task, for the factors block type and valence."<br>Method, ERP procedures and data analysis: "In the analysis of behavioral performance in the lines task, the additional factor of target type (identical lines vs. different lines) was included." |
| ERP mean amplitude of the N170 at T5 and T6, 160-200 ms, to emotional versus neutral ignored faces | stated | Method, ERP procedures and data analysis: "The first set of analyses was based on mean amplitudes obtained at lateral posterior electrodes T5 and T6 (where the N170 is maximal) within a time window centered on the mean latency of the facespecific posterior N170 component (160–200 msec poststimulus)." |
| ERP mean amplitudes in five windows (120-155, 160-215, 220-315, 320-495, 500-700 ms) at frontal, central, parietal, lateral temporal and lateral occipital sites, to emotional versus neutral ignored faces | stated | Method, ERP procedures and data analysis: "The second set of analyses was based on mean amplitude values computed within five successive poststimulus time windows" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | authors | Abstract: "In the other half of the experiment, attention was directed away from the faces toward a demanding perceptual discrimination task." |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | coder | Introduction: "Participants had to monitor a pair of vertical lines presented bilaterally close to fixation (Figure 1, bottom panel) in order to decide on each trial whether the two lines were identical or differed in length. Faces had to be entirely ignored."<br>The lines are selected and the faces in the same display are ignored. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Discussion: "In the present experiment, a sustained attention paradigm was employed (with emotion and lines tasks delivered in separate experimental halves), facial expression was task relevant in the emotion task, and, most important, all six basic facial emotional expressions were included in different blocks."<br>The authors call the design a sustained attention paradigm: attention stays on the lines for the whole half. |
| [Perceptual decision making](../processes/perceptual_decision_making_evidence_accumulation.md#hed-perceptual-decision-making) | coder | Method, Procedure: "and to indicate with a left-hand or right-hand buttonpress whether these lines differed in length or were identical (lines task)."<br>A same-different decision on a small length difference. |
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Abstract: "The face-specific N170 component was unaffected by any emotional expression, supporting the hypothesis that structural encoding and expression analysis are independent processes."<br>Processing of the ignored faces is measured by ERPs. |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Introduction: "If emotional facial expressions were detected preattentively and attracted attention automatically, systematic ERP modulations in response to arrays containing emotional versus neutral faces should be found not only in the emotion task, but also, although perhaps in an attenuated fashion, in the lines task."<br>The hypothesis tested is whether ignored emotional faces capture attention; the paper concludes they do not. |

### Participants and recording

**Participants:** n = 14. The same 14 participants as the emotion task (15 tested, one excluded; 7 female, 7 male; 18-54 years, mean 29.6).

**Recorded:** EEG (23 scalp electrodes, linked-earlobe reference), horizontal EOG

### Game model limits

The point of this task is the faces the participant is told to ignore: their emotion changes from block to block and from trial to trial, and the brain response to them is what is measured. The rule answers have no place for material that is manipulated but answered by nothing, and they say competitor none because the faces favour neither key. The model therefore does not say that the faces carry emotion that varies; that is only in the procedure and the facets.

### Notes

The point of this task is the faces it asks the participant to ignore: their emotion is manipulated block by block and trial by trial, and the measure is the brain response to them. No rule of respond_to_rule records ignored material that is manipulated but not mapped to any response; competitor is none because the faces do not favour either answer. The share of identical line pairs is not given; about 50% is inferred from the equiprobable short and long lines on each side. Not stated: practice, feedback, breaks, the response deadline, and whether the 2000 ms interval is onset to onset. Timing: stimulus duration 300 ms; between trials 2000 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Emotion task: 1 answers are still `assumed`
- Emotion task: 6 differences from the base form of hedtsk_face_processing
- Emotion task:   rule reference: 'none', catalog 'held_in_mind'
- Emotion task:   rule response_demand: 'always_respond', catalog 'withhold_on_some'
- Emotion task:   rule rule_asks: 'classify', catalog 'detect'
- Emotion task:   rule target_stimulus_rate: 'frequent', catalog 'rare'
- Emotion task:   facet stimulus_type: ['faces', 'shapes'], catalog ['faces', 'pictures']
- Emotion task:   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['blocked_trials', 'fixed_time_trials']
- Lines task: 1 answers are still `assumed`
