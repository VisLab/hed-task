(hedtsk_intentional_binding)=
# Intentional Binding Task

**Family:** [Metacognition, agency and interoception tasks](families/metacognition_and_interoception.md)

**Also known as:** Temporal Binding Task, Action-Effect Binding Task, Libet Clock Binding Task, Interval Estimation Agency Task

The participant makes voluntary actions, usually key presses, that produce a sound after a short delay, and reports when the action or the sound happened, usually by reading a rotating clock hand, or estimates the time between them. A voluntary action and its effect are typically judged to be closer together in time than they were, and an involuntary action and its effect are not. This 'intentional binding' is used as an implicit measure of the sense of agency.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** An action, usually a key press, produces a sensory effect, usually a tone, after a short delay. The participant reports the perceived time of the action or of the effect, or the interval between them.

**Compares:** The judged timing of an action and its effect when the action is the participant's own voluntary one against when it is involuntary, someone else's or does not cause the effect.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td></td></tr></table>

**Varies:** Action type (voluntary vs. involuntary/TMS-induced vs. passive observation); Action-effect interval (150, 250, 450, 650 ms); Effect probability (certain vs. uncertain); Causal belief (participant told action causes vs. does not cause effect); Outcome valence (positive vs. negative vs. neutral tone); Social agency (self-caused vs. other-caused)

**Measures:** Action binding (shift of perceived action time toward the effect); Effect binding (shift of perceived effect time toward the action); Overall intentional binding (action binding + effect binding); Interval estimation (judged action-effect interval vs. actual); Binding magnitude as individual-difference variable

## Cognitive processes

Every variation of the task is designed to engage:

- [Sense of agency](../processes/awareness_agency_and_metacognition.md#hed-sense-of-agency)
- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
- [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring)

Each variation lists the further processes it engages.

## Variations

The 5 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-libet-clock-intentional-binding" class="variation-anchor"></div>

### Libet Clock Intentional Binding

A clock hand rotates on a screen. The participant presses a key whenever they choose, and a tone follows after a fixed delay of about a quarter of a second. In separate blocks they report where the clock hand was when they pressed or when they heard the tone.

**Compares:** The judged time of the press and of the tone when the press caused the tone against when each occurs alone.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div><div class="phase-sub">where the clock hand was when the player pressed the key, or in other blocks when the tone was heard</div></td><td><div><b>Presented:</b> a rotating clock hand (Libet clock) and a tone that follows the key press after a fixed delay.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>The clock position of the action or of the sound, in separate blocks.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-interval-estimation-method" class="variation-anchor"></div>

### Interval Estimation Method

No clock is shown. After each key press and tone, the participant estimates or reproduces the time between them.

**Compares:** The judged interval between a voluntary press and its tone against the interval actually used.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div><div class="phase-sub">the time between the key press and the tone, estimated or reproduced</div></td><td><div><b>Presented:</b> a key press followed by a tone after a set delay.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>The interval is estimated or reproduced.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-involuntary-action-control-tms" class="variation-anchor"></div>

### Involuntary Action Control (TMS)

A magnetic pulse to motor cortex makes the participant's finger move, so the movement is not their decision, and a tone follows after a delay. They report the time of the movement or the tone.

**Compares:** The judged timing of an involuntary movement and its tone against a voluntary one.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div><div class="phase-sub">the time of the finger movement that the magnetic pulse made, or of the tone</div></td><td><div><b>Presented:</b> a magnetic pulse over motor cortex that moves a finger, followed by a tone.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-social-intentional-binding" class="variation-anchor"></div>

### Social Intentional Binding

Another person presses the key, or two people act together, and the participant judges the time of that person's action and of the tone that follows, so the action is someone else's and not their own.

**Compares:** The judged timing of an action and its tone when the participant's own action caused the tone against when another person's did.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div><div class="phase-sub">the time of another person&#x27;s key press and of the tone that follows</div></td><td><div><b>Presented:</b> a key press by another person or by two people together, followed by a tone, and a clock.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-social-aspect">social_aspect</a>: <a href="vocabulary.html#facet-social-aspect-social-interaction">social_interaction</a></div></td></tr></table>

**Also engages:** [Self-other distinction](../processes/social_cognition_and_strategic_social_choice.md#hed-self-other-distinction)

<div id="variation-outcome-valence-manipulation" class="variation-anchor"></div>

### Outcome Valence Manipulation

The key press produces a pleasant, an unpleasant or a neutral sound, or wins or loses money, and the participant judges the time of the press and of its outcome.

**Compares:** The judged timing of the press and its outcome for pleasant, unpleasant and neutral outcomes.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: report when an action or its effect happened, or the time between them</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a></div><div class="phase-sub">the time of the key press and of its outcome</div></td><td><div><b>Presented:</b> key presses followed by pleasant, unpleasant or neutral sounds, or by gains and losses of money.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal_sounds</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value_amounts</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-both">both</a></div><div class="kv"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#motivator-what">what</a>: <a href="vocabulary.html#motivator-what-money">money</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-reward-probability">reward_probability</a></div></td></tr></table>

## Studies compared with this task

- [Veillette et al. (2023)](../papers/veillette_2023_temporal_dynamics_brain.md), Stimulation block: reaction time task with muscle stimulation and an agency judgment: new task, compared with the variant "Involuntary Action Control (TMS)"; 9 differences (draft model)

## Key references

- Haggard, P., Clark, S., & Kalogeras, J. (2002). Voluntary action and conscious awareness. Nature Neuroscience, 5(4), 382-385. ([DOI](https://doi.org/10.1038/nn827), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11896397/))
- Moore, J. W., & Obhi, S. S. (2012). Intentional binding and the sense of agency: A review. Consciousness and Cognition, 21(1), 546-561. ([DOI](https://doi.org/10.1016/j.concog.2011.12.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22240158/))
- Wolpe, N., Haggard, P., Siebner, H. R., & Rowe, J. B. (2013). Cue integration and the perception of action in intentional binding. Experimental Brain Research, 229(3), 467-474. ([DOI](https://doi.org/10.1007/s00221-013-3419-2), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23371752/))

## Further references

- Voss, M., Moore, J., Hauser, M., Gallinat, J., Heinz, A., & Haggard, P. (2010). Altered awareness of action in schizophrenia: A specific deficit in predicting action consequences. Brain, 133(10), 3104-3112. ([DOI](https://doi.org/10.1093/brain/awq152), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20685805/))
- Borhani, K., Beck, B., & Haggard, P. (2017). Choosing, doing, and controlling: Implicit sense of agency over somatosensory events. Psychological Science, 28(7), 882-893. ([DOI](https://doi.org/10.1177/0956797617697693), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28488908/))
- Suzuki, K., Lush, P., Seth, A. K., & Roseboom, W. (2019). Intentional binding without intentional action. Psychological Science, 30(6), 842-853. ([DOI](https://doi.org/10.1177/0956797619842191), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31023161/))

## External links

- Cognitive Atlas: [Interval Estimation Task](https://www.cognitiveatlas.org/task/id/tsk_YShVp2KOuWrSS) (related match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Illusion of Agency over Electrically-Actuated Movements: [10.82901/nemar.on004561](https://doi.org/10.82901/nemar.on004561) (variation [Involuntary Action Control (TMS)](#variation-involuntary-action-control-tms))

