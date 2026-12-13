# Gregory et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Gregory, S. E. A., Wang, H., &amp; Kessler, K. (2022). EEG alpha and theta signatures of socially and non-socially cued working memory in virtual reality. Social Cognitive and Affective Neuroscience, 17(6), 531-540.

**Paper:** DOI [10.1093/scan/nsab123](https://doi.org/10.1093/scan/nsab123); [full text read](https://doi.org/10.1093/scan/nsab123)

**Datasets:** NEMAR [on003702](https://nemar.org/dataexplorer/detail?dataset_id=on003702); OpenNeuro [ds003702](https://openneuro.org/datasets/ds003702)

**Model file:** `data/paper_models/gregory_2021_eeg_alpha_theta.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper (advance access 2021); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary materials at SCAN online: avatar creation and ratings, the programming error, ERP predictions, and the methods of Experiment 2. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on003702 (OpenNeuro ds003702): task description, event codes and trial information.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv of dataset on003702: age, handedness and gender of 47 participants.

**Tasks modeled:** Socially and non-socially cued working memory task in virtual reality, Socially and non-socially cued item-presence memory task (online)

## Session structure

**Experiment 1 session (EEG in virtual reality).** One session: five familiarization trials while the headset is fitted, EEG set-up, then the task with one cue type (10 practice and 112 trials, breaks encouraged every 28 trials), an enforced break, and the task with the other cue type (10 practice and 112 trials). Which cue type came first was counterbalanced across participants.

**Order of the parts:** counterbalanced. Method, Procedure: "A 5-trial familiarization session preceded the main experiment during which the HMD was configured prior to EEG set up." Method, Procedure: "cue condition was counterbalanced such that participants saw either the social avatar or the non-social stick condition first and all trials were completed before seeing the other cue condition." Method, Procedure: "For both cue types there were 10 practice trials and 112 experimental trials." Method, Procedure: "Breaks were encouraged every 28 trials and an enforced break was taken between the two cue type sessions." Method, Procedure: "Participants could remove the HMD during breaks." The two cue-type blocks are counterbalanced; the familiarization comes first.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | familiarization trials | not modeled here | 5 trials, while the headset was configured and before EEG set-up; the cue type used is not stated. |
| 2 | practice trials with the first cue type | not modeled here | 10 trials. |
| 3 | cued working memory task with the first cue type (avatar or stick) | modeled below: **Socially and non-socially cued working memory task in virtual reality** | 112 trials; breaks encouraged every 28 trials, the headset could be removed. |
| 4 | enforced break between cue types | not modeled here | The headset could be removed; duration not stated. |
| 5 | practice trials with the second cue type | not modeled here | 10 trials. |
| 6 | cued working memory task with the second cue type | modeled below: **Socially and non-socially cued working memory task in virtual reality** | 112 trials. |

**Avatar rating study (separate online sample).** 61 people online, not the EEG participants, rated the avatars on personality traits and on anthropomorphism, animacy and likeability; a robot avatar was also rated. Details are in the supplement, not read.

**Order of the parts:** not stated. Method, Stimuli, Human avatar cue: "Avatars were independently rated (n = 61, online study; see Supplementary materials) for human personality traits (Oosterhof and Todorov, 2008), anthropomorphism, animacy and likeability (Bartneck et al., 2009)." Only the rating scales are named in the paper.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | rating the avatars on trait and Godspeed scales | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 9-point scales (Table 1). |

**Experiment 2 (online follow-up, separate sample).** 60 participants online did a simpler memory task with the same two cues: after encoding five items, they said whether a probe item had been one of them. The rest of its methods are in the supplement, not read; the task is modeled from the paper's own description.

**Order of the parts:** not stated. Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)." Results, Behavioural: "This 60-participant study replicated the status memory effects" The paper gives the test form (say whether a probe item was one of the five studied), the set size (five), the two cues, cue validity and the measure (presence accuracy); the other details are in the supplement, so the task entry marks them assumed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | cued item-presence memory task (gaze or stick cue, five items, one probe) | modeled below: **Socially and non-socially cued item-presence memory task (online)** | Modeled from the Results, the Discussion and the Fig. 2 caption; the methods in the supplement were not read, so the number of trials and the order of conditions are not known. |

## Socially and non-socially cued working memory task in virtual reality

In a virtual environment seen through a headset, an avatar (or a stick) looks at the participant and then turns to one side of a table; four kitchen items appear briefly on that side or the other, and the participant, told to ignore the cue, remembers where each item was and what state it was in. After a short blank, one item reappears in grey at its old place or another item's place and the participant answers same or different; then a written question asks about one item's state, answered yes or no; feedback follows each answer.

**In the study:** Experiment 1, the EEG study in virtual reality; the same task was run once with the avatar cue and once with the stick cue, in counterbalanced order.

**In the dataset:** [on003702](https://nemar.org/dataexplorer/detail?dataset_id=on003702) (no task label)

### Relation to the catalog

**New variant of [Change Detection Task](../tasks/hedtsk_change_detection.md).** The location test is like Single-Probe Change Detection (one item reappears and is judged same or different), but here the change is in the item's location, a status question about one item follows, and a non-predictive gaze or stick cue precedes the items, as in a Posner cueing task (hedtsk_posner_spatial_cueing) whose target is the memory display rather than something to respond to.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | stated | Introduction: "Participants were asked to remember multidimensional (i.e. Baddeley, 2010) location and status information about the four presented items."<br>Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>Four items are taken in, held over a blank interval and then tested; the cue before them calls for no response. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | inferred | Method, Procedure: "Four items were presented for encoding (500 ms) in four of the six possible locations (Figure 1C) on either the valid or invalid side."<br>Each trial shows its own set of four items once and tests it once; nothing is studied again. |
| Rule: *Is a judgment about one's own memory added?* | <a href="../tasks/vocabulary.html#rule-study-then-test-inserted-judgment-none">none</a> (default) | none | inferred | No judgment about the participant's own memory is described. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>The maintenance interval is blank. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>The four items go away, a blank interval follows, and then the probes come. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | seconds | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>The location probe follows the items after a 1000-ms blank; the status question follows the location response, so it is held a few seconds at most. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>** | items (differs) | stated | Introduction: "Participants were asked to remember multidimensional (i.e. Baddeley, 2010) location and status information about the four presented items."<br>Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>Each item is to be remembered with where it was (location) and with its state (status), and the location probe tests where it was presented. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | remember all | stated | Introduction: "Participants were asked to remember multidimensional (i.e. Baddeley, 2010) location and status information about the four presented items."<br>The paper says participants were asked to remember the location and status of all four items. The instruction to ignore the cue concerns the cue, not the studied items, so no remember-or-forget cue applies. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | inferred | Method, Procedure: "Participants were instructed that the cue was not informative and should be ignored."<br>Fig. 1 caption: "The experiment was a free viewing experiment; thus, participants could move their eyes as they wished."<br>The items are viewed freely for 500 ms with no other job; the cue before them is to be ignored and calls for no response. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-same-changed">same changed</a> (nearest value) | same changed | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>Method, Procedure: "Participants responded with a button press and received accuracy feedback."<br>Method, Procedure: "Next, the status of an item at encoding was probed using text ... and participants responded with a button press and received feedback."<br>Each trial has two tests. The first, a single greyscale item shown at its own or another item's former location, is a same-or-changed judgment about where the item was, which same_changed covers. The second, a written yes-or-no question about the state of one item (was the bowl full), is not covered by any value: it is not old_new (the item is not judged studied or not), not same_changed (no display is compared), and not cued_recall (nothing is recalled and produced). Nor is it source_attribution, which asks about the context an item was studied in (a list, a voice, a location), while the status question asks about a feature of the item itself. The value takes the first test; the gap is named in not_in_vocabulary. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Method, Participants: "We recruited 49 participants [33 females, 16 males, mean age 21 years (s.d. = 3.1, range 18...32), 3 left-handed] from Aston university for payment"<br>Participants were paid by the hour or given course credit for taking part, which is not a motivator. Nothing is won or lost on a trial and no emphasis on speed or accuracy is reported; the accuracy feedback is recorded under the feedback facet. |
| Phases | none | none | inferred | The familiarization and practice trials are parts of the session, not phases of the game; nothing is learned in one phase and tested in another. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Method, Apparatus: "Participants viewed the study through the Oculus Rift S PC-Powered VR Gaming Head-Mounted Display (HMD) and responded using a touch controller."<br>Everything described is seen in the headset. The paper does not say what form the accuracy feedback took; it is taken to be visual, since no sound is mentioned. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | shapes (differs) | stated | Method, Stimuli, Human avatar cue: "Four male and four female identities with neutral facial expressions and plain grey clothing were created"<br>Introduction: "(bowl, plate, cup and teapot) appeared on the left or right side of a table below the cue."<br>Abstract: "In a virtual environment realistic human-avatars dynamically looked to the left or right side of a table."<br>Method, Procedure: "Next, the status of an item at encoding was probed using text ... and participants responded with a button press and received feedback."<br>Method, Stimuli, Non-social stick cue: "Created in Unity as a cylindrical game object which extended to a similar distance from the participant and table as the avatars"<br>The cues are computer-rendered 3D avatars, whose face and eyes do the cueing, and a rendered stick; the items are rendered 3D kitchen objects on a table in a virtual environment; the status question is written text. faces (human faces, in any format) and text fit exactly. scenes, renderings of a place, fits the rendered setting, although the paper describes only a virtual environment and a table, not a room. pictures, which includes renderings of things, covers the kitchen objects and the stick cue. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | stated | Abstract: "In a virtual environment realistic human-avatars dynamically looked to the left or right side of a table."<br>Introduction: "Presented using a head-mounted display, 3D avatars looked up to engage the participant in eye contact before looking down to the left or right."<br>The avatar is a depicted person who makes eye contact and then turns head and eyes; the participant's job is about the objects, not the avatar, so explicit_social_task does not apply, and the avatar is not a partner, so social_interaction does not apply. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>** | keys or buttons, computer screen (differs) | stated | Method, Apparatus: "Participants viewed the study through the Oculus Rift S PC-Powered VR Gaming Head-Mounted Display (HMD) and responded using a touch controller." |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Method, Procedure: "cue condition was counterbalanced such that participants saw either the social avatar or the non-social stick condition first and all trials were completed before seeing the other cue condition."<br>Method, Design: "Within-subjects independent variables were cue type (avatar and stick) and cue-target validity (50% valid and 50% invalid) pseudorandomised."<br>Cue type is run in two blocks, one after the other; valid and invalid trials are mixed within each block (pseudorandomised). Pacing is neither of the listed forms: the timing up to the probe is fixed, but there is no response deadline, so a trial waits for the responses; the paper does not say the participant starts each trial. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Method, Procedure: "Participants responded with a button press and received accuracy feedback."<br>Method, Procedure: "Next, the status of an item at encoding was probed using text ... and participants responded with a button press and received feedback."<br>Feedback on accuracy follows each of the two responses. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | open (not compared) | stated | Abstract: "In a virtual environment realistic human-avatars dynamically looked to the left or right side of a table."<br>Method, Apparatus: "Participants viewed the study through the Oculus Rift S PC-Powered VR Gaming Head-Mounted Display (HMD) and responded using a touch controller." |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | young adults (not compared) | stated | Method, Participants: "We recruited 49 participants [33 females, 16 males, mean age 21 years (s.d. = 3.1, range 18...32), 3 left-handed] from Aston university for payment"<br>The age range was 18 to 32 with a mean of 21, so a few participants fall in the adult band; nothing says the task was adapted for any group. |

### Settings and material

**Material:** Four rendered kitchen items (bowl, cup, plate, teapot), each in one of two states, shown in colour on one side of a virtual table and probed in greyscale, below a cue that is either a human avatar (eight identities) or a cylindrical stick.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 | items | stated | Method, Procedure: "Four items were presented for encoding (500 ms) in four of the six possible locations (Figure 1C) on either the valid or invalid side." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 | % valid cues | stated | Method, Design: "Within-subjects independent variables were cue type (avatar and stick) and cue-target validity (50% valid and 50% invalid) pseudorandomised."<br>Method, Design: "Per cue type there were 56 valid and 56 invalid trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 112 per cue type (56 valid, 56 invalid), 224 in all, plus 10 practice trials per cue type and 5 familiarization trials | trials | stated | Method, Design: "Per cue type there were 56 valid and 56 invalid trials."<br>Method, Procedure: "For both cue types there were 10 practice trials and 112 experimental trials."<br>Method, Procedure: "A 5-trial familiarization session preceded the main experiment during which the HMD was configured prior to EEG set up." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation cross is shown for 1000 ms. | stated | Method, Procedure: "a fixation cross was presented for 1000 ms (inter-trial interval) and then replaced by the cue looking/pointing at the table (1500 ms)." |
| 2 | The cue appears - a human avatar above the table, or a stick - looking or pointing down at the table for 1500 ms. | stated | Method, Procedure: "a fixation cross was presented for 1000 ms (inter-trial interval) and then replaced by the cue looking/pointing at the table (1500 ms)."<br>Introduction: "(bowl, plate, cup and teapot) appeared on the left or right side of a table below the cue." |
| 3 | The cue turns to look or point at the participant (500 ms), holds there for 1000 ms (eye contact with the avatar), then turns to the left or right side of the table (500 ms); it stays in view for the rest of the trial. | stated | Method, Procedure: "The cue then looked/pointed at the participant (transition 500 ms) and after 1000 ms pointed/looked to the left or right"<br>Introduction: "Presented using a head-mounted display, 3D avatars looked up to engage the participant in eye contact before looking down to the left or right."<br>Fig. 1 caption: "the cue remained on screen for the entire trial" |
| 4 | 500 ms after the cue starts to turn, four kitchen items (bowl, plate, cup, teapot) appear in colour for 500 ms in four of six places on one side of the table, the cued side or the other one; each item is in one of two states (full or empty, bitten or whole, cracked or not). The participant was told the cue is not informative and should be ignored, and remembers where each item was and what state it was in. | stated | Method, Procedure: "targets were then presented [stimulus onset asynchrony (SOA) 500 ms, calculated from the moment the cue began to shift]."<br>Method, Procedure: "Four items were presented for encoding (500 ms) in four of the six possible locations (Figure 1C) on either the valid or invalid side."<br>Method, Procedure: "Participants were instructed that the cue was not informative and should be ignored."<br>Method, Stimuli, Targets: "the cup and bowl were presented either empty or full by adding coffee/soup, the plate contained a pastry"<br>Method, Stimuli, Targets: "that was bitten or whole and the teapot was presented cracked or not cracked." |
| 5 | A blank interval of 1000 ms follows. | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)." |
| 6 | One item reappears in greyscale, either where it was or where another item was; the participant presses a button to answer and gets feedback on accuracy. | stated | Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)."<br>Method, Procedure: "Participants responded with a button press and received accuracy feedback."<br>Method, Stimuli, Targets: "Items were presented in colour at encoding and greyscale at retrieval to avoid colour matching." |
| 7 | A written yes-or-no question asks about the state of one item (for example, whether the bowl had soup in it), possibly a different item from the one just probed; the participant presses a button and gets feedback. There is no time limit on either response. | stated | Method, Procedure: "Next, the status of an item at encoding was probed using text ... and participants responded with a button press and received feedback."<br>Method, Design: "Further controlled variables were probe-item location (same/different, 50% each) and correct answer to status question (yes/no, 50% each)."<br>Method, Design: "It was possible for location and status questions to probe memory for different items."<br>Method, Procedure: "The experiment was a free-viewing study and there was no response-window cut-off." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Cue type: human avatar (gaze and head turn), stick (non-social control); run in separate counterbalanced blocks | stated | Method, Design: "Within-subjects independent variables were cue type (avatar and stick) and cue-target validity (50% valid and 50% invalid) pseudorandomised."<br>Method, Procedure: "cue condition was counterbalanced such that participants saw either the social avatar or the non-social stick condition first and all trials were completed before seeing the other cue condition." |
| Cue validity: items on the cued side (valid), items on the other side (invalid); 50% each, non-predictive | stated | Method, Design: "Within-subjects independent variables were cue type (avatar and stick) and cue-target validity (50% valid and 50% invalid) pseudorandomised."<br>Method, Procedure: "Participants were instructed that the cue was not informative and should be ignored." |
| Location probe: item at its own location (same), at another item's location (different); 50% each | stated | Method, Design: "Further controlled variables were probe-item location (same/different, 50% each) and correct answer to status question (yes/no, 50% each)."<br>Method, Procedure: "After a blank maintenance interval (1000 ms) a probe item was shown in greyscale either in the location in which it was initially presented, or in a different location (occupied previously by another object)." |
| Correct answer to the status question: yes, no; 50% each | stated | Method, Design: "Further controlled variables were probe-item location (same/different, 50% each) and correct answer to status question (yes/no, 50% each)." |
| Side of the items and direction of the cue: left, right; balanced | stated | Method, Design: "Additionally, we pseudorandomised equally whether items appeared to the left or right and whether the cues looked left or right." |
| Avatar identity (four male, four female), item locations, probed item and status question: randomised | stated | Method, Design: "The computer programme randomised (simple randomisation) avatar identity, item location (six possible locations), probe item for location and probe question for status."<br>Method, Stimuli, Human avatar cue: "Four male and four female identities with neutral facial expressions and plain grey clothing were created" |

| Measurement | Basis | Evidence |
|---|---|---|
| Location accuracy (percent correct) | stated | Data analysis and results, Behavioural data: "instead percent accuracy was used."<br>Data analysis and results, Behavioural data: "Repeated-measures analyses of variance (ANOVAs) were conducted on percent accuracy separately for the location and status data with cue type (social and non-social) and cue validity (valid and invalid) as within-subjects variables." |
| Status accuracy (percent correct) | stated | Data analysis and results, Behavioural data: "instead percent accuracy was used."<br>Data analysis and results, Behavioural data: "Repeated-measures analyses of variance (ANOVAs) were conducted on percent accuracy separately for the location and status data with cue type (social and non-social) and cue validity (valid and invalid) as within-subjects variables." |
| EEG time-frequency power in the alpha (8-12 Hz) and theta (3-7 Hz) bands during the cue shift, encoding and probe (retrieval) windows, on trials with a correct location answer | stated | Introduction: "Neural activity was assessed during cue shift, encoding and retrieval."<br>Data analysis and results, Time-frequency analysis: "Time-frequency representations were generated for the full time"<br>Data analysis and results, Time-frequency analysis: "Analysis compared valid and invalid conditions separately for each cue type."<br>Results, EEG: "EEG analysis was performed on trials where the location question was answered correctly."<br>The band limits are from the Introduction and the Time-frequency analysis section, quoted only in part because the extracted text breaks at the dash. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Title: "socially and non-socially cued working memory in virtual reality" |
| [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory) | authors | Discussion: "evidence suggests that visuo-spatial working memory works as a distributed network, processing visual appearance (i.e. status) information separately from spatial location information"<br>The status of an item is its visual appearance; the authors place it in visual working memory. |
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | authors | Discussion: "evidence suggests that visuo-spatial working memory works as a distributed network, processing visual appearance (i.e. status) information separately from spatial location information"<br>The location probe tests memory for where each item was. |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | authors | Discussion: "with objects seen under joint attention appearing to require less processing power to be encoded." |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | authors | Introduction: "Neural activity was assessed during cue shift, encoding and retrieval." |
| [Joint attention](../processes/social_cognition_and_strategic_social_choice.md#hed-joint-attention) | authors | Key words: "EEG; gaze; social; joint attention; virtual reality"<br>Discussion: "with objects seen under joint attention appearing to require less processing power to be encoded." |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | authors | Abstract: "Alpha power changes were equivalent for the cues during cueing and encoding, reflecting similar attentional processing."<br>The authors read the alpha effects as attention drawn to the cued side. |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | coder | Abstract: "Kitchen items were presented in the valid cued or invalid un-cued location for encoding."<br>A non-predictive directional cue that shifts attention to one side is the orienting response studied in cueing tasks. |
| [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking) | authors | Discussion: "The significant decrease in the social condition may be due to the apparent automatic nature of Level-1 perspective taking (Samson et al., 2010)."<br>Offered by the authors in the Discussion as a possible explanation, not tested. |

### Participants and recording

**Participants:** n = 49. 49 participants from Aston University (33 female, 16 male; mean age 21, range 18-32; 3 left-handed), paid or given course credit; all with normal or corrected vision. The dataset participants.tsv lists 47 (31 female, 16 male).

**Recorded:** EEG (64 channels, 500 Hz, ANT Neuro eego sports, wireless triggers from Unity)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule test_form | `feature_question` | A question names one studied item and asks about one of its features or states (was the cup full, was the teapot cracked), answered yes or no. Differs from old_new (the item is known to have been studied), from cued_recall (nothing is produced) and from source_attribution (the question is about a feature of the item itself, not the context it was studied in). | Method, Procedure: "Next, the status of an item at encoding was probed using text ... and participants responded with a button press and received feedback."<br>test_form takes one value, so a trial with two tests of different forms cannot be said either; the value same_changed covers the first test only. |
| rule study_cue | `study_cue: none | location_cue` | Study, then be tested has no rule for a cue before the study display. Here a directional cue (an avatar's gaze, a pointing stick), which the participant is told is uninformative and to ignore, turns to one side before the items appear on that side or the other; its validity is the main manipulation. respond_to_rule has cue: location_cue, but that game type does not apply. A new rule for study_then_test with the value location_cue (validity carried by the setting proportion_congruent) would say it. | Method, Procedure: "Participants were instructed that the cue was not informative and should be ignored."<br>Abstract: "Kitchen items were presented in the valid cued or invalid un-cued location for encoding." |

### Game model limits

Each trial has two tests, and the model gives only the first, the same-or-different judgment of an item's place. The second, a written yes-or-no question about the state of one item, such as whether a bowl was full, has no value (a proposed value, feature_question). The avatar's gaze or stick that turns to one side before the items appear, and that the participant is told to ignore, has no rule question either, although its validity is the main manipulation (a proposed value, location_cue for a study cue).

### Notes

Not stated in the paper: the wording of the instructions beyond ignoring the cue, any emphasis on speed or accuracy, the form of the feedback (taken as visual), which cue type the 5 familiarization trials used, the button mapping and how many buttons, whether the participant started each trial, and the avatar creation and rating details, the programming error and Experiment 2's methods, all of which the paper sends to Supplementary materials, which were not read. Response times are not reported. Datasets: participants.tsv of on003702 has 47 rows (lines 2-48; 31 female, 16 male, ages 18-32, 3 left-handed), where the paper reports 49 participants (33 female, 16 male); the dataset README (lines 16-21) agrees with the paper on the task. The README calls valid and invalid trials congruent and incongruent (lines 49-53, 72-74), which means the same thing. Timing: stimulus duration 500 ms (study items); onset to onset 500 ms (start of cue shift to items); response deadline none; study to test 1000 ms (to the location probe).

## Socially and non-socially cued item-presence memory task (online)

A human avatar's gaze or a stick turns to one side, and five items are shown on the cued side or the other one. A probe item then appears and the participant says whether it was one of the five.

**In the study:** Experiment 2, an online follow-up with a separate sample of 60 participants and no EEG; the same two cues (avatar and stick) in a simpler memory task.

### Relation to the catalog

**New variant of [Sternberg Item Recognition Task](../tasks/hedtsk_sternberg_item_recognition.md).** A small memory set followed by one probe judged in the set or not is the procedure of Sternberg Item Recognition (set size 5 is within its 1-6), not of Change Detection, which Experiment 1 is matched to; the old-new test makes the difference. It is a new variant because a non-predictive gaze or stick cue precedes the items, as in a Posner cueing task (hedtsk_posner_spatial_cueing), and cue validity rather than set size is the manipulation; the items are not said to be digits or letters, and accuracy, not response time, is measured.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Five items are presented at encoding and a later probe tests whether an item was among them: material is taken in and then tested. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | assumed | The paper does not say how the five items were given out across trials. In Experiment 1 each trial showed its own set once and tested it once, and the follow-up is taken to work the same way. |
| Rule: *Is a judgment about one's own memory added?* | <a href="../tasks/vocabulary.html#rule-study-then-test-inserted-judgment-none">none</a> (default) | none | assumed | No judgment about the participant's own memory is mentioned; the paper does not describe the trial in full, so this is the default, as in Experiment 1. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | assumed | The paper does not say what came between the five items and the probe. The paper does not describe this for Experiment 2 (its methods are in the supplement, not read); the answer is carried over from Experiment 1, whose simpler follow-up this is. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The probe is judged against the items presented at encoding, so the study display comes first and the test follows it. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | seconds | inferred | Discussion: "Contrary to predictions, working memory for status information was modulated by both the social and non-social cues"<br>Discussion: "This finding was replicated in Experiment 2 using a different task."<br>The authors treat the effect of the cues as an effect on working memory and say Experiment 2 replicated it, so the five items are held for seconds, as in Experiment 1. The length of the interval is not given. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) | items | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The probe asks only whether an item was one of the five, not where or how it was shown, so what must be kept is the set of items. Whether the items also differed in location or state is not said. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | remember all | assumed | The instructions for Experiment 2 are not given; any of the five items could be probed, and in Experiment 1 all items were to be remembered. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | assumed | No job during encoding is mentioned. The paper does not describe this for Experiment 2 (its methods are in the supplement, not read); the answer is carried over from Experiment 1, whose simpler follow-up this is. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-old-new">old new</a> | old new | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The participant says whether the probe item was one of the five studied, which is a judgment of whether an item was studied. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing about payment, rewards or an emphasis on speed or accuracy is reported for Experiment 2; as in Experiment 1, nothing is taken to be won or lost. |
| Phases | none | none | assumed | No practice, learning or test phases are described for Experiment 2; as in Experiment 1, every trial is the same game. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The cues are an avatar's gaze and a moving stick and the items are presented for encoding, all of which are seen. Whether any sound was used is not said. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>** | numbers (differs) | assumed | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues"<br>The social cue is the avatar, whose face and eyes do the cueing, so faces follows from the two cues. What the five items were is not said; they are taken to be pictures of objects shown on a screen, like the kitchen items of Experiment 1. Online, the stick cue is also a picture of a thing. The answer as a whole rests on the assumption about the items. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues"<br>One of the two cues is the social cue, the avatar of Experiment 1, a depicted person whose gaze turns to one side. The participant's job is about the items, not the avatar, so explicit_social_task does not apply. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | keys or buttons, computer screen | assumed | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The study ran online, so it was taken on the participant's own device; the paper does not say which. A computer screen and keyboard are the usual case for an online study, but a phone or tablet is possible. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | assumed | The paper does not say how the cue types and validity conditions were ordered in Experiment 2. The paper does not describe this for Experiment 2 (its methods are in the supplement, not read); the answer is carried over from Experiment 1, whose simpler follow-up this is. There, cue type was blocked and valid and invalid trials were mixed. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | assumed | Feedback is not mentioned for Experiment 2. The paper does not describe this for Experiment 2 (its methods are in the supplement, not read); the answer is carried over from Experiment 1, whose simpler follow-up this is. There, accuracy feedback followed each answer. |
| Facet: Experimental environment | no value fits | open (not compared) | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>The task was run online, outside the lab, and no value says so; see not_in_vocabulary. It is not virtual_world: nothing says a headset was used. |
| Facet: Population | none | young adults (not compared) | - | The paper gives no ages or other details of the 60 online participants, so no age group can be named. |

### Settings and material

**Material:** Five items per encoding display and one probe item, preceded by a gaze cue from a human avatar or a stick cue; what the items were is not stated in the paper.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 5 | items | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A cue - a human avatar's gaze or a moving stick - turns to one side. | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Discussion: "Due to its size and motion, in the studies presented here the non-social cue is much more potent than the traditional arrow."<br>The paper names the two cues of Experiment 1 and says the stick cue was the same moving cue in both studies; that the cue turns to one side follows from the analysis by cue validity. |
| 2 | Five items are presented for encoding, on the cued side (valid) or the other side (invalid). | inferred | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Fig. 2 caption: "presence accuracy for Experiment 2 (C) plotted as a function of cue validity."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues"<br>The number of items is stated; that they appear at a cued or an uncued place follows from the validly and invalidly cued items the results compare. Their timing and layout are not given. |
| 3 | A probe item is shown and the participant says whether it was one of the five. | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Cue type: human avatar (social), stick (non-social) | stated | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues" |
| Cue validity: items on the cued side (valid), items on the other side (invalid) | stated | Fig. 2 caption: "presence accuracy for Experiment 2 (C) plotted as a function of cue validity."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues" |

| Measurement | Basis | Evidence |
|---|---|---|
| Presence accuracy (proportion correct) | stated | Fig. 2 caption: "presence accuracy for Experiment 2 (C) plotted as a function of cue validity."<br>Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Discussion: "Contrary to predictions, working memory for status information was modulated by both the social and non-social cues"<br>Discussion: "This finding was replicated in Experiment 2 using a different task." |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | coder | Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues"<br>As in Experiment 1, a non-predictive directional cue that shifts attention to one side is the orienting response studied in cueing tasks. |

### Participants and recording

**Participants:** n = 60. 60 participants tested online, a separate sample from Experiment 1; ages, sex and recruitment are not given in the paper.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet experimental_environment | `online` | The participant does the task over the internet on their own device, wherever they are, without an experimenter present. None of virtual_world, augmented_reality, real_world or outdoors applies, and the ordinary lab default is not true. | Results, Behavioural: "we ran an online follow-up to test the effects of the two cues in a simpler memory task; participants indicated if a probe item had been one of five items presented at encoding (see Supplementary materials)." |
| rule study_cue | `study_cue: none | location_cue` | Study, then be tested has no rule for a cue before the study display. Here, as in Experiment 1, an avatar's gaze or a stick turns to one side before the items appear on that side or the other, and the validity of the cue is the main manipulation. | Results, Behavioural: "with validly cued items (M = 0.63, s.d. = 0.09) being recalled more accurately than invalidly cued items (M = 0.58, s.d. = 0.07) items for both the social and non-social cues" |

### Game model limits

The task was done over the internet on the participant's own device, and the model has no value for that (a proposed value of the facet experimental_environment, online). The avatar's gaze or stick that turns to one side before the items appear has no rule question, although its validity is the main manipulation (a proposed value, location_cue for a study cue).

### Notes

The supplement, which holds the methods of Experiment 2, was not read; only two sentences in the Results, a sentence in the Discussion and the Fig. 2 caption describe it. Not stated in the paper: what the items were, their timing and layout, the retention interval, whether absent probes were new items, the share of valid trials, the number of trials, the order of cue types, the instructions, feedback, the device used, and the participants' ages, sex and recruitment. Answers carried over from Experiment 1 are marked assumed. Response times are not reported. The paper writes that validly cued items were recalled more accurately, but the test it describes is recognition of a probe, not recall.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Socially and non-socially cued working memory task in virtual reality: 1 answers use the nearest value
- Socially and non-socially cued working memory task in virtual reality: 4 differences from the base form of hedtsk_change_detection
- Socially and non-socially cued working memory task in virtual reality:   rule studied_material: 'items_with_context', catalog 'items'
- Socially and non-socially cued working memory task in virtual reality:   facet stimulus_type: ['faces', 'pictures', 'scenes', 'text'], catalog ['shapes']
- Socially and non-socially cued working memory task in virtual reality:   facet task_io_device: ['handheld_controller', 'immersive_display'], catalog ['computer_screen', 'keys_or_buttons']
- Socially and non-socially cued working memory task in virtual reality:   facet trial_structure: ['blocked_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Socially and non-socially cued item-presence memory task (online): 11 answers are still `assumed`
- Socially and non-socially cued item-presence memory task (online): 1 answers have no value that fits
- Socially and non-socially cued item-presence memory task (online): 2 differences from the base form of hedtsk_sternberg_item_recognition
- Socially and non-socially cued item-presence memory task (online):   facet stimulus_type: ['faces', 'pictures'], catalog ['numbers']
- Socially and non-socially cued item-presence memory task (online):   facet trial_structure: ['blocked_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Socially and non-socially cued item-presence memory task (online): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
