# Gifford et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Gifford, A. T., Dwivedi, K., Roig, G., &amp; Cichy, R. M. (2022). A large and rich EEG dataset for modeling human visual object recognition. NeuroImage, 264, 119754.

**Paper:** DOI [10.1016/j.neuroimage.2022.119754](https://doi.org/10.1016/j.neuroimage.2022.119754); [full text read](https://doi.org/10.1016/j.neuroimage.2022.119754)

**Datasets:** NEMAR [nm000232](https://nemar.org/dataset/nm000232); OSF [3jk45](https://osf.io/3jk45/)

**Model file:** `data/paper_models/gifford_2022_large_rich_eeg.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the paper: the text refers to Supplementary Figs. 1-13 (ERPs of all participants and further analyses). The methods of the task are in the paper itself.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000232 (THINGS-EEG2 converted to BIDS): session layout, task labels, events columns and trial_type levels.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv of NEMAR dataset nm000232: age, sex and number of sessions of the 10 participants.

**Tasks modeled:** RSVP of object images with target detection (dataset labels train and test), Resting state with central fixation (dataset label rest)

## Session structure

**recording session (four per participant).** Each participant came for four equivalent EEG sessions. A session opened with five minutes of rest with fixation, then 19 runs of about 5 minutes of rapid image streams with target detection (4 runs of the 200 test images, then 15 runs of half of the training images), and closed with another five minutes of rest.

**Order of the parts:** fixed. Methods, 2.3 Experimental paradigm: "All 10 participants completed four equivalent experimental sessions" Methods, 2.3 Experimental paradigm: "One session comprised 19 runs, all lasting around 5 m. In each of the first 4 runs we showed participants the 200 test image conditions through 51 rapid serial sequences of 20 images" Methods, 2.3 Experimental paradigm: "In each of the following 15 runs we showed 8270 training image conditions (half of all the training image conditions, as different halves were shown on different sessions) through 56 rapid serial sequences of 20 images" Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements." The paper puts the test runs first and the training runs after them in every session, and the rest recordings at the beginning and the end, so the order is fixed. Breaks between runs are not described.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | resting state with fixation, before the runs | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 5 minutes; fixate a bull's eye on a gray background, blink as little as possible, do not move. The paper did not analyze these data. |
| 2 | test runs | modeled below: **RSVP of object images with target detection (dataset labels train and test)** | 4 runs of about 5 minutes, each 51 sequences of 20 images drawn from the 200 test images. |
| 3 | training runs | modeled below: **RSVP of object images with target detection (dataset labels train and test)** | 15 runs of about 5 minutes, each 56 sequences of 20 images; together they show the half of the training images assigned to the session. |
| 4 | resting state with fixation, after the runs | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 5 minutes, as at the start. |

## RSVP of object images with target detection (dataset labels train and test)

While keeping their eyes on a bull's eye in the middle of the screen, the participant watches streams of 20 photographs of objects on natural backgrounds, five per second. After each stream they blink and then press a key to say whether a picture of the Toy Story character Buzz Lightyear was in it.

**In the study:** The only task of the study, run in four sessions per participant; test runs and training runs differ in which images are shown, how often they repeat, and the number of sequences per run (51 or 56); the 4 test runs come first in every session.

**In the dataset:** [nm000232](https://nemar.org/dataexplorer/detail?dataset_id=nm000232) `train`, [nm000232](https://nemar.org/dataexplorer/detail?dataset_id=nm000232) `test`

### Relation to the catalog

**New task.** Viewing a very large set of object photographs in rapid streams so that the EEG response to each image can be modeled; no catalog task has this as its procedure. Nearest: hedtsk_face_processing (faces vs objects), whose inclusion test is about face-selective responses; and hedtsk_rapid_serial_visual_presentation, whose inclusion test (a rapid stream, targets among distractors) the detection job meets. Since 2026-12-21 the model takes that job as the game (respond_to_rule), so the closest form is hedvar_rapid_serial_visual_presentation__rapid_scene_categorization (presence of a target reported once per stream), with object photographs instead of scenes and a keypress after every stream; the study drops the target trials from all analysis. Proposed new task: rapid serial viewing of object images for neural encoding (THINGS-style).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods, 2.3 Experimental paradigm: "The experiment consisted in a RSVP paradigm (Intraub, 1981; Keysers et al., 2001; Grootswagers et al., 2019) with an orthogonal target detection task to ensure participants paid attention to the visual stimuli (Fig. 1C)."<br>Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>The participant's instructed job is to watch each stream for a picture of Buzz Lightyear and report after the stream whether one appeared. Watching for and picking out a target is responding to a rule, so the game is respond_to_rule; the object images, whose EEG responses the study models, are the watched material and not a game. Recoded 2026-12-21 from experience_passively with this job as a combined respond_to_rule game, by the decided rule that a participant told to watch and pick out certain things plays respond_to_rule and the watched material is not a game (MODEL.md; Kay, 2026-12-21). |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods, 2.3 Experimental paradigm: "The experiment consisted in a RSVP paradigm (Intraub, 1981; Keysers et al., 2001; Grootswagers et al., 2019) with an orthogonal target detection task to ensure participants paid attention to the visual stimuli (Fig. 1C)."<br>The paper does not treat the object images around a target as competing with it. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Nothing announces a target. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Each image is judged against the one target class, which does not change. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a> | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>No response is made during the stream; whether a target appeared is reported once after it. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Say whether the target appeared. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>The participants were told the target. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, 2.3 Experimental paradigm: "The images were presented in a pseudo-randomized order, and a target image appeared in 6 sequences per run."<br>The same target throughout. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-rapid-stream">rapid stream</a> | stated | Methods, 2.3 Experimental paradigm: "each of the 20 images was presented centrally with a visual angle of 7° for 100 ms and a stimulus onset asynchrony (SOA) of 200 ms"<br>Twenty images at five per second at one place. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | stated | Methods, 2.3 Experimental paradigm: "The images were presented in a pseudo-randomized order, and a target image appeared in 6 sequences per run."<br>A target appears in 6 of the 56 sequences of a run. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>The participant says whether the target was in the stream. Whether no target is reported by a second key or by no press is not stated. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | inferred | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>The stream is the item that is answered, as in the catalog's Rapid Serial Visual Presentation Task. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Asked once after each stream of 20 images. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, 2.1 Participants: "They all provided informed written consent and received monetary reimbursement."<br>The reimbursement is payment for taking part, not a motivator. No reward tied to performance is mentioned, so instructions only is taken. |
| Phases | none | inferred | The test runs and the training runs are the same game with different images; the split into training and test partitions is for fitting and evaluating encoding models, not a learning phase for the participant. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, 2.3 Experimental paradigm: "to ensure participants paid attention to the visual stimuli"<br>No sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | stated | Methods, 2.2 Stimuli: "All images came from THINGS (Hebart et al., 2019), a database of 12 or more images of objects on a natural background for each of 1854 object concepts"<br>Methods, 2.2 Stimuli: "as task-relevant target stimuli we used 10 different images of the ... character Buzz Lightyear."<br>Images of objects on a natural background, and images of a cartoon character as targets, are pictures of things. The object is the subject of each image, not a place, so scenes is not given. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | inferred | Methods, 2.3 Experimental paradigm: "then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Methods, 2.3 Experimental paradigm: "A central bull’s eye fixation target (Thaler et al., 2013) was present on the screen throughout the entire experiment"<br>The screen is named, and Psychtoolbox ran the presentation. The paper says the answer is given by a keypress without naming the device (the dataset README speaks of a button); keys_or_buttons covers it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | inferred | Methods, 2.3 Experimental paradigm: "Every rapid serial sequence started with 750 ms of blank screen, then each of the 20 images was presented centrally with a visual angle of 7° for 100 ms and a stimulus onset asynchrony (SOA) of 200 ms, and it ended with another 750 ms of blank screen."<br>Methods, 2.3 Experimental paradigm: "In each of the first 4 runs we showed participants the 200 test image conditions"<br>Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Each sequence runs on fixed timing whatever the participant does. The response window is 'up to 2 s'; whether a keypress ends it early is not said. The test images and the training images are shown in separate runs, but that split is a partition for the analysis and not a condition for the participant, so blocked_trials is not coded. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | inferred | Methods, 2.1 Participants: "Ten healthy adults (mean age 28.5 years, SD = 4; 8 female, 2 male) participated"<br>Discussion, 4.8 Dataset limitations: "our participants’ sample is biased towards young adults"<br>participants.tsv, age column (source: dataset participants)<br>The paper gives a mean of 28.5 years with SD 4 and no range. participants.tsv gives ages 24 to 34, so five of the ten are over 30; adults is taken from the dataset file only. |

### Settings and material

**Material:** Square photographs from the THINGS database of single objects on natural backgrounds, shown at 500 x 500 pixels and 7 degrees of visual angle: 16,540 training images (10 per object concept for 1654 concepts) and 200 test images (1 per concept for 200 other concepts), with the concepts of the two sets balanced over 27 higher-level categories; 10 images of Buzz Lightyear as targets; a bull's eye fixation target throughout.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 5 | images per second | inferred | Methods, 2.3 Experimental paradigm: "a stimulus onset asynchrony (SOA) of 200 ms"<br>README.md, Overview: "using rapid serial visual presentation (RSVP) at 5 Hz" (source: dataset readme)<br>One image every 200 ms is five per second; the dataset README states 5 Hz. |
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 20 | images per sequence | stated | Fig. 1 caption: "The paradigm consisted of rapid serial sequences of 20 images." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 6 of 51 sequences per test run, 6 of 56 per training run | sequences with a target | stated | Methods, 2.3 Experimental paradigm: "The images were presented in a pseudo-randomized order, and a target image appeared in 6 sequences per run."<br>About one sequence in nine holds a target. How many target images such a sequence holds is not said. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 4 test runs x 51 sequences x 20 images = 4080 and 15 training runs x 56 sequences x 20 images = 16,800 per session; 82,160 image trials per participant kept for analysis | image trials | stated | Methods, 2.3 Experimental paradigm: "for a total of 4 test runs × 51 sequences per run × 20 images per sequence = 4080 image trials."<br>Methods, 2.3 Experimental paradigm: "for a total of 15 training runs × 56 sequences per run × 20 images per sequence = 16,800 image trials."<br>Results, 3.1: "for a total of 82,160 image trials per participant over the course of four sessions." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | each training image 4 times, each test image 80 times, over the four sessions | presentations | stated | Results, 3.1: "We presented each training image condition 4 times and each test image condition 80 times" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | around 5 | min per run | stated | Methods, 2.3 Experimental paradigm: "One session comprised 19 runs, all lasting around 5 m." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 4 sessions of 19 runs each | sessions | stated | Methods, 2.3 Experimental paradigm: "All 10 participants completed four equivalent experimental sessions"<br>Methods, 2.3 Experimental paradigm: "One session comprised 19 runs, all lasting around 5 m." |

### Combined games

- hold state, throughout. Gaze constantly at the central bull's eye present throughout the experiment; blink or move only in the response window after each stream.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant keeps their eyes on a bull's eye in the middle of the screen for the whole run. | stated | Methods, 2.3 Experimental paradigm: "A central bull’s eye fixation target (Thaler et al., 2013) was present on the screen throughout the entire experiment, and we asked participants to constantly gaze at it." |
| 2 | Each sequence starts with 750 ms of blank screen. | stated | Methods, 2.3 Experimental paradigm: "Every rapid serial sequence started with 750 ms of blank screen" |
| 3 | Twenty object photographs appear one after another in the centre, each for 100 ms, one every 200 ms; in some sequences a picture of Buzz Lightyear appears. | stated | Methods, 2.3 Experimental paradigm: "each of the 20 images was presented centrally with a visual angle of 7° for 100 ms and a stimulus onset asynchrony (SOA) of 200 ms"<br>Methods, 2.3 Experimental paradigm: "The images were presented in a pseudo-randomized order, and a target image appeared in 6 sequences per run." |
| 4 | The sequence ends with another 750 ms of blank screen. | stated | Methods, 2.3 Experimental paradigm: "and it ended with another 750 ms of blank screen." |
| 5 | Within up to 2 s the participant first blinks (or moves) and then presses a key to say whether Buzz Lightyear appeared in the sequence. | stated | Methods, 2.3 Experimental paradigm: "After every rapid sequence there were up to 2 s during which we instructed participants to first blink (or make any other movement) and then report, with a keypress, whether the target image of Buzz Lightyear appeared in the sequence."<br>Methods, 2.3 Experimental paradigm: "This reduced the chances of eye blinks and other artifacts during the image presentations." |
| 6 | A run is 51 sequences (test runs) or 56 sequences (training runs) and lasts about 5 minutes. | stated | Methods, 2.3 Experimental paradigm: "One session comprised 19 runs, all lasting around 5 m."<br>Methods, 2.3 Experimental paradigm: "through 56 rapid serial sequences of 20 images" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Image: 16,740 object images (16,540 training images of 1654 concepts, 200 test images of 200 other concepts), spanning 27 higher-level categories | stated | Methods, 2.2 Stimuli: "we pseudo-randomly divided the 1854 object concepts into non-overlapping 1654 training (Fig. 1A) and 200 test (Fig. 1B) concepts under the constraint that the same proportion of the 27 higher-level categories had to be kept in both partitions."<br>Methods, 2.2 Stimuli: "We then selected ten images for each training partition concept and one image for each test partition concept" |
| Image partition: training (4 repetitions, half of the images per session) or test (80 repetitions, all in every session), in separate runs | stated | Results, 3.1: "We presented each training image condition 4 times and each test image condition 80 times"<br>Methods, 2.3 Experimental paradigm: "In each of the following 15 runs we showed 8270 training image conditions (half of all the training image conditions, as different halves were shown on different sessions)" |
| Sequence: with a Buzz Lightyear target, without | stated | Methods, 2.3 Experimental paradigm: "a target image appeared in 6 sequences per run." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG response to each non-target image (epoch -200 to 800 ms, 17 occipital and parietal channels in the analysis) | stated | Methods, 2.4 EEG recording and preprocessing: "We epoched the continuous EEG data into trials ranging from 200 ms before stimulus onset to 800 ms after stimulus onset"<br>Methods, 2.4 EEG recording and preprocessing: "All trials containing target stimuli were not analyzed further" |
| Target detection accuracy | stated | Results, 3.1: "The participants performed the target detection task well above chance (mean accuracy = 99.55%, SD = 0.41, P &lt; 0.05, one-sample one-sided t-test)" |
| How well encoding models built on deep neural networks predict the EEG responses to the test images (correlation, pairwise decoding, zero-shot identification) | stated | Methods, 2.5 DNN models used: "We built linearizing encoding models ... of EEG visual responses using four different DNNs" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Title: "A large and rich EEG dataset for modeling human visual object recognition" |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The EEG responses analyzed are the visual responses to each image, from 60 ms after onset. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Methods, 2.3 Experimental paradigm: "with an orthogonal target detection task to ensure participants paid attention to the visual stimuli"<br>The cover job keeps attention on runs of about 5 minutes of rapid streams with rare targets; the paper does not analyze attention. |

### Participants and recording

**Participants:** n = 10. Ten healthy adults (8 female, 2 male), mean age 28.5 years (SD 4), with normal or corrected-to-normal vision; paid for taking part. participants.tsv gives ages 24-34.

**Recorded:** EEG (64 channels, 1000 Hz)

### Game model limits

The rule answers describe the target-detection job. What the study measures, the EEG response to each of the object images, which are judged only as not-targets, is said in the measurements and the material, not in the rule answers.

### Notes

Not stated in the paper: the wording of the instructions, whether the keypress after a stream is made on every stream (two keys, yes or no) or only when a target was seen, the response device, how many target images a target sequence holds and where in the stream, what is on the screen in the 100 ms between images, whether a keypress ends the 2-s window, practice, breaks between runs, and feedback. The supplement (figures only, by its citations) was not read. Dataset files that differ from the paper: README.md lines 14-16 give 5 training runs of about 3,360 trials and 1 test run of about 4,080 trials per session, where the paper has 15 training runs of 1120 image trials and 4 test runs of 1020 (the totals agree, so the dataset probably joins the runs); README.md line 15 says the training runs of a session cover about 16,540 unique images, where the paper shows half of them (8270) per session; README.md line 19 gives about 32,540 training trials per subject, where the paper has 16,540 x 4 = 66,160 kept (67,200 shown); README.md line 28 gives an online band-pass of 0.01-100 Hz, where the paper has 0.1-100 Hz; README.md line 36 describes rest with a fixation cross, where the paper has a bull's eye on a gray background; README.md line 58 describes a target as a random catch trial on which the subject must press a button, where the paper has a keypress report after every stream of whether the target appeared. .nemar/metadata.json line 6 repeats the run counts and the 0.01-100 Hz band-pass of the README. participants.tsv agrees with the paper (mean 28.5, 8 F and 2 M). Timing: stimulus duration 100 ms; onset to onset 200 ms; between stimuli 100 ms; response deadline up to 2 s after each sequence.

## Resting state with central fixation (dataset label rest)

The participant looks at a bull's eye in the middle of a gray screen for five minutes, blinking as little as possible and keeping still, while EEG is recorded; this is done at the start and at the end of each session.

**In the study:** Five minutes at the beginning and at the end of each of the four recording sessions.

**In the dataset:** [nm000232](https://nemar.org/dataexplorer/detail?dataset_id=nm000232) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** The paper calls it resting state and gaze is not monitored, so it is the Rest Task and not the Fixate Task, although the participants were instructed to fixate the target; five minutes, at the start and end of each session.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>The participants were instructed to fixate the target, blink little and not move, and had nothing to answer; keeping that state is the whole job, which is Hold a state. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; payment for taking part is not a motivator. |
| Phases | none | none | inferred | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>One unbroken five-minute recording; no phase of the vocabulary applies. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>The participant looks at a fixation target presented on a gray background. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | open (not compared) | inferred | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>The bull's eye is the target the participant is told to fixate, so it is the material of the task, as in the catalog's Fixate Task. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | inferred | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>The target is presented on a gray background, which is taken to be the screen used for the image streams. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements."<br>One unbroken five-minute recording with no trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | inferred | Methods, 2.1 Participants: "Ten healthy adults (mean age 28.5 years, SD = 4; 8 female, 2 male) participated"<br>Discussion, 4.8 Dataset limitations: "our participants’ sample is biased towards young adults"<br>participants.tsv, age column (source: dataset participants)<br>The paper gives a mean of 28.5 years with SD 4 and no range. participants.tsv gives ages 24 to 34, so five of the ten are over 30; adults is taken from the dataset file only. |

### Settings and material

**Material:** A central bull's eye fixation target on a gray background.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | At the start of the session, the participant fixates a central bull's eye on a gray background for five minutes, blinking as little as possible and making no facial or bodily movements. | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements." |
| 2 | The same recording is made again at the end of the session. | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Position in the session: beginning, end | stated | Methods, 2.3 Experimental paradigm: "Additionally, we collected five minutes of resting state data at the beginning and end of each of the four recording sessions, where we instructed participants to fixate a central bull’s eye fixation target presented on a gray background, to blink as little as possible, and to refrain from other facial or bodily movements." |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (not analysed in the paper) | stated | Methods, 2.3 Experimental paradigm: "We did not further preprocess or analyze this data." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |

### Participants and recording

**Participants:** n = 10. Ten healthy adults (8 female, 2 male), mean age 28.5 years (SD 4), with normal or corrected-to-normal vision; paid for taking part. participants.tsv gives ages 24-34.

**Recorded:** EEG (64 channels, 1000 Hz)

### Notes

The entry is matched to hedtsk_rest although the participants were instructed to fixate the target: an eyes-open rest with a fixation mark, called resting state and with gaze not monitored, is the Rest Task. Dataset disagreement: README.md line 36 describes task-rest as eyes open with a fixation cross; the paper says a bull's eye fixation target. The paper is followed. Not stated: whether gaze was monitored.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- RSVP of object images with target detection (dataset labels train and test): 1 answers are still `assumed`
- Resting state with central fixation (dataset label rest): 1 answers are still `assumed`
- Resting state with central fixation (dataset label rest): 0 differences from the base form of hedtsk_rest
- Resting state with central fixation (dataset label rest): no session places this task
