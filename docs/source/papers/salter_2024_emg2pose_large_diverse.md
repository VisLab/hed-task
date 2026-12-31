# Salter et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Salter, S., Warren, R., Schlager, C., Spurr, A., Han, S., Bhasin, R., Cai, Y., Walkington, P., Bolarinwa, A., Wang, R., Danielson, N., Merel, J., Pnevmatikakis, E., &amp; Marshall, J. (2024). emg2pose: A large and diverse benchmark for surface electromyographic hand pose estimation. Advances in Neural Information Processing Systems 37 (NeurIPS 2024), Datasets and Benchmarks Track, 55703-55728.

**Paper:** DOI [10.52202/079017-1770](https://doi.org/10.52202/079017-1770); [full text read](https://doi.org/10.52202/079017-1770)

**Datasets:** NEMAR [nm000281](https://nemar.org/dataexplorer/detail?dataset_id=nm000281)

**Model file:** `data/paper_models/salter_2024_emg2pose_large_diverse.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The NeurIPS 2024 Datasets and Benchmarks paper with its checklist and appendices (datasheet, dataset details, stage descriptions in Table 6); full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000281: source, conversion notes and limitations.
- **dataset description** (dataset file; full text, 2026-12-09): dataset_description.json of NEMAR dataset nm000281: authors, license, source dataset.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset nm000281: an anonymized user id for each of 193 participants.

**Tasks modeled:** Prompted gesture stages (dataset label emg2pose), Freeform movement stages (dataset label emg2pose)

## Session structure

**emg2pose data-collection visit.** The participant is fitted with motion capture markers on both hands and an sEMG band on each wrist, makes 17 calibration gestures with each hand, then performs the stages, prompted gesture stages and freeform stages, in four band-placement sessions: two groups of stages, each run twice, with the bands taken off and put back on between sessions.

**Order of the parts:** not stated. Appendix B.2, Motion Capture: "Before collection, participants were asked to perform a series of 17 calibration gestures with each hand." Appendix B.2.1, Data Collection Protocol: "Data collection was divided into 4 different sessions (band placements). Participants performed two repetitions of two different groups of prompted stages." Appendix A, Collection Process: "We organized the data collection into two repetitions of two different groups of 15 and 26 stages with a different band placement for each." Section 3.2, Dataset: "Each group of stages with a single band placement is referred to as a session." Fitting and calibration come before collection. The paper does not say in what order the stages came within a group, or how gesture and freeform stages were mixed; the gestures within a stage came in random order.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | fitting of markers and wristbands, and 17 calibration gestures with each hand | not modeled here | The calibration fits a hand model for the motion capture. |
| 2 | prompted gesture stages | modeled below: **Prompted gesture stages (dataset label emg2pose)** | 45-60 s each; spread over the four band-placement sessions. |
| 3 | freeform movement stages | modeled below: **Freeform movement stages (dataset label emg2pose)** | 60-120 s each; where they fall among the gesture stages is not stated. |

## Prompted gesture stages (dataset label emg2pose)

Standing in a motion capture array with an sEMG band on each wrist, the participant follows a video of example hand movements, making a mix of 3 to 5 similar gestures in random order (finger pinches, counting up and down on the fingers, thumb swipes, a vulcan salute, mimed throws, handling a cup or chess pieces) while moving the hands across the body between waist and shoulders.

**In the study:** emg2pose data collection: 29 stages of hand movement recorded with sEMG at both wrists and motion capture of both hands, over four band placements.

**In the dataset:** [nm000281](https://nemar.org/dataexplorer/detail?dataset_id=nm000281) `emg2pose`

### Relation to the catalog

**New task.** The catalog's Make a movement tasks are finger tapping, mirror tracing and motor sequence learning. None has the participant copy a demonstrated mix of varied hand gestures; finger tapping repeats one tap and motor sequence learning repeats a fixed sequence to be learned.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Section 3.2, Dataset: "All sEMG and motion capture data were streamed to a real-time data acquisition system at 2kHz and 60 Hz, respectively."<br>The prompted hand movements themselves, with the muscle activity and joint angles that go with them, are what is recorded, to train decoders of hand pose; nothing is chosen, judged or scored. That is Make a movement. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-gesture-or-posture">gesture or posture</a> (nearest value) | stated | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Section 3.2, Dataset: "Stages can be viewed as a categorization of gestures. For example, the Counting stage categorizes Counting Up and Counting Down gestures (see Fig. 2)."<br>Appendix D.1: "Hand-hand interactions (HandHandInteractions stage) consisted of sliding the fingers across the opposite palm, clapping the hands together, and wiggling the fingers such that the fingertips of opposite hands tap against one another."<br>Each stage holds 3 to 5 gestures of one kind, each defined by its form (a pinch, a count, a swipe, a claw, a salute). Stages that handle a cup or chess pieces or mime a throw or a doorknob are counted as gestures by the paper too. The fit is nearest because the paper's word gesture is wider than the value: counting up and down is an ordered series of finger movements, the object and hand-hand stages are handling and contact, and a Draw stage mimes drawing, none of them a form taken from a set. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-externally-paced">externally paced</a> | inferred | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>The participant follows along with a video of example movements, so the video sets when each gesture is made throughout the stage. The paper does not say whether the video is played first and then copied, which would be cued_start. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-demonstrated">demonstrated</a> | inferred | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant."<br>The gesture to make is shown as a movement in the video and copied, with verbal instructions from the research assistant; it is not named by a symbol or chosen by the participant. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each stage is an unbroken recording of 45 to 60 s in which the gestures follow one another with no trials marked; one kind of gesture is held for a stage, so the stages are blocks. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Appendix A, Collection Process: "We recruited participants through a third-party vendor, who compensated participants at market rates."<br>Payment by the recruiting vendor was for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | inferred | Section 3.2, Dataset: "an offline inverse kinematics (IK) solver to reconstruct the joint angles of the hand"<br>No system acts on the recorded signals during collection: the joint angles are reconstructed offline afterwards, and the decoders are trained later. The 17 calibration gestures before collection fit a hand model for the motion capture; they are a session part, not a phase of the task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant."<br>The movements are shown in videos and the research assistant also gives verbal instructions. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-real-objects">real objects</a> | inferred | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>Appendix D.1: "Hand-object interactions consisted of the Object1 and Object2 stages, in which participants interacted with a cup, a soft toy, blocks, and chess pieces."<br>The movements to make are shown in videos (stated). In the object stages the participant handles a cup, a soft toy, blocks and chess pieces, which are real objects; whether the Object2 stage (blocks, chess pieces) was a prompted gesture stage or a freer one is not clear. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | assumed | Section 3.2, Dataset: "Consenting participants (see Appendix A) stood in a 26 camera motion capture array (Appendix B.2)."<br>Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant."<br>Appendix B.2, Motion Capture: "Participants additionally wore a 3D printed frame of an XR headset, tethered to a PC, that was not relevant to the present data collection."<br>The hand movements are what the task collects, and a 26-camera motion capture system records them (stated). The example videos must be shown on a display, which the paper does not describe; a flat screen is assumed, and that assumption sets the basis of the facet as a whole, although motion_capture is stated. The XR headset frame was a dummy with no display and is not an immersive display. The sEMG wristbands record muscle activity and are listed under recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Each stage is an unbroken recording of 45 to 60 s in which the gestures follow one another with no trials marked; one kind of gesture is held for a stage, so the stages are blocks. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Appendix B, Figure 8 caption: "Figure 8: Participant demographic information."<br>Ages are given only in Figure 8, whose values did not survive the text extraction; adult volunteers recruited by a vendor are assumed. No patient group is described. |

### Settings and material

**Material:** Videos of example hand movements with verbal instructions from a research assistant; for the object stages a cup, a soft toy, blocks and chess pieces.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-actions">number of actions</a> | 3-5 | gestures per stage | stated | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>The gestures of one stage, made in random order. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 50 | gesture categories in the whole protocol (Table 1); the paper does not say how many belong to freeform stages | stated | Table 1<br>Section 2, Related work: "In Table 1, # gestures represents the number of pose classification categories."<br>The demonstrated movements are drawn from the gestures; Table 1 gives 50 for this dataset. The 29 stages are the blocks of the design and are listed under manipulations. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 45-60 | s per gesture stage | stated | Appendix B.2.1, Data Collection Protocol: "Stages lasted 45 to 60s, while freeform stages lasted 60 to 120s."<br>Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Appendix A, Collection Process: "Participants followed a standardized data collection protocol across a diverse set of 30-120 s stages in which participants were prompted to perform a mix of 3-5 gestures."<br>Appendix B.2.1 gives 45-60 s for gesture stages; Section 3.2 gives 45-120 s and Appendix A 30-120 s for all stages. |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 | repetitions of each group of stages, each with a new band placement | stated | Appendix B.2.1, Data Collection Protocol: "Data collection was divided into 4 different sessions (band placements). Participants performed two repetitions of two different groups of prompted stages." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 4 band-placement sessions (3.9 on average; 3 for a few participants); about 1 h of recording per participant | - | inferred | Section 3.2, Dataset: "During data collection, the majority of users donned on-and-off the device 4 times, with a small fraction only thrice."<br>Appendix B.2.1, Data Collection Protocol: "During data collection, users donned on-and-off the device on average 3.9 times in total, see Table 3."<br>Section 3.2, Dataset: "Note that the number of hours counts the right-handed and left-handed data separately for each participant, although they were collected simultaneously."<br>Table 3<br>The number of sessions is stated (3.9 on average in Table 3). Table 3 gives 1.9 +/- 0.5 h per subject, counting the two hands, recorded at the same time, separately, so about an hour of recording per participant is inferred; the time spent on fitting and calibration is not given. |
| <a href="../tasks/vocabulary.html#setting-movement-amplitude">movement amplitude</a> | across the body, between waist and shoulders | - | stated | Section 3.2, Dataset: "Participants were instructed to move their hands across their body and between their waist and shoulders to ensure a range of different postures were sampled."<br>The hand as a whole is moved through this range while gesturing, to sample many postures. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant stands in a 26-camera motion capture array; a research assistant puts 19 small markers on each hand and an sEMG wristband on each wrist, and the participant also wears an empty XR headset frame. | stated | Section 3.2, Dataset: "A research assistant placed 19 motion capture markers on each of the participants’ hands (Han et al. [2018]) and an sEMG-RD band on each wrist"<br>Appendix B.2, Motion Capture: "Participants additionally wore a 3D printed frame of an XR headset, tethered to a PC, that was not relevant to the present data collection." |
| 2 | Before collection the participant makes 17 calibration gestures with each hand, used to fit a hand model for the motion capture. | stated | Appendix B.2, Motion Capture: "Before collection, participants were asked to perform a series of 17 calibration gestures with each hand." |
| 3 | In each stage of 45 to 60 s the participant, standing or sitting on a tall stool, follows along with a video of a set of example movements and makes a mix of 3 to 5 similar gestures in random order, guided also by verbal instructions from the research assistant. | stated | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>Appendix B.2.1, Data Collection Protocol: "Participants performed all movements while standing or sitting on a tall stool."<br>Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant." |
| 4 | While gesturing, the participant moves the hands from right to left and up and down, across the body between waist and shoulders. | stated | Appendix B.2.1, Data Collection Protocol: "During each stage participants were asked to move their hand from right to left and up and down to ensure a broad range of postures."<br>Section 3.2, Dataset: "Participants were instructed to move their hands across their body and between their waist and shoulders to ensure a range of different postures were sampled." |
| 5 | Stages differ in the gestures: finger pinches, counting up and down, thumb swipes and rotations, wiggling and spreading the fingers, pointing, snapping, hand shapes such as a vulcan salute or a peace sign, mimed actions (throwing a ball, opening a doorknob, punching), wrist flexion, handling objects, and hand-hand contact (clapping, sliding the fingers along the other palm). | stated | Table 6: "Single and multiple finger pinches (multiple fingers touching the thumb simultaneously)"<br>Table 6: "Mimic throwing a ball"<br>Appendix D.1: "Hand-object interactions consisted of the Object1 and Object2 stages, in which participants interacted with a cup, a soft toy, blocks, and chess pieces."<br>Appendix D.1: "Hand-hand interactions (HandHandInteractions stage) consisted of sliding the fingers across the opposite palm, clapping the hands together, and wiggling the fingers such that the fingertips of opposite hands tap against one another." |
| 6 | Some stages repeat another with the hands held very close to or far from the body, or occluding each other, so that a headset camera could not see them. | stated | Appendix D.1: "Each subject performed the CountingWiggling and FingerPinches stages under two conditions: with the hands in front them - such that they would be visible to a headset based CV tracking system - and with the hands very close to or very far away from the body - such that they would be occluded." |
| 7 | The stages are grouped into sessions; after each group the wristbands are taken off and put back on, about four times in all, and each group is run twice. | stated | Section 3.2, Dataset: "During data collection, the majority of users donned on-and-off the device 4 times, with a small fraction only thrice."<br>Appendix B.2.1, Data Collection Protocol: "Data collection was divided into 4 different sessions (band placements). Participants performed two repetitions of two different groups of prompted stages." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stage (kind of gesture): 29 stages in all, including the freeform stages modeled in the second entry, such as FingerPinches, Counting, ThumbRotations, Gesture, Object, HandHandInteractions, WristFlex | stated | Section 3.2, Dataset: "In total, we collected data from 193 participants, spanning 370 hours, 751 sessions, 29 diverse stages"<br>Table 6: "Table 6: Stage descriptions." |
| Gesture within a stage: 3 to 5 similar gestures in random order (for Counting: counting up, counting down) | stated | Section 3.2, Dataset: "Stages can be viewed as a categorization of gestures. For example, the Counting stage categorizes Counting Up and Counting Down gestures (see Fig. 2)." |
| Hand position relative to a headset view: in front of the body, very close to or far from the body (occluded) | stated | Appendix D.1: "Each subject performed the CountingWiggling and FingerPinches stages under two conditions: with the hands in front them - such that they would be visible to a headset based CV tracking system - and with the hands very close to or very far away from the body - such that they would be occluded." |
| Interaction: none, hand-object, hand-hand | stated | Appendix D.1: "Hand-object interactions consisted of the Object1 and Object2 stages, in which participants interacted with a cup, a soft toy, blocks, and chess pieces."<br>Appendix D.1: "Hand-hand interactions (HandHandInteractions stage) consisted of sliding the fingers across the opposite palm, clapping the hands together, and wiggling the fingers such that the fingertips of opposite hands tap against one another." |
| Band placement: four sessions, the bands taken off and put back on between them | stated | Section 3.2, Dataset: "During data collection, the majority of users donned on-and-off the device 4 times, with a small fraction only thrice." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at both wrists (16 channels each) through each stage | stated | Section 3.2, Dataset: "All sEMG and motion capture data were streamed to a real-time data acquisition system at 2kHz and 60 Hz, respectively." |
| Joint angles of each hand (20 per hand: flexion of the finger and thumb joints, abduction at the MCP joints), reconstructed offline from the motion capture by inverse kinematics; wrist angles were not recorded | stated | Appendix A, Preprocessing: "This model produced an estimate of joint angles for the MCP, PIP and DIP joints for each finger as well as the IP, MCP and CMC joints of the thumb."<br>Section 3.3, Evaluation: "We do not regress to wrist angles, which were not recorded for this dataset." |
| Joint angle error and landmark distance of pose decoders trained on the recordings, on held-out users and stages | stated | Section 3.3, Evaluation: "We evaluate on 5 second trajectories and report test set mean absolute joint angular error"<br>A measure of the decoders, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Finger pinches, counts, swipes and hand shapes are the whole task. |
| [Imitation](../processes/social_cognition_and_strategic_social_choice.md#hed-imitation) | coder | The gestures are copied from a video of example movements. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The movements to make are taken in from the video. |

### Participants and recording

**Participants:** n = 193. 193 participants recruited through a third-party vendor and paid at market rates; 751 band-placement sessions in all, mostly 4 per participant. Demographics are shown only in Figure 8.

**Recorded:** Surface EMG at both wrists (sEMG-RD band on each wrist, 16 bipolar channels, 2 kHz), Motion capture of 19 markers on each hand (26 OptiTrack Prime13W cameras, 60 Hz), turned offline into 20 joint angles per hand

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule movement | - | A protocol whose stages mix kinds of movement - forms taken from a set (pinches, swipes, hand shapes), ordered series (counting up and down), handling of objects, contact between the hands and mimed drawing - all called gestures by the paper. The rule takes one value, so gesture_or_posture, the kind most stages hold, is given as the nearest. | Fig. 2 caption: "Users are prompted to perform a sequence of movement types (gestures), such as counting up and down."<br>Appendix D.1: "Hand-object interactions consisted of the Object1 and Object2 stages, in which participants interacted with a cup, a soft toy, blocks, and chess pieces."<br>No new value is proposed: each kind has a value of its own, and the gap is that one answer covers stages of different kinds. |

### Game model limits

The rule answers say that demonstrated gestures are copied in time with a video. The movement answer gesture_or_posture is only the nearest value, since some stages hold counting sequences, object handling, hand-hand contact or mimed drawing. The answers do not say that the whole hand is moved across the body at the same time to vary the posture, or that one hand may be still while the other moves.

### Notes

The paper does not say on what the videos were shown, how fast the gestures came, whether the video ran alongside the movements or was shown first, whether both hands or one hand moved in each stage (Table 6 lists a StaticHands stage, the hand that is not prompted to move), in what order the stages came, or how the 29 stages fall into the two groups. Ages are only in Figure 8. Wrist angles were not recorded, although a WristFlex stage exists. The paper is not consistent on the stages: Section 3.2 gives stages of 45-120 s, Appendix A 30-120 s, and Appendix B.2.1 45-60 s for gesture stages and 60-120 s for freeform stages; Appendix A says two repetitions of two groups of 15 and 26 stages (41 stage slots) while there are 29 unique stages in all, so the split between groups and how often a stage recurs are unclear. Table 6 lost its row alignment in the text extraction, so which stage holds which movements can be read only roughly, and FingerPinches2 appears twice in the stage list. Where the dataset files differ from the paper: dataset_description.json line 21 (under Authors, line 6) lists Alexandre Gramfort among the authors, who is not an author of the paper (he wrote the conversion, as its Acknowledgements say); README.md line 8-10 cites the arXiv version (arXiv:2412.02725) where the text read is the NeurIPS 2024 proceedings version (doi 10.52202/079017-1770); participants.tsv holds only an anonymized user id for each of the 193 participants, while the paper shows participant demographics in Figure 8. No file contradicts the paper on what participants did.

## Freeform movement stages (dataset label emg2pose)

Standing in a motion capture array with an sEMG band on each wrist, the participant moves the fingers, one hand, or both hands freely for 60 to 120 s, in any way they like, while moving the hands across the body between waist and shoulders.

**In the study:** emg2pose data collection: the freeform stages among the 29 stages of hand movement recorded with sEMG at both wrists and motion capture of both hands.

**In the dataset:** [nm000281](https://nemar.org/dataexplorer/detail?dataset_id=nm000281) `emg2pose`

### Relation to the catalog

**New task.** No catalog task records free, unconstrained hand movement; the catalog's Make a movement tasks (finger tapping, mirror tracing, motor sequence learning) all set the movement.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>The free hand movements themselves, with the muscle activity and joint angles that go with them, are what is recorded, to give the decoders a wide range of hand poses; nothing is chosen for a payoff, judged or scored. That is Make a movement. |
| Rule: *What movement is made?* | no value fits | stated | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements"<br>Table 6: "Freeform movements of fingers"<br>Table 6: "Free style movements with one hand"<br>The movements are unconstrained: their form is left to the participant and they are not taken from a set, not repeated, not aimed and not a sequence or a path. No value of the rule says a free movement. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-self-paced">self paced</a> (default) | inferred | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>In freeform, unprompted movement the participant sets the timing. The paper says that in each stage, freeform ones included, participants followed a video; if the freeform video was also followed in time, the pacing would be externally_paced. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-free-choice">free choice</a> | stated | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>The movements are freeform and unprompted: the participant chooses them. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Appendix B.2.1, Data Collection Protocol: "Stages lasted 45 to 60s, while freeform stages lasted 60 to 120s."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each freeform stage is an unbroken recording of 60 to 120 s with no trials; each stage is a block of its own. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Appendix A, Collection Process: "We recruited participants through a third-party vendor, who compensated participants at market rates."<br>Payment by the recruiting vendor was for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | inferred | Section 3.2, Dataset: "an offline inverse kinematics (IK) solver to reconstruct the joint angles of the hand"<br>No system acts on the recorded signals during collection: the joint angles are reconstructed offline afterwards, and the decoders are trained later. The 17 calibration gestures before collection fit a hand model for the motion capture; they are a session part, not a phase of the task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant."<br>The movements are shown in videos and the research assistant also gives verbal instructions. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a> | stated | Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>The paper says that in each stage, freeform stages included, participants followed a video of example movements; what the freeform video showed is not said. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-motion-capture">motion capture</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | assumed | Section 3.2, Dataset: "Consenting participants (see Appendix A) stood in a 26 camera motion capture array (Appendix B.2)."<br>Section 3.2, Dataset: "During each stage, we prompted participants using videos and verbal instructions by the research assistant."<br>Appendix B.2, Motion Capture: "Participants additionally wore a 3D printed frame of an XR headset, tethered to a PC, that was not relevant to the present data collection."<br>The hand movements are what the task collects, and a 26-camera motion capture system records them (stated). The example videos must be shown on a display, which the paper does not describe; a flat screen is assumed, and that assumption sets the basis of the facet as a whole, although motion_capture is stated. The XR headset frame was a dummy with no display and is not an immersive display. The sEMG wristbands record muscle activity and are listed under recording. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Appendix B.2.1, Data Collection Protocol: "Stages lasted 45 to 60s, while freeform stages lasted 60 to 120s."<br>Each freeform stage is an unbroken recording of 60 to 120 s with no trials; each stage is a block of its own. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | assumed | Appendix B, Figure 8 caption: "Figure 8: Participant demographic information."<br>Ages are given only in Figure 8, whose values did not survive the text extraction; adult volunteers recruited by a vendor are assumed. No patient group is described. |

### Settings and material

**Material:** A video of example freeform movements, by the paper's general statement, and verbal instructions from a research assistant.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 60-120 | s per freeform stage | stated | Appendix B.2.1, Data Collection Protocol: "Stages lasted 45 to 60s, while freeform stages lasted 60 to 120s." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 | repetitions of each group of stages, each with a new band placement | stated | Appendix B.2.1, Data Collection Protocol: "Data collection was divided into 4 different sessions (band placements). Participants performed two repetitions of two different groups of prompted stages."<br>Said of all stages; which group holds the freeform stages is not stated. |
| <a href="../tasks/vocabulary.html#setting-movement-amplitude">movement amplitude</a> | across the body, between waist and shoulders | - | stated | Section 3.2, Dataset: "Participants were instructed to move their hands across their body and between their waist and shoulders to ensure a range of different postures were sampled."<br>Said of all stages. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant stands in a 26-camera motion capture array; a research assistant puts 19 small markers on each hand and an sEMG wristband on each wrist, and the participant also wears an empty XR headset frame. | stated | Section 3.2, Dataset: "A research assistant placed 19 motion capture markers on each of the participants’ hands (Han et al. [2018]) and an sEMG-RD band on each wrist"<br>Appendix B.2, Motion Capture: "Participants additionally wore a 3D printed frame of an XR headset, tethered to a PC, that was not relevant to the present data collection." |
| 2 | Before collection the participant makes 17 calibration gestures with each hand, used to fit a hand model for the motion capture. | stated | Appendix B.2, Motion Capture: "Before collection, participants were asked to perform a series of 17 calibration gestures with each hand." |
| 3 | In a freeform stage of 60 to 120 s the participant, standing or sitting on a tall stool, moves the fingers, one hand, or both hands freely, after a video and verbal instructions. | stated | Appendix B.2.1, Data Collection Protocol: "Stages lasted 45 to 60s, while freeform stages lasted 60 to 120s."<br>Appendix B.2.1, Data Collection Protocol: "In each stage participants were asked to follow along a video of a set of example movements, either a mix of discrete gestures or freeform unprompted movements."<br>Table 6: "Freeform movements of fingers"<br>Table 6: "Free style movement with both hands" |
| 4 | While moving, the participant moves the hands from right to left and up and down, across the body between waist and shoulders. | stated | Appendix B.2.1, Data Collection Protocol: "During each stage participants were asked to move their hand from right to left and up and down to ensure a broad range of postures." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Freeform stage: fingers only (FingerFreeform), one hand (Freestyle1), both hands (Freestyle2), unconstrained (Unconstrained) | inferred | Table 6: "Freeform movements of fingers"<br>Table 6: "Free style movements with one hand"<br>Table 6: "Free style movement with both hands"<br>Table 6 lost its row alignment in the text extraction; the pairing of stage names and descriptions is read from the names and the order of the lists. |
| Band placement: four sessions, the bands taken off and put back on between them | stated | Section 3.2, Dataset: "During data collection, the majority of users donned on-and-off the device 4 times, with a small fraction only thrice." |

| Measurement | Basis | Evidence |
|---|---|---|
| Surface EMG at both wrists (16 channels each) through each stage | stated | Section 3.2, Dataset: "All sEMG and motion capture data were streamed to a real-time data acquisition system at 2kHz and 60 Hz, respectively." |
| Joint angles of each hand (20 per hand: flexion of the finger and thumb joints, abduction at the MCP joints), reconstructed offline from the motion capture by inverse kinematics; wrist angles were not recorded | stated | Appendix A, Preprocessing: "This model produced an estimate of joint angles for the MCP, PIP and DIP joints for each finger as well as the IP, MCP and CMC joints of the thumb."<br>Section 3.3, Evaluation: "We do not regress to wrist angles, which were not recorded for this dataset." |
| Joint angle error and landmark distance of pose decoders trained on the recordings, on held-out users and stages | stated | Section 3.3, Evaluation: "We evaluate on 5 second trajectories and report test set mean absolute joint angular error"<br>A measure of the decoders, not of the participant's performance. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Free movements of the fingers and hands are the whole task. |
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | The participant generates the movements without a model to copy. |

### Participants and recording

**Participants:** n = 193. 193 participants recruited through a third-party vendor and paid at market rates; 751 band-placement sessions in all, mostly 4 per participant. Demographics are shown only in Figure 8.

**Recorded:** Surface EMG at both wrists (sEMG-RD band on each wrist, 16 bipolar channels, 2 kHz), Motion capture of 19 markers on each hand (26 OptiTrack Prime13W cameras, 60 Hz), turned offline into 20 joint angles per hand

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule movement | `unconstrained_movement` | Movement whose form the player chooses within a broad instruction (move the fingers or hands freely), made to sample the range of movement rather than to produce a set form. Another task in the class: a spontaneous or free-movement block in a motor decoding corpus, or improvised dance. No candidate in data/vocabulary_candidates.json is the same idea. | Section 3.2, Dataset: "Participants followed a standardized data collection protocol across a diverse set of 45-120 s stages in which participants were prompted to perform either a mix of 3-5 similar gestures in random orderings (e.g. specific finger counting orderings such as ascending or descending) or unconstrained freeform movements" |

### Game model limits

No value of the rule movement says a free, unconstrained movement, so that answer is empty (proposed value unconstrained_movement). The rule answers do not say that the hands are also moved across the body to vary the posture.

### Notes

The paper names the freeform stages only in Table 6 and says that freeform stages lasted 60 to 120 s; which stages are freeform is read from their names (FingerFreeform, Unconstrained, Freestyle1, Freestyle2), and whether the Object2 stage (play with blocks, move chess pieces) and the Draw stage were freeform is unclear. The paper says that in each stage participants followed a video, freeform stages included, but not what the freeform video showed or whether it was followed in time. Ages are only in Figure 8. The paper is not consistent on the stages: Section 3.2 gives stages of 45-120 s, Appendix A 30-120 s, and Appendix B.2.1 45-60 s for gesture stages and 60-120 s for freeform stages; Appendix A says two repetitions of two groups of 15 and 26 stages (41 stage slots) while there are 29 unique stages in all, so the split between groups and how often a stage recurs are unclear. Table 6 lost its row alignment in the text extraction, so which stage holds which movements can be read only roughly, and FingerPinches2 appears twice in the stage list. Where the dataset files differ from the paper: dataset_description.json line 21 (under Authors, line 6) lists Alexandre Gramfort among the authors, who is not an author of the paper (he wrote the conversion, as its Acknowledgements say); README.md line 8-10 cites the arXiv version (arXiv:2412.02725) where the text read is the NeurIPS 2024 proceedings version (doi 10.52202/079017-1770); participants.tsv holds only an anonymized user id for each of the 193 participants, while the paper shows participant demographics in Figure 8. No file contradicts the paper on what participants did.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Prompted gesture stages (dataset label emg2pose): 2 answers are still `assumed`
- Prompted gesture stages (dataset label emg2pose): 1 answers use the nearest value
- Freeform movement stages (dataset label emg2pose): 2 answers are still `assumed`
- Freeform movement stages (dataset label emg2pose): 1 answers have no value that fits
