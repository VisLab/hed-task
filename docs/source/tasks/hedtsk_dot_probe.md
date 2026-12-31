(hedtsk_dot_probe)=
# Dot-Probe Task

**Family:** [Attentional cueing and orienting tasks](families/attentional_cueing.md)

**Also known as:** Visual Probe Task, Attentional Probe

Two items, one of them emotionally salient (such as a threatening face) and the other neutral, appear side by side briefly. They disappear and a probe appears where one of them was; the participant responds to the probe. Faster responses when the probe replaces the salient item show attention drawn to it, and slower responses show attention turned away from it.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Two items, one emotionally salient and one neutral, appear briefly at different places on the screen. A probe appears at the place of one of them and the participant responds to it.

**Compares:** Probes that replace the salient item against probes that replace the neutral item.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: respond to the probe that follows each pair of items</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** Stimulus valence (threat, positive, neutral); Stimulus duration; Probe location (congruent with threat vs. incongruent); Stimulus type (faces, words, scenes or objects)

**Measures:** RT difference between congruent and incongruent probe trials (attentional bias score); Vigilance vs. avoidance patterns

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
- [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
- [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
- [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting)

## Variations

The 4 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-face-dot-probe" class="variation-anchor"></div>

### Face Dot-Probe

A threatening (or other emotional) face and a neutral face appear side by side for about half a second. A dot then appears where one of the faces was and the participant presses the key for the side on which it appeared.

**Compares:** Probes replacing the emotional face against probes replacing the neutral face.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to the probe that follows each pair of items</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">the side on which the dot appeared</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">nothing the player is told: a threatening or other emotional face and a neutral face are shown side by side, and the dot comes where one of them was</div></td><td><div><b>Presented:</b> pairs of faces, one emotional and one neutral, followed by a dot at the place of one of them.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div><div class="kv"><a href="vocabulary.html#facet-social-aspect">social_aspect</a>: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social_stimuli</a></div></td></tr></table>

<div id="variation-word-dot-probe" class="variation-anchor"></div>

### Word Dot-Probe

A threat word and a neutral word appear together briefly. A probe then appears where one of the words was and the participant presses the key for the side on which it appeared.

**Compares:** Probes replacing the threat word against probes replacing the neutral word.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to the probe that follows each pair of items</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">the side on which the probe appeared</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">nothing the player is told: a threat word and a neutral word are shown together, and the probe comes where one of them was</div></td><td><div><b>Presented:</b> pairs of words, one threatening and one neutral, followed by a probe at the place of one of them.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-pictorial-dot-probe" class="variation-anchor"></div>

### Pictorial Dot-Probe

An emotional and a neutral photograph of a scene or an object appear together briefly. A probe then appears where one of the photographs was and the participant presses the key for its side.

**Compares:** Probes replacing the emotional photograph against probes replacing the neutral photograph.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to the probe that follows each pair of items</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">the side on which the probe appeared</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">nothing the player is told: an emotional and a neutral photograph are shown together, and the probe comes where one of them was</div></td><td><div><b>Presented:</b> pairs of photographs, one emotional and one neutral, followed by a probe at the place of one of them.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-detection-vs-classification-probe" class="variation-anchor"></div>

### Detection vs. Classification Probe

After a pair of faces, one emotional and one neutral, a probe appears at the place of one of them. The participant does not say where it was: they either press one key as soon as the probe appears, or say which of two probe forms it was.

**Compares:** Probes replacing the emotional face against probes replacing the neutral face, when the response is detecting or classifying the probe.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to the probe that follows each pair of items</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the probe has appeared, or which of two forms the probe has</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-location-cue">location_cue</a></div><div class="phase-sub">nothing the player is told: an emotional and a neutral face are shown, and the probe comes where one of them was</div></td><td><div><b>Presented:</b> pairs of faces, one emotional and one neutral, followed by one of two probe forms at the place of one of them.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>One key for any probe, or one of two keys for the form of the probe, depending on the condition.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div><div class="kv"><a href="vocabulary.html#facet-social-aspect">social_aspect</a>: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social_stimuli</a></div></td></tr></table>

## Key references

- MacLeod, C., Mathews, A., & Tata, P. (1986). Attentional bias in emotional disorders. *Journal of Abnormal Psychology*, 95(1), 15-20. ([DOI](https://doi.org/10.1037/0021-843x.95.1.15))
- Mogg, K., & Bradley, B. P. (1998). A cognitive-motivational analysis of anxiety. *Behaviour Research and Therapy*, 36(9), 809-848. ([DOI](https://doi.org/10.1016/s0005-7967(98)00063-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9701859/))
- Bar-Haim, Y., Lamy, D., Pergamin, L., Bakermans-Kranenburg, M. J., & van IJzendoorn, M. H. (2007). Threat-related attentional bias in anxious and nonanxious individuals: A meta-analytic study. *Psychological Bulletin*, 133(1), 1-24. ([DOI](https://doi.org/10.1037/0033-2909.133.1.1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17201568/))

## Further references

- Kruijt, A.-W., Parsons, S., & Fox, E. (2019). A meta-analysis of bias at baseline in RCTs of attention bias modification: No evidence for dot-probe bias towards threat in clinical anxiety and PTSD. *Journal of Abnormal Psychology*, 128(6), 563-573. ([DOI](https://doi.org/10.1037/abn0000406), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31368735/))
- Price, R. B., Kuckertz, J. M., Siegle, G. J., Ladouceur, C. D., Silk, J. S., Ryan, N. D., ... & Amir, N. (2015). Empirical recommendations for improving the stability of the dot-probe task in clinical research. *Psychological Assessment*, 27(2), 365-376. ([DOI](https://doi.org/10.1037/pas0000036), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25419646/))
- Zvielli, A., Bernstein, A., & Koster, E. H. W. (2015). Temporal dynamics of attentional bias. *Clinical Psychological Science*, 3(5), 772-788. ([DOI](https://doi.org/10.1177/2167702614551572))
- Schmukle, S. C. (2005). Unreliability of the dot probe task. *European Journal of Personality*, 19(7), 595-605. ([DOI](https://doi.org/10.1002/per.554))

## External links

- Cognitive Atlas: [attention bias](https://www.cognitiveatlas.org/task/id/trm_50df0d8dc717b) (close match)

### Datasets

Datasets that may run the task, not yet checked:

- Can we dissociate hypervigilance to social threats from altered perceptual decision-making processes in lonely individuals? An exploration with Drift Diffusion Modelling and event-related potentials.: [10.82901/nemar.on004626](https://doi.org/10.82901/nemar.on004626)

