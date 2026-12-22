(hedtsk_memory_span)=
# Memory Span Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** DS, Forward/Backward Span, Digit Span, Corsi Block-Tapping Task, Corsi, Block Tapping, Corsi Span, Corsi Block-Tapping, Spatial Span, Memory Span

A sequence of items is presented one at a time - digits or letters read out or shown, or blocks or places tapped or lit up - and the participant reproduces it right away, in the same order or in some versions in reverse or reordered. The sequences get longer until the participant fails, and the longest sequence reproduced is the span. Forward span mainly shows short-term storage of the items and their order, and backward or reordered span adds the work of manipulating them.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A sequence of items, such as digits or places, is presented one at a time. The participant reproduces the sequence immediately, in the same order or in a changed order. The sequences get longer until recall fails.
- Compares: Longer sequences against shorter ones, and recall that needs reordering against recall in the order presented, to find the longest sequence reproduced.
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
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Direction (forward, backward, sequencing)
  - Sequence length
  - Presentation modality (auditory vs. visual)
  - Task instruction (keep only the most recent items vs. report all)
  - List presentation (grouped by pauses vs. even pace)
  - Stimulus type (spatial grid sequence vs. digits)
  - Forward vs. backward reproduction
  - Block spatial arrangement
- Measures:
  - Span (longest correct sequence)
  - Total score
  - Forward-backward difference as index of executive load
  - Span (longest sequence correctly recalled)
  - Total score across trials

## Cognitive processes

Every variation of the task is designed to engage:

- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Manipulation](../processes/short_term_and_working_memory.md#hed-manipulation)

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
  - The length of each list is set from how the last lists went, longer after a correct recall and shorter after an error, instead of running up a fixed series. Span is read from where performance settles.
  - - Compares: Span found by adjusting the length to the participant's performance against stepping up through a fixed series.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking)
* - <span id="variation-auditory-vs-visual-presentation"></span>Auditory vs. Visual Presentation
  - The digits are shown one at a time on a screen instead of being read out, and the participant says or types them back in order.
  - - Compares: Digits seen against digits heard.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-computerized-ecorsi"></span>Computerized (eCorsi)
  - Squares on a screen light up one after another, and the participant touches or clicks them in the same order. Each touch is timed.
  - - Compares: Longer sequences against shorter ones, on a screen instead of a board, with timed responses.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-touch-surface">touch surface</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
* - <span id="variation-corsi-board"></span>Corsi Board

    Cognitive Atlas: [block tapping test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb9498df) (close match), [Corsi Blocks](https://www.cognitiveatlas.org/task/id/trm_4da881dace79c)
  - Nine blocks are fixed in an irregular pattern on a board. The examiner taps a sequence of them one at a time, and the participant taps the same blocks in the same order. The sequences get longer until the participant fails two in a row.
  - - Compares: Longer sequences against shorter ones, to find the longest the participant reproduces.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 9 categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
* - <span id="variation-letter-number-sequencing"></span>Letter-Number Sequencing

    Cognitive Atlas: [letter number sequencing](https://www.cognitiveatlas.org/task/id/trm_4c3e0a9576c3b)
  - The examiner reads a mixed list of letters and digits. The participant says the digits first in ascending order and then the letters in alphabetical order.
  - - Compares: Reordering a mixed list against repeating a list as heard.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking)
* - <span id="variation-matrix-span"></span>Matrix Span
  - A sequence of cells lights up one at a time in a grid on a screen, and the participant clicks the cells in the order shown.
  - - Compares: Remembering a sequence of places against remembering a sequence of digits.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking), [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-running-digit-span"></span>Running Digit Span
  - The list stops at a point the participant cannot predict, and the participant reports only the last few digits, so older digits must be dropped as new ones come in.
  - - Compares: Reporting the last few digits of a list of unknown length against reporting a whole list of known length.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking), [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)
* - <span id="variation-sequential-vs-simultaneous-presentation"></span>Sequential vs. Simultaneous Presentation
  - All the blocks of a set are highlighted at once, with numbers or arrows giving the order, instead of being tapped one after another. The participant still taps them in that order.
  - - Compares: Blocks shown all at once with their order marked against blocks shown one after another.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
* - <span id="variation-spatial-digit-span"></span>Spatial Digit Span
  - Each digit appears at a different position on the screen. The participant gives the digits in order, and sometimes also says where each one appeared.
  - - Compares: Remembering each digit together with its place against remembering the digits alone.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand. The digits, in order.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand. Where each digit appeared; asked in some versions.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking), [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-spoken-digit-span"></span>Spoken Digit Span

    Cognitive Atlas: [digit span task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a0d), [forward digit span task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a85)
  - The examiner reads out digits at about one a second and the participant says them back at once in the same order, or in the backward version in reverse. The lists get longer until the participant fails two lists of the same length.
  - - Compares: Longer lists against shorter ones, and backward recall against forward recall.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking)
* - <span id="variation-supra-span-corsi"></span>Supra-Span Corsi
  - A single sequence longer than the participant can reproduce is tapped again and again until it is reproduced correctly. The number of attempts needed is the score.
  - - Compares: Repeated presentations of one long sequence, to see how quickly it is learned, against single presentations of new sequences.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-learn-to-criterion">learn to criterion</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
* - <span id="variation-supra-span-lists"></span>Supra-Span Lists

    Cognitive Atlas: [span/supra-span test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949de3) (close match)
  - One list longer than the participant can repeat is read again and again until it is recalled perfectly. The number of readings needed is the score.
  - - Compares: Repeated readings of one long list, to see how quickly it is learned, against single readings of new lists.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-learn-to-criterion">learn to criterion</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a free response, asked later; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory), [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal), [Chunking](../processes/short_term_and_working_memory.md#hed-chunking)
* - <span id="variation-walking-corsi-large-scale"></span>Walking Corsi (large-scale)
  - The blocks are tiles on the floor of a room. The examiner walks a route over some of them and the participant walks the same route.
  - - Compares: Large-scale routes walked on the floor against sequences tapped on a small board.
    - Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-sequence-order">sequence order</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand. The answer is a series of picks, given in order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
```

## Studies compared with this task

- [Langer et al. (2017)](../papers/langer_2017_hbn_eeg.md), Sequence learning (dataset labels seqLearning6target, seqLearning8target): new variant; 6 differences (draft model)
- [Pavlov et al. (2022)](../papers/pavlov_2022_pupillometry_electroencephalography_digit.md), Digit span task, memory condition: new variant; 5 differences (draft model)
- [Shirazi et al. (2024)](../papers/shirazi_2024_hbn_eeg_fair.md), Sequence Learning (dataset labels seqLearning6target, seqLearning8target): new variant; 6 differences (draft model)

## Key references

- Baddeley, A. D. (1986). *Working Memory*. Oxford University Press. ([DOI](https://doi.org/10.1016/s0166-4115(08)61202-9))
- Miller, G. A. (1956). The magical number seven, plus or minus two: Some limits on our capacity for processing information. *Psychological Review*, 63(2), 81-97. ([DOI](https://doi.org/10.1037/h0043158), [PubMed](https://pubmed.ncbi.nlm.nih.gov/13310704/))
- Corsi, P. M. (1972). *Human memory and the medial temporal region of the brain*. Unpublished doctoral dissertation, McGill University.
- Milner, B. (1971). Interhemispheric differences in the localization of psychological processes in man. *British Medical Bulletin*, 27(3), 272-277. ([DOI](https://doi.org/10.1093/oxfordjournals.bmb.a070866), [PubMed](https://pubmed.ncbi.nlm.nih.gov/4937273/))

## Further references

- Woods, D. L., Kishiyama, M. M., Yund, E. W., Herron, T. J., Edwards, B., Poliva, O., ... & Reed, B. (2011). Improving digit span assessment of short-term verbal memory. *Journal of Clinical and Experimental Neuropsychology*, 33(1), 101-111. ([DOI](https://doi.org/10.1080/13803395.2010.493149))
- Pagulayan, K. F., Busch, R. M., Medina, K. L., Bartok, J. A., & Krikorian, R. (2006). Developmental normative data for the Corsi Block-Tapping Task. *Journal of Clinical and Experimental Neuropsychology*, 28(6), 1043-1052. ([DOI](https://doi.org/10.1080/13803390500350977), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16822742/))
- Brunetti, R., Del Gatto, C., & Delogu, F. (2014). eCorsi: Implementation and testing of the Corsi Block-Tapping Task for digital tablets. *Frontiers in Psychology*, 5, 939. ([DOI](https://doi.org/10.3389/fpsyg.2014.00939), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25228888/))

## External links

- Cognitive Atlas: [digit span task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a0d) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Healthy Brain Network EEG - Not for Commercial Use: [10.82901/nemar.nm000103](https://doi.org/10.82901/nemar.nm000103)
- EEG, pupillometry, ECG and photoplethysmography, and behavioral data in the digit span task and rest: [10.82901/nemar.on003838](https://doi.org/10.82901/nemar.on003838)
- Healthy Brain Network (HBN) EEG - Release 1: [10.82901/nemar.on005505](https://doi.org/10.82901/nemar.on005505)
- Healthy Brain Network (HBN) EEG - Release 2: [10.82901/nemar.on005506](https://doi.org/10.82901/nemar.on005506)
- Healthy Brain Network (HBN) EEG - Release 3: [10.82901/nemar.on005507](https://doi.org/10.82901/nemar.on005507)
- Healthy Brain Network (HBN) EEG - Release 4: [10.82901/nemar.on005508](https://doi.org/10.82901/nemar.on005508)
- Healthy Brain Network (HBN) EEG - Release 5: [10.82901/nemar.on005509](https://doi.org/10.82901/nemar.on005509)
- Healthy Brain Network (HBN) EEG - Release 6: [10.82901/nemar.on005510](https://doi.org/10.82901/nemar.on005510)
- Healthy Brain Network (HBN) EEG - Release 7: [10.82901/nemar.on005511](https://doi.org/10.82901/nemar.on005511)
- Healthy Brain Network (HBN) EEG - Release 8: [10.82901/nemar.on005512](https://doi.org/10.82901/nemar.on005512)
- Healthy Brain Network (HBN) EEG - Release 9: [10.82901/nemar.on005514](https://doi.org/10.82901/nemar.on005514)

