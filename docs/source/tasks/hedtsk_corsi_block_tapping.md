(hedtsk_corsi_block_tapping)=
# Corsi Block-Tapping Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** Corsi, Block Tapping, Corsi Span

Blocks are set out in an irregular pattern, and a sequence of them is tapped one after another. The participant taps the same blocks in the same order, or in some versions in the reverse order. The sequences get longer until the participant can no longer reproduce them, and the longest sequence reproduced is the span, a measure of memory for places and their order.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A sequence of blocks in an irregular layout is tapped, one block at a time. The participant reproduces the sequence in the same order, or in some versions in reverse. The sequences get longer until recall fails.
- Compares: Longer sequences against shorter ones, to find the longest sequence the participant reproduces.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: Depends on the variation
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-serial-recall">serial recall</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Sequence length
  - Forward vs. backward reproduction
  - Block spatial arrangement
- Measures:
  - Span (longest sequence correctly recalled)
  - Total score across trials

## Cognitive processes

Every variation of the task is designed to engage:

- [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
- [Manipulation](../processes/short_term_and_working_memory.md#hed-manipulation)

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-computerized-ecorsi"></span>Computerized (eCorsi)
  - Squares on a screen light up one after another, and the participant touches or clicks them in the same order. Each touch is timed.
  - - Compares: Longer sequences against shorter ones, on a screen instead of a board, with timed responses.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-touch-surface">touch surface</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
* - <span id="variation-corsi-board"></span>Corsi Board
  - Nine blocks are fixed in an irregular pattern on a board. The examiner taps a sequence of them one at a time, and the participant taps the same blocks in the same order. The sequences get longer until the participant fails two in a row.
  - - Compares: Longer sequences against shorter ones, to find the longest the participant reproduces.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
* - <span id="variation-sequential-vs-simultaneous-presentation"></span>Sequential vs. Simultaneous Presentation
  - All the blocks of a set are highlighted at once, with numbers or arrows giving the order, instead of being tapped one after another. The participant still taps them in that order.
  - - Compares: Blocks shown all at once with their order marked against blocks shown one after another.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
* - <span id="variation-supra-span-corsi"></span>Supra-Span Corsi
  - A single sequence longer than the participant can reproduce is tapped again and again until it is reproduced correctly. The number of attempts needed is the score.
  - - Compares: Repeated presentations of one long sequence, to see how quickly it is learned, against single presentations of new sequences.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-learn-to-criterion">learn to criterion</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
* - <span id="variation-walking-corsi-large-scale"></span>Walking Corsi (large-scale)
  - The blocks are tiles on the floor of a room. The examiner walks a route over some of them and the participant walks the same route.
  - - Compares: Large-scale routes walked on the floor against sequences tapped on a small board.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
```

## Studies compared with this task

- [Langer et al. (2017)](../papers/langer_2017_hbn_eeg.md), Sequence learning (dataset labels seqLearning6target, seqLearning8target): new variant; 4 differences (draft model)
- [Shirazi et al. (2024)](../papers/shirazi_2024_hbn_eeg_fair.md), Sequence Learning (dataset labels seqLearning6target, seqLearning8target): new variant; 4 differences (draft model)

## Key references

- Corsi, P. M. (1972). *Human memory and the medial temporal region of the brain*. Unpublished doctoral dissertation, McGill University.
- Milner, B. (1971). Interhemispheric differences in the localization of psychological processes in man. *British Medical Bulletin*, 27(3), 272-277. ([DOI](https://doi.org/10.1093/oxfordjournals.bmb.a070866), [PubMed](https://pubmed.ncbi.nlm.nih.gov/4937273/))

## Further references

- Pagulayan, K. F., Busch, R. M., Medina, K. L., Bartok, J. A., & Krikorian, R. (2006). Developmental normative data for the Corsi Block-Tapping Task. *Journal of Clinical and Experimental Neuropsychology*, 28(6), 1043-1052. ([DOI](https://doi.org/10.1080/13803390500350977), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16822742/))
- Brunetti, R., Del Gatto, C., & Delogu, F. (2014). eCorsi: Implementation and testing of the Corsi Block-Tapping Task for digital tablets. *Frontiers in Psychology*, 5, 939. ([DOI](https://doi.org/10.3389/fpsyg.2014.00939), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25228888/))

## External links

- Cognitive Atlas: [Corsi Blocks](https://www.cognitiveatlas.org/task/id/trm_4da881dace79c)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Healthy Brain Network EEG - Not for Commercial Use: [10.82901/nemar.nm000103](https://doi.org/10.82901/nemar.nm000103)
- Healthy Brain Network (HBN) EEG - Release 1: [10.82901/nemar.on005505](https://doi.org/10.82901/nemar.on005505)
- Healthy Brain Network (HBN) EEG - Release 2: [10.82901/nemar.on005506](https://doi.org/10.82901/nemar.on005506)
- Healthy Brain Network (HBN) EEG - Release 3: [10.82901/nemar.on005507](https://doi.org/10.82901/nemar.on005507)
- Healthy Brain Network (HBN) EEG - Release 4: [10.82901/nemar.on005508](https://doi.org/10.82901/nemar.on005508)
- Healthy Brain Network (HBN) EEG - Release 5: [10.82901/nemar.on005509](https://doi.org/10.82901/nemar.on005509)
- Healthy Brain Network (HBN) EEG - Release 6: [10.82901/nemar.on005510](https://doi.org/10.82901/nemar.on005510)
- Healthy Brain Network (HBN) EEG - Release 7: [10.82901/nemar.on005511](https://doi.org/10.82901/nemar.on005511)
- Healthy Brain Network (HBN) EEG - Release 8: [10.82901/nemar.on005512](https://doi.org/10.82901/nemar.on005512)
- Healthy Brain Network (HBN) EEG - Release 9: [10.82901/nemar.on005514](https://doi.org/10.82901/nemar.on005514)

