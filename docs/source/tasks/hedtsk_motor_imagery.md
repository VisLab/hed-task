(hedtsk_motor_imagery)=
# Motor Imagery Task

**Family:** [Motor performance and speeded response tasks](families/motor_performance.md)

**Also known as:** Kinesthetic Motor Imagery, Imagined Movement, Motor Imagery Paradigm

On a cue the participant imagines making a movement of a part of the body, such as grasping with a hand, moving a foot or the tongue, or walking, for a few seconds while keeping still, and periods of imagery alternate with rest. Nothing is produced, so the measure is the recording made during imagery: the drop in mu and beta power over sensorimotor cortex, the activity of motor areas in fMRI, or how well a classifier tells one imagined movement from another. The recording is often turned into the movement of a display or device in a brain-computer interface; imagining stays the task whatever the display moves, but when the movement is really made, or attempted, it is no longer imagery.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A cue tells the participant which movement to imagine, or a block of imagery begins, and the participant imagines making the movement for a few seconds without moving. No response is made; periods of imagery alternate with rest.

**Compares:** Periods of imagining a movement against rest, or imagining one movement against imagining another.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: imagine making the cued movement while keeping still</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-number-of-trials">number_of_trials</a>, <a href="vocabulary.html#setting-number-of-actions">number_of_actions</a></div></td></tr></table>

**Varies:** Body part imagined (hand, foot, tongue, legs); Number of different movements cued; Kind of imagery instructed (the feeling of the movement, or the sight of it); Feedback from the recording (none, or a display that moves with it); Comparison condition (rest, or the same movement really made)

**Measures:** EEG mu and beta rhythm power over sensorimotor cortex during imagery; fMRI activity of motor areas during imagery; Accuracy of classifying the imagined movement from the recording; Muscle activity (EMG), to check that no movement is made

## Cognitive processes

Every variation of the task is designed to engage:

- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)

## Variations

The 7 variations follow, each written in full, in the stored order and all on the same level.
A phase marked "added" is a phase of the variation that the base form does not state.

<div id="variation-left-right-hand-imagery" class="variation-anchor"></div>

### Left-Right Hand Imagery

A cue, such as an arrow pointing left or right, tells the participant which hand to imagine closing or grasping with; they imagine it for a few seconds without moving and then rest.

**Compares:** Imagery of one hand against imagery of the other hand, and against rest.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: imagine making the cued movement while keeping still</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> an arrow cue for each imagined hand movement.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-other-body-parts" class="variation-anchor"></div>

### Other Body Parts

The imagined movement is of the feet, the tongue or another part of the body instead of a hand, or several body parts are cued in one run.

**Compares:** Imagery of one body part against imagery of another, and against rest.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: imagine making the cued movement while keeping still</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cue for each body part to imagine, such as an arrow or a picture.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-blocked-imagery" class="variation-anchor"></div>

### Blocked Imagery

The same movement is imagined over and over through a block of 20 seconds or more that alternates with rest blocks, instead of one cued movement per trial.

**Compares:** Imagery blocks against rest blocks.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: imagine making the cued movement while keeping still</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cue marking the start of each imagery block and each rest block.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-with-neurofeedback" class="variation-anchor"></div>

### With Neurofeedback

A bar, a ball or another display moves with the recording while the participant imagines, so they can see how well the imagery is being picked up.

**Compares:** Imagery of one movement against imagery of another, with a display that responds to the recording.

<div class="phase-gaps"><b>Not written yet.</b> The stored phases are <code>calibration</code> and <code>closed_loop_use</code>. The description says nothing about the first, so what is presented in it is not written. The player imagines in both stored phases, so the stored rule of the game is written in both.</div>

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-for-calibration">perform_for_calibration</a> <span class="phase-was">added</span></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: imagine making the cued movement while keeping still</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> not written</div><div><b>Responds:</b> nothing</div></td></tr><tr><td class="kv">2. <a href="vocabulary.html#working-phase-control-by-own-signals">control_by_own_signals</a> <span class="phase-was">added</span></td><td><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: imagine the cued movement so that the display moves</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cue for each movement and a display driven by the participant&#x27;s recorded brain activity.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b> nothing</div></td></tr><tr class="phase-all"><td>Every phase</td><td></td><td><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain_computer_interface</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-feedback">feedback</a>: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous_feedback</a></div></td></tr></table>

<div id="variation-cursor-control" class="variation-anchor"></div>

### Cursor Control

A decoder turns the recording into the movement of a cursor, and on each trial the participant uses imagery to bring the cursor to a target on the screen, on one axis or two.

**Compares:** Imagery for one target against imagery for another, scored by whether the cursor reaches the target.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-control-by-own-signals">control_by_own_signals</a> <span class="phase-was">added</span></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: bring the cursor to the target by imagining movements</div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cursor and targets on a screen, with the cursor moved by the decoded recording.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-brain-computer-interface">brain_computer_interface</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-feedback">feedback</a>: <a href="vocabulary.html#facet-feedback-continuous-feedback">continuous_feedback</a></div></td></tr></table>

<div id="variation-imagined-walking-with-an-exoskeleton" class="variation-anchor"></div>

### Imagined Walking with an Exoskeleton

The participant imagines walking while an exoskeleton moves their legs through the steps, so the imagined movement is at the same time imposed on the limbs.

**Compares:** Imagined walking with the legs moved by the exoskeleton against rest.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: imagine walking while the exoskeleton moves the legs <span class="phase-was">(base form: imagine making the cued movement while keeping still)</span></div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cue to imagine walking, and an exoskeleton that moves the legs through the steps.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-proprioceptive">proprioceptive_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-imposed-movement">imposed_movement</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-body-moving-device">body_moving_device</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-visual-imagery-instruction" class="variation-anchor"></div>

### Visual Imagery Instruction

The participant is told to picture the movement as it would look, instead of imagining the feeling of making it.

**Compares:** Imagery of the sight of the movement against imagery of its feel, and against rest.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-imagine-performing-action">imagine_performing_action</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: picture how the cued movement would look, while keeping still <span class="phase-was">(base form: imagine making the cued movement while keeping still)</span></div><div class="kv"><a href="vocabulary.html#rule-imagine-performing-action-imagined-action">imagined_action</a>: <a href="vocabulary.html#rule-imagine-performing-action-imagined-action-moving">moving</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a cue for each movement, with the instruction to picture how it looks.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

## Studies compared with this task

- [Dreyer et al. (2023)](../papers/dreyer_2023_large_eeg_database.md), Left and right hand motor imagery BCI training, Graz protocol (dataset label imagery): the variant "With Neurofeedback"; 3 differences (draft model)
- [Guttmann-Flury et al. (2025)](../papers/guttmann_flury_2025_dataset_combining_eeg.md), Motor imagery of hand grasping (MI): base form; 2 differences (draft model)
- [Lee et al. (2019)](../papers/lee_2019_openbmi_bci.md), MI paradigm (dataset label imagery): new variant of the variant "With Neurofeedback"; 1 difference (draft model)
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

