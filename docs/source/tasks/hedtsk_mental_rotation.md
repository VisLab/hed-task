(hedtsk_mental_rotation)=
# Mental Rotation Task

**Family:** [Spatial cognition and navigation tasks](families/spatial_navigation.md) (also [Perceptual judgment and psychophysics tasks](families/perceptual_judgment.md))

**Also known as:** MRT, Shepard-Metzler Task, Mental Rotation

Participants judge whether a figure that is turned away from a reference orientation is the same as the reference or its mirror image; the figure may be shown with a second figure to compare or alone, and may be a block figure, a letter or a hand. The more the figure is turned, the longer the judgment takes, and response time rises roughly linearly with the angle, which suggests that the figure is rotated in the mind. The task measures spatial visualization and visuospatial working memory.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A figure is shown turned through some angle from a reference orientation, alone or together with a second figure. Participants judge whether the figure is the same as the reference or its mirror image (for hands, whether it is a left or a right hand).
- Compares: Judgments of figures turned through a larger angle against figures turned through a smaller angle.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Reference: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-viewpoint-angle">viewpoint angle</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Angular disparity between the two figures (0-180 degrees)
  - Stimulus complexity
  - Dimensionality (2D vs. 3D)
  - Task rule (hand laterality judgment vs. same-or-mirror comparison)
  - Concurrent movement (hand rotation congruent or incongruent with the imagined rotation)
  - Rotation frame (self-rotation vs. object rotation)
- Measures:
  - RT as a function of angular disparity (linear slope = rotation rate)
  - Accuracy
  - The RT-angle linear function

## Cognitive processes

Every variation of the task is designed to engage:

- [Mental rotation](../processes/spatial_cognition_and_navigation.md#hed-mental-rotation)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
- [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-2d-shape-rotation"></span>2D Shape Rotation
  - A single flat letter, digit or polygon, turned in the picture plane, is judged to be normal or mirror-reversed against its remembered upright form, instead of being compared with a partner on screen.
  - - Compares: Judgments of items turned through a larger angle against items turned through a smaller angle.
    - Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-body-part-rotation-hand-laterality"></span>Body Part Rotation (Hand Laterality)
  - A single picture of a hand in some orientation is classified as a left or a right hand, instead of two pictures being compared as same or mirrored.
  - - Compares: Judgments of hands turned through a larger angle against hands turned through a smaller angle.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-egocentric-vs-allocentric-rotation"></span>Egocentric vs. Allocentric Rotation
  - In one condition the participant imagines turning themselves to a new viewpoint and reports what they would see; in the other they imagine the object turning while they stay still.
  - - Compares: Judgments when imagining oneself turning against judgments when imagining the object turning.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)
* - <span id="variation-embodied-motor-assisted-rotation"></span>Embodied/Motor-Assisted Rotation
  - While judging, the participant turns a handle or rotates a hand in the same or the opposite direction as the imagined rotation.
  - - Compares: Judgments when the hand turns the same way as the imagined rotation against when it turns the opposite way.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>
    - Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-produce-movement">produce movement</a> (A hand movement is made while the rotation judgment is formed)
* - <span id="variation-mirror-vs-identical-discrimination"></span>Mirror vs. Identical Discrimination
  - One turned figure is shown per trial and judged to be the standard figure or its mirror image, so the comparison is with a figure held in memory.
  - - Compares: Judgments of figures turned through a larger angle against figures turned through a smaller angle.
    - Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-paired-block-figure-rotation"></span>Paired Block-Figure Rotation
  - Two figures, usually 3D block shapes, are shown side by side at different orientations; the participant presses a key to say whether they are the same figure turned or mirror images of each other.
  - - Compares: Judgments of pairs turned through a larger angle against pairs turned through a smaller angle.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-virtual-reality-mental-rotation"></span>Virtual Reality Mental Rotation
  - The objects are shown in stereoscopic 3D through a head-mounted display and may be walked around or handled; the participant still judges whether they are the same or mirror images.
  - - Compares: Judgments of objects turned through a larger angle against objects turned through a smaller angle, seen in virtual reality.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>
    - Experimental environment: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a>
```

## Key references

- Shepard, R. N., & Metzler, J. (1971). Mental rotation of three-dimensional objects. *Science*, 171(3972), 701-703. ([DOI](https://doi.org/10.1126/science.171.3972.701), [PubMed](https://pubmed.ncbi.nlm.nih.gov/5540314/))
- Zacks, J. M. (2008). Neuroimaging studies of mental rotation: A meta-analysis and review. *Journal of Cognitive Neuroscience*, 20(1), 1-19. ([DOI](https://doi.org/10.1162/jocn.2008.20.1.1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17919082/))

## Further references

- Milivojevic, B., et al. (2023). Imaging the spin: Disentangling the core processes underlying mental rotation by meta-analysis. *Neuroscience & Biobehavioral Reviews*, 147, 105131. ([DOI](https://doi.org/10.1016/j.neubiorev.2023.105187))

## External links

- Cognitive Atlas: [mental rotation task](https://www.cognitiveatlas.org/task/id/trm_4c8990810541d)

- BrainMap: [Mental Rotation](https://www.brainmap.org/taxonomy/paradigms/Mental_Rotation.html) (provisional); CogPO: [Mental Rotation Paradigm](http://www.wiki.cogpo.org/index.php?title=Mental_Rotation_Paradigm)

