(hedtsk_mental_rotation)=
# Mental Rotation Task

**Family:** [Spatial cognition and navigation tasks](families/spatial_navigation.md) (also [Perceptual judgment and psychophysics tasks](families/perceptual_judgment.md))

**Also known as:** MRT, Shepard-Metzler Task, Mental Rotation

Participants judge whether a figure that is turned away from a reference orientation is the same as the reference or its mirror image; the figure may be shown with a second figure to compare or alone, and may be a block figure, a letter or a hand. The more the figure is turned, the longer the judgment takes, and response time rises roughly linearly with the angle, which suggests that the figure is rotated in the mind. The task measures spatial visualization and visuospatial working memory.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A figure is shown turned through some angle from a reference orientation, alone or together with a second figure. Participants judge whether the figure is the same as the reference or its mirror image (for hands, whether it is a left or a right hand).

**Compares:** Judgments of figures turned through a larger angle against figures turned through a smaller angle.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-viewpoint-angle">viewpoint_angle</a></div></td></tr></table>

**Varies:** Angular disparity between the two figures (0-180 degrees); Stimulus complexity; Dimensionality (2D vs. 3D); Task rule (hand laterality judgment vs. same-or-mirror comparison); Concurrent movement (hand rotation congruent or incongruent with the imagined rotation); Rotation frame (self-rotation vs. object rotation)

**Measures:** RT as a function of angular disparity (linear slope = rotation rate); Accuracy; The RT-angle linear function

## Cognitive processes

Every variation of the task is designed to engage:

- [Mental rotation](../processes/spatial_cognition_and_navigation.md#hed-mental-rotation)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
- [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The 7 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-paired-block-figure-rotation" class="variation-anchor"></div>

### Paired Block-Figure Rotation

Two figures, usually 3D block shapes, are shown side by side at different orientations; the participant presses a key to say whether they are the same figure turned or mirror images of each other.

**Compares:** Judgments of pairs turned through a larger angle against pairs turned through a smaller angle.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">whether the two figures are the same figure turned or mirror images of each other</div></td><td><div><b>Presented:</b> pairs of 2D or 3D figures (block figures, letters or hands) turned relative to each other, identical or mirror-reversed.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-2d-shape-rotation" class="variation-anchor"></div>

### 2D Shape Rotation

A single flat letter, digit or polygon, turned in the picture plane, is judged to be normal or mirror-reversed against its remembered upright form, instead of being compared with a partner on screen.

**Compares:** Judgments of items turned through a larger angle against items turned through a smaller angle.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">whether the turned letter, digit or polygon is normal or mirror-reversed</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-reference">reference</a>: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held_in_mind</a></div><div class="phase-sub">the remembered upright form of the letter, digit or polygon</div></td><td><div><b>Presented:</b> single letters, digits or polygons turned in the picture plane, normal or mirror-reversed.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-body-part-rotation-hand-laterality" class="variation-anchor"></div>

### Body Part Rotation (Hand Laterality)

A single picture of a hand in some orientation is classified as a left or a right hand, instead of two pictures being compared as same or mirrored.

**Compares:** Judgments of hands turned through a larger angle against hands turned through a smaller angle.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">whether the pictured hand is a left or a right hand</div></td><td><div><b>Presented:</b> pictures of left and right hands in different orientations.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-mirror-vs-identical-discrimination" class="variation-anchor"></div>

### Mirror vs. Identical Discrimination

One turned figure is shown per trial and judged to be the standard figure or its mirror image, so the comparison is with a figure held in memory.

**Compares:** Judgments of figures turned through a larger angle against figures turned through a smaller angle.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">whether the turned figure is the standard figure or its mirror image</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-reference">reference</a>: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held_in_mind</a></div><div class="phase-sub">the standard figure, kept in memory</div></td><td><div><b>Presented:</b> single figures turned through different angles, either the standard figure or its mirror image.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-embodied-motor-assisted-rotation" class="variation-anchor"></div>

### Embodied/Motor-Assisted Rotation

While judging, the participant turns a handle or rotates a hand in the same or the opposite direction as the imagined rotation.

**Compares:** Judgments when the hand turns the same way as the imagined rotation against when it turns the opposite way.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">whether the two figures are the same or mirror images, while the player turns a handle or a hand</div></td><td><div><b>Presented:</b> figures turned through different angles, with a handle or a hand movement made during the judgment.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#ways-of-combining-games">combined_with</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a>, <a href="vocabulary.html#ways-of-combining-games">how</a>: <a href="vocabulary.html#how-throughout">throughout</a></div><div class="phase-sub">A hand movement is made while the rotation judgment is formed.</div></td></tr></table>

<div id="variation-virtual-reality-mental-rotation" class="variation-anchor"></div>

### Virtual Reality Mental Rotation

The objects are shown in stereoscopic 3D through a head-mounted display and may be walked around or handled; the participant still judges whether they are the same or mirror images.

**Compares:** Judgments of objects turned through a larger angle against objects turned through a smaller angle, seen in virtual reality.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">whether the two objects are the same or mirror images</div></td><td><div><b>Presented:</b> 3D objects shown in a head-mounted display, turned through different angles.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-immersive-display">immersive_display</a>, <a href="vocabulary.html#facet-task-io-device-handheld-controller">handheld_controller</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-egocentric-vs-allocentric-rotation" class="variation-anchor"></div>

### Egocentric vs. Allocentric Rotation

In one condition the participant imagines turning themselves to a new viewpoint and reports what they would see; in the other they imagine the object turning while they stay still.

**Compares:** Judgments when imagining oneself turning against judgments when imagining the object turning.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a></div><div class="phase-sub">what would be seen after an imagined turn, of the player in one condition and of the object in the other</div></td><td><div><b>Presented:</b> pictures of objects or scenes, with an instruction to imagine turning oneself or the object.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)

## Key references

- Shepard, R. N., & Metzler, J. (1971). Mental rotation of three-dimensional objects. *Science*, 171(3972), 701-703. ([DOI](https://doi.org/10.1126/science.171.3972.701), [PubMed](https://pubmed.ncbi.nlm.nih.gov/5540314/))
- Zacks, J. M. (2008). Neuroimaging studies of mental rotation: A meta-analysis and review. *Journal of Cognitive Neuroscience*, 20(1), 1-19. ([DOI](https://doi.org/10.1162/jocn.2008.20.1.1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17919082/))

## Further references

- Milivojevic, B., et al. (2023). Imaging the spin: Disentangling the core processes underlying mental rotation by meta-analysis. *Neuroscience & Biobehavioral Reviews*, 147, 105131. ([DOI](https://doi.org/10.1016/j.neubiorev.2023.105187))

## External links

- Cognitive Atlas: [mental rotation task](https://www.cognitiveatlas.org/task/id/trm_4c8990810541d)

- BrainMap: [Mental Rotation](https://www.brainmap.org/taxonomy/paradigms/Mental_Rotation.html) (provisional); CogPO: [Mental Rotation Paradigm](http://www.wiki.cogpo.org/index.php?title=Mental_Rotation_Paradigm)

