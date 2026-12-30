(hedtsk_change_detection)=
# Change Detection Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** Luck-Vogel Task, VWM Capacity Task

The participant sees an array of items, such as colored squares, for a moment. After a blank pause the array, or one item from it, comes back, and the participant reports whether something changed, or what the item looked like. How many items can be held at once, and how precisely, is estimated from how accurate the reports are as the number of items grows.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A brief array of items, such as colored squares or oriented bars, is shown and then removed. After a retention interval the array, or one item from it, is shown again. The participant reports whether a change occurred, or what the probed item looked like.

**Compares:** Arrays with more items against arrays with fewer, and trials with a change against trials without one, in the accuracy of the report.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-set-size">set_size</a></div></td></tr></table>

**Varies:** Set size (number of items); Retention interval; Number of changes; Feature complexity; Presentation format (sequential vs. simultaneous)

**Measures:** Accuracy converted to capacity estimate K (Cowan's K or Pashler's K); RT

## Cognitive processes

Every variation of the task is designed to engage:

- [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Encoding](../processes/long_term_memory.md#hed-encoding)

## Variations

The 4 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-color-square-change-detection" class="variation-anchor"></div>

### Color Square Change Detection

A few colored squares flash on the screen and disappear. After a blank pause of about a second they return, and on half the trials one of them has changed color. The participant presses a key to say whether anything changed.

**Compares:** Arrays in which one square changed against arrays that stayed the same, at different numbers of squares.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-same-changed">same_changed</a></div></td><td><div><b>Presented:</b> arrays of colored squares in which one item may change color between the memory array and the test array.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-several-items">several_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-single-probe-change-detection" class="variation-anchor"></div>

### Single-Probe Change Detection

After the pause only one square comes back, at one of the original places, and the participant presses a key to say whether that square is the same color as before.

**Compares:** Probed squares that changed against probed squares that stayed the same.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-same-changed">same_changed</a></div></td><td><div><b>Presented:</b> arrays of colored squares followed by a single probe square at one of the original places.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-several-items">several_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table><details class="phase-stored"><summary>Stored today as rules of this form</summary><div class="phase-sub"><div class="kv"><a href="vocabulary.html#rule-study-then-test-studied-material">studied_material</a>: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a></div></div></details>

<div id="variation-change-detection-with-filtering" class="variation-anchor"></div>

### Change Detection with Filtering

The array holds items of two kinds, marked by a feature such as color, and the participant is told to remember only one kind, such as the red bars and not the blue ones. The participant presses a key to say whether one of the items to be remembered changed.

**Compares:** Arrays with items to ignore against arrays with only items to remember, in the accuracy of detecting a change.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-cued-subset">remember_cued_subset</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-same-changed">same_changed</a></div></td><td><div><b>Presented:</b> arrays of colored bars of two kinds, one to remember and one to ignore.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-several-items">several_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#answer-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-continuous-report-precision" class="variation-anchor"></div>

### Continuous Report / Precision

One place in the array is probed and the participant reproduces the remembered color on a continuous scale such as a color wheel, instead of judging whether it changed.

**Compares:** Errors of the reproduced color at different numbers of items, as a measure of precision.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-study-then-test">study_then_test</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-cycles">cycles</a>: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a></div><div class="kv phase-same"><a href="vocabulary.html#rule-study-then-test-retention-interval">retention_interval</a>: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-interval-filler">interval_filler</a>: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-and-test">study_and_test</a>: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a></div><div class="kv"><a href="vocabulary.html#working-study-strategy">study_strategy</a>: <a href="vocabulary.html#working-study-strategy-attend-to-item">attend_to_item</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-study-instruction">study_instruction</a>: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember_all</a></div><div class="kv"><a href="vocabulary.html#rule-study-then-test-test-form">test_form</a>: <a href="vocabulary.html#rule-study-then-test-test-form-cued-recall">cued_recall</a></div></td><td><div><b>Presented:</b> arrays of colored items followed by a probed place and a color wheel.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a></div><div class="kv"><a href="vocabulary.html#working-material-batch">material_batch</a>: <a href="vocabulary.html#working-material-batch-several-items">several_items</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#answer-label-game-answer">game_answer</a>: <a href="vocabulary.html#answer-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#answer-when">when</a>: <a href="vocabulary.html#answer-when-answer-later">answer_later</a></div><div class="kv"><a href="vocabulary.html#answer-told">told</a>: <a href="vocabulary.html#answer-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table><details class="phase-stored"><summary>Stored today as rules of this form</summary><div class="phase-sub"><div class="kv"><a href="vocabulary.html#rule-study-then-test-studied-material">studied_material</a>: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a></div></div></details>

## Studies compared with this task

- [Gregory et al. (2022)](../papers/gregory_2021_eeg_alpha_theta.md), Socially and non-socially cued working memory task in virtual reality: new variant; 5 differences (draft model)
- [Vogel and Machizawa (2004)](../papers/vogel_2004_neural_activity_predicts.md), Lateralized visual change detection (cued hemifield): the variant "Change Detection with Filtering"; 2 differences (draft model)

## Key references

- Luck, S. J., & Vogel, E. K. (1997). The capacity of visual working memory for features and conjunctions. *Nature*, 390(6657), 279-281. ([DOI](https://doi.org/10.1038/36846), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9384378/))
- Cowan, N. (2001). The magical number 4 in short-term memory: A reconsideration of mental storage capacity. *Behavioral and Brain Sciences*, 24(1), 87-114. ([DOI](https://doi.org/10.1017/s0140525x01003922), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11515286/))
- Vogel, E. K., & Machizawa, M. G. (2004). Neural activity predicts individual differences in visual working memory capacity. *Nature*, 428(6984), 748-751. ([DOI](https://doi.org/10.1038/nature02447), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15085132/))

## Further references

- Luck, S. J., & Vogel, E. K. (2013). Visual working memory capacity: From psychophysics and neurobiology to individual differences. *Trends in Cognitive Sciences*, 17(8), 391-400. ([DOI](https://doi.org/10.1016/j.tics.2013.06.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23850263/))
- Adam, K. C. S., Mance, I., Fukuda, K., & Vogel, E. K. (2015). The contribution of attentional lapses to individual differences in visual working memory capacity. *Journal of Cognitive Neuroscience*, 27(8), 1601-1616. ([DOI](https://doi.org/10.1162/jocn_a_00811), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25811710/))
- Luria, R., Balaban, H., Awh, E., & Vogel, E. K. (2016). The contralateral delay activity as a neural measure of visual working memory. *Neuroscience & Biobehavioral Reviews*, 62, 100-108. ([DOI](https://doi.org/10.1016/j.neubiorev.2016.01.003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26802451/))
- Ma, W. J., Husain, M., & Bays, P. M. (2014). Changing concepts of working memory. *Nature Neuroscience*, 17(3), 347-356. ([DOI](https://doi.org/10.1038/nn.3655), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24569831/))

## External links

- Cognitive Atlas: [Change Detection Task](https://www.cognitiveatlas.org/task/id/trm_5154906cbead5)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Social Memory cuing: [10.82901/nemar.on003702](https://doi.org/10.82901/nemar.on003702)

Datasets that may run the task, not yet checked:

- Effects of Forward and Backward Span Trainings on Working Memory: Evidence from a Randomized, Controlled Trial: [10.82901/nemar.on004166](https://doi.org/10.82901/nemar.on004166)
- Color Change Detection Task: [10.82901/nemar.on005624](https://doi.org/10.82901/nemar.on005624)
- Examining Perceptual Grouping on Stages of Processing in Visual Working Memory: An ERP Study: [10.82901/nemar.on006979](https://doi.org/10.82901/nemar.on006979)

