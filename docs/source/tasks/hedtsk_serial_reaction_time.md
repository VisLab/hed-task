(hedtsk_serial_reaction_time)=
# Serial Reaction Time Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md) (also [Motor performance and speeded response tasks](families/motor_performance.md))

**Also known as:** SRTT, Serial RT, Serial Reaction Time

A stimulus appears at one of several locations and the participant responds as fast as possible with the response that matches its location. Unknown to them, the locations follow a repeating sequence in some blocks and a random order in others. Faster responses to the repeating sequence than to random order show that the sequence was learned, often without awareness of it.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A stimulus appears at one of several locations, in a repeating sequence that the participant is not told about. The participant responds to each location with the matching response as fast as possible. Blocks with the sequence alternate with blocks in random order. Optional: afterwards the participant is asked whether a sequence was noticed, asked to reproduce it, or shown fragments to recognize.

**Compares:** Responses to a repeating sequence against responses to random order.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: respond to each stimulus with its matching response, as fast as possible</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden_regularity</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-list-length">list_length</a></div></td></tr></table>

**Varies:** Sequence length and complexity; Sequence vs. random blocks; Explicit vs. implicit instruction; Secondary task (dual-task interference); Sequence structure (probabilistic vs. deterministic)

**Measures:** RT slowing when sequence is replaced by random order (sequence learning effect); Explicit sequence knowledge (generation task, recognition); Offline consolidation gains

## Cognitive processes

Every variation of the task is designed to engage:

- [Motor sequence learning](../processes/motor_preparation_timing_and_execution.md#hed-motor-sequence-learning)
- [Implicit memory](../processes/implicit_and_statistical_learning.md#hed-implicit-memory)
- [Procedural memory](../processes/implicit_and_statistical_learning.md#hed-procedural-memory)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)
- [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)

Each variation lists the further processes it engages.

## Variations

The 4 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-keypress-srtt" class="variation-anchor"></div>

### Keypress SRTT

A symbol appears at one of several screen locations, each mapped to a key, and the participant presses the matching key as fast as possible. The locations follow a repeating sequence in some blocks and a random order in others.

**Compares:** Response times in blocks with the repeating sequence against blocks in random order.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to each stimulus with its matching response, as fast as possible</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">where the symbol is, by pressing the key for that place as fast as possible</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden_regularity</a></div><div class="phase-sub">the places follow a repeating sequence in some blocks and a random order in others</div></td><td><div><b>Presented:</b> a stimulus at one of several screen locations, each mapped to a key, following a repeating sequence or a random order.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-alternating-serial-reaction-time-asrt" class="variation-anchor"></div>

### Alternating Serial Reaction Time (ASRT)

Positions that follow a fixed sequence alternate item by item with random positions, so the regularity spans every other element, and the participant presses the matching key for each.

**Compares:** Responses to the positions that follow the sequence against the random positions between them.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to each stimulus with its matching response, as fast as possible</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">where the item is, by pressing the key for that place</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden_regularity</a></div><div class="phase-sub">places that follow a fixed sequence alternate, item by item, with random places</div></td><td><div><b>Presented:</b> a stimulus at one of several screen locations, with sequence positions alternating with random positions.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-arm-reaching-foot-stepping-srtt" class="variation-anchor"></div>

### Arm-Reaching/Foot-Stepping SRTT

The responses are reaches to targets or steps onto floor pads instead of finger presses, as the targets light up in a repeating sequence or a random order.

**Compares:** Response times for the repeating sequence against random order, in arm or foot movements.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to each stimulus with its matching response, as fast as possible</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">which target lit up, by reaching to it or stepping onto its floor pad</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden_regularity</a></div><div class="phase-sub">the targets light up in a repeating sequence or in a random order</div></td><td><div><b>Presented:</b> targets or floor pads that light up at several locations, in a repeating sequence or a random order.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-motion-capture">motion_capture</a>, <a href="vocabulary.html#facet-task-io-device-pedal">pedal</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-cross-modal-srtt" class="variation-anchor"></div>

### Cross-Modal SRTT

The cues are tones of different pitches, each mapped to a key, instead of visual positions, or the sense used for the cues switches between learning and test.

**Compares:** Response times for the repeating sequence against random order, within one sense and across senses.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond to each stimulus with its matching response, as fast as possible</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">which tone was played, by pressing the key for its pitch</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden_regularity</a></div><div class="phase-sub">the tones follow a repeating sequence or a random order</div></td><td><div><b>Presented:</b> tones of different pitches, each mapped to a key, following a repeating sequence or a random order.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)

## Key references

- Nissen, M. J., & Bullemer, P. (1987). Attentional requirements of learning: Evidence from performance measures. *Cognitive Psychology*, 19(1), 1-32. ([DOI](https://doi.org/10.1016/0010-0285(87)90002-8))
- Robertson, E. M. (2007). The serial reaction time task: Implicit motor skill learning? *Journal of Neuroscience*, 27(38), 10073-10075. ([DOI](https://doi.org/10.1523/jneurosci.2747-07.2007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17881512/))
- Grafton, S. T., Hazeltine, E., & Ivry, R. B. (1995). Functional mapping of sequence learning in normal humans. *Journal of Cognitive Neuroscience*, 7(4), 497-510. ([DOI](https://doi.org/10.1162/jocn.1995.7.4.497), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23961907/))

## Further references

- Janacsek, K., & Nemeth, D. (2012). Predicting the future: From implicit learning to consolidation. *International Journal of Psychophysiology*, 83(2), 213-221. ([DOI](https://doi.org/10.1016/j.ijpsycho.2011.11.012), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22154521/))
- Abrahamse, E. L., Jiménez, L., Verwey, W. B., & Clegg, B. A. (2010). Representing serial action and perception. *Psychonomic Bulletin & Review*, 17(5), 603-623. ([DOI](https://doi.org/10.3758/pbr.17.5.603), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21037157/))
- Siegert, R. J., Taylor, K. D., Weatherall, M., & Abernethy, D. A. (2006). Is implicit sequence learning impaired in Parkinson's disease? A meta-analysis. *Neuropsychology*, 20(4), 490-495. [Updated: Clark, G. M., Lum, J. A., & Ullman, M. T. (2014). A meta-analysis and meta-regression of serial reaction time task performance in Parkinson's disease. *Neuropsychology*, 28(6), 945-958.] ([DOI](https://doi.org/10.1037/0894-4105.20.4.490), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16846267/))

## External links

- Cognitive Atlas: [serial reaction time task](https://www.cognitiveatlas.org/task/id/trm_4f241c735e7f6)

