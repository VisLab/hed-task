(hedtsk_n_back)=
# N-Back Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** N-Back, Dual N-Back Task, Dual N-Back

A stream of items is presented one at a time, and the participant responds whenever the current item is the same as the one shown n items earlier. The value of n sets the memory load, so the participant must keep the last n items in mind and update them with every new item. Accuracy and response time fall as n rises. In some forms two streams run at once, such as places on a grid and spoken letters, and each is matched separately.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A stream of items is presented one at a time. The participant responds when the current item matches the item presented n items earlier, and does not respond otherwise.
- Compares: Items that match the one n back against items that do not, at different levels of n.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Load level (N = 0, 1, 2, 3)
  - Stimulus type (letters, locations, faces)
  - Lure trials (N+/-1 matches)
  - Load level (N)
- Measures:
  - Hit rate
  - False alarm rate
  - D-prime
  - RT
  - Load-dependent accuracy decline
  - Hit rate for each stream
  - False alarm rate for each stream

## Cognitive processes

Every variation of the task is designed to engage:

- [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-adaptive-n-back"></span>Adaptive N-Back

    Cognitive Atlas: [adaptive n-back task](https://www.cognitiveatlas.org/task/id/trm_56674133b666c)
  - Letters appear one at a time and the participant presses a key whenever a letter matches the one n back. Between blocks n goes up after a block done well and down after a block done poorly, to keep each participant near a set level of accuracy.
  - - Compares: Blocks at a level of n that follows the participant's performance against blocks at a fixed n.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)
* - <span id="variation-auditory-n-back"></span>Auditory N-Back
  - Tones or spoken letters are heard one at a time. The participant presses a key whenever the current one is the same as the one n steps back.
  - - Compares: Sounds that match the one n back against sounds that do not.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection), [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-dual-n-back"></span>Dual N-Back
  - On every trial a square appears at one of several places on a grid and a letter is spoken. The participant responds separately when the position is the one shown n trials back and when the letter is the one spoken n trials back.
  - - Compares: Positions and letters that match the item n back against those that do not, at different levels of n.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. Whether the position matches the one shown n trials back.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. Whether the letter matches the one spoken n trials back.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection), [Divided attention](../processes/selective_and_sustained_attention.md#hed-divided-attention)
* - <span id="variation-emotional-n-back"></span>Emotional N-Back
  - Emotional faces or words appear one at a time. The participant presses a key whenever the current one matches the one n steps back, in who it is or in the expression it shows.
  - - Compares: Emotional faces or words that match the one n back against those that do not.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
* - <span id="variation-fractal-object-n-back"></span>Fractal/Object N-Back

    Cognitive Atlas: [object n-back](https://www.cognitiveatlas.org/task/id/trm_4ebd477ab5a11)
  - Unnameable patterns appear one at a time, so they cannot be rehearsed in words. The participant presses a key whenever the pattern matches the one n steps back.
  - - Compares: Patterns that match the one n back against patterns that do not.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection), [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)
* - <span id="variation-identical-pairs-cpt"></span>Identical Pairs CPT
  - Digits or shapes appear one at a time. The participant presses a key whenever an item is identical to the one just before it, so each item is compared with the previous one.
  - - Compares: Items identical to the one before against items that differ from it.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-presentation-rate">presentation rate</a>, <a href="vocabulary.html#setting-session-duration">session duration</a>, <a href="vocabulary.html#setting-target-probability">target probability</a>
    - Also engages: [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention), [Alerting](../processes/selective_and_sustained_attention.md#hed-alerting), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention), [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering)
* - <span id="variation-letter-n-back"></span>Letter N-Back
  - Letters appear one at a time. The participant presses a key whenever the letter on the screen is the same as the one shown n letters earlier, for example two back, and does not respond otherwise.
  - - Compares: Letters that match the one n back against letters that do not, at different levels of n.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)
* - <span id="variation-spatial-n-back"></span>Spatial N-Back

    Cognitive Atlas: [spatial n-back task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949df1)
  - A square appears at one grid position after another. The participant presses a key whenever the square is at the same position as n steps earlier.
  - - Compares: Positions that match the one n back against positions that do not.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control), [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection), [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
```

## Studies compared with this task

- [Brandmeyer and Delorme (2020)](../papers/brandmeyer_2020_closed_loop_frontal.md), N-back task, 1- to 3-back (dataset label NB): base form; 1 difference (draft model)
- [Moerel et al. (2025)](../papers/moerel_2025_collaborative_rule_learning.md), Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test): new variant; 8 differences (draft model)

## Key references

- Jonides, J., Schumacher, E. H., Smith, E. E., Koeppe, R. A., Awh, E., Minoshima, S., & Mintun, M. A. (1997). The role of parietal cortex in verbal working memory. *Journal of Neuroscience*, 17(13), 5282-5288. ([DOI](https://doi.org/10.1523/jneurosci.18-13-05026.1998))
- Owen, A. M., McMillan, K. M., Laird, A. R., & Bullmore, E. (2005). N-back working memory paradigm: A meta-analysis of normative functional neuroimaging studies. *Human Brain Mapping*, 25(1), 46-59. ([DOI](https://doi.org/10.1002/hbm.20131), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15846822/))
- Jaeggi, S. M., Buschkuehl, M., Jonides, J., & Perrig, W. J. (2008). Improving fluid intelligence with training on working memory. *Proceedings of the National Academy of Sciences*, 105(19), 6829-6833. ([DOI](https://doi.org/10.1073/pnas.0801268105))

## Further references

- Redick, T. S., & Lindsey, D. R. B. (2013). Complex span and n-back measures of working memory: A meta-analysis. *Psychonomic Bulletin & Review*, 20(6), 1102-1113. ([DOI](https://doi.org/10.3758/s13423-013-0453-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23733330/))
- Jaeggi, S. M., Buschkuehl, M., Perrig, W. J., & Meier, B. (2010). The concurrent validity of the N-back task as a working memory measure. *Memory*, 18(4), 394-412. ([DOI](https://doi.org/10.1080/09658211003702171), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20408039/))
- Chatham, C. H., Herd, S. A., Brant, A. M., Hazy, T. E., Miyake, A., O'Reilly, R., & Friedman, N. P. (2011). From an executive network to executive control: A computational model of the n-back task. *Journal of Cognitive Neuroscience*, 23(11), 3598-3619. ([DOI](https://doi.org/10.1162/jocn_a_00047), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21563882/))
- Soveri, A., Antfolk, J., Karlsson, L., Salo, B., & Laine, M. (2017). Working memory training revisited: A multi-level meta-analysis of n-back training studies. *Psychonomic Bulletin & Review*, 24(4), 1077-1096. ([DOI](https://doi.org/10.3758/s13423-016-1217-0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28116702/))
- Exploring the n-back task: insights, applications, and future directions. (2025). *Frontiers in Human Neuroscience*, 19, 1721330. doi:10.3389/fnhum.2025.1721330 ([DOI](https://doi.org/10.3389/fnhum.2025.1721330), [PubMed](https://pubmed.ncbi.nlm.nih.gov/41426299/))

## External links

- Cognitive Atlas: [n-back task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949bcd)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Executive Functionning Study for Assessing the Effect of Neurofeedback: [10.82901/nemar.on004350](https://doi.org/10.82901/nemar.on004350)
- Collaborative rule learning promotes interbrain information alignment: [10.82901/nemar.on006802](https://doi.org/10.82901/nemar.on006802)

Datasets that may run the task, not yet checked:

- ANDI: [10.82901/nemar.on004661](https://doi.org/10.82901/nemar.on004661)
- STRONG: [10.82901/nemar.on004849](https://doi.org/10.82901/nemar.on004849)
- ODE: [10.82901/nemar.on004850](https://doi.org/10.82901/nemar.on004850)
- InsurgentCivilian: [10.82901/nemar.on004852](https://doi.org/10.82901/nemar.on004852)
- TX17: [10.82901/nemar.on004853](https://doi.org/10.82901/nemar.on004853)
- TX18: [10.82901/nemar.on004854](https://doi.org/10.82901/nemar.on004854)
- FT: [10.82901/nemar.on004855](https://doi.org/10.82901/nemar.on004855)
- Multimodal Cognitive Workload n-back Task, 4 Difficulties: [10.82901/nemar.on007169](https://doi.org/10.82901/nemar.on007169)
- Multimodal dataset from the CMx7-MM Experiment: [10.82901/nemar.on007554](https://doi.org/10.82901/nemar.on007554)

