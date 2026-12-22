(hedtsk_multiple_object_tracking)=
# Multiple Object Tracking Task

**Family:** [Visual search and tracking tasks](families/visual_search_and_tracking.md)

**Also known as:** MOT, Pylyshyn Tracking, Multiple Object Tracking

A set of identical objects moves about the display. A few are marked at the start as targets, then all look alike and keep moving for several seconds. At the end the participant says which objects were the targets. Accuracy as the load grows, for example with more targets or faster movement, measures how many objects can be kept in attention at once.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A set of identical objects is shown and a few of them are marked as targets. All objects move independently for several seconds. The participant then says which objects were the targets.
- Compares: Tracking accuracy under higher load, such as more targets or faster movement, against lower load.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: Depends on the variation
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-number-of-distractors">number of distractors</a>, <a href="vocabulary.html#setting-number-of-targets">number of targets</a>
- Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-hold-state">hold state</a> (Gaze is held on the fixation target while the main game is played)

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Number of targets
  - Number of distractors
  - Speed of motion
  - Tracking duration
  - Added identity report for tracked objects
  - Occlusion during tracking (barriers or vanishing)
  - Grouping of tracked objects (clusters vs. independent)
- Measures:
  - Tracking accuracy (proportion correct)
  - Capacity estimate (Pylyshyn's 4+/-1)
  - Effects of load on accuracy

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Divided attention](../processes/selective_and_sustained_attention.md#hed-divided-attention)
- [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention)
- [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)
- [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-3d-mot-neurotracker"></span>3D MOT (NeuroTracker)
  - Spheres move within a simulated three-dimensional volume seen through a stereoscopic display, and the participant tracks the marked ones. A staircase raises the speed after a correct answer and lowers it after an error to find the fastest speed the participant can track.
  - - Compares: Tracking accuracy at different speeds, to find the fastest trackable speed.
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is several picks, one for each target.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-stereoscopic-display">stereoscopic display</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-auditory-mot-analogs"></span>Auditory MOT Analogs
  - Sounds move around the listener in a virtual auditory space. A few are marked as targets at the start, and after the movement the participant says which sounds were the targets.
  - - Compares: Tracking accuracy with more target sounds against fewer.
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is several picks, one for each target.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-classic-mot"></span>Classic MOT
  - Eight to sixteen identical circles are shown and a few flash as targets. All circles then move independently and randomly for several seconds, and the participant clicks on the circles they think were the targets.
  - - Compares: Accuracy with more targets against accuracy with fewer.
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is several picks, one for each target.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-identity-mot-mit"></span>Identity-MOT (MIT)
  - The participant tracks the targets as in the classic form. Each object also carries a hidden identity (a letter, picture or color) that is shown at the start, and at the end the participant is cued with a position and says which identity belonged to the object there.
  - - Compares: Memory for the identity of tracked objects against memory for their positions.
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-cued-recall">cued recall</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-probe-based-mot"></span>Probe-Based MOT
  - The participant tracks the targets as in the classic form. During or after the movement one object is highlighted and the participant presses yes or no for whether it is a target.
  - - Compares: Probes on target objects against probes on distractors.
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
```

## Key references

- Pylyshyn, Z. W., & Storm, R. W. (1988). Tracking multiple independent targets: Evidence for a parallel tracking mechanism. *Spatial Vision*, 3(3), 179-197. ([DOI](https://doi.org/10.1163/156856888x00122), [PubMed](https://pubmed.ncbi.nlm.nih.gov/3153671/))
- Cavanagh, P., & Alvarez, G. A. (2005). Tracking multiple targets with multifocal attention. *Trends in Cognitive Sciences*, 9(7), 349-354. ([DOI](https://doi.org/10.1016/j.tics.2005.05.009), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15953754/))

## Further references

- Meyerhoff, H. S., Papenmeier, F., & Huff, M. (2017). Studying visual attention using the multiple object tracking paradigm: A tutorial review. *Attention, Perception, & Psychophysics*, 79(5), 1255-1274. ([DOI](https://doi.org/10.3758/s13414-017-1338-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28584953/))
- Oksama, L., & Hyönä, J. (2016). Position tracking and identity tracking are separate systems: Evidence from eye movements. *Cognition*, 146, 393-409. ([DOI](https://doi.org/10.1016/j.cognition.2015.10.016), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26529194/))
- Alvarez, G. A., & Franconeri, S. L. (2007). How many objects can you track? Evidence for a resource-limited attentive tracking mechanism. *Journal of Vision*, 7(13), 14. ([DOI](https://doi.org/10.1167/7.13.14), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17997642/))
- Drew, T., & Vogel, E. K. (2008). Neural measures of individual differences in selecting and tracking multiple moving objects. *Journal of Neuroscience*, 28(16), 4183-4191. ([DOI](https://doi.org/10.1523/jneurosci.0556-08.2008), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18417697/))

## External links

- BrainMap: [Visual Pursuit/Tracking](https://www.brainmap.org/taxonomy/paradigms/Visual_Pursuit-Tracking.html) (close match, provisional); CogPO: [Visual Pursuit/Tracking Paradigm](http://www.wiki.cogpo.org/index.php?title=Visual_Pursuit_or_Tracking_Paradigm)

