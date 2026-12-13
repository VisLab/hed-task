(hedtsk_sternberg_item_recognition)=
# Sternberg Item Recognition Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** Sternberg Memory Scanning, Memory Search Task

The Sternberg task measures the speed of short-term memory scanning. On each trial, participants encode a brief study list of 1-6 items, then after a retention interval, judge whether a test probe was in the studied list. The critical finding is that RT increases linearly with memory set size for both positive and negative probes, suggesting serial exhaustive scanning. The slope of the RT-by-set-size function indexes memory scanning speed, while the intercept indexes stimulus encoding and response execution time.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants memorize a small set of items (1-6 digits or letters), then a probe appears and they indicate whether it was in the memory set.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: Depends on the variation
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: Depends on the variation
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-set-size">set size</a>, <a href="vocabulary.html#setting-stimulus-intensity">stimulus intensity</a>
- Material: A memory set of 1-6 digits or letters, shown or spoken, followed by a single probe item.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Set size (1-6)
  - Probe type (positive/present vs. negative/absent)
  - Degraded probes
  - Varied vs. fixed set across trials
- Measures:
  - RT as a function of set size (slope = scanning rate, ~38 ms/item)
  - Intercept
  - Accuracy

## Cognitive processes

Every variation of the task is designed to engage:

- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory)
- [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory)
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
* - <span id="variation-auditory-sternberg"></span>Auditory Sternberg
  - The set and the probe are spoken through headphones instead of displayed.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-cross-modal-sternberg"></span>Cross-Modal Sternberg
  - The set is presented in one modality and the probe in the other, so the match is made on identity rather than on the item's look or sound.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-recent-probes-sternberg"></span>Recent-Probes Sternberg

    Cognitive Atlas: [Sternberg Recent Probes](https://www.cognitiveatlas.org/task/id/trm_56674987c8f0c)
  - Some negative probes were members of the previous trial's set, so rejecting them is slower; a negative-probe subtype rather than a change in structure.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Also engages: [Proactive interference](../processes/long_term_memory.md#hed-proactive-interference)
* - <span id="variation-sternberg-item-recognition-task-original-form"></span>Sternberg Item Recognition Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
* - <span id="variation-sternberg-with-delay-distractors"></span>Sternberg with Delay Distractors
  - Extra items that are not to be remembered are shown during the delay, and some probes match them.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-interference-list">interference list</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
* - <span id="variation-sternberg-with-ignored-items"></span>Sternberg with Ignored Items
  - Items to be ignored are mixed into the study series and marked by a cue such as their color; some probes may match them.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-or-forget-by-cue">remember or forget by cue</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
```

## Studies compared with this task

- [Dzianok and Kublik (2024)](../papers/dzianok_2024_pearl_neuro_database.md), Sternberg memory task (dataset label sternberg): new variant; 1 difference (draft model)
- [Gregory et al. (2022)](../papers/gregory_2021_eeg_alpha_theta.md), Socially and non-socially cued item-presence memory task (online): new variant; 1 difference (draft model)
- [Nugent et al. (2022)](../papers/nugent_2022_nimh_intramural_healthy.md), Modified Sternberg task (dataset label sternberg): base form; 0 differences (draft model)
- [Onton et al. (2005)](../papers/onton_2005_frontal_midline_theta.md), Modified Sternberg task (dataset label WorkingMemory): the variant "Sternberg with Ignored Items"; 3 differences (draft model)
- [Pavlov and Kotchoubey (2020)](../papers/pavlov_2020_electrophysiological_underpinnings_variation.md), Retention task: new variant; 2 differences (draft model)
- [Pavlov and Kotchoubey (2020)](../papers/pavlov_2020_electrophysiological_underpinnings_variation.md), Manipulation task: new variant; 2 differences (draft model)

## Key references

- Sternberg, S. (1966). High-speed scanning in human memory. *Science*, 153(3736), 652-654. ([DOI](https://doi.org/10.1126/science.153.3736.652), [PubMed](https://pubmed.ncbi.nlm.nih.gov/5939936/))
- Sternberg, S. (1969). Memory-scanning: Mental processes revealed by reaction-time experiments. *American Scientist*, 57(4), 421-457.

## Further references

- Donkin, C., & Nosofsky, R. M. (2012). A power-law model of psychological memory strength in short-term and long-term recognition. *Psychological Science*, 23(6), 625-634. ([DOI](https://doi.org/10.1177/0956797611430961), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22527527/))
- Van Vugt, M. K., Schulze-Bonhage, A., Litt, B., Brandt, A., & Kahana, M. J. (2010). Hippocampal gamma oscillations increase with memory load. *Journal of Neuroscience*, 30(7), 2694-2699. ([DOI](https://doi.org/10.1523/jneurosci.0567-09.2010), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20164353/))
- Oberauer, K., Lewandowsky, S., Awh, E., Brown, G. D., Conway, A., et al. (2018). Benchmarks for models of short-term and working memory. *Psychological Bulletin*, 144(9), 885-958. ([DOI](https://doi.org/10.1037/bul0000153), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30148379/))

## External links

- Cognitive Atlas: [Sternberg Item Recognition Task](https://www.cognitiveatlas.org/task/id/trm_551f0a8b5ba2c)

- CogPO: [Sternberg Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Sternberg_Task_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- VerbalWorkingMemory: [10.82901/nemar.on003655](https://doi.org/10.82901/nemar.on003655)
- Sternberg Working Memory: [10.82901/nemar.on004117](https://doi.org/10.82901/nemar.on004117) (variation [Sternberg with Ignored Items](#variation-sternberg-with-ignored-items))
- A Polish Electroencephalography, Alzheimer's Risk-genes, Lifestyle and Neuroimaging (PEARL-Neuro) Database: [10.82901/nemar.on004796](https://doi.org/10.82901/nemar.on004796)
- The NIMH Healthy Research Volunteer Dataset: [10.82901/nemar.on005752](https://doi.org/10.82901/nemar.on005752)

