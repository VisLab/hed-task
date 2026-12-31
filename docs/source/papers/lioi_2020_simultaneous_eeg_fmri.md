# Lioi et al. (2020)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Lioi, G., Cury, C., Perronnet, L., Mano, M., Bannier, E., Lécuyer, A., &amp; Barillot, C. (2020). Simultaneous EEG-fMRI during a neurofeedback task, a brain imaging dataset for multimodal data integration. Scientific Data, 7, 173.

**Paper:** DOI [10.1038/s41597-020-0498-3](https://doi.org/10.1038/s41597-020-0498-3); [full text read](https://doi.org/10.1038/s41597-020-0498-3)

**Datasets:** NEMAR [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336); OpenNeuro [ds002336](https://openneuro.org/datasets/ds002336); NEMAR [on002338](https://nemar.org/dataexplorer/detail?dataset_id=on002338); OpenNeuro [ds002338](https://openneuro.org/datasets/ds002338)

**Model file:** `data/paper_models/lioi_2020_simultaneous_eeg_fmri.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published data descriptor; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Files 1 and 2: the CRED-nf checklist of the experimental design and comments on its items. Not available.
- **dataset readme xp1** (dataset file; full text, 2026-12-04): README.md of dataset on002336 (OpenNeuro ds002336, XP1): experimental paradigm, EEG and fMRI sections.
- **dataset readme xp2** (dataset file; full text, 2026-12-04): README.md of dataset on002338 (OpenNeuro ds002338, XP2): overview, experimental paradigm and group lists, EEG and fMRI sections.

**Tasks modeled:** Motor localizer, XP1 (dataset label motorloc), Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost), Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost)

## Session structure

**XP1 session (10 participants).** One MR session with simultaneous EEG and fMRI: a briefing, then six runs of alternating 20 s rest and task blocks - the motor localizer, motor imagery without feedback, three neurofeedback runs in random order, and motor imagery without feedback again.

**Order of the parts:** mixed. Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)." Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)." Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects." Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." EXPERIMENTAL PARADIGM: "three NF runs with different NF conditions (task-eegNF, task-fmriNF, task-eegfmriNF) occurring in random order- 10 blocks X (20s rest+20 s task)" (source: dataset readme xp1) The localizer, MIpre and MIpost are in fixed places; the order of the three feedback runs is random across subjects (Table 2 lists each subject's order).

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | briefing on the task and the feedback display | not modeled here | Before the runs; instructions repeated verbally and on screen at the start of each feedback run. |
| 2 | motor localizer (motorloc) | modeled below: **Motor localizer, XP1 (dataset label motorloc)** | 5 min 20 s, 8 rest and 8 movement blocks. |
| 3 | motor imagery without feedback (MIpre) | modeled below: **Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost)** | 3 min 20 s, 5 blocks. |
| 4 | three neurofeedback runs: eegNF, fmriNF, eegfmriNF | modeled below: **Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost)** | 6 min 40 s each, 10 blocks; order random across subjects. |
| 5 | motor imagery without feedback (MIpost) | modeled below: **Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost)** | 3 min 20 s, 5 blocks; the transfer run. |
| 6 | rest blocks | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 20 s with a fixation cross, alternating with the task blocks inside every run; each run starts with rest. |

**XP2 session (20 participants, 17 public).** One MR session with simultaneous EEG and fMRI: written and verbal instructions, then motor imagery without feedback (calibration), three neurofeedback runs with a 1 min break between them, and motor imagery without feedback again. Each participant saw one feedback display throughout (1d or 2d group).

**Order of the parts:** fixed. Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)." Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break." Methods, Experimental Paradigm, XP2: "A MIpost block without feedback concluded the session." EXPERIMENTAL PARADIGM: "Each subjects had 3 runs. 8 blocks per run." (source: dataset readme xp2) The paper gives the runs in this order with Firstly and concluded; the three feedback runs are alike, so their order does not matter.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | written and verbal instructions on motor imagery and the feedback display | not modeled here | Before and during the session. |
| 2 | motor imagery without feedback (MIpre), used for calibration | modeled below: **Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost)** | 5 min 20 s (8 blocks per the dataset README). |
| 3 | three neurofeedback runs (1dNF or 2dNF, by group) | modeled below: **Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost)** | 5 min 20 s each, a 1 min break between runs. |
| 4 | motor imagery without feedback (MIpost) | modeled below: **Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost)** | Length not given in the paper; 8 blocks per the dataset README. |
| 5 | rest blocks | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Alternating with the task blocks inside every run (20 s per the dataset README); each run starts with rest. |

## Motor localizer, XP1 (dataset label motorloc)

In alternating 20 s blocks the participant rests, looking at a fixation cross, or clenches the right hand once a second while a cue on the screen says to move the right hand. Eight rest and eight movement blocks.

**In the study:** XP1 (10 participants), first run of the session, before the motor imagery runs. Its fMRI data set the regions of interest for the fMRI feedback.

**In the dataset:** [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `motorloc`

### Relation to the catalog

**New variant of [Rhythmic Movement Task](../tasks/hedtsk_rhythmic_movement.md).** The catalog's block-design motor paradigm is Finger Tapping. Here the whole right hand is clenched once a second, with no key or button and nothing recorded of the movement, so it is a form not in the catalog; the closest catalog task is named.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | Make a movement | stated | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)."<br>Usage Notes: "An additional limit of the experimental setup is that hand movements were only monitored online by means of a camera in the MR bore and were not recorded (by measuring the electromyographic signal, for instance)."<br>The participant really makes a hand movement, paced at about one a second, in each task block, and the movement is the point of the task. The movement itself is not recorded (only watched on a camera); what is measured is the brain activity that goes with it, used to localize the motor cortex, which the boundary of Make a movement includes. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-repeated-movement">repeated movement</a> (default) | repeated movement | inferred | The right hand is clenched over and over through each movement block. |
| Rule: *What sets the timing of the movement?* | **<a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a>** | self paced (differs) | inferred | The cue on the screen starts each 20-s block; the rate of one clench a second is instructed, with no beat to follow. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> (default) | fixed | inferred | It is always the right hand and the same clench. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Within a 20 s block the movement goes on with no trials; task and rest blocks alternate at fixed times. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a>** | instructed emphasis (differs) | assumed | No payment, reward or speed emphasis is mentioned. |
| Phases | none | none | inferred | One run of identical blocks; nothing is learned or tested across parts. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | inferred | Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)."<br>Methods, Real-Time Data processing and NF computation, XP1: "During rest blocks, a fixation cross was displayed and participants were asked to rest."<br>The cue and the fixation cross are on the screen; nothing else is presented. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | open (not compared) | inferred | Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)."<br>The paper gives the task cue of XP1 as the words move right or imagine right; move right is taken to be the cue of the localizer, the only run where the hand really moves. The fixation cross of the rest blocks belongs to the interleaved rest. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons (differs) | stated | Methods, Data acquisition: "a rear-facing mirror fixed on the top of the head coil allowed the subjects to view the screen."<br>An LCD screen at the back of the scanner, seen through a mirror on the head coil. No response device: the clenching is only watched on a camera. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | blocked trials | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)."<br>Within a 20 s block the movement goes on with no trials; task and rest blocks alternate at fixed times. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "Thirty right-handed NF-naïve healthy subjects were involved, of which 12 were female (mean age 33.7 ± 9.9 years old)."<br>Table 2<br>Healthy right-handed adults; XP1 participants were 19 to 39 years old (Table 2). |

### Settings and material

**Material:** The words move right on the screen during movement blocks and a fixation cross during rest blocks, seen through a mirror while lying in the MR scanner.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (task) and 20 (rest); run 5 min 20 s | s | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 8 | task blocks (alternating with 8 rest blocks, starting with rest) | stated | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." |
| <a href="../tasks/vocabulary.html#setting-movement-rate">movement rate</a> | 1 | clench per second | stated | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." |

### Combined games

- Rest Task, interleaved. 20 s rest blocks with a fixation cross alternate with the 20 s movement blocks; the rest blocks are the baseline of the analysis.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant lies still in the MR scanner and sees a screen through a mirror. | stated | Methods, Data acquisition: "For the whole duration of the experiment the subjects were asked to lie still in the MR bore."<br>Methods, Data acquisition: "a rear-facing mirror fixed on the top of the head coil allowed the subjects to view the screen." |
| 2 | A 20 s rest block: a fixation cross is shown and the participant rests. | stated | Methods, Real-Time Data processing and NF computation, XP1: "During rest blocks, a fixation cross was displayed and participants were asked to rest."<br>Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." |
| 3 | A 20 s movement block: a cue says to move the right hand, and the participant clenches the right hand once every second. | inferred | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)."<br>Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)."<br>The wording of the cue (move right) is inferred from the cue sentence, which names the XP1 cues together. |
| 4 | Rest and movement blocks alternate, eight of each, for 5 min 20 s. | stated | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Block type: rest, right-hand clenching | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)." |

| Measurement | Basis | Evidence |
|---|---|---|
| BOLD activation (GLM) of movement against rest, used to place the left and right motor-cortex regions of interest for the fMRI feedback | stated | Methods, Real-Time Data processing and NF computation, XP1: "Data collected during the motorloc session were used to identify a ROI for fMRI NF computation." |
| EEG and BOLD sources of the movement, estimated jointly in the technical validation | stated | Technical Validation, A data fusion approach for joint EEG-fMRI source estimation (XP1): "to the motor localizer (motorloc) runs." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | catalog |  |
| [Motor timing](../processes/motor_preparation_timing_and_execution.md#hed-motor-timing) | coder | Methods, Experimental Paradigm, XP1: "Beforehand a motor localizer (motorloc) was performed where the subject was instructed to clench his right-hand every second during task, for a total duration of 5 min and 20 s (8 blocks, starting with rest)."<br>The clenching is paced at one a second; no metronome is described, so the timing is the participant's own. |

### Participants and recording

**Participants:** n = 10. XP1: 10 healthy right-handed, neurofeedback-naive subjects (8 male, 2 female, ages 19-39 in Table 2), part of 30 across both studies. The paper's joint source analysis of motorloc uses all subjects having performed a motorloc run and averages over 8 subjects (Fig. 8); some XP1 sessions are missing (Usage Notes).

**Recorded:** EEG (64-channel MR-compatible cap, 63 EEG channels and one ECG channel), fMRI (BOLD, 3T, TR 2 s), structural MRI (T1 MPRAGE)

### Game model limits

The rule answers say that the same movement is repeated when cued. They do not say that movement blocks of 20 s alternate with rest, which is in the procedure and the settings. The movement itself is not recorded, only watched on a camera.

### Notes

Not stated: whether anything paced the clenching (no metronome is mentioned), the exact cue text of this run (inferred from the cue sentence for XP1), and practice. The paper gives no measure of the movement; it was only watched by camera. The dataset README of XP1 agrees with the paper on this run (8 blocks of 20 s rest and 20 s task).

## Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost)

In alternating 20 s blocks the participant rests, looking at a fixation cross, or imagines moving the right hand without moving it. In the three feedback runs a white ball on the screen moves with the participant's brain activity (up-down for EEG, left-right for fMRI, or both) and the job is to bring it to a square target; the runs before and after have no ball.

**In the study:** XP1 (10 participants): unimodal versus bimodal neurofeedback. Five runs after the motor localizer: motor imagery without feedback, three feedback runs (EEG only, fMRI only, EEG and fMRI) in random order, and motor imagery without feedback again.

**In the dataset:** [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `MIpre`, [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `eegNF`, [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `fmriNF`, [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `eegfmriNF`, [on002336](https://nemar.org/dataexplorer/detail?dataset_id=on002336) `MIpost`

### Relation to the catalog

**New variant of the variant "With Neurofeedback" of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** The Motor Imagery Task was added to the catalog on 2026-12-07 after this paper was modeled. A ball moves with the EEG and fMRI recorded during the imagery, which is the With Neurofeedback variant. The imagery is done in 20 s blocks that alternate with rest, coded as rest combined interleaved, and the runs without feedback before and after are a transfer phase; both change the job, so new_variant of that variant.

The model differs from that variant on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-action">Imagine performing an action</a> | Imagine performing an action | stated | Methods, Experimental Paradigm, XP1: "They were instructed to perform a kinaesthetic motor imagery (MI) of the right hand and to find their own strategy to control and bring the ball to the target."<br>Usage Notes: "We therefore decided to repeat to participants before each training session to stay still and not to execute the imagined movement and we verified via video monitoring that these instructions were respected."<br>In every task block the participant imagines a right-hand movement and is told not to make it; nothing outward is produced and the measure is the EEG and BOLD recording. In the feedback runs the imagery moves a ball, but the ball is the recorded signal itself, shown back; the job stays the imagery, so keep_control (an outward control kept on course) is not taken. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-action-imagined-action-moving">moving</a> (default) | moving | stated | Methods, Experimental Paradigm, XP1: "They were instructed to perform a kinaesthetic motor imagery (MI) of the right hand and to find their own strategy to control and bring the ball to the target."<br>Methods, Experimental Paradigm, XP1: "Specifically, they were informed that the NF would be a measure of laterality and that they had to maximize the activity only over the right hand motor region, therefore avoiding to image movements involving the two hands."<br>A kinaesthetic imagery of a right-hand movement; the participant chooses the movement but must avoid movements of both hands. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a>** | discrete trials (differs) | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Imagery goes on through each 20 s block with no trials; task and rest blocks alternate at fixed times, and each feedback condition has its own run. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Experimental Paradigm, XP1: "They were instructed to perform a kinaesthetic motor imagery (MI) of the right hand and to find their own strategy to control and bring the ball to the target."<br>No payment or reward is mentioned. In the feedback runs the participant works to bring the ball to the target, but nothing is won or lost by it. |
| Phases | **<a href="../tasks/vocabulary.html#phase-closed-loop-use">closed loop use</a>, <a href="../tasks/vocabulary.html#phase-transfer">transfer</a> (nearest value)** | calibration, closed loop use (differs) | stated | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)."<br>Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects."<br>Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre."<br>The three feedback runs are closed_loop_use: the EEG and BOLD signals move the ball as they are recorded. The paper calls the last run without feedback a transfer block that assesses the learning effect, which is transfer. The first run without feedback (MIpre) comes before them as the baseline for that comparison; in XP1 it is not used to set up the feedback (the localizer is), so it is not calibration, and no phase names a pre-training baseline. See not_in_vocabulary. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)."<br>Cue, ball, target and fixation cross are on the screen; instructions are also given verbally. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | symbols (differs) | stated | Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)."<br>Methods, Experimental Paradigm, XP1: "During NF runs the screen displayed a white ball moving in the vertical (condition eegNF, EEG laterality depicted the ball ordinate), or horizontal (condition fmriNF, BOLD laterality depicted the ball abscissa) or both dimensions (condition eegfmriNF) and a square representing the target."<br>The cue is the words imagine right; the feedback display is a white ball and a square target. The fixation cross of the rest blocks belongs to the interleaved rest. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a> | computer screen, brain computer interface | stated | Methods, Data acquisition: "a rear-facing mirror fixed on the top of the head coil allowed the subjects to view the screen."<br>Methods, Experimental Paradigm, XP1: "During NF runs the screen displayed a white ball moving in the vertical (condition eegNF, EEG laterality depicted the ball ordinate), or horizontal (condition fmriNF, BOLD laterality depicted the ball abscissa) or both dimensions (condition eegfmriNF) and a square representing the target."<br>An LCD screen seen through a mirror. In the feedback runs the EEG laterality index sets the ball's vertical position and the BOLD laterality index its horizontal position, so the recorded brain signal is the input. There is no response device. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects."<br>Imagery goes on through each 20 s block with no trials; task and rest blocks alternate at fixed times, and each feedback condition has its own run. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | continuous feedback | stated | Methods, Experimental Paradigm, XP1: "During NF runs the screen displayed a white ball moving in the vertical (condition eegNF, EEG laterality depicted the ball ordinate), or horizontal (condition fmriNF, BOLD laterality depicted the ball abscissa) or both dimensions (condition eegfmriNF) and a square representing the target."<br>Methods, Real-Time Data processing and NF computation, XP1: "The EEG laterality index was then smoothed by averaging over the last 6 values, normalized and eventually translated as the ordinate of the NF ball and updated every 250 ms."<br>Methods, Real-Time Data processing and NF computation, XP1: "The fMRI NF dimension was updated every 2 s (TR)."<br>Feedback runs only. The ball follows the brain signal during each block (EEG every 250 ms, BOLD every 2 s); it is not a right-or-wrong verdict after a trial nor a score at the end of a run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "Thirty right-handed NF-naïve healthy subjects were involved, of which 12 were female (mean age 33.7 ± 9.9 years old)."<br>Table 2<br>Healthy right-handed adults; XP1 participants were 19 to 39 years old (Table 2). |

### Settings and material

**Material:** The words imagine right, a white ball and a square target on a screen seen through a mirror in the MR scanner; a fixation cross in rest blocks. The ball moves vertically with the EEG alpha-band (8-12 Hz) laterality between C1 and C2, horizontally with the BOLD laterality between left and right motor-cortex regions, or both.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (task) and 20 (rest) | s | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 min 20 s (MIpre, MIpost); 6 min 40 s (each feedback run) | run length | stated | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)."<br>Methods, Experimental Paradigm, XP1: "Each of the NF training run consisted of 10 blocks (6 min and 40 s)."<br>Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 5 (MIpre), 10 (each of 3 feedback runs) | task blocks per run, each after a rest block | stated | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)."<br>Methods, Experimental Paradigm, XP1: "Each of the NF training run consisted of 10 blocks (6 min and 40 s)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 5 (MIpost) | task blocks per run, each after a rest block | inferred | Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre."<br>The paper gives MIpost only as 3 min 20 s, the same length as MIpre, hence 5 blocks; the dataset README also says 5. |
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 250 ms (EEG, vertical); 2 s, one TR (BOLD, horizontal) | - | stated | Methods, Real-Time Data processing and NF computation, XP1: "The EEG laterality index was then smoothed by averaging over the last 6 values, normalized and eventually translated as the ordinate of the NF ball and updated every 250 ms."<br>Methods, Real-Time Data processing and NF computation, XP1: "The fMRI NF dimension was updated every 2 s (TR)." |

### Combined games

- Rest Task, interleaved. 20 s rest blocks with a fixation cross alternate with the 20 s imagery blocks in every run; the rest blocks are the baseline of the feedback scores.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the runs the participant is told the task and shown the feedback display, a ball that moves in one or two dimensions with brain activity. | stated | Methods, Experimental Paradigm, XP1: "Subjects were briefed about the task and familiarized with the NF metaphor (a ball moving in one or two dimensions depending on their brain activity)." |
| 2 | The participant is told to imagine, kinaesthetically, a movement of the right hand only, to find a personal strategy, and not to make the movement; the participant lies still in the scanner. | stated | Methods, Experimental Paradigm, XP1: "They were instructed to perform a kinaesthetic motor imagery (MI) of the right hand and to find their own strategy to control and bring the ball to the target."<br>Methods, Experimental Paradigm, XP1: "Specifically, they were informed that the NF would be a measure of laterality and that they had to maximize the activity only over the right hand motor region, therefore avoiding to image movements involving the two hands."<br>Usage Notes: "We therefore decided to repeat to participants before each training session to stay still and not to execute the imagined movement and we verified via video monitoring that these instructions were respected." |
| 3 | Each run alternates 20 s rest blocks (fixation cross, rest) with 20 s imagery blocks (cue imagine right). | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)."<br>Methods, Real-Time Data processing and NF computation, XP1: "During rest blocks, a fixation cross was displayed and participants were asked to rest."<br>Methods, Real-Time Data processing and NF computation, XP1: "During task, the screen displayed a cue (“move right”/“imagine right”) as well as the NF metaphor consisting in a ball moving along the horizontal (fmriNF) axis, along the vertical (eegNF) axes or along both axes (Fig. 1)." |
| 4 | Run MIpre: 5 imagery blocks with no feedback (3 min 20 s). | stated | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)." |
| 5 | Three feedback runs of 10 imagery blocks each (6 min 40 s), in random order: EEG only (ball moves up and down), fMRI only (ball moves left and right), EEG and fMRI (both); at the start of each the instructions and the direction the ball can move are repeated, and the participant tries to bring the ball to the square target. | stated | Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects."<br>Methods, Experimental Paradigm, XP1: "Each of the NF training run consisted of 10 blocks (6 min and 40 s)."<br>Methods, Experimental Paradigm, XP1: "Instructions were iterated verbally and on the screen at the beginning of NF run, together with the information about the direction (vertical, horizontal or both) along which the ball could be moved (Fig. 1a)."<br>Methods, Experimental Paradigm, XP1: "During NF runs the screen displayed a white ball moving in the vertical (condition eegNF, EEG laterality depicted the ball ordinate), or horizontal (condition fmriNF, BOLD laterality depicted the ball abscissa) or both dimensions (condition eegfmriNF) and a square representing the target." |
| 6 | Run MIpost: 5 imagery blocks with no feedback (3 min 20 s). | stated | Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Feedback modality (within participants, order random): EEG only, fMRI only, EEG and fMRI | stated | Methods, Experimental Paradigm, XP1: "Three NF blocks followed where the subject performed EEG-NF only (eegNF), fMRI-NF (fmriNF) and EEG-fMRI-NF (eegfmriNF) in random order across subjects."<br>Table 2: "Table 2. Participant demographic for XP1. Participants ID age and sex is indicated, together with the NF tasks listed in the order they performed them." |
| Feedback: none (MIpre, MIpost), shown (feedback runs) | stated | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)."<br>Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |
| Time: before training (MIpre), after training (MIpost) | stated | Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |
| Block type: rest, motor imagery | stated | Methods, Experimental Paradigm, XP1: "The experiment included six runs of a block-design alternating rest (20 s) and task (20 s)." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG neurofeedback score: laterality of 8-12 Hz band power between C1 and C2, relative to rest | stated | Methods, Real-Time Data processing and NF computation, XP1: "In other words, NFeeg (t) is a measure of the MI desynchronization laterality."<br>Background &amp; Summary: "As dataset derivatives, we computed EEG and fMRI NF scores for each training session." |
| fMRI neurofeedback score: laterality of the BOLD signal change between left and right motor-cortex regions of interest | stated | Methods, Real-Time Data processing and NF computation, XP1: "The activations from these two ROIs were included in the computation of the laterality NF feature and fed back to the subject during NF training." |
| Change in imagery-related activity from MIpre to MIpost (learning effect of the feedback) | stated | Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |
| Head motion (framewise displacement) and its correlation with the feedback scores | stated | Technical Validation: "A correlation analysis between the FD time-series and the NF signals was then performed." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | coder | Technical Validation: "These areas are involved in the planning and imagination of movement."<br>By analogy with the authors' statement about the same task in XP2: the sentence describes the group fMRI maps of XP2 (Fig. 7), not XP1. The catalog has no process for motor imagery; this is the nearest. |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | coder | Methods, Experimental Paradigm, XP1: "They were instructed to perform a kinaesthetic motor imagery (MI) of the right hand and to find their own strategy to control and bring the ball to the target."<br>Participants were told to find their own strategy to move the ball. |

### Participants and recording

**Participants:** n = 10. XP1: 10 healthy right-handed, neurofeedback-naive subjects (8 male, 2 female, ages 19-39 in Table 2), part of 30 across both studies (12 female, mean age 33.7 +/- 9.9).

**Recorded:** EEG (64-channel MR-compatible cap, 63 EEG channels and one ECG channel), fMRI (BOLD, 3T, TR 2 s), structural MRI (T1 MPRAGE)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| phases | `pre_test` | A run of the task before training, without the training condition, that is the baseline for a later test; it is not used to set anything up, so it is not calibration. | Methods, Experimental Paradigm, XP1: "A preliminary MI (MIpre) without feedback was then executed for 3 min and 20 s (5 blocks)."<br>Methods, Experimental Paradigm, XP1: "Finally, a transfer block of MI without NF (MIpost) was performed (3 min and 20 s), with the rationale of assessing the NF learning effect with respect to MIpre." |

### Game model limits

The run before the feedback runs is a baseline for the run after them, and the model has no phase value for a baseline before training (proposed value of phases: pre_test). One entry covers five kinds of run: without a ball, and with a ball driven by the EEG (up and down), by the fMRI (left and right) or by both, so the model does not say which run has which feedback.

### Notes

Not stated: the wording of the instructions beyond what is quoted, any practice, any payment, and what the participant saw during MIpre and MIpost task blocks beyond the cue (the dataset lists an instruction image). The cue imagine right is in a sentence that names the XP1 cues together. The abstract's 'five training sessions' does not match the protocol (one session of six runs in XP1); it is read as runs. The detailed methods are referred to an earlier paper (Perronnet et al. 2017), which was not read. The dataset README of XP1 agrees with the paper on the runs, the blocks and the random order of the feedback runs. One sentence of the XP1 real-time methods says the fMRI laterality index was translated in the ordinate of the ball, which conflicts with two statements that fMRI drives the horizontal axis (the ball abscissa); it is read as a slip.

## Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost)

In alternating 20 s blocks the participant rests or imagines moving one hand without moving it. In three feedback runs a ball moves with the participant's EEG and fMRI activity, on a vertical gauge (1d group), where the job is to bring it to the target at the top, or in a plane whose two axes are EEG and fMRI (2d group), where the paper names no target; a run before and a run after have no ball.

**In the study:** XP2 (20 participants, 17 in the public dataset): bimodal EEG-fMRI neurofeedback shown as a one-dimensional gauge (1d group) or a two-dimensional plot (2d group). Five runs: motor imagery without feedback (used for calibration), three feedback runs, motor imagery without feedback.

**In the dataset:** [on002338](https://nemar.org/dataexplorer/detail?dataset_id=on002338) `MIpre`, [on002338](https://nemar.org/dataexplorer/detail?dataset_id=on002338) `1dNF`, [on002338](https://nemar.org/dataexplorer/detail?dataset_id=on002338) `2dNF`, [on002338](https://nemar.org/dataexplorer/detail?dataset_id=on002338) `MIpost`

### Relation to the catalog

**New variant of the variant "With Neurofeedback" of [Motor Imagery Task](../tasks/hedtsk_motor_imagery.md).** The Motor Imagery Task was added to the catalog on 2026-12-07 after this paper was modeled. A ball moves with the EEG and fMRI recorded during the imagery, which is the With Neurofeedback variant. The imagery is done in 20 s blocks that alternate with rest, coded as rest combined interleaved, and the runs without feedback before and after are a transfer phase; both change the job, so new_variant of that variant.

The model differs from that variant on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-action">Imagine performing an action</a> | Imagine performing an action | stated | Methods, Experimental Paradigm, XP2: "Similar instructions for kinaesthetic MI were given and the two NF metaphors (bi-dimensional 2d and unidimensional 1d) described."<br>Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>Usage Notes: "We therefore decided to repeat to participants before each training session to stay still and not to execute the imagined movement and we verified via video monitoring that these instructions were respected."<br>As in XP1: in every task block the participant imagines a hand movement and is told not to make it; nothing outward is produced and the measure is the recording. The ball in the feedback runs is the recorded signal shown back, not an outward control, so keep_control is not taken. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-action-imagined-action-moving">moving</a> (default) | moving | stated | Methods, Experimental Paradigm, XP2: "Similar instructions for kinaesthetic MI were given and the two NF metaphors (bi-dimensional 2d and unidimensional 1d) described."<br>Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>Kinaesthetic imagery of a hand movement. The paper says left hand here but right-hand imagery elsewhere (left motor cortex target, C3); see notes. Either way the imagined action is a movement. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a>** | discrete trials (differs) | inferred | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break."<br>EXPERIMENTAL PARADIGM: "The experimental protocol consisted of 5 EEG-fMRI runs with a 20s block design alternating rest and task." (source: dataset readme xp2)<br>Methods, Real-Time Data processing and NF computation, XP2: "is divided by the corresponding signal averaged across the last 6 s of the previous rest block (to take into account the hemodynamic delay)."<br>Fig. 5 caption: "In the last column average (mean + std error) NF scores across 3 NF sessions are shown (rest blocks in white and NF task blocks in grey)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). The paper says XP2 runs alternate rest and task blocks but gives only run lengths; the 20 s rest and task blocks are from the dataset README and match the run lengths. Imagery goes on through each block with no trials. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>No payment or reward is mentioned. In the feedback runs the participant works to bring the ball to the target, but nothing is won or lost by it. |
| Phases | **<a href="../tasks/vocabulary.html#phase-calibration">calibration</a>, <a href="../tasks/vocabulary.html#phase-closed-loop-use">closed loop use</a>, <a href="../tasks/vocabulary.html#phase-transfer">transfer</a>** | calibration, closed loop use (differs) | inferred | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "Data collected from this session was used to identify the region-of-interest (ROI) for fMRI processing and the optimal EEG filter (see next section)."<br>Methods, Real-Time Data processing and NF computation, XP2: "For the second study, a more sophisticated calibration procedure was performed:data collected during the MIpre session were used to identify an optimal spatial filter for EEG and a ROI based on the maximum of activation in the target motor area."<br>Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break."<br>Methods, Experimental Paradigm, XP2: "A MIpost block without feedback concluded the session."<br>MIpre is played without feedback and its recording sets the EEG spatial filter and the fMRI region of interest for the runs that follow: calibration (stated). The three feedback runs are closed_loop_use. The last run without feedback is taken as transfer by analogy with XP1, where the paper calls the same run a transfer block; for XP2 the paper only says it concluded the session. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Real-Time Data processing and NF computation, XP2: "During NF runs the screen displayed instructions and the feedback which consisted of a ball moving in a two-dimensional plot for the 2d group or in a one-dimensional gauge for the 1d group (Fig. 1b)."<br>Instructions and the feedback display are on the screen; instructions are also given verbally. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | symbols (differs) | inferred | Methods, Real-Time Data processing and NF computation, XP2: "During NF runs the screen displayed instructions and the feedback which consisted of a ball moving in a two-dimensional plot for the 2d group or in a one-dimensional gauge for the 1d group (Fig. 1b)."<br>Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>The screen shows instructions (text) and a ball on a gauge or in a two-dimensional plot. Whether XP2 used the same word cue as XP1 is not said. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a> | computer screen, brain computer interface | stated | Methods, Data acquisition: "a rear-facing mirror fixed on the top of the head coil allowed the subjects to view the screen."<br>Methods, Real-Time Data processing and NF computation, XP2: "EEG NF scores were then smoothed over the last 4 values, normalized and converted in the visual feedback (ball movement) every 250 ms."<br>Methods, Real-Time Data processing and NF computation, XP2: "The fMRI NF index was averaged over the last three volumes and translated in a movement of the ball in the NF animation every second."<br>An LCD screen seen through a mirror. In the feedback runs the EEG and BOLD scores move the ball, so the recorded brain signal is the input. There is no response device. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break."<br>EXPERIMENTAL PARADIGM: "The experimental protocol consisted of 5 EEG-fMRI runs with a 20s block design alternating rest and task." (source: dataset readme xp2)<br>Methods, Real-Time Data processing and NF computation, XP2: "is divided by the corresponding signal averaged across the last 6 s of the previous rest block (to take into account the hemodynamic delay)."<br>Fig. 5 caption: "In the last column average (mean + std error) NF scores across 3 NF sessions are shown (rest blocks in white and NF task blocks in grey)."<br>The paper says XP2 runs alternate rest and task blocks but gives only run lengths; the 20 s rest and task blocks are from the dataset README and match the run lengths. Imagery goes on through each block with no trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | continuous feedback | stated | Methods, Real-Time Data processing and NF computation, XP2: "During NF runs the screen displayed instructions and the feedback which consisted of a ball moving in a two-dimensional plot for the 2d group or in a one-dimensional gauge for the 1d group (Fig. 1b)."<br>Methods, Real-Time Data processing and NF computation, XP2: "EEG NF scores were then smoothed over the last 4 values, normalized and converted in the visual feedback (ball movement) every 250 ms."<br>Methods, Real-Time Data processing and NF computation, XP2: "The fMRI NF index was averaged over the last three volumes and translated in a movement of the ball in the NF animation every second."<br>Feedback runs only. The ball follows the EEG every 250 ms and the BOLD signal every second during each block; no right-or-wrong verdict and no end-of-run score is described. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Methods, Participants: "Thirty right-handed NF-naïve healthy subjects were involved, of which 12 were female (mean age 33.7 ± 9.9 years old)."<br>Table 3: "Table 3. Participant demographic for XP2. Participants ID, age and sex is indicated, together with the NF tasks listed in the order they performed them."<br>Healthy right-handed adults; the 17 public XP2 participants were 26 to 66 years old (Table 3). One participant (66, 1d group) is over 60, so older_adults was tested. |

### Settings and material

**Material:** Instructions and a ball on a screen seen through a mirror in the MR scanner: for the 1d group a ball on a vertical gauge whose darkest top part is the target; for the 2d group a ball in a plane whose two axes are the EEG and the fMRI score. The EEG score is 8-30 Hz desynchronization relative to rest after a spatial filter set in MIpre; the fMRI score is the BOLD change in a motor region of interest relative to a background slice.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (task) and 20 (rest) | s | stated | EXPERIMENTAL PARADIGM: "The experimental protocol consisted of 5 EEG-fMRI runs with a 20s block design alternating rest and task." (source: dataset readme xp2)<br>Stated only in the dataset README; the paper's XP2 section gives run lengths, which fit 8 rest-task pairs of 40 s. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 min 20 s (each run); 1 min break between feedback runs | run length | stated | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 8 per run (MIpre, each of 3 feedback runs, MIpost) | task blocks | inferred | Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break."<br>EXPERIMENTAL PARADIGM: "Each subjects had 3 runs. 8 blocks per run." (source: dataset readme xp2)<br>EXPERIMENTAL PARADIGM: "_task-MIpre : motor imagery run without NF. 8 blocks." (source: dataset readme xp2)<br>320 s divided by 40 s per rest-task pair gives 8; the dataset README says 8 blocks per run. The length of MIpost is not given in the paper. |
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 250 ms (EEG); 1 s (BOLD) | - | stated | Methods, Real-Time Data processing and NF computation, XP2: "EEG NF scores were then smoothed over the last 4 values, normalized and converted in the visual feedback (ball movement) every 250 ms."<br>Methods, Real-Time Data processing and NF computation, XP2: "The fMRI NF index was averaged over the last three volumes and translated in a movement of the ball in the NF animation every second." |

### Combined games

- Rest Task, interleaved. Rest blocks alternate with the imagery blocks in every run (20 s each per the dataset README); the rest blocks are the baseline of the feedback scores.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before and during the session the task and the feedback display are explained in writing and aloud; the participant is told to imagine a hand movement kinaesthetically and not to make it, and lies still in the scanner. | stated | Methods, Experimental Paradigm, XP2: "As for the first study, the experimental procedure and the NF task were carefully explained to participants before and during the experiment, in the form of written and verbal instructions."<br>Methods, Experimental Paradigm, XP2: "Similar instructions for kinaesthetic MI were given and the two NF metaphors (bi-dimensional 2d and unidimensional 1d) described."<br>Usage Notes: "We therefore decided to repeat to participants before each training session to stay still and not to execute the imagined movement and we verified via video monitoring that these instructions were respected." |
| 2 | Run MIpre: motor imagery blocks alternating with rest, no feedback (5 min 20 s). Its recording sets the EEG filter and the fMRI region of interest. | stated | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "Data collected from this session was used to identify the region-of-interest (ROI) for fMRI processing and the optimal EEG filter (see next section)." |
| 3 | Three feedback runs of 5 min 20 s with a 1 min break between them: in each imagery block a ball moves with the EEG and fMRI scores. The 1d group tries to bring the ball to the top of the gauge; the 2d group moves a ball in a plane whose axes are the EEG and fMRI scores (the paper does not name a target for the 2d display). | stated | Methods, Experimental Paradigm, XP2: "Three NF runs followed, each of 5 min and 20 s and spaced by a 1 min break."<br>Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>Methods, Experimental Paradigm, XP2: "In the second group (2d) subjects could regulate separately the contribution of EEG and fMRI activities on the left and right axes, respectively (Fig. 2)."<br>Methods, Real-Time Data processing and NF computation, XP2: "During NF runs the screen displayed instructions and the feedback which consisted of a ball moving in a two-dimensional plot for the 2d group or in a one-dimensional gauge for the 1d group (Fig. 1b)." |
| 4 | Run MIpost: motor imagery blocks alternating with rest, no feedback. | stated | Methods, Experimental Paradigm, XP2: "A MIpost block without feedback concluded the session." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Feedback display (between groups): one-dimensional gauge (1d), two-dimensional plot with EEG and fMRI on separate axes (2d) | stated | Methods, Experimental Paradigm, XP2: "For the first group (1d) a ball moving on a mono-dimensional gauge was shown, and participants instructed to bring the ball towards the target (top, darkest areas of the gauge) by imagining moving their left hand."<br>Methods, Experimental Paradigm, XP2: "In the second group (2d) subjects could regulate separately the contribution of EEG and fMRI activities on the left and right axes, respectively (Fig. 2)."<br>Technical Validation: "experiment was intended to characterize a more subtle aspect: the impact of visual representation (2D or 1D) of bimodal NF on the NF performances" |
| Feedback: none (MIpre, MIpost), shown (feedback runs) | stated | Methods, Experimental Paradigm, XP2: "Firstly, a Mipre run (without feedback) was performed (5 min 20 s)."<br>Methods, Experimental Paradigm, XP2: "A MIpost block without feedback concluded the session." |
| Block type: rest, motor imagery | stated | Methods, Real-Time Data processing and NF computation, XP2: "is divided by the corresponding signal averaged across the last 6 s of the previous rest block (to take into account the hemodynamic delay)."<br>Fig. 5 caption: "In the last column average (mean + std error) NF scores across 3 NF sessions are shown (rest blocks in white and NF task blocks in grey)." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG neurofeedback score: event-related desynchronization in 8-30 Hz relative to the preceding rest block | stated | Methods, Real-Time Data processing and NF computation, XP2: "In XP2, EEG NF score was a measure of event-related desynchronization (ERD)"<br>Methods, Real-Time Data processing and NF computation, XP2: "NFeeg (t) is a measure of the desynchronization occurring during MI with respect to the baseline at rest." |
| fMRI neurofeedback score: BOLD change in the motor region of interest minus that of a background slice | stated | Methods, Real-Time Data processing and NF computation, XP2: "BBG(v) is the BOLD signal in a background lower slice, used here in order to normalize by global BOLD signal changes" |
| ERD per block and run, and its scalp and source distribution (technical validation) | stated | Technical Validation: "ERDs for each block and NF run were then computed." |
| BOLD activation of the feedback task against rest (group GLM) | stated | Technical Validation: "BOLD activation maps typically show activation of primary and supplementary motor areas and visual areas during the NF task as compared to rest." |
| Head motion (framewise displacement) and its correlation with the feedback scores | stated | Technical Validation: "A correlation analysis between the FD time-series and the NF signals was then performed." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning) | authors | Technical Validation: "These areas are involved in the planning and imagination of movement."<br>The authors link the motor areas active during the feedback task to the planning and imagination of movement. The catalog has no process for motor imagery; this is the nearest. |

### Participants and recording

**Participants:** n = 20. XP2: 20 healthy right-handed, neurofeedback-naive volunteers; 17 in the public dataset (Table 3: 9 in the 1d group, 8 in the 2d group, ages 26-66).

**Recorded:** EEG (64-channel MR-compatible cap, 63 EEG channels and one ECG channel), fMRI (BOLD, 3T, TR 1 s, upper half of the brain), structural MRI (T1 MPRAGE)

### Game model limits

One entry covers two groups of participants and four kinds of run: a ball on a vertical gauge that mixes the EEG and fMRI activity (with a target at the top), a ball in a plane with the EEG on one axis and the fMRI on the other (no target named), and the runs before and after without a ball. The model does not say which group sees which display.

### Notes

Not stated in the paper for XP2: the rest and task block lengths (from the dataset README), the cue text, the length of MIpost, practice and payment. The paper says participants in the 1d group imagined moving their left hand, but the target is the left motor cortex (C3), the XP1 instruction is the right hand, and the dataset README says right-hand imagery; the left hand is probably a slip. How the 1d gauge combines EEG and fMRI is not said in the paper; the dataset README says it shows the mean of the two scores. Group assignment is called random only in the README. Detailed methods are referred to Perronnet et al. (preprint, ref. 16), not read. Dataset differences: the README of XP2 says 16 subjects (line 15) where the paper says 20 volunteers and 17 public; participants.tsv lists 23; the NF events files end with a ninth rest block (onset 322 s), so the run is 340 s from the first onset against 5 min 20 s in the paper; the README gives an 8-mm smoothing kernel and background slice 3 of 16 for the offline fMRI scores where the paper says 6 mm and slice 6. participants.tsv and the NF events files of on002338 were read but are not cited.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Motor localizer, XP1 (dataset label motorloc): 1 answers are still `assumed`
- Motor localizer, XP1 (dataset label motorloc): 4 differences from the base form of hedtsk_rhythmic_movement
- Motor localizer, XP1 (dataset label motorloc):   rule pacing: 'cued_start', catalog 'self_paced'
- Motor localizer, XP1 (dataset label motorloc):   motivator incentive: ['instructions_only'], catalog ['instructed_emphasis']
- Motor localizer, XP1 (dataset label motorloc):   facet task_io_device: ['computer_screen'], catalog ['keys_or_buttons']
- Motor localizer, XP1 (dataset label motorloc):   combined_with: [('hedtsk_rest', 'interleaved')], catalog []
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost): 1 answers are still `assumed`
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost): 1 answers use the nearest value
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost): 5 differences from hedvar_motor_imagery__with_neurofeedback
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost):   rule temporal_structure: 'continuous', catalog 'discrete_trials'
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost):   phases: ['closed_loop_use', 'transfer'], catalog ['calibration', 'closed_loop_use']
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost):   facet stimulus_type: ['shapes', 'text'], catalog ['symbols']
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost):   facet trial_structure: ['blocked_trials'], catalog ['fixed_time_trials']
- Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost):   combined_with: [('hedtsk_rest', 'interleaved')], catalog []
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost): 1 answers are still `assumed`
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost): 5 differences from hedvar_motor_imagery__with_neurofeedback
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost):   rule temporal_structure: 'continuous', catalog 'discrete_trials'
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost):   phases: ['calibration', 'closed_loop_use', 'transfer'], catalog ['calibration', 'closed_loop_use']
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost):   facet stimulus_type: ['shapes', 'text'], catalog ['symbols']
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost):   facet trial_structure: ['blocked_trials'], catalog ['fixed_time_trials']
- Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost):   combined_with: [('hedtsk_rest', 'interleaved')], catalog []
