(hedtsk_digit_span)=
# Digit Span Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** DS, Forward/Backward Span, Digit Span

The Digit Span task measures verbal short-term and working memory capacity. In the Forward condition, participants listen to sequences of digits presented at a rate of one per second and immediately repeat them in the same order; sequence length increases until recall fails. In the Backward condition, participants repeat digits in reverse order, adding a manipulation component. The Sequencing condition (from WAIS-IV) requires reordering digits numerically. Digit Span is one of the oldest and most widely administered neuropsychological measures, embedded in the Wechsler intelligence and memory scales. Forward span primarily indexes the phonological loop, while backward span engages central executive processes.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Sequences of digits are presented at a rate of one per second. Participants reproduce the sequence in forward, backward, or sequencing order. Length increases until two consecutive failures.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: Depends on the variation
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: Depends on the variation
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-serial-recall">serial recall</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>
- Material: Spoken sequences of digits, one per second, growing longer until recall fails.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Direction (forward, backward, sequencing)
  - Sequence length
  - Presentation modality (auditory vs. visual)
  - Task instruction (keep only the most recent items vs. report all)
  - List presentation (grouped by pauses vs. even pace)
  - Stimulus type (spatial grid sequence vs. digits)
- Measures:
  - Span (longest correct sequence)
  - Total score
  - Forward-backward difference as index of executive load

## Cognitive processes

Every variation of the task is designed to engage:

- [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory)
- [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal)
- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Manipulation](../processes/short_term_and_working_memory.md#hed-manipulation)
- [Chunking](../processes/short_term_and_working_memory.md#hed-chunking)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-adaptive-staircase-versions"></span>Adaptive Staircase Versions
  - A computer sets each list length from recent accuracy instead of running the fixed ascending series, and span is read from where performance settles.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-auditory-vs-visual-presentation"></span>Auditory vs. Visual Presentation
  - The digits are shown one at a time on a screen instead of being spoken, and are said or typed back.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-digit-span-task-original-form"></span>Digit Span Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-letter-number-sequencing"></span>Letter-Number Sequencing

    Cognitive Atlas: [letter number sequencing](https://www.cognitiveatlas.org/task/id/trm_4c3e0a9576c3b)
  - The list mixes letters and digits and the participant reports the digits in ascending order then the letters in alphabetical order, the sequencing direction applied twice to one list.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-matrix-span"></span>Matrix Span
  - A sequence of cells lights up in a grid and the participant indicates the cells in the order shown, a spatial counterpart of digit span.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-running-digit-span"></span>Running Digit Span
  - Lists stop at an unpredictable point and only the last few digits are reported, so the participant keeps only the most recent items and drops older ones as new ones arrive.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)
* - <span id="variation-spatial-digit-span"></span>Spatial Digit Span
  - Each digit appears at a different screen position and the participant reproduces the digits in order, sometimes also reporting where each one appeared, which binds a location to each item.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-supra-span-lists"></span>Supra-Span Lists

    Cognitive Atlas: [span/supra-span test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949de3) (close match)
  - One list longer than span is repeated until recalled perfectly, so the study-test cycle repeats to a criterion and the number of repetitions is the score.
  - - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-learn-to-criterion">learn to criterion</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
```

## Studies compared with this task

- [Pavlov et al. (2022)](../papers/pavlov_2022_pupillometry_electroencephalography_digit.md), Digit span task, memory condition: base form; 4 differences (draft model)

## Key references

- Baddeley, A. D. (1986). *Working Memory*. Oxford University Press. ([DOI](https://doi.org/10.1016/s0166-4115(08)61202-9))
- Miller, G. A. (1956). The magical number seven, plus or minus two: Some limits on our capacity for processing information. *Psychological Review*, 63(2), 81-97. ([DOI](https://doi.org/10.1037/h0043158), [PubMed](https://pubmed.ncbi.nlm.nih.gov/13310704/))

## Further references

- Woods, D. L., Kishiyama, M. M., Yund, E. W., Herron, T. J., Edwards, B., Poliva, O., ... & Reed, B. (2011). Improving digit span assessment of short-term verbal memory. *Journal of Clinical and Experimental Neuropsychology*, 33(1), 101-111. ([DOI](https://doi.org/10.1080/13803395.2010.493149))

## External links

- Cognitive Atlas: [digit span task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a0d)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- EEG, pupillometry, ECG and photoplethysmography, and behavioral data in the digit span task and rest: [10.82901/nemar.on003838](https://doi.org/10.82901/nemar.on003838)

