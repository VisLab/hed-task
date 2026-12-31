(hedtsk_delayed_match_to_sample)=
# Delayed Match-to-Sample Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** DMTS, DMS, Delayed Match-to-Sample

A sample stimulus is shown and then removed. After a delay the participant chooses, from several alternatives, the one that matches the sample. The delay, the number of alternatives, and what happens during the delay are varied to show how well a single item is held in memory and what disturbs it.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A sample stimulus is shown and then removed. After a delay of seconds, test stimuli are shown. The participant chooses the one that matches the sample.

**Compares:** Choices after a longer delay, with more alternatives or with something to distract during the delay against choices after a short, empty delay.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: remember the sample over the delay and pick the one that matches</div><div class="kv"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced_choice</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** Delay duration; Sample complexity; Number of test alternatives; Interference during delay; Remembered attribute (location vs. identity); Test rule (choose the non-match vs. the match)

**Measures:** Accuracy (proportion correct); RT; Decay function across delay intervals

## Cognitive processes

Every variation of the task is designed to engage:

- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Recognition](../processes/long_term_memory.md#hed-recognition)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)

Each variation lists the further processes it engages.

## Variations

The 4 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-picture-dmts" class="variation-anchor"></div>

### Picture DMTS

A picture or pattern is shown and then removed. After a delay of a few seconds several pictures appear and the participant presses a key for the one that matches the first.

**Compares:** Choices after a longer delay against choices after a shorter one.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: remember the sample over the delay and pick the one that matches</div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced_choice</a></div></td><td><div><b>Presented:</b> a picture or pattern as the sample, followed after a delay by test pictures, one of which matches it.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract_patterns</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-single-items">single_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-dmts-with-distraction-during-delay" class="variation-anchor"></div>

### DMTS with Distraction During Delay

Other pictures, sounds or a short second job fill the delay between the sample and the choice, and the participant then chooses the picture that matches the sample.

**Compares:** Delays filled with distraction against empty delays.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: remember the sample over the delay and pick the one that matches</div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-distraction">distraction</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced_choice</a></div></td><td><div><b>Presented:</b> a sample picture, a delay filled with other pictures, sounds or a second job, and test pictures.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract_patterns</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-single-items">single_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-spatial-dmts" class="variation-anchor"></div>

### Spatial DMTS

The place where the sample was shown has to be remembered, not what it looked like. After the delay the participant indicates where the sample was, or chooses between places.

**Compares:** Memory for the place of the sample against memory for its identity, at different delays.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: remember where the sample was over the delay and indicate the place <span class="phase-was">(base form: remember the sample over the delay and pick the one that matches)</span></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced_choice</a></div></td><td><div><b>Presented:</b> a sample shown at one place, followed after a delay by a choice between places.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract_patterns</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-single-items">single_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div><div>In some versions the participant points to the remembered place instead of choosing between places.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)

<div id="variation-dmts-with-object-complexity-manipulation" class="variation-anchor"></div>

### DMTS with Object Complexity Manipulation

The samples range from simple colored shapes to detailed patterns that are hard to name. After the delay the participant chooses the one that matches.

**Compares:** Complex samples against simple samples.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: remember the sample over the delay and pick the one that matches</div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced_choice</a></div></td><td><div><b>Presented:</b> samples from simple colored shapes to detailed, hard-to-name patterns.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract_patterns</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-single-items">single_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

## Studies compared with this task

- [Nugent et al. (2022)](../papers/nugent_2022_nimh_intramural_healthy.md), Modified Hariri Hammer task (dataset label haririhammer): base form; 1 difference (draft model)

## Key references

- Fuster, J. M., & Alexander, G. E. (1971). Neuron activity related to short-term memory. *Science*, 173(3997), 652-654. ([DOI](https://doi.org/10.1126/science.173.3997.652), [PubMed](https://pubmed.ncbi.nlm.nih.gov/4998337/))
- Miller, E. K., Erickson, C. A., & Desimone, R. (1996). Neural mechanisms of visual working memory in prefrontal cortex of the macaque. *Journal of Neuroscience*, 16(16), 5154-5167. ([DOI](https://doi.org/10.1523/jneurosci.16-16-05154.1996), [PubMed](https://pubmed.ncbi.nlm.nih.gov/8756444/))
- Pessoa, L., Gutierrez, E., Bandettini, P. A., & Ungerleider, L. G. (2002). Neural correlates of visual working memory: fMRI amplitude predicts task performance. *Neuron*, 35(5), 975-987. ([DOI](https://doi.org/10.1016/s0896-6273(02)00817-6), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12372290/))

## Further references

- Lara, A. H., & Wallis, J. D. (2015). The role of prefrontal cortex in working memory: A mini review. *Frontiers in Systems Neuroscience*, 9, 173. ([DOI](https://doi.org/10.3389/fnsys.2015.00173), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26733825/))
- Constantinidis, C., Funahashi, S., Lee, D., Murray, J. D., Qi, X. L., Wang, M., & Arnsten, A. F. T. (2018). Persistent spiking activity underlies working memory. *Journal of Neuroscience*, 38(32), 7020-7028. ([DOI](https://doi.org/10.1523/jneurosci.2486-17.2018), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30089641/))
- Lundqvist, M., Herman, P., & Miller, E. K. (2018). Working memory: Delay activity, yes! Persistent activity? Maybe not. *Journal of Neuroscience*, 38(32), 7013-7019. ([DOI](https://doi.org/10.1523/jneurosci.2485-17.2018), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30089640/))
- Stokes, M. G. (2015). 'Activity-silent' working memory in prefrontal cortex: A dynamic coding framework. *Trends in Cognitive Sciences*, 19(7), 394-405. ([DOI](https://doi.org/10.1016/j.tics.2015.05.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26051384/))

## External links

- Cognitive Atlas: [delayed match to sample task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb9499e3)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- The NIMH Healthy Research Volunteer Dataset: [10.82901/nemar.on005752](https://doi.org/10.82901/nemar.on005752)

Datasets that may run the task, not yet checked:

- Memory Reactivation Levels Remain Unaffected by Anticipated Interference: [10.82901/nemar.on006367](https://doi.org/10.82901/nemar.on006367)
- Memory Reactivation Levels Remain Unaffected by Anticipated Interference Experiment 2 Dataset: [10.82901/nemar.on006370](https://doi.org/10.82901/nemar.on006370)

