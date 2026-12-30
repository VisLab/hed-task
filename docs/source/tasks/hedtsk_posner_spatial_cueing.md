(hedtsk_posner_spatial_cueing)=
# Posner Spatial Cueing Task

**Family:** [Attentional cueing and orienting tasks](families/attentional_cueing.md)

**Also known as:** Posner Task, Spatial Cueing Task

A cue comes before a target. It may say where the target will appear, what it will look like, or only that it is about to come, and the participant responds to the target. When the cue is right on most trials, responses are faster after a correct cue than after a misleading one, which shows how attention is moved to a place, a feature or an object before the eyes move.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A cue comes before a target and gives information about where the target will appear, what it will look like, or that it is about to come. The target then appears and the participant detects or discriminates it.

**Compares:** Targets that a cue predicted correctly against targets that a cue predicted wrongly or not at all.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-proportion-congruent">proportion_congruent</a></div></td></tr></table>

**Varies:** Cue type (exogenous/peripheral, endogenous/central, double/alerting); Cue validity (proportion valid trials); SOA; Target task (detection vs. discrimination); Fixation offset (gap vs. overlap); Cue dimension (target feature vs. location); Cue placement (within vs. between objects)

**Measures:** RT difference between valid and invalid trials (attention effect); Costs (invalid - neutral) and benefits (neutral - valid); IOR at long SOAs

## Cognitive processes

Every variation of the task is designed to engage:

- [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
- [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting)
- [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
- [Attention shifting](../processes/selective_and_sustained_attention.md#hed-attention-shifting)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)

Each variation lists the further processes it engages.

## Variations

The 6 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-peripheral-spatial-cueing" class="variation-anchor"></div>

### Peripheral Spatial Cueing

Two boxes stand left and right of a fixation point. One box flashes as a cue, and then a target appears in the flashed box (valid cue) or in the other box (invalid cue). The participant presses a key as soon as the target appears.

**Compares:** Targets in the cued box against targets in the other box.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the target has appeared, by a key press as soon as it appears</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">where the target may appear: one of two boxes flashes, and the target comes in that box or in the other</div></td><td><div><b>Presented:</b> a central fixation point with two marked peripheral locations, a cue (a peripheral flash) and a target at the cued or the other location.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-double-cue-paradigm" class="variation-anchor"></div>

### Double-Cue Paradigm

Both boxes flash at once before the target, so the cue warns that a target is coming without saying where. The participant presses a key as soon as the target appears in one of the boxes.

**Compares:** Targets after a warning that gives no location against targets after no warning.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the target has appeared, by a key press as soon as it appears</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-alerting-cue">alerting_cue</a></div><div class="phase-sub">that a target is coming, and not where: both boxes flash at once</div></td><td><div><b>Presented:</b> two marked locations that flash together as a cue, then a target in one of them.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-feature-based-cueing" class="variation-anchor"></div>

### Feature-Based Cueing

Before the target, a cue tells the participant which color or orientation the target will have, instead of where it will be. The participant presses a key as soon as the target appears.

**Compares:** Targets whose feature the cue named against targets with another feature.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the target has appeared, by a key press as soon as it appears</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-feature-cue">feature_cue</a></div><div class="phase-sub">which color or orientation the target will have</div></td><td><div><b>Presented:</b> a cue naming a color or orientation, then a target with that feature or another.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention)

<div id="variation-object-based-cueing" class="variation-anchor"></div>

### Object-Based Cueing

Two elongated bars are shown, and a cue flashes at one end of one bar. The target then appears at the cued end, at the other end of the same bar, or at an end of the other bar at the same distance from the cue. The participant presses a key as soon as it appears.

**Compares:** Targets in the cued object but at an uncued place against targets in the other object at the same distance from the cue.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the target has appeared, by a key press as soon as it appears</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">where the target may appear: a cue flashes at one end of one of two bars</div></td><td><div><b>Presented:</b> two elongated objects with a cue at one end of one, then a target at the same or another end.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention)

<div id="variation-cross-modal-cueing" class="variation-anchor"></div>

### Cross-Modal Cueing

A sound from one side or a touch on one hand cues that side. A visual target then appears on the cued side or on the other side, and the participant presses a key as soon as it appears.

**Compares:** Visual targets on the side of the sound or touch against targets on the other side.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the visual target has appeared, by a key press as soon as it appears</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">the side the target may appear on, by a sound from that side or a touch on that hand</div></td><td><div><b>Presented:</b> a sound from one side or a touch on one hand as the cue, then a visual target on either side.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-tactile">tactile_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-pressure">pressure</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception)

<div id="variation-detection-vs-discrimination-targets" class="variation-anchor"></div>

### Detection vs. Discrimination Targets

A cue flashes at one place and the target then appears there or at another place. The participant either presses for any target, or reports which of two target forms appeared.

**Compares:** Targets at the cued place against targets at another place, when the response is detecting or discriminating the target.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">that a target has appeared, or which of two target forms appeared</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">where the target may appear: a cue flashes at one place, and the target comes there or at another place</div></td><td><div><b>Presented:</b> a cue at one place, then a target of one of two forms at the same or another place.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>One key for any target, or one of two keys for the form of the target, depending on the condition.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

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

