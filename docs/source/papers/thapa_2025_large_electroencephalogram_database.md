# Thapa et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Thapa, B. R., Boggess, J., &amp; Bae, J. (2025). A large electroencephalogram database of freewill reaching and grasping tasks for brain machine interfaces. Scientific Data, 12, 1760.

**Paper:** DOI [10.1038/s41597-025-06039-9](https://doi.org/10.1038/s41597-025-06039-9); [full text read](https://doi.org/10.1038/s41597-025-06039-9)

**Datasets:** NEMAR [nm000324](https://nemar.org/dataexplorer/detail?dataset_id=nm000324); Figshare [10.6084/m9.figshare.28632599](https://doi.org/10.6084/m9.figshare.28632599)

**Model file:** `data/paper_models/thapa_2025_large_electroencephalogram_database.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published Data Descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Table 1 of the paper, which by the paper's account lists 20 other public EEG datasets for BMIs; it is not cited for the methods. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000324, a MOABB re-release of the Figshare deposit: sections Experimental Protocol and Dataset Overview.

## Session structure

**recording day.** Each participant came on two or three days (one day for two participants). Each day began with a health questionnaire and the fitting of the EEG cap, followed by three to seven runs of the reaching and grasping task, each run usually 30 trials, with breaks of 2 to 5 minutes between runs.

**Order of the parts:** fixed. Methods, Participants: "At the start of each recording day, a detailed questionnaire was used to review the participant's general health condition, including caffeine intake, medication usage, and fatigue levels" Methods, Experimental Paradigm: "Participants typically completed two or three recording sessions on different days except for two participants (sub-02 and sub-17), who completed only one recording" Methods, Experimental Paradigm: "Each recording session included multiple runs, ranging from three to seven, where each run contained a block of trials, which typically included 30 trials, ranging from 20 to 35 trials." Methods, Experimental Paradigm: "Between runs, a break of around 2 to 5 minutes was provided mainly to allow participants to rest." The questionnaire is said to come at the start of each recording day, and the cap must be fitted before recording, so the order is fixed. Every day repeats the same task; there is nothing to counterbalance.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | health questionnaire (caffeine, medication, fatigue) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At the start of each recording day; used to confirm eligibility. |
| 2 | EEG cap and EOG electrode fitting | not modeled here | Not a task; listed because it sets the time left for runs. |
| 3 | freewill reaching and grasping task | modeled below: **Freewill reaching and grasping task (dataset label reachingandgrasping)** | Three to seven runs of 20 to 35 trials (usually 30), with 2 to 5 minute breaks between runs; the number of runs and trials depended on time left and the participant's fatigue. |

## Freewill reaching and grasping task (dataset label reachingandgrasping)

Four cups stand on the desk, two with water and two empty. After a 'start' audio cue the participant, whenever they like within 12 seconds, picks any one of the cups with the right hand; a water cup is sipped from and then set on a red square, an empty cup is set on the square directly. After the 'end' cue the participant puts the cup back and rests the hands until the next trial.

**In the study:** The only task of the study, run on one to three days per participant.

**In the dataset:** [nm000324](https://nemar.org/dataexplorer/detail?dataset_id=nm000324) `imagery`

### Relation to the catalog

**New task.** The catalog has no reach-to-grasp task and no self-initiated (freewill) movement task. Its Make a movement tasks are finger tapping (whose self-paced form is the nearest in pacing), mirror tracing (whose prism-adaptation variant reaches to targets) and motor sequence learning; none has a free choice among real objects to reach for, grasp and move.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Background &amp; Summary: "During the experiment, subjects moved their dominant arm and hand to complete a reaching and grasping task."<br>Data Processing, Movement Onset Time: "Movement onset was marked at the first sample where the difference exceeded the threshold within the time window between the 'start' and 'end' of the trial."<br>The player carries out a real arm and hand movement, and what is recorded and analysed is the EEG around the movement and its onset. The choice of cup has no payoff and no correct answer, so it is not Choose for a payoff or Respond under a rule; it is not imagined, so it is not Imagine performing an action. The free choice of target and the self-paced onset are answers of the rules of this game type. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-aimed-movement">aimed movement</a> (nearest value) | stated | Methods, Experimental Paradigm: "If they chose a cup with water (Tgt1 or Tgt3), they were instructed to take a sip of water and then place the cup in the designated red square on the table."<br>The hand reaches to a cup, which is a movement to a target place; but the cup is then grasped, sometimes sipped from, and carried to a marked square, which the value does not say. The proposed value is under not_in_vocabulary. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-self-paced">self paced</a> (default) | stated | Methods, Experimental Paradigm: "Participants were instructed to complete a reaching and grasping task at their own pace and will, within the 12-second trial duration."<br>The participant starts whenever they like within the 12 s between the start and end sounds; the window is given in the notes. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-free-choice">free choice</a> | stated | Methods, Experimental Paradigm: "During a trial, the subject freely selects one of the four cups without any external influence."<br>The participant freely picks one of the four cups, with no cue and no payoff. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Experimental Paradigm: "Each trial starts with a 'start' audio cue and ends with an 'end' audio cue, and lasts a total of 12 seconds."<br>Methods, Experimental Paradigm: "A 7-second break starts with the 'end' cue and ends with the next 'start' cue for the next trial, and the sequence continues until the run ends."<br>Each reach is one trial, which opens with a start sound and closes with an end sound. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no reward, payment or score. The sip of water is part of the instructed movement for the water cups, not an outcome earned by performance. |
| Phases | none | inferred | Background &amp; Summary: "continuous EEG input enables the simulation of online BMI implementation"<br>Technical Validation, Movement Intention Classification: "LSVM was trained and evaluated for each time segment, and average accuracies over five-fold stratified cross-validation are displayed in the right panels of Figs. 9, 10 and 11."<br>Every run is the same task. The EEG decoding was done afterwards on the recorded data, by cross-validation, and the paper offers the continuous data only for simulating online use, so there is no calibration phase and no closed-loop use. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Methods, Experimental Paradigm: "Both 'start' and 'end' cues are played through two speakers"<br>Methods, Experimental Paradigm: "Four different cups were placed on the table in front of the subject"<br>Methods, Experimental Paradigm: "A designated red square and two white rectangles were marked on the table to guide participant’s movement."<br>Methods, Experimental Paradigm: "To minimize visual disturbances, participants were seated facing a plain white cement wall."<br>The cues are auditory (stated). Visual is inferred: the cups, the red square and the white rectangles are seen, and the marks were put on the table to guide the movement; the visual surroundings were kept plain for that reason. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-real-objects">real objects</a> | stated | Methods, Experimental Paradigm: "The cups Tgt1 and Tgt3 were filled with water, while Tgt2 and Tgt4 were empty."<br>The cups are real objects that the participant grasps and moves. The audio cues are not described beyond their names 'start' and 'end' and the files Start.wav and End.wav, so it is not known whether they are words or sounds, and no value is given for them. The water is drunk as part of the movement and marks two of the targets; it is not presented as a food stimulus, so food is not given. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a> | stated | Methods, Experimental Paradigm: "Both 'start' and 'end' cues are played through two speakers (Bose Companion 2 Series III Multimedia Speaker System for PC), which are placed on the left side of the subjects"<br>Methods, Data Acquisition System: "A lightweight 3D accelerometer sensor ... was placed left to the distal end of the ulna to record the tri-axial acceleration (channel names of X, Y, and Z) from the hand movements"<br>The wrist accelerometer records the limb movement and is used to find movement onset, which is what motion_capture means here; it is one sensor, not a camera system. There is no screen and no response button. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | stated | Methods, Experimental Paradigm: "Each trial starts with a 'start' audio cue and ends with an 'end' audio cue, and lasts a total of 12 seconds."<br>Methods, Experimental Paradigm: "A 7-second break starts with the 'end' cue and ends with the next 'start' cue for the next trial, and the sequence continues until the run ends."<br>Methods, Experimental Paradigm: "Participants were instructed to complete a reaching and grasping task at their own pace and will, within the 12-second trial duration."<br>Fig. 1 caption: "Each trial lasts 12 seconds, and it is followed by a 7-second break."<br>The cues are played by a timed script whatever the participant does; only the moment of movement inside the 12-s window is the participant's. There are no conditions, so neither blocked nor interleaved applies. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Participants: "Twenty-three healthy right-handed young adults participated in this study." |

### Settings and material

**Material:** Four real cups on transparent shelves on a desk, numbered counterclockwise from the participant's view (two filled with water, two empty, one of each on the left and the right), a red square marking where the chosen cup goes, two white rectangles where the hands rest, and two recorded audio cues, 'start' and 'end', from loudspeakers on the left.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 4 | cups (targets) | stated | Methods, Experimental Paradigm: "During a trial, the subject freely selects one of the four cups without any external influence." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | approximately 65 | dB (cue volume) | stated | Methods, Experimental Paradigm: "with the volume maintained at approximately 65 dB" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 20-35 per run (typically 30); 3-7 runs per session; 6808 in all (76-207 per session, Table 1) | trials | stated | Methods, Experimental Paradigm: "Each recording session included multiple runs, ranging from three to seven, where each run contained a block of trials, which typically included 30 trials, ranging from 20 to 35 trials."<br>Methods, Participants: "A total of 6808 trials were collected in 49 recording days."<br>The range per session is read from Table 1. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 1-3 (49 in all for 23 participants) | recording sessions on different days | stated | Methods, Experimental Paradigm: "Participants typically completed two or three recording sessions on different days except for two participants (sub-02 and sub-17), who completed only one recording" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits at a desk facing a plain white wall, with both hands resting in two white rectangles. Four numbered cups stand in front: Tgt1 and Tgt3 hold water, Tgt2 and Tgt4 are empty. A red square on the desk marks where the chosen cup is to be put. | stated | Methods, Experimental Paradigm: "Four different cups were placed on the table in front of the subject, and each cup was numbered in a counterclockwise manner from the participant's perspective."<br>Methods, Experimental Paradigm: "The red square indicates the final destination where the selected cup must be placed, and the white rectangles show where subjects are instructed to keep both hands while resting. To minimize visual disturbances, participants were seated facing a plain white cement wall." |
| 2 | A 'start' cue sounds from loudspeakers on the left and opens a 12-s trial. The participant is told to wait about 1 to 2 s after it. | stated | Methods, Experimental Paradigm: "They are instructed to wait for around 1 to 2 seconds after hearing the start cue to avoid event-related potentials (ERPs) in EEG caused by the auditory stimulus." |
| 3 | At a moment of their own choosing within the 12 s, the participant picks any one of the four cups, with no cue saying which, and reaches for and grasps it with the right hand, at an even speed and with a consistent posture. | stated | Methods, Experimental Paradigm: "During a trial, the subject freely selects one of the four cups without any external influence."<br>Methods, Experimental Paradigm: "They were instructed to perform the task as naturally as possible using only their dominant hand (right), while maintaining a uniform speed and consistent hand and arm postures throughout the entire recording." |
| 4 | If the cup holds water, the participant takes a sip and then puts the cup on the red square; an empty cup is put on the red square directly. | stated | Methods, Experimental Paradigm: "If they chose a cup with water (Tgt1 or Tgt3), they were instructed to take a sip of water and then place the cup in the designated red square on the table. When the subject selects an empty cup (Tgt2 or Tgt4), the subject is instructed to place the cup directly onto the red square." |
| 5 | An 'end' cue closes the trial and starts a 7-s break, in which the participant puts the cup back in its place, returns the hand to the rest area and relaxes. | stated | Methods, Experimental Paradigm: "During the 7-second break, the subject is instructed to place the selected cup back to its original location and then put their hand back to the resting area within the white rectangle on the table."<br>Methods, Experimental Paradigm: "During the resting phase, the participants were asked to relax their muscles to minimize the artifacts caused by voluntary muscle contraction" |
| 6 | The next 'start' cue follows, until the run of about 30 trials ends; runs are separated by breaks of 2 to 5 minutes. | stated | Methods, Experimental Paradigm: "A 7-second break starts with the 'end' cue and ends with the next 'start' cue for the next trial, and the sequence continues until the run ends."<br>Methods, Experimental Paradigm: "Between runs, a break of around 2 to 5 minutes was provided mainly to allow participants to rest." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target cup, chosen freely by the participant on each trial: Tgt1 (water), Tgt2 (empty), Tgt3 (water), Tgt4 (empty) | inferred | Methods, Experimental Paradigm: "We evenly distributed water-filled cups (Tgt1 and Tgt3) and empty cups (Tgt2 and Tgt4) across left and right positions, eliminating the water content in the cup as an unintended indicator of left or right target location."<br>Technical Validation, Movement Intention Classification: "In our experimental paradigm, each target corresponds to a unique class, making it a four-class classification task."<br>The target is not set by the experimenter; it is the participant's free choice, and it is the variable by which ERPs are averaged and classified. Water content is tied to the target by design, so whether the cup is sipped from goes with the target. |

| Measurement | Basis | Evidence |
|---|---|---|
| The cup chosen on each trial (TgtID) and whether the trial was completed as instructed (TrialDiscardIndex) | stated | Data Records, MATLAB Data Structure: "TgtID: an integer value from 1 to 4 indicating the selected target number."<br>Data Records, MATLAB Data Structure: "Bad trials include the trials where the subject failed to complete the instructed movement" |
| Movement onset time, from the wrist accelerometer | stated | Methods, Data Acquisition System: "The accelerometer values were used primarily to detect the movement onset." |
| Average EEG potentials (0.1-30 Hz) at C3 for 3 s from movement onset, by target | stated | Technical Validation, Event-Related Potential (ERP): "Starting from movement onset, we display average ERPs with respect to the four different targets for 3 seconds" |
| Accuracy of decoding the chosen target from 0.5-s EEG windows after movement onset (four-class linear SVM, five-fold cross-validation) | stated | Technical Validation, Movement Intention Classification: "LSVM was trained and evaluated for each time segment, and average accuracies over five-fold stratified cross-validation are displayed" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reaching](../processes/motor_preparation_timing_and_execution.md#hed-reaching) | authors | Title: "freewill reaching and grasping tasks" |
| [Grasping](../processes/motor_preparation_timing_and_execution.md#hed-grasping) | authors | Title: "freewill reaching and grasping tasks" |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | authors | Background &amp; Summary: "we provide continuous EEG data, containing both movement planning" |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | authors | Technical Validation, Event-Related Potential (ERP): "movement-related cortical potential (MRCP) is known to be a unique slow EEG dynamic, containing 0.1-4 Hz components, which can be observed before and during movement"<br>The authors give the MRCP before movement as a reason for the filter band; they do not analyse the period before onset in the paper. |
| [Action initiation](../processes/motor_preparation_timing_and_execution.md#hed-action-initiation) | coder | Background &amp; Summary: "subjects were allowed to decide the movement initiation time and target object by their own will"<br>The participant decides when to start each movement, which is self-initiated action; the paper names the freewill design but not this process. |

### Participants and recording

**Participants:** n = 23. Twenty-three healthy right-handed young adults, 8 female and 15 male, aged 18 to 24 years (mean 20.74), screened for neurological disorders and medication.

**Recorded:** EEG (31 channels, actiCHamp Plus; 250 Hz, 1000 Hz for two participants), EOG (4 channels), Wrist accelerometer (3 axes), Audio cue channel (TRIG)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule movement | `reach_grasp_and_place` | Reach to a real object, grasp it and carry it to a marked place (here with a sip from the cup when it holds water). The catalog candidate reach_to_target (cand_produce_movement__movement__reach_to_target) has no grasp or transport of an object. | Methods, Experimental Paradigm: "If they chose a cup with water (Tgt1 or Tgt3), they were instructed to take a sip of water and then place the cup in the designated red square on the table." |

### Game model limits

The rule answers say that the participant freely chooses the target and the moment of a reach. The movement is only the nearest value: a real cup is grasped, sipped from if it holds water, and carried to a marked place, which an aimed movement does not say (proposed value of the rule movement: reach_grasp_and_place).

### Notes

Not stated in the paper: what the 'start' and 'end' cues sound like (words or tones; only the file names Start.wav and End.wav are given), which cups are on the left and which on the right (only that the cups are numbered counterclockwise and that one water cup and one empty cup are on each side; the positions are in Fig. 2, which was not readable in the extracted text), whether participants were asked to choose the cups equally often or at random (Table 1 shows all four chosen in every session, with Tgt2 chosen most), practice trials, payment, and the exact instruction wording. The paper gives no behavioural result other than the counts of cups chosen. Supplementary Table 1 was not read; the paper describes it as a list of other datasets, not methods. The NEMAR README of nm000324 labels the paradigm 'imagery' and 'motor_imagery' (a MOABB category) while also saying 'Task type: motor execution'; the paper makes clear the movements were really made, so imagine_action was not used. The README also says 5 runs per session and a 0-4 s trial interval, which are loader defaults, not the paper's 3-7 runs and 12-s trials. Timing: response deadline 12 s (trial window from 'start' to 'end' cue); between trials 7 s (break from 'end' cue to next 'start' cue).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Freewill reaching and grasping task (dataset label reachingandgrasping): 1 answers are still `assumed`
- Freewill reaching and grasping task (dataset label reachingandgrasping): 1 answers use the nearest value
