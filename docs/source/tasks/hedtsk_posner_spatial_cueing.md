(hedtsk_posner_spatial_cueing)=
# Posner Spatial Cueing Task

**Family:** [Attentional cueing and orienting tasks](families/attentional_cueing.md)

**Also known as:** Posner Task, Spatial Cueing Task

A cue comes before a target. It may say where the target will appear, what it will look like, or only that it is about to come, and the participant responds to the target. When the cue is right on most trials, responses are faster after a correct cue than after a misleading one, which shows how attention is moved to a place, a feature or an object before the eyes move.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A cue comes before a target and gives information about where the target will appear, what it will look like, or that it is about to come. The target then appears and the participant detects or discriminates it.
- Compares: Targets that a cue predicted correctly against targets that a cue predicted wrongly or not at all.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Cue: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
- Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-hold-state">hold state</a> (Gaze is held on the fixation target while the main game is played)

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Cue type (exogenous/peripheral, endogenous/central, double/alerting)
  - Cue validity (proportion valid trials)
  - SOA
  - Target task (detection vs. discrimination)
  - Fixation offset (gap vs. overlap)
  - Cue dimension (target feature vs. location)
  - Cue placement (within vs. between objects)
- Measures:
  - RT difference between valid and invalid trials (attention effect)
  - Costs (invalid - neutral) and benefits (neutral - valid)
  - IOR at long SOAs

## Cognitive processes

Every variation of the task is designed to engage:

- [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
- [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting)
- [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
- [Attention shifting](../processes/selective_and_sustained_attention.md#hed-attention-shifting)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-cross-modal-cueing"></span>Cross-Modal Cueing
  - A sound from one side or a touch on one hand cues that side. A visual target then appears on the cued side or on the other side, and the participant presses a key as soon as it appears.
  - - Compares: Visual targets on the side of the sound or touch against targets on the other side.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a single category, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-tactile">tactile</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-pressure">pressure</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception)
* - <span id="variation-detection-vs-discrimination-targets"></span>Detection vs. Discrimination Targets
  - A cue flashes at one place and the target then appears there or at another place. The participant either presses for any target, or reports which of two target forms appeared.
  - - Compares: Targets at the cued place against targets at another place, when the response is detecting or discriminating the target.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand. One key for any target, or one of two keys for the form of the target, depending on the condition.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-double-cue-paradigm"></span>Double-Cue Paradigm
  - Both boxes flash at once before the target, so the cue warns that a target is coming without saying where. The participant presses a key as soon as the target appears in one of the boxes.
  - - Compares: Targets after a warning that gives no location against targets after no warning.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-alerting-cue">alerting cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a single category, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-feature-based-cueing"></span>Feature-Based Cueing
  - Before the target, a cue tells the participant which color or orientation the target will have, instead of where it will be. The participant presses a key as soon as the target appears.
  - - Compares: Targets whose feature the cue named against targets with another feature.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-feature-cue">feature cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a single category, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention)
* - <span id="variation-object-based-cueing"></span>Object-Based Cueing
  - Two elongated bars are shown, and a cue flashes at one end of one bar. The target then appears at the cued end, at the other end of the same bar, or at an end of the other bar at the same distance from the cue. The participant presses a key as soon as it appears.
  - - Compares: Targets in the cued object but at an uncued place against targets in the other object at the same distance from the cue.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a single category, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention)
* - <span id="variation-peripheral-spatial-cueing"></span>Peripheral Spatial Cueing
  - Two boxes stand left and right of a fixation point. One box flashes as a cue, and then a target appears in the flashed box (valid cue) or in the other box (invalid cue). The participant presses a key as soon as the target appears.
  - - Compares: Targets in the cued box against targets in the other box.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a single category, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
```

## Studies compared with this task

- [Busch and VanRullen (2010)](../papers/busch_2010_spontaneous_eeg_oscillations.md), Cued detection of threshold light flashes: new variant; 4 differences (draft model)

## Key references

- Posner, M. I. (1980). Orienting of attention. *Quarterly Journal of Experimental Psychology*, 32(1), 3-25. ([DOI](https://doi.org/10.1080/00335558008248231), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7367577/))
- Corbetta, M., & Shulman, G. L. (2002). Control of goal-directed and stimulus-driven attention in the brain. *Nature Reviews Neuroscience*, 3(3), 201-215. ([DOI](https://doi.org/10.1038/nrn755), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11994752/))
- Corbetta, M., Kincade, J. M., Lewis, C., Snyder, A. Z., & Sapir, A. (2005). Neural basis and recovery of spatial attention deficits in spatial neglect. *Nature Neuroscience*, 8(11), 1603-1610. ([DOI](https://doi.org/10.1038/nn1574), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16234807/))

## Further references

- Chica, A. B., Martín-Arévalo, E., Botta, F., & Lupiáñez, J. (2014). The Spatial Orienting paradigm: How to design and interpret spatial attention experiments. *Neuroscience & Biobehavioral Reviews*, 40, 35-51. ([DOI](https://doi.org/10.1016/j.neubiorev.2014.01.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24462751/))
- Theeuwes, J. (2019). Goal-driven, stimulus-driven, and history-driven selection. *Current Opinion in Psychology*, 29, 97-101. ([DOI](https://doi.org/10.1016/j.copsyc.2018.12.024), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30711911/))
- Petersen, S. E., & Posner, M. I. (2012). The attention system of the human brain: 20 years after. *Annual Review of Neuroscience*, 35, 73-89. ([DOI](https://doi.org/10.1146/annurev-neuro-062111-150525), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22524787/))
- Dugué, L., Merriam, E. P., Heeger, D. J., & Carrasco, M. (2020). Differential impact of endogenous and exogenous attention on activity in human visual cortex. *Scientific Reports*, 10, 21274. ([DOI](https://doi.org/10.1038/s41598-020-78172-x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/33277552/))

## External links

- Cognitive Atlas: [Posner cueing task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949d17)

