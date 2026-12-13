(hedtsk_n_back)=
# N-Back Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** N-Back

The N-Back task is a continuous performance paradigm in which participants view a sequence of stimuli (letters, numbers, or spatial locations) and judge whether each current stimulus matches the one presented n trials earlier. Difficulty scales parametrically with n (1-back, 2-back, 3-back). The task engages working memory maintenance, updating, and comparison processes. Performance typically shows decreased accuracy and increased RT with higher n values. The N-back is the most widely used working memory paradigm in neuroimaging, consistently activating dorsolateral prefrontal cortex and parietal regions.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A continuous stream of stimuli is presented. Participants indicate when the current item matches the one presented N items back.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Material: A stream of letters (or numbers, spatial locations or sounds), some of which match the item n back.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Load level (N = 0, 1, 2, 3)
  - Stimulus type (letters, locations, faces)
  - Lure trials (N+/-1 matches)
- Measures:
  - Hit rate
  - False alarm rate
  - D-prime
  - RT
  - Load-dependent accuracy decline

## Cognitive processes

Every variation of the task is designed to engage:

- [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory)
- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-adaptive-n-back"></span>Adaptive N-Back

    Cognitive Atlas: [adaptive n-back task](https://www.cognitiveatlas.org/task/id/trm_56674133b666c)
  - The level n rises or falls between blocks to hold each participant near a target accuracy.
  - - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-auditory-n-back"></span>Auditory N-Back
  - The items are heard (tones or spoken letters) rather than seen.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-emotional-n-back"></span>Emotional N-Back
  - The items are emotional faces or words and the match n back is on identity or on expression.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
* - <span id="variation-fractal-object-n-back"></span>Fractal/Object N-Back

    Cognitive Atlas: [object n-back](https://www.cognitiveatlas.org/task/id/trm_4ebd477ab5a11)
  - The items are unnameable patterns so they cannot be rehearsed verbally.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)
* - <span id="variation-n-back-task-original-form"></span>N-Back Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-spatial-n-back"></span>Spatial N-Back

    Cognitive Atlas: [spatial n-back task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949df1)
  - A square appears at grid positions and the match is on position n back rather than identity.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
```

## Studies compared with this task

- [Brandmeyer and Delorme (2020)](../papers/brandmeyer_2020_closed_loop_frontal.md), N-back task, 1- to 3-back (dataset label NB): base form; 1 difference (draft model)
- [Moerel et al. (2025)](../papers/moerel_2025_collaborative_rule_learning.md), Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test): new variant; 4 differences (draft model)

## Key references

- Jonides, J., Schumacher, E. H., Smith, E. E., Koeppe, R. A., Awh, E., Minoshima, S., & Mintun, M. A. (1997). The role of parietal cortex in verbal working memory. *Journal of Neuroscience*, 17(13), 5282-5288. ([DOI](https://doi.org/10.1523/jneurosci.18-13-05026.1998))
- Owen, A. M., McMillan, K. M., Laird, A. R., & Bullmore, E. (2005). N-back working memory paradigm: A meta-analysis of normative functional neuroimaging studies. *Human Brain Mapping*, 25(1), 46-59. ([DOI](https://doi.org/10.1002/hbm.20131), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15846822/))

## Further references

- Redick, T. S., & Lindsey, D. R. B. (2013). Complex span and n-back measures of working memory: A meta-analysis. *Psychonomic Bulletin & Review*, 20(6), 1102-1113. ([DOI](https://doi.org/10.3758/s13423-013-0453-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23733330/))
- Jaeggi, S. M., Buschkuehl, M., Perrig, W. J., & Meier, B. (2010). The concurrent validity of the N-back task as a working memory measure. *Memory*, 18(4), 394-412. ([DOI](https://doi.org/10.1080/09658211003702171), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20408039/))
- Chatham, C. H., Herd, S. A., Brant, A. M., Hazy, T. E., Miyake, A., O'Reilly, R., & Friedman, N. P. (2011). From an executive network to executive control: A computational model of the n-back task. *Journal of Cognitive Neuroscience*, 23(11), 3598-3619. ([DOI](https://doi.org/10.1162/jocn_a_00047), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21563882/))
- Soveri, A., Antfolk, J., Karlsson, L., Salo, B., & Laine, M. (2017). Working memory training revisited: A multi-level meta-analysis of n-back training studies. *Psychonomic Bulletin & Review*, 24(4), 1077-1096. ([DOI](https://doi.org/10.3758/s13423-016-1217-0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28116702/))
- Exploring the n-back task: insights, applications, and future directions. (2025). *Frontiers in Human Neuroscience*, 19, 1721330. doi:10.3389/fnhum.2025.1721330 ([DOI](https://doi.org/10.3389/fnhum.2025.1721330), [PubMed](https://pubmed.ncbi.nlm.nih.gov/41426299/))

## External links

- Cognitive Atlas: [n-back task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949bcd)

- CogPO: [n-back Paradigm](http://www.wiki.cogpo.org/index.php?title=N-back_Paradigm)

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

