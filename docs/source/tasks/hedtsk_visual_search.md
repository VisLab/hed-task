(hedtsk_visual_search)=
# Visual Search Task

**Family:** [Visual search and tracking tasks](families/visual_search_and_tracking.md)

**Also known as:** Feature Search, Conjunction Search

The participant looks for a target among other items and reports whether it is there or where it is. How response time grows as items are added shows how efficient the search is: a target that differs from the others in one feature is found about as fast among many items as among few, while a target defined by a combination of features takes longer with each added item.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** An array of items is displayed. The participant searches for a target among the other items and reports whether it is there or where it is.

**Compares:** Search time as the number of items grows, for targets that are easy to tell from the other items against targets that are hard to tell from them.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-number-of-targets">number_of_targets</a>, <a href="vocabulary.html#setting-set-size">set_size</a>, <a href="vocabulary.html#setting-stimulus-similarity">stimulus_similarity</a>, <a href="vocabulary.html#setting-target-probability">target_probability</a></div></td></tr></table>

**Varies:** Set size; Target-distractor similarity; Feature vs. conjunction target; Target prevalence; Display duration; Number of targets per display (multiple targets, with patch leaving); Display type (real-world scene vs. simple array); Target information before the display (feature cue or preview); Irrelevant singleton distractor (color singleton vs. none); Display onset (preview of half the distractors vs. simultaneous); Memory set size (hybrid search through a memorized set)

**Measures:** RT x set size slope (search efficiency); Intercept; Accuracy; Miss rate at low target prevalence

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention)
- [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
- [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention)

Each variation lists the further processes it engages.

## Variations

The 8 variations follow, each written in full, in the stored order and all on the same level.
A phase marked "added" is a phase of the variation that the base form does not state.

<div id="variation-feature-and-conjunction-search" class="variation-anchor"></div>

### Feature and Conjunction Search

An array of shapes or letters is shown. The participant presses one key if the target is present and another if it is absent. The target differs from the other items in one feature, or in a combination of features, and the number of items changes from display to display.

**Compares:** Targets defined by one feature against targets defined by a combination of features, at each number of items.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">whether the target is among the shapes or letters of the array</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the array</div></td><td><div><b>Presented:</b> an array of items with a target defined by one feature or by a conjunction of features among distractors (such as a red square among red triangles and green squares).</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-absent-trials-and-target-present-absent-ratio" class="variation-anchor"></div>

### Absent Trials and Target-Present/Absent Ratio

The participant searches arrays for a target and says whether it is there. How often the target is present is set for each block, from half the displays down to 2 percent.

**Compares:** Misses in blocks where the target is rare against blocks where it is common.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">whether the target is in the array</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the array</div></td><td><div><b>Presented:</b> an array of items with a target that is present on a set proportion of the displays.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-multiple-target-search-foraging" class="variation-anchor"></div>

### Multiple-Target Search (Foraging)

Each display holds several targets that the participant collects by clicking them. They decide when to stop and move on to a new display.

**Compares:** How long the participant stays on a display against how quickly the next target is found there.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a></div><div class="phase-sub">where each target is, by clicking it</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the display</div></td><td><div><b>Presented:</b> displays with several targets among distractors, to be clicked one by one.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>The answer is several picks, one for each target found.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#ways-of-combining-games">combined_with</a>: <a href="vocabulary.html#game-choose-for-payoff">choose_for_payoff</a>, <a href="vocabulary.html#ways-of-combining-games">how</a>: <a href="vocabulary.html#how-throughout">throughout</a></div><div class="phase-sub">The player decides when to leave the display.</div></td></tr></table>

**Also engages:** [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)

<div id="variation-real-world-naturalistic-search" class="variation-anchor"></div>

### Real-World/Naturalistic Search

The participant searches a photograph of a real scene, or a three-dimensional environment, for a named object and presses a key when it is found.

**Compares:** Search in real scenes against search in arrays of simple items.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">that the named object has been found, by a key press</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the rest of the scene</div></td><td><div><b>Presented:</b> photographs of real scenes or three-dimensional environments with a named object to find.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 1</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition)

<div id="variation-guided-search-variants" class="variation-anchor"></div>

### Guided Search Variants

Before the display, the participant is told or shown what the target looks like, or sees part of the display in advance, and then searches for the target.

**Compares:** Search after a cue to the target's feature against search without one.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">whether the target is in the display</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the display</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-feature-cue">feature_cue</a></div><div class="phase-sub">what the target looks like, told or shown before the display, or a part of the display seen in advance</div></td><td><div><b>Presented:</b> an array of items with a target, preceded by a cue to the target&#x27;s feature.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-additional-singleton-paradigm" class="variation-anchor"></div>

### Additional-Singleton Paradigm

The participant looks for a target that differs in shape. On some trials one of the other items differs in color, which is irrelevant, and stands out.

**Compares:** Trials with a color-different distractor against trials without one.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">a feature of the target, the item that differs in shape</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-distractor">distractor</a></div><div class="phase-sub">the other items, among them on some trials one that stands out by its color</div></td><td><div><b>Presented:</b> an array of shapes with a shape-defined target, and on some trials one distractor of a different color.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)

<div id="variation-adaptive-choice-visual-search" class="variation-anchor"></div>

### Adaptive Choice Visual Search

Every display holds two targets, one in each of two colors, and the participant chooses which to look for. The proportions of the two colors drift over the session.

**Compares:** Choices of the easier target against choices of the harder one as the proportions change.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">one of two targets, of the color the player chooses to look for</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the display</div></td><td><div><b>Presented:</b> arrays with two targets, one in each of two colors, among distractors.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-hybrid-search-visual-memory" class="variation-anchor"></div>

### Hybrid Search (Visual + Memory)

The participant first memorizes a set of possible targets, from a few to a hundred, and then searches each display for any of them.

**Compares:** Search time as the number of memorized targets and the number of items grow.

<div class="phase-gaps"><b>Not written yet.</b> The memorizing before the search is not a stored phase; it is read from the description. How the set is studied, whether it is tested before the search, and how the memorizing is run are not written.</div>

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-learn-something">learn_something</a> <span class="phase-was">added</span></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-what-is-learned">what_is_learned</a>: <a href="vocabulary.html#working-what-is-learned-material">material</a></div></td><td><div><b>Presented:</b> a set of possible targets, from a few to a hundred, to memorize.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b> nothing</div></td></tr><tr><td class="kv phase-same">2. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a></div><div class="phase-sub">whether any of the memorized targets is in the display</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-competitor">competitor</a>: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring_items</a></div><div class="phase-sub">the other items of the display</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-reference">reference</a>: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held_in_mind</a></div><div class="phase-sub">the memorized set of possible targets</div></td><td><div><b>Presented:</b> arrays of items in which any of the memorized targets may appear.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory), [Recognition](../processes/long_term_memory.md#hed-recognition)

## Studies compared with this task

- [Couperus et al. (2021)](../papers/couperus_2021_individual_differences_working.md), Visual search task (dataset label VisualSearch): new variant; 5 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Form discrimination task, experiment 1 (experiment 1a): new variant; 2 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Color discrimination task, experiment 1 (experiment 1b): new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Form discrimination task, experiment 2: new variant; 2 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Color discrimination task, experiment 2: new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Word discrimination task, target content condition, experiment 3: new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Word discrimination task, target location condition, experiment 3: new variant; 3 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Simple visual search: new variant; 5 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Simple visual search: new variant; 5 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), N2pc: new variant; 5 differences (draft model)
- [Langer et al. (2017)](../papers/langer_2017_hbn_eeg.md), Symbol search (dataset label symbolSearch): new variant; 5 differences (draft model)
- [Shirazi et al. (2024)](../papers/shirazi_2024_hbn_eeg_fair.md), Symbol Search (dataset label symbolSearch): new variant; 5 differences (draft model)

## Key references

- Treisman, A., & Gelade, G. (1980). A feature-integration theory of attention. *Cognitive Psychology*, 12(1), 97-136. ([DOI](https://doi.org/10.1016/0010-0285(80)90005-5), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7351125/))
- Behrmann, M., Geng, J. J., & Shomstein, S. (2004). Parietal cortex and attention. *Current Opinion in Neurobiology*, 14(2), 212-217. ([DOI](https://doi.org/10.1016/j.conb.2004.03.012), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15082327/))

## Further references

- Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, 28, 1060-1092. ([DOI](https://doi.org/10.3758/s13423-020-01859-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/33547630/))
- Eckstein, M. P. (2011). Visual search: A retrospective. *Journal of Vision*, 11(5), 14. ([DOI](https://doi.org/10.1167/11.5.14), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22209816/))
- Luck, S. J., & Ford, M. A. (1998). On the role of selective attention in visual perception. *Proceedings of the National Academy of Sciences*, 95(3), 825-830. [Updated by: Liesefeld, H. R., & Müller, H. J. (2019). Distractor handling via dimension weighting. *Current Opinion in Psychology*, 29, 160-167.] ([DOI](https://doi.org/10.1073/pnas.95.3.825), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9448247/))
- Wolfe, J. M., & Horowitz, T. S. (2017). Five factors that guide attention in visual search. *Nature Human Behaviour*, 1, 0058. ([DOI](https://doi.org/10.1038/s41562-017-0058), [PubMed](https://pubmed.ncbi.nlm.nih.gov/36711068/))

## External links

- Cognitive Atlas: [visual search task](https://www.cognitiveatlas.org/task/id/trm_4f2447fe67fb9)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Healthy Brain Network EEG - Not for Commercial Use: [10.82901/nemar.nm000103](https://doi.org/10.82901/nemar.nm000103)
- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- Healthy Brain Network (HBN) EEG - Release 1: [10.82901/nemar.on005505](https://doi.org/10.82901/nemar.on005505)
- Healthy Brain Network (HBN) EEG - Release 2: [10.82901/nemar.on005506](https://doi.org/10.82901/nemar.on005506)
- Healthy Brain Network (HBN) EEG - Release 3: [10.82901/nemar.on005507](https://doi.org/10.82901/nemar.on005507)
- Healthy Brain Network (HBN) EEG - Release 4: [10.82901/nemar.on005508](https://doi.org/10.82901/nemar.on005508)
- Healthy Brain Network (HBN) EEG - Release 5: [10.82901/nemar.on005509](https://doi.org/10.82901/nemar.on005509)
- Healthy Brain Network (HBN) EEG - Release 6: [10.82901/nemar.on005510](https://doi.org/10.82901/nemar.on005510)
- Healthy Brain Network (HBN) EEG - Release 7: [10.82901/nemar.on005511](https://doi.org/10.82901/nemar.on005511)
- Healthy Brain Network (HBN) EEG - Release 8: [10.82901/nemar.on005512](https://doi.org/10.82901/nemar.on005512)
- Healthy Brain Network (HBN) EEG - Release 9: [10.82901/nemar.on005514](https://doi.org/10.82901/nemar.on005514)
- Healthy Brain Network (HBN) EEG - Release 10: [10.82901/nemar.on005515](https://doi.org/10.82901/nemar.on005515)
- Healthy Brain Network (HBN) EEG - Release 11: [10.82901/nemar.on005516](https://doi.org/10.82901/nemar.on005516)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: [10.82901/nemar.on005863](https://doi.org/10.82901/nemar.on005863)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: An EEG dataset: [10.82901/nemar.on006018](https://doi.org/10.82901/nemar.on006018)
- PURSUE N2pc Visual Search: [10.82901/nemar.on007137](https://doi.org/10.82901/nemar.on007137)

