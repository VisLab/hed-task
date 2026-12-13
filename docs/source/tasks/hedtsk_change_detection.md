(hedtsk_change_detection)=
# Change Detection Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** Luck-Vogel Task, VWM Capacity Task

The Change Detection Task, developed by Luck and Vogel (1997), is the standard paradigm for measuring visual working memory capacity. Participants briefly view a memory array of colored squares (typically 100-500 ms), followed by a blank retention interval (~900 ms), then a test array. On half the trials, one item changes color; participants report whether a change occurred. Performance is converted to a capacity estimate (K) using Cowan's formula: K = set size x (hit rate - false alarm rate). The task established that visual WM capacity is approximately 3-4 items in healthy adults and has been instrumental in research linking WM capacity to attention, intelligence, and neural oscillations.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A brief memory array of colored squares (or oriented bars) is followed by a retention interval and a test array. Participants indicate whether a change occurred.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: Depends on the variation
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-same-changed">same changed</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-set-size">set size</a>
- Material: Arrays of colored squares (or oriented bars) in which one item may change color between the memory array and the test array.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Set size (number of items)
  - Retention interval
  - Number of changes
  - Feature complexity
  - Presentation format (sequential vs. simultaneous)
- Measures:
  - Accuracy converted to capacity estimate K (Cowan's K or Pashler's K)
  - RT

## Cognitive processes

Every variation of the task is designed to engage:

- [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Encoding](../processes/long_term_memory.md#hed-encoding)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-change-detection-task-original-form"></span>Change Detection Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-change-detection-with-filtering"></span>Change Detection with Filtering
  - The array includes items the participant is told by a feature cue to ignore (remember the red bars, not the blue), so the study instruction selects a cued subset of the array.
  - - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-or-forget-by-cue">remember or forget by cue</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-continuous-report-precision"></span>Continuous Report / Precision
  - One location is probed and the participant reproduces the remembered feature on a continuous scale such as a color wheel, instead of judging whether it changed; the spread of the errors measures memory precision.
  - - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
* - <span id="variation-single-probe-change-detection"></span>Single-Probe Change Detection
  - Only one square reappears at one of the original locations and the same/different judgment is about that item alone rather than the whole array.
  - - Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
```

## Studies compared with this task

- [Gregory et al. (2022)](../papers/gregory_2021_eeg_alpha_theta.md), Socially and non-socially cued working memory task in virtual reality: new variant; 4 differences (draft model)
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

