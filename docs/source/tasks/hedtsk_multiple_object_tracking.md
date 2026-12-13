(hedtsk_multiple_object_tracking)=
# Multiple Object Tracking Task

**Family:** [Visual search and tracking tasks](families/visual_search_and_tracking.md)

**Also known as:** MOT, Pylyshyn Tracking, Multiple Object Tracking

In the Multiple Object Tracking task, participants view a set of identical objects (typically 8-16 circles), a subset of which are briefly designated as targets (by flashing or color). All objects then move independently and randomly for several seconds, and participants must track the targets among distractors. After movement stops, participants identify which objects were the original targets. Performance is measured as tracking accuracy as a function of target load (typically 1-5 targets). The task provides a direct index of how many individual objects can be simultaneously tracked - a measure of visual attention capacity, estimated at approximately 4 objects.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A set of identical objects (dots) move randomly. a subset is designated as targets. After the targets are highlighted, all dots move for several seconds, then participants identify which dots were targets.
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
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-number-of-distractors">number of distractors</a>, <a href="vocabulary.html#setting-number-of-targets">number of targets</a>
- Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, [Fixate Task](hedtsk_fixate.md) (Gaze is held on the fixation target while the main game is played)
- Material: 8-16 identical circles, a few briefly flashed or colored as targets, that then move independently and randomly.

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
  - The spheres move in a simulated three-dimensional volume seen through a stereoscopic display and a staircase adjusts speed to find the fastest trackable rate.
  - - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-stereoscopic-display">stereoscopic display</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-auditory-mot-analogs"></span>Auditory MOT Analogs
  - The moving items are sounds that move around the listener in virtual auditory space and the target sounds are tracked by ear.
  - - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-identity-mot-mit"></span>Identity-MOT (MIT)
  - Each object carries a hidden identity (letter, picture, or color) and at the end the participant reports which identity is at each target position, so identities bound to tracked positions are studied and recalled to a position cue.
  - - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-cued-recall">cued recall</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-multiple-object-tracking-task-original-form"></span>Multiple Object Tracking Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-probe-based-mot"></span>Probe-Based MOT
  - One object is highlighted during or after movement and the participant answers yes or no to whether it is a target, a single old/new judgment instead of selecting all targets.
  - - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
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

- CogPO: [Visual Pursuit/Tracking Paradigm](http://www.wiki.cogpo.org/index.php?title=Visual_Pursuit_or_Tracking_Paradigm) (close match)

