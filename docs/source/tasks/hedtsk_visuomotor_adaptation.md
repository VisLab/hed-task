(hedtsk_visuomotor_adaptation)=
# Visuomotor Adaptation Task

**Family:** [Motor performance and speeded response tasks](families/motor_performance.md)

**Also known as:** MTT, Mirror Drawing, Mirror Tracing, Mirror Tracing Task

The participant traces a path or reaches to targets with the hand while the visual feedback of the movement is altered, for example seen in a mirror, turned by a fixed angle or shifted sideways by prism goggles. The altered view conflicts with the felt movement, and over repeated trials the participant adapts. Tracing time, errors and the rate of improvement measure sensorimotor adaptation and procedural learning, which stays intact in amnesia.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** The participant traces a path or reaches to targets with the hand while the visual feedback of the movement is altered, for example reversed in a mirror. They keep the movement accurate despite the conflict between what they see and what they feel, over repeated trials. Optional: tracing is practiced in one session and retested hours or days later with no practice between.

**Compares:** Movement with altered visual feedback against movement with normal feedback, and early trials against late trials as the participant adapts.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-number-of-trials">number_of_trials</a></div></td></tr></table>

**Varies:** Path complexity; Practice blocks; Dominant vs. non-dominant hand; Visuomotor mapping (left-right mirror, up-down or two-axis mirror, rotation); Visual field shift (prism goggles; reach to targets)

**Measures:** Tracing time; Number of boundary errors; Improvement across trials (learning curve)

## Cognitive processes

Every variation of the task is designed to engage:

- [Visuomotor adaptation](../processes/motor_preparation_timing_and_execution.md#hed-visuomotor-adaptation)
- [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control)
- [Procedural memory](../processes/implicit_and_statistical_learning.md#hed-procedural-memory)
- [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection)
- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)

Each variation lists the further processes it engages.

## Variations

The 5 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-mirror-star-tracing" class="variation-anchor"></div>

### Mirror Star Tracing

The participant traces the outline of a star, or another path, with a pencil while seeing the paper and their hand only in a mirror that reverses the view, and tries to stay inside the lines across several trials.

**Compares:** Tracing with the mirror-reversed view against tracing with a direct view, and early against late trials.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div><div class="kv"><a href="vocabulary.html#rule-produce-movement-movement">movement</a>: <a href="vocabulary.html#rule-produce-movement-movement-traced-path">traced_path</a></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-pacing">pacing</a>: <a href="vocabulary.html#rule-produce-movement-pacing-self-paced">self_paced</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-selection">selection</a>: <a href="vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a star outline to trace on paper, and a mirror or screen that hides the hand and shows the page reversed.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> traces the outline with a pencil</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-writing-device">writing_device</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-computerized-mirror-tracing" class="variation-anchor"></div>

### Computerized Mirror Tracing

The participant moves a mouse or stylus to trace a path shown on a screen while the cursor's movement is mirror-reversed by the software; there is no physical mirror and no feel of the track's edge.

**Compares:** Tracing with a reversed cursor against a normal cursor, and early against late trials.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div><div class="kv"><a href="vocabulary.html#rule-produce-movement-movement">movement</a>: <a href="vocabulary.html#rule-produce-movement-movement-traced-path">traced_path</a></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-pacing">pacing</a>: <a href="vocabulary.html#rule-produce-movement-pacing-self-paced">self_paced</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-selection">selection</a>: <a href="vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a path on a screen and a cursor whose movement is mirrored in software.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> traces the path with a mouse or stylus</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-stylus">stylus</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-rotation-non-mirror-variants" class="variation-anchor"></div>

### Rotation (Non-Mirror) Variants

The cursor moves in a direction turned by a fixed angle from the hand's movement, instead of mirror-reversed, while the participant traces a path with a mouse or stylus.

**Compares:** Tracing with the rotated cursor against a normal cursor, and early against late trials.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div><div class="kv"><a href="vocabulary.html#rule-produce-movement-movement">movement</a>: <a href="vocabulary.html#rule-produce-movement-movement-traced-path">traced_path</a></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-pacing">pacing</a>: <a href="vocabulary.html#rule-produce-movement-pacing-self-paced">self_paced</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-selection">selection</a>: <a href="vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a path on a screen and a cursor whose movement is rotated by a fixed angle.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> traces the path with a mouse or stylus</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="vocabulary.html#facet-task-io-device-stylus">stylus</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-prism-adaptation-analog" class="variation-anchor"></div>

### Prism Adaptation Analog

The participant wears goggles with prisms that shift the scene sideways and reaches to visible targets instead of tracing a shape; the first reaches miss and then adapt.

**Compares:** Reaches with the shifted view against reaches without it, and early against late reaches.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div><div class="kv"><a href="vocabulary.html#rule-produce-movement-movement">movement</a>: <a href="vocabulary.html#rule-produce-movement-movement-aimed-movement">aimed_movement</a></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-pacing">pacing</a>: <a href="vocabulary.html#rule-produce-movement-pacing-self-paced">self_paced</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-selection">selection</a>: <a href="vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> prism goggles that shift the view sideways, and targets to reach to.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> reaches to the targets</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Reaching](../processes/motor_preparation_timing_and_execution.md#hed-reaching)

<div id="variation-dual-hand-mirror-tracing" class="variation-anchor"></div>

### Dual-Hand Mirror Tracing

Both hands trace paths at the same time, each seeing its movement mirror-reversed.

**Compares:** Tracing with both hands in the reversed view against tracing with one hand.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-produce-movement">produce_movement</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: trace or reach accurately although the view of the movement is altered</div><div class="kv"><a href="vocabulary.html#rule-produce-movement-movement">movement</a>: <a href="vocabulary.html#rule-produce-movement-movement-traced-path">traced_path</a></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-pacing">pacing</a>: <a href="vocabulary.html#rule-produce-movement-pacing-self-paced">self_paced</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-produce-movement-selection">selection</a>: <a href="vocabulary.html#rule-produce-movement-selection-fixed">fixed</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> two paths to trace, one for each hand, seen only in a mirror.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div></div><div><b>Responds:</b> traces a path with each hand at the same time</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-writing-device">writing_device</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

## Studies compared with this task

- [Srisrisawang and Müller-Putz (2024)](../papers/srisrisawang_2024_simultaneous_encoding_speed.md), Four-direction center-out reaching with quick or slow speed and near or far distance: new task, compared with the variant "Prism Adaptation Analog"; 3 differences (draft model)

## Key references

- Gabrieli, J. D. E., Corkin, S., Mickel, S. F., & Growdon, J. H. (1993). Intact acquisition and long-term retention of mirror-tracing skill in Alzheimer's disease and in global amnesia. *Behavioral Neuroscience*, 107(6), 899-910. ([DOI](https://doi.org/10.1037/0735-7044.107.6.899), [PubMed](https://pubmed.ncbi.nlm.nih.gov/8136066/))
- Sanes, J. N. (2003). Neocortical mechanisms in motor learning. *Current Opinion in Neurobiology*, 13(2), 225-231. ([DOI](https://doi.org/10.1016/s0959-4388(03)00046-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12744978/))

## Further references

- Halsband, U., & Lange, R. K. (2006). Motor learning in man: A review of functional and clinical studies. *Journal of Physiology-Paris*, 99(4-6), 414-424. ([DOI](https://doi.org/10.1016/j.jphysparis.2006.03.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16730432/))
- Treutwein, B., & Strasburger, H. (1999). Fitting the psychometric function. *Perception & Psychophysics*, 61(1), 87-106. [Methodological context for motor learning curves] ([DOI](https://doi.org/10.3758/bf03211951), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10070202/))
- Hardwick, R. M., Rottschy, C., Miall, R. C., & Eickhoff, S. B. (2013). A quantitative meta-analysis and review of motor learning in the human brain. *NeuroImage*, 67, 283-297. ([DOI](https://doi.org/10.1016/j.neuroimage.2012.11.020), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23194819/))
- Boyd, L. A., & Winstein, C. J. (2004). Cerebellar stroke impairs temporal but not spatial accuracy during implicit motor learning. *Neurorehabilitation and Neural Repair*, 18(3), 134-143. ([DOI](https://doi.org/10.1177/0888439004269072), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15375273/))

## External links

- Cognitive Atlas: [mirror tracing task](https://www.cognitiveatlas.org/task/id/trm_4f244a67d5b17) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- BNCI 2025-001 Motor Kinematics Reaching dataset: [10.82901/nemar.nm000162](https://doi.org/10.82901/nemar.nm000162) (variation [Prism Adaptation Analog](#variation-prism-adaptation-analog))

