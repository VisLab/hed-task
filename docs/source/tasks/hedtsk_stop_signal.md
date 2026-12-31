(hedtsk_stop_signal)=
# Stop-Signal Task

**Family:** [Response inhibition and stopping tasks](families/response_inhibition.md)

**Also known as:** SST, Stop Task, Stop-Signal, Stop Signal

On most trials the participant makes a speeded response to a go stimulus. On some trials a stop signal follows after a delay and the participant must cancel the response. Because the response is already under way, stopping is a race between going and stopping, and the time a participant needs to stop - the stop-signal reaction time - is estimated from how stopping becomes less successful as the delay grows.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** On most trials, the participant makes a speeded response to a go stimulus. On a minority of trials, a stop signal appears after a delay and tells the participant to cancel the response.

**Compares:** Trials on which a stop signal requires the response to be cancelled against trials on which there is no stop signal.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-target-probability">target_probability</a></div></td></tr></table>

**Varies:** Stop-signal delay (SSD, adjusted by staircase); Proportion of stop trials (typically 25%); Go stimulus type; Response on signal trials (change to a different response vs. cancel); Stop-signal relevance (every signal vs. only signals or responses of one kind); Context cue paired with stop probability (background color)

**Measures:** Stop-signal reaction time (SSRT, estimated via race model); Go RT; Probability of stopping at each SSD

## Cognitive processes

Every variation of the task is designed to engage:

- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)
- [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)
- [Reactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-reactive-control)

Each variation lists the further processes it engages.

## Variations

The 6 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-staircase-stop-signal" class="variation-anchor"></div>

### Staircase Stop-Signal

The participant presses a key quickly for each go stimulus. On a minority of trials a tone or visual signal comes after a delay that is lengthened after a successful stop and shortened after a failed one, so that stopping succeeds about half the time.

**Compares:** Stop trials against go trials, at delays set by the participant's performance.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is, by a quick key press</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">on the minority of trials on which a tone or a visual signal follows the go stimulus</div></td><td><div><b>Presented:</b> a go stimulus on every trial and, on a minority of trials, a stop signal (a tone or a visual cue) after a delay set by a staircase.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-fixed-ssd-procedure" class="variation-anchor"></div>

### Fixed SSD Procedure

The stop signal comes at a few preset delays that do not depend on the participant's performance.

**Compares:** Stop trials at each preset delay against go trials.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is, by a quick key press</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">when a stop signal follows the go stimulus, at one of a few preset delays</div></td><td><div><b>Presented:</b> a go stimulus on every trial and a stop signal on a minority of trials, at a few preset delays.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-stop-change" class="variation-anchor"></div>

### Stop-Change

On signal trials the participant cancels the planned response and makes a different one instead.

**Compares:** Trials on which the response is cancelled and replaced against go trials.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but switch responses on the signal <span class="phase-was">(base form: respond quickly to each go stimulus, but stop if the stop signal comes)</span></div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">when a signal comes: the planned response is cancelled and a different one is made in its place</div></td><td><div><b>Presented:</b> a go stimulus on every trial and a signal on a minority of trials that calls for a different response.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

**Cognitive Atlas:** [stop-change task](https://www.cognitiveatlas.org/task/id/trm_4f2447dfa5947)

<div id="variation-proactive-vs-reactive-inhibition-manipulation" class="variation-anchor"></div>

### Proactive vs. Reactive Inhibition Manipulation

A cue or a block instruction says how likely a stop signal is on the coming trials, and the participant otherwise does the stop-signal task.

**Compares:** Responses when a stop signal is likely against responses when it is unlikely.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-demand-probability-cue">demand_probability_cue</a></div><div class="phase-sub">how likely a stop signal is on the coming trials, by a cue or a block instruction</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">when a stop signal follows the go stimulus</div></td><td><div><b>Presented:</b> a go stimulus on every trial, a stop signal on a minority, and a cue or instruction about how likely it is.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Proactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-proactive-control)

<div id="variation-stop-signal-in-reaching-saccade-tasks" class="variation-anchor"></div>

### Stop-Signal in Reaching/Saccade Tasks

The response to be cancelled is an arm reach or an eye movement instead of a key press, and a stop signal tells the participant to cancel it.

**Compares:** Stop trials against go trials, for reaches or saccades.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is, by an arm reach or an eye movement</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">when a stop signal comes</div></td><td><div><b>Presented:</b> a target to reach or look at on every trial and a stop signal on a minority of trials.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-eye-tracker">eye_tracker</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-context-dependent-stop-signal" class="variation-anchor"></div>

### Context-Dependent Stop-Signal

A display feature, such as the background color, goes with a probability of a stop signal that the participant is not told and learns from experience.

**Compares:** Responses in contexts that predict a stop signal against contexts that do not.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-respond-to-rule">respond_to_rule</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: respond quickly to each go stimulus, but stop if the stop signal comes</div><div class="kv phase-same"><a href="vocabulary.html#working-asks">asks</a>: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a></div><div class="phase-sub">which go stimulus it is</div><div class="kv"><a href="vocabulary.html#rule-respond-to-rule-cue">cue</a>: <a href="vocabulary.html#rule-respond-to-rule-cue-demand-probability-cue">demand_probability_cue</a></div><div class="phase-sub">how likely a stop signal is: a feature of the display, such as the background color, goes with a probability that the player is not told</div><div class="kv phase-same"><a href="vocabulary.html#rule-respond-to-rule-response-demand">response_demand</a>: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel_on_signal</a></div><div class="phase-sub">when a stop signal follows the go stimulus</div></td><td><div><b>Presented:</b> a go stimulus on every trial, a stop signal on a minority, and a background color tied to the stop probability.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-each-item">answer_each_item</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Proactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-proactive-control), [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)

## Studies compared with this task

- [Diesburg et al. (2021)](../papers/diesburg_2021_stop_signal_dbs.md), Stop-signal task (dataset label stopsignal): new variant; 5 differences (draft model)

## Key references

- Logan, G. D., & Cowan, W. B. (1984). On the ability to inhibit thought and action: A theory of an act of control. *Psychological Review*, 91(3), 295-327. ([DOI](https://doi.org/10.1037/0033-295x.91.3.295))
- Aron, A. R., & Poldrack, R. A. (2006). Cortical and subcortical contributions to Stop signal response inhibition: Role of the subthalamic nucleus. *Journal of Neuroscience*, 26(9), 2424-2433. ([DOI](https://doi.org/10.1523/jneurosci.4682-05.2006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16510720/))
- Verbruggen, F., & Logan, G. D. (2008). Response inhibition in the stop-signal paradigm. *Trends in Cognitive Sciences*, 12(11), 418-424. ([DOI](https://doi.org/10.1016/j.tics.2008.07.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18799345/))

## Further references

- Verbruggen, F., Aron, A. R., Band, G. P., Beste, C., et al. (2019). A consensus guide to capturing the ability to inhibit actions and impulsive behaviors in the stop-signal task. *eLife*, 8, e46323. ([DOI](https://doi.org/10.7554/elife.46323), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31033438/))
- Matzke, D., Curley, S., Gong, Q., & Heathcote, A. (2019). Bayesian modeling of stop-signal reaction time distributions. *Psychological Review*, 126(5), 663-722.
- Skippen, P., Matzke, D., Heathcote, A., Fulham, W. R., Michie, P., & Karayanidis, F. (2019). Reliability of triggering inhibitory process is a better predictor of impulsivity than SSRT. *Acta Psychologica*, 192, 104-117. ([DOI](https://doi.org/10.1016/j.actpsy.2018.10.016), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30469044/))
- Bissett, P. G., Hagen, M. P., Jones, H. M., & Poldrack, R. A. (2021). Design issues and solutions for stop-signal data from the Adolescent Brain Cognitive Development (ABCD) study. *eLife*, 10, e60185. ([DOI](https://doi.org/10.7554/elife.60185), [PubMed](https://pubmed.ncbi.nlm.nih.gov/33661097/))

## External links

- Cognitive Atlas: [stop signal task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949e1a)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Intraoperative STN/thalamic DBS-lead LFP with subgaleal sensorimotor strips during a stop-signal task (Diesburg, Greenlee & Wessel, 2021): [10.82901/nemar.nm000465](https://doi.org/10.82901/nemar.nm000465)

Datasets that may run the task, not yet checked:

- Effect of obesity on inhibitory control in preadolescents during stop-signal task. An event-related potentials study: [10.82901/nemar.on004151](https://doi.org/10.82901/nemar.on004151)

