(hedtsk_continuous_recognition)=
# Continuous Recognition Task

**Family:** [Recall and recognition memory tests](families/recall_and_recognition.md)

**Also known as:** Continuous Recognition, Continuous Recognition Memory Task, Continuous Recognition Paradigm

Items such as words or pictures are presented one at a time in a single stream, and some of them come again later. For each item the participant says at once whether it is new or has appeared before, so every item is answered and is also something to remember for later. There is no separate study list and no separate test. The number of items between the first and the second showing of an item, the lag, sets how long the item must be remembered. In the mnemonic similarity form some pictures resemble an earlier picture without being the same, and the participant has a third answer for them.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Items are presented one at a time in one stream, and some items come again later in the stream. The participant says of each item, as it appears, whether it has appeared before in the stream.

**Compares:** Items that have appeared before against new items, by the number of items in between.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-based-on-rules">respond_based_on_rules</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: say of each item whether it has appeared before</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-asks-compare">compare</a></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-reference">reference</a>: <a href="vocabulary.html#rule-respond-based-on-rules-reference-held-in-mind">held_in_mind</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-lag">lag</a></div></td></tr></table>

**Varies:** Lag (number of items between the first and the second presentation); Number of repetitions of an item; Lure similarity (mnemonic similarity parameter); Stimulus type (words, pictures, faces); Response deadline

**Measures:** Hit rate by lag; False alarm rate; d-prime (discriminability); RT; Lure discrimination index (LDI: p('similar'|lure) - p('similar'|foil)); ERP old/new effects

## Cognitive processes

Every variation of the task is designed to engage:

- [Recognition](../processes/long_term_memory.md#hed-recognition)
- [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
- [Familiarity](../processes/long_term_memory.md#hed-familiarity)

Each variation lists the further processes it engages.

## Variations

The 2 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-continuous-recognition" class="variation-anchor"></div>

### Continuous Recognition

Items appear in one continuous stream, and for each item the participant says whether it is new or has appeared before. An item may repeat again later.

**Compares:** Repeated items against new items, in how often each is called old.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-based-on-rules">respond_based_on_rules</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: say of each item whether it has appeared before</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-asks-compare">compare</a></div><div class="phase-sub">whether the item is the same as one shown earlier in the series</div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-cue">cue</a>: <a href="vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-based-on-rules-reference">reference</a>: <a href="vocabulary.html#rule-respond-based-on-rules-reference-held-in-mind">held_in_mind</a></div><div class="phase-sub">every item shown so far</div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always_respond</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-rule-stability">rule_stability</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate">target_stimulus_rate</a>: <a href="vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a stream of items, many of which repeat.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-words">words</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Recollection](../processes/long_term_memory.md#hed-recollection), [Retrieval](../processes/long_term_memory.md#hed-retrieval)

<div id="variation-continuous-mst" class="variation-anchor"></div>

### Continuous MST

Pictures appear in one continuous stream, and as each appears the participant says whether it is new, a repeat of an earlier picture, or similar to an earlier picture.

**Compares:** Pictures that resemble an earlier picture against repeated and new pictures.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-based-on-rules">respond_based_on_rules</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: say whether each item is new, repeated or similar to an earlier one <span class="phase-was">(base form: say of each item whether it has appeared before)</span></div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-asks-compare">compare</a></div><div class="phase-sub">whether the picture is the same as an earlier picture, similar to one, or new</div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-cue">cue</a>: <a href="vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-based-on-rules-reference">reference</a>: <a href="vocabulary.html#rule-respond-based-on-rules-reference-held-in-mind">held_in_mind</a></div><div class="phase-sub">every picture shown so far</div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always_respond</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-rule-source">rule_source</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-rule-stability">rule_stability</a>: <a href="vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate">target_stimulus_rate</a>: <a href="vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> a stream of pictures in which some repeat and some are similar to earlier pictures.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 3</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-stimulus-similarity">stimulus_similarity</a> <span class="phase-was">(base form: <a href="vocabulary.html#setting-lag">lag</a>)</span></div></td></tr></table>

**Also engages:** [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion)

## Key references

- Shepard, R. N., & Teghtsoonian, M. (1961). Retention of information under conditions approaching a steady state. *Journal of Experimental Psychology*, 62(3), 302-309. ([DOI](https://doi.org/10.1037/h0048606), [PubMed](https://pubmed.ncbi.nlm.nih.gov/13911664/))
- Kirwan, C. B., & Stark, C. E. L. (2007). Overcoming interference: An fMRI investigation of pattern separation in the medial temporal lobe. *Learning & Memory*, 14(9), 625-633. ([DOI](https://doi.org/10.1101/lm.663507), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17848502/))

## Further references

- Bakker, A., Kirwan, C. B., Miller, M., & Stark, C. E. L. (2008). Pattern separation in the human hippocampal CA3 and dentate gyrus. *Science*, 319(5870), 1640-1642. ([DOI](https://doi.org/10.1126/science.1152882), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18356518/))

## External links

- Cognitive Atlas: [continuous recognition paradigm](https://www.cognitiveatlas.org/task/id/tsk_4a57abb9499c7)

