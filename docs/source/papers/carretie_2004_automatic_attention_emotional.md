# Carretié et al. (2004)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Carretié, L., Hinojosa, J. A., Martín-Loeches, M., Mercado, F., &amp; Tapia, M. (2004). Automatic attention to emotional stimuli: Neural correlates. Human Brain Mapping, 22(4), 290-299.

**Paper:** DOI [10.1002/hbm.20037](https://doi.org/10.1002/hbm.20037); [full text read](https://doi.org/10.1002/hbm.20037)

**Model file:** `data/paper_models/carretie_2004_automatic_attention_emotional.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF. There is no supplement.

## Session structure

**recording session.** One EEG recording of the passive oddball run in 9 blocks, each followed by a spoken count; after the recording, the participant rates the four pictures.

**Order of the parts:** fixed. Subjects and Methods, Stimuli and Procedure: "The 378 presentations (303 standard and 75 deviant) were divided into 9 blocks of 43 presentations, and subjects verbally reported the number of changes they counted after each of the blocks." Results, Control Analyses: "Each subject filled out a bidimensional scaling test for each type of picture after the recording sessions, assessing its valence" The ratings come after the recording, as the paper says; the oddball run is one task, so there is no order of tasks to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | visual passive oddball with frame-color counting | modeled below: **Visual passive oddball with emotional deviant pictures and a frame-color counting task** | 378 presentations in 9 blocks; the count is said aloud after each block. |
| 2 | ratings of the four pictures (valence, arousal, familiarity, physical complexity, -2 to 2) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Coded in the task entry as report_after rating; listed here so that its place after the recording is recorded. |

## Visual passive oddball with emotional deviant pictures and a frame-color counting task

Pictures flash one at a time in the middle of the screen. Most are the same wristwatch; now and then a nude of the opposite sex, a snarling wolf's open mouth or a wheel appears instead. The participant is not asked about the pictures: the job is to count silently how often the color of the picture's frame (green or red) changes from one picture to the next, and to say the count aloud after each block. After the recording the participant rates each of the four pictures.

**In the study:** The only experiment of the paper: one EEG recording of 378 pictures in 9 blocks, followed by ratings of the four pictures.

### Relation to the catalog

**New variant of [Mismatch Negativity Task](../tasks/hedtsk_mismatch_negativity.md).** The paper's 'passive oddball paradigm' is the catalog's Mismatch Negativity Task in form: a repeated standard, rare deviants, no instruction about them, attention held by an unrelated job. It is a new variant: the stream is visual and the deviants differ in emotional content, the counting job is on the frames of the same central pictures (not a separate peripheral stream as in hedvar_mismatch_negativity__visual_mmn_vmmn), and the pictures are rated afterwards. The catalog variant hedvar_oddball__emotional_oddball has emotional pictures as deviants but an active response to them.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | inferred | Subjects and Methods, Stimuli and Procedure: "the passive oddball paradigm was used as experimental task"<br>Subjects and Methods, Stimuli and Procedure: "this distracting task was designed to ensure that participants directed their limited controlled resources mainly to this distracting task, rather than to the images’ content."<br>Introduction: "In contrast to the active oddball task, subjects are not instructed to attend actively to deviant stimuli."<br>The pictures, and the participant's reaction to them in the ERP, are what the study measures; no judgment about the pictures is asked while they run. The participant's only job, counting frame-color changes, is there to draw controlled attention away from the picture content, so it is coded as a combined game under combined_with, as the experience_passively boundary says for a second job done meanwhile. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | none | inferred | Introduction: "In contrast to the active oddball task, subjects are not instructed to attend actively to deviant stimuli."<br>Subjects and Methods, Stimuli and Procedure: "this distracting task was designed to ensure that participants directed their limited controlled resources mainly to this distracting task, rather than to the images’ content."<br>Introduction: "To avoid the interference of differential voluntary attention toward these stimuli, subjects were requested to carry out a distracting, high-demand task while the images were being presented."<br>The paper says that in the passive oddball subjects are not told to attend to the deviants, and that the counting job was designed to keep controlled attention off the images' content. It does not quote an instruction to ignore the pictures, so the value is inferred: no instruction about the pictures themselves is described. |
| Rule: *Is anything asked afterwards?* | **<a href="../tasks/vocabulary.html#rule-experience-passively-report-after-rating">rating</a> (default)** | none (differs) | stated | Results, Control Analyses: "Each subject filled out a bidimensional scaling test for each type of picture after the recording sessions, assessing its valence"<br>Results, Control Analyses: "subjects also assessed the familiarity"<br>After the recording each participant rated each of the four pictures for valence, arousal, familiarity and physical complexity on scales from -2 to 2. The verbal count after each block belongs to the combined counting job, not to the pictures. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Subjects and Methods, Subjects: "They took part voluntarily in the experiment and provided their informed consent to participate in it, reporting normal or corrected-to-normal visual acuity."<br>Participants took part voluntarily and nothing in the procedure is won, lost or delivered; the paper mentions no reward and no feedback on the counts. |
| Phases | none | none | inferred | One run of 9 blocks of the same kind; no learning, extinction or test phase is described. The ratings after the recording are the report_after rule. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen."<br>Only pictures on a screen are presented. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>** | tones (differs) | stated | Subjects and Methods, Stimuli and Procedure: "In total, 378 stimuli were presented to subjects. The standard stimulus (303 presentations) consisted of an emotionally neutral picture (a wristwatch)."<br>Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>Subjects and Methods, Stimuli and Procedure: "deviant negative (open mouth of a snarling wolf), and D0 or deviant neutral (a wheel)"<br>Subjects and Methods, Stimuli and Procedure: "All photographs were of the same size (13.22 degrees [visual angle] high"<br>All four stimuli are photographs of things: a wristwatch, a nude, a wolf's mouth, a wheel. The green or red frame around each photograph is the material of the combined counting job and is described there and in the procedure. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a> | open (not compared) | stated | Abstract: "Stimuli capturing automatic attention were of three types: emotionally positive, emotionally negative, and nonemotional pictures."<br>Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>Subjects and Methods, Stimuli and Procedure: "deviant negative (open mouth of a snarling wolf), and D0 or deviant neutral (a wheel)"<br>Two of the three deviant pictures were chosen for positive and negative emotional content; the standard and the third deviant are neutral. The participant's job is not about the emotion, so explicit_emotion_task does not apply. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | inferred | Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>The positive deviant is a nude person of the opposite gender, a depiction of a human body, which the value social_stimuli covers. It is one of four pictures and was chosen for its emotional (erotic) content rather than as a social stimulus. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | inferred | Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen."<br>Subjects and Methods, Stimuli and Procedure: "The 378 presentations (303 standard and 75 deviant) were divided into 9 blocks of 43 presentations, and subjects verbally reported the number of changes they counted after each of the blocks."<br>The pictures are shown in the center of a screen. No device collects a response during the run: the count is said aloud after each block, and the paper does not say who or what recorded it. How the ratings were filled out (paper form or computer) is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | inferred | Subjects and Methods, Stimuli and Procedure: "Each presentation lasted 200 msec."<br>Subjects and Methods, Stimuli and Procedure: "Intertrial interval was 1,000 msec."<br>Introduction: "with a different stimulus (“deviant”) inserted sporadically in the sequence"<br>Subjects and Methods, Stimuli and Procedure: "The 378 presentations (303 standard and 75 deviant) were divided into 9 blocks of 43 presentations, and subjects verbally reported the number of changes they counted after each of the blocks."<br>Each picture lasts 200 ms and the next follows at a fixed interval, with no response; the three deviant types are mixed among the standards within each block. The 9 blocks are breaks for the count report, not conditions, so blocked_trials does not apply. The exact order of deviants is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Subjects and Methods, Subjects: "These 37 subjects (28 women) were aged between 20 – 48 years (mean, 21.54 years; standard deviation [SD], 4.59 years)."<br>Students aged 20 to 48, mean 21.5 years: mostly young adults, with at least one adult over 30. |

### Settings and material

**Material:** Four color photographs shown at the center of the screen - a wristwatch (standard), an opposite-gender nude (positive deviant), the open mouth of a snarling wolf (negative deviant) and a wheel (neutral deviant) - each surrounded by a thin green or red frame.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 19.8 (each deviant type 25 of 378, about 6.6); standard 80.2 | % of presentations | stated | Introduction: "presenting an emotionally neutral picture as standard stimulus (80.2% of trials)"<br>Introduction: "pictures as deviant stimuli (19.8%)"<br>Subjects and Methods, Stimuli and Procedure: "Three types of deviant stimuli were employed (25 presentations for each type), all with similar contrast, brightness, physical complexity and color saturation" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 378 in total (303 standard, 25 of each deviant), in 9 blocks said to be of 43 presentations | presentations | stated | Subjects and Methods, Stimuli and Procedure: "In total, 378 stimuli were presented to subjects. The standard stimulus (303 presentations) consisted of an emotionally neutral picture (a wristwatch)."<br>Subjects and Methods, Stimuli and Procedure: "The 378 presentations (303 standard and 75 deviant) were divided into 9 blocks of 43 presentations, and subjects verbally reported the number of changes they counted after each of the blocks."<br>9 blocks of 43 make 387, not 378; the paper does not resolve this (378 would be 9 blocks of 42). |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 4 (one standard picture and one picture for each deviant type) | pictures | stated | Subjects and Methods, Stimuli and Procedure: "In total, 378 stimuli were presented to subjects. The standard stimulus (303 presentations) consisted of an emotionally neutral picture (a wristwatch)."<br>Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>Subjects and Methods, Stimuli and Procedure: "deviant negative (open mouth of a snarling wolf), and D0 or deviant neutral (a wheel)"<br>Each condition is a single photograph repeated: the wristwatch 303 times, each deviant 25 times. |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | deviants matched for contrast, brightness, physical complexity and color saturation | - | stated | Subjects and Methods, Stimuli and Procedure: "Three types of deviant stimuli were employed (25 presentations for each type), all with similar contrast, brightness, physical complexity and color saturation"<br>The paper does not say whether the standard was matched as well. |
| `stimulus_size` | 13.22 high x 19.39 wide (frame 0.21 wide) | degrees of visual angle | stated | Subjects and Methods, Stimuli and Procedure: "All photographs were of the same size (13.22 degrees [visual angle] high"<br>Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen."<br>Subjects and Methods, Stimuli and Procedure: "or a red frame (50%) 0.21 degree"<br>No setting of the vocabulary names the size of a presented stimulus; see not_in_vocabulary. |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 0 (center of the screen) | degrees | stated | Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 green-framed, 50 red-framed, in each picture category | % of presentations | stated | Subjects and Methods, Stimuli and Procedure: "All stimuli had a green frame (50% of images in standard"<br>Subjects and Methods, Stimuli and Procedure: "or a red frame (50%) 0.21 degree"<br>Subjects and Methods, Stimuli and Procedure: "Green- and red-framed stimuli were presented in random order."<br>The share of frame colors is set by the design for the combined counting job; the order is random, so the number of changes to count varies by block. |

### Combined games

- respond to rule, throughout. Counting job on the frames of the same pictures: silently count how often the frame color (green or red, random order, 50% each) changes from the previous picture to the current one, and say the count aloud after each of the 9 blocks. As a game it is rule_asks count with reference held_in_mind (each frame is compared with the previous one), target_stimulus_rate frequent, instructed, fixed. Its purpose is to keep controlled attention off picture content; the counts are reported only to show the job was hard (no participant was correct; mean deviation 15.22, SD 18.87). Subjects and Methods, Stimuli and Procedure.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to count silently the changes of frame color from one picture to the next and to keep looking at a small mark in the center of the screen. | stated | Subjects and Methods, Stimuli and Procedure: "The task consisted of “mentally counting” the number of changes in the color frame from the previous presentation to the current one."<br>Subjects and Methods, Stimuli and Procedure: "Participants were instructed to look continuously at a small mark located in the center of the screen." |
| 2 | Pictures appear one at a time at the center of the screen for 200 ms, 1000 ms apart, each with a green or a red frame in random order. | stated | Subjects and Methods, Stimuli and Procedure: "Each presentation lasted 200 msec."<br>Subjects and Methods, Stimuli and Procedure: "Intertrial interval was 1,000 msec."<br>Subjects and Methods, Stimuli and Procedure: "Green- and red-framed stimuli were presented in random order."<br>Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen." |
| 3 | Most pictures (80.2%) are the same wristwatch; the rest are, 25 times each, a nude of the opposite gender to the participant, the open mouth of a snarling wolf, or a wheel. | stated | Subjects and Methods, Stimuli and Procedure: "In total, 378 stimuli were presented to subjects. The standard stimulus (303 presentations) consisted of an emotionally neutral picture (a wristwatch)."<br>Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>Subjects and Methods, Stimuli and Procedure: "deviant negative (open mouth of a snarling wolf), and D0 or deviant neutral (a wheel)"<br>Introduction: "presenting an emotionally neutral picture as standard stimulus (80.2% of trials)" |
| 4 | After each of 9 blocks the participant says aloud how many frame-color changes were counted. | stated | Subjects and Methods, Stimuli and Procedure: "The 378 presentations (303 standard and 75 deviant) were divided into 9 blocks of 43 presentations, and subjects verbally reported the number of changes they counted after each of the blocks." |
| 5 | After the recording the participant rates each of the four pictures for valence (negative to positive), arousal (calming to arousing), familiarity (familiar to strange) and physical complexity (simple to complex), each on a scale from -2 to 2. | stated | Results, Control Analyses: "Each subject filled out a bidimensional scaling test for each type of picture after the recording sessions, assessing its valence"<br>Results, Control Analyses: "subjects also assessed the familiarity"<br>Table III caption: "Means and SEM (in brackets) of valence" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Picture type: standard (wristwatch, neutral), deviant positive (opposite-gender nude), deviant negative (snarling wolf's mouth), deviant neutral (wheel) | stated | Subjects and Methods, Stimuli and Procedure: "In total, 378 stimuli were presented to subjects. The standard stimulus (303 presentations) consisted of an emotionally neutral picture (a wristwatch)."<br>Subjects and Methods, Stimuli and Procedure: "deviant positive (an opposite-gender nude)"<br>Subjects and Methods, Stimuli and Procedure: "deviant negative (open mouth of a snarling wolf), and D0 or deviant neutral (a wheel)" |
| Frame color: green, red (random order; the material of the counting job, not analysed) | stated | Subjects and Methods, Stimuli and Procedure: "All stimuli had a green frame (50% of images in standard"<br>Subjects and Methods, Stimuli and Procedure: "or a red frame (50%) 0.21 degree"<br>Subjects and Methods, Stimuli and Procedure: "Green- and red-framed stimuli were presented in random order." |

| Measurement | Basis | Evidence |
|---|---|---|
| P1 (105 ms), P2 (180 ms) and N2 (240 ms) amplitudes as temporal-PCA factor scores in frontal and posterior spatial-PCA regions, deviant minus standard | stated | Results, Temporal Principal Component Analysis: "Components explaining most ERP variance were extracted and quantified through a covariance matrix-based temporal principal component analysis (tPCA)."<br>Results, Experimental Effects ANOVA: "factor scores to standards were subtracted from factor scores to" |
| LORETA source locations of P1, P2 and N2 | stated | Results, Source Localization: "Low-resolution brain electromagnetic tomography (LORETA) was applied to locate the origins of P1, P2, and N2." |
| Ratings of valence, arousal, familiarity and physical complexity of each picture, and their association with P1, P2 and N2 amplitudes | stated | Results, Control Analyses: "Each subject filled out a bidimensional scaling test for each type of picture after the recording sessions, assessing its valence"<br>Results, Control Analyses: "Multiple regression analyses were carried out to test the association of valence, arousal, familiarity, and complexity with P1, P2, and N2 amplitudes" |
| Deviation of the reported frame-change counts from the correct counts (used only as a check of the difficulty of the counting job) | stated | Subjects and Methods, Stimuli and Procedure: "none of the participants reported the correct number of frame color changes (mean deviation from correct answer on changes in color frame per subject, 15.22; SD, 18.87)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Title: "Automatic Attention to Emotional Stimuli"<br>Abstract: "Stimuli capturing automatic attention were of three types: emotionally positive, emotionally negative, and nonemotional pictures."<br>The study is about the capture of automatic attention by deviant pictures. |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | authors | Introduction: "this orienting response is elicited mainly by two classes of biologically important stimulation"<br>The authors frame the deviant response as the orienting response to biologically important stimuli. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The deviants are pictures; the catalog links visual perception to the visual MMN variant. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | coder | Subjects and Methods, Stimuli and Procedure: "this distracting task was designed to ensure that participants directed their limited controlled resources mainly to this distracting task, rather than to the images’ content."<br>The counting job asks the participant to attend to the frame color and away from the picture content. |

### Participants and recording

**Participants:** n = 37. Thirty-seven right-handed students of the Universidad Autonoma de Madrid (28 women), aged 20-48 (mean 21.54, SD 4.59), normal or corrected-to-normal vision, taking part voluntarily.

**Recorded:** EEG (58 scalp electrodes, tin electrodes in an ElectroCap, right-mastoid reference re-referenced to averaged mastoids, 250 Hz, 0.1-50 Hz), EOG (vertical and horizontal)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| setting stimulus_size | `stimulus_size` | The size of a presented stimulus, as a visual angle or a physical extent: the height and width of a picture, the size of the letters of a flanker display, the diameter of a grating. Distinct from target_size, which is the size of a target to reach or a zone to stay in, and from eccentricity, which is where the stimulus is. No candidate in data/vocabulary_candidates.json names it. | Subjects and Methods, Stimuli and Procedure: "All photographs were of the same size (13.22 degrees [visual angle] high"<br>Subjects and Methods, Stimuli and Procedure: "19.39 degrees wide) and were presented in the center of the screen." |

### Game model limits

The model has no setting for the size of the pictures shown, which the study fixes as a visual angle (a proposed setting, stimulus_size). The rule answers describe only the report after the blocks, the ratings of the four pictures. The silent count of frame-color changes, which keeps attention off the pictures, is in the combined game and the procedure, not in these answers.

### Notes

Not stated in the paper: the exact instructions (in particular whether participants were told anything about the pictures), the order of the deviants within the sequence and whether deviants could follow each other, whether the 1000 ms interval is offset-to-onset, practice, payment, who recorded the spoken counts, any feedback on the counts, how the ratings were collected, and whether the positive deviant was one photograph per gender (it is an opposite-gender nude, so it differed between men and women). The paper says 378 presentations in 9 blocks of 43, which would be 387; one of the numbers is wrong. Recording is said to be by a 60-electrode array in the abstract and 58 scalp electrodes in the methods (the two mastoids make 60). No dataset was read. Timing: stimulus duration 200 ms; between stimuli 1000 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Visual passive oddball with emotional deviant pictures and a frame-color counting task: 1 answers are still `assumed`
- Visual passive oddball with emotional deviant pictures and a frame-color counting task: 6 differences from the base form of hedtsk_mismatch_negativity
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   rule report_after: 'rating', catalog 'none'
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   facet stimulus_modality: ['visual'], catalog ['auditory']
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   facet stimulus_type: ['pictures'], catalog ['tones']
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   facet task_io_device: ['computer_screen'], catalog ['headphones']
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Visual passive oddball with emotional deviant pictures and a frame-color counting task:   combined_with: [('respond_to_rule', 'throughout')], catalog [('experience_passively', 'throughout')]
