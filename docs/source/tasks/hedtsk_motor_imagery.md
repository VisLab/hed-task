(hedtsk_motor_imagery)=
# Motor Imagery Task

**Family:** [Motor performance and speeded response tasks](families/motor_performance.md)

**Also known as:** Kinesthetic Motor Imagery, Imagined Movement, Motor Imagery Paradigm

On a cue the participant imagines making a movement of a part of the body, such as grasping with a hand, moving a foot or the tongue, or walking, for a few seconds while keeping still, and periods of imagery alternate with rest. Nothing is produced, so the measure is the recording made during imagery: the drop in mu and beta power over sensorimotor cortex, the activity of motor areas in fMRI, or how well a classifier tells one imagined movement from another. The recording is often turned into the movement of a display or device in a brain-computer interface; imagining stays the task whatever the display moves, but when the movement is really made, or attempted, it is no longer imagery.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A cue tells the participant which movement to imagine, or a block of imagery begins, and the participant imagines making the movement for a few seconds without moving. No response is made; periods of imagery alternate with rest.
- Compares: Periods of imagining a movement against rest, or imagining one movement against imagining another.
- Game type: <a href="vocabulary.html#game-imagine-action">Imagine performing an action</a>
- Imagined action: <a href="vocabulary.html#rule-imagine-action-imagined-action-moving">moving</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-number-of-alternatives">number of alternatives</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Body part imagined (hand, foot, tongue, legs)
  - Number of different movements cued
  - Kind of imagery instructed (the feeling of the movement, or the sight of it)
  - Feedback from the recording (none, or a display that moves with it)
  - Comparison condition (rest, or the same movement really made)
- Measures:
  - EEG mu and beta rhythm power over sensorimotor cortex during imagery
  - FMRI activity of motor areas during imagery
  - Accuracy of classifying the imagined movement from the recording
  - Muscle activity (EMG), to check that no movement is made

## Cognitive processes

Every variation of the task is designed to engage:

- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Population: <a href="vocabulary.html#facet-population-adults">adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-blocked-imagery"></span>Blocked Imagery
  - The same movement is imagined over and over through a block of 20 seconds or more that alternates with rest blocks, instead of one cued movement per trial.
  - - Compares: Imagery blocks against rest blocks.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-cursor-control"></span>Cursor Control
  - A decoder turns the recording into the movement of a cursor, and on each trial the participant uses imagery to bring the cursor to a target on the screen, on one axis or two.
  - - Compares: Imagery for one target against imagery for another, scored by whether the cursor reaches the target.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a>
    - Phases: <a href="vocabulary.html#phase-closed-loop-use">closed loop use</a>
* - <span id="variation-imagined-walking-with-an-exoskeleton"></span>Imagined Walking with an Exoskeleton
  - The participant imagines walking while an exoskeleton moves their legs through the steps, so the imagined movement is at the same time imposed on the limbs.
  - - Compares: Imagined walking with the legs moved by the exoskeleton against rest.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-imposed-movement">imposed movement</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-body-moving-device">body moving device</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-left-right-hand-imagery"></span>Left-Right Hand Imagery
  - A cue, such as an arrow pointing left or right, tells the participant which hand to imagine closing or grasping with; they imagine it for a few seconds without moving and then rest.
  - - Compares: Imagery of one hand against imagery of the other hand, and against rest.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-other-body-parts"></span>Other Body Parts
  - The imagined movement is of the feet, the tongue or another part of the body instead of a hand, or several body parts are cued in one run.
  - - Compares: Imagery of one body part against imagery of another, and against rest.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-visual-imagery-instruction"></span>Visual Imagery Instruction
  - The participant is told to picture the movement as it would look, instead of imagining the feeling of making it.
  - - Compares: Imagery of the sight of the movement against imagery of its feel, and against rest.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-with-neurofeedback"></span>With Neurofeedback
  - A bar, a ball or another display moves with the recording while the participant imagines, so they can see how well the imagery is being picked up.
  - - Compares: Imagery of one movement against imagery of another, with a display that responds to the recording.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a>
    - Phases: <a href="vocabulary.html#phase-calibration">calibration</a>, <a href="vocabulary.html#phase-closed-loop-use">closed loop use</a>
```

## Studies compared with this task

- [Dreyer et al. (2023)](../papers/dreyer_2023_large_eeg_database.md), Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery): the variant "With Neurofeedback"; 3 differences (draft model)
- [Guttmann-Flury et al. (2025)](../papers/guttmann_flury_2025_dataset_combining_eeg.md), Motor imagery of hand grasping (MI): base form; 2 differences (draft model)
- [Lee et al. (2019)](../papers/lee_2019_openbmi_bci.md), MI paradigm (dataset label imagery): the variant "With Neurofeedback"; 0 differences (draft model)
- [Lioi et al. (2020)](../papers/lioi_2020_simultaneous_eeg_fmri.md), Motor imagery neurofeedback, XP1 (dataset labels MIpre, eegNF, fmriNF, eegfmriNF, MIpost): new variant of the variant "With Neurofeedback"; 4 differences (draft model)
- [Lioi et al. (2020)](../papers/lioi_2020_simultaneous_eeg_fmri.md), Motor imagery neurofeedback, XP2 (dataset labels MIpre, 1dNF, 2dNF, MIpost): new variant of the variant "With Neurofeedback"; 4 differences (draft model)
- [Ortiz et al. (2023)](../papers/ortiz_2023_eeg_database_cognitive.md), Motor imagery of gait while walking in the exoskeleton (dataset event motor_imagery): new variant; 3 differences (draft model)
- [Schalk et al. (2004)](../papers/schalk_2004_bci2000_general_purpose.md), Imagined fist or feet movement, Tasks 2 and 4 (dataset label motion): base form; 2 differences (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Left/right cursor control (LR): the variant "Cursor Control"; 1 difference (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Up/down cursor control (UD): the variant "Cursor Control"; 1 difference (draft model)
- [Stieger et al. (2021)](../papers/stieger_2021_continuous_sensorimotor_rhythm.md), Two-dimensional cursor control (2D): the variant "Cursor Control"; 1 difference (draft model)

## External links

- Cognitive Atlas: [imagined movement](https://www.cognitiveatlas.org/task/id/trm_4c899005b11d5)

- BrainMap: [Imagined Movement](https://www.brainmap.org/taxonomy/paradigms/Imagined_Movement.html) (provisional); CogPO: [Imagined Movement Paradigm](http://www.wiki.cogpo.org/index.php?title=Imagined_Movement_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Eye-BCI multimodal MI/ME dataset from Guttmann-Flury et al 2025: [10.82901/nemar.nm000235](https://doi.org/10.82901/nemar.nm000235)
- Dreyer et al. 2023 - A large EEG database with users' profile information for motor imagery brain-computer interface research: [10.82901/nemar.nm000250](https://doi.org/10.82901/nemar.nm000250) (variation [With Neurofeedback](#variation-with-neurofeedback))
- Ortiz2023: Motor imagery during walking with a lower-limb exoskeleton: [10.82901/nemar.nm000320](https://doi.org/10.82901/nemar.nm000320)
- Lee et al. 2019 (Motor Imagery) - EEG dataset and OpenBMI toolbox for three BCI paradigms: an investigation into BCI illiteracy: [10.82901/nemar.nm000338](https://doi.org/10.82901/nemar.nm000338) (variation [With Neurofeedback](#variation-with-neurofeedback))
- Stieger et al. 2021 - Continuous sensorimotor rhythm based brain computer interface learning in a large population: [10.82901/nemar.nm000339](https://doi.org/10.82901/nemar.nm000339) (variation [Cursor Control](#variation-cursor-control))
- A multi-modal human neuroimaging dataset for data integration: simultaneous EEG and fMRI acquisition during a motor imagery neurofeedback task: XP1: [10.82901/nemar.on002336](https://doi.org/10.82901/nemar.on002336) (variation [With Neurofeedback](#variation-with-neurofeedback))
- A multi-modal human neuroimaging dataset for data integration: simultaneous EEG and fMRI acquisition during a motor imagery neurofeedback task: XP2: [10.82901/nemar.on002338](https://doi.org/10.82901/nemar.on002338) (variation [With Neurofeedback](#variation-with-neurofeedback))
- EEG Motor Movement/Imagery Dataset: [10.82901/nemar.on004362](https://doi.org/10.82901/nemar.on004362)

