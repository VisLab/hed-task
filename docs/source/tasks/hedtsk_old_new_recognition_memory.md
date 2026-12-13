(hedtsk_old_new_recognition_memory)=
# Old/New Recognition Memory Task

**Family:** [Recall and recognition memory tests](families/recall_and_recognition.md)

**Also known as:** Recognition Memory Test, Yes/No Recognition

Participants study a list of stimuli (words, pictures, or faces) during an encoding phase. In the test phase, they view a mixture of studied (old) and unstudied (new) items and make binary old/new recognition judgments. Performance is analyzed using signal detection measures (hits, false alarms, d') and can be further decomposed into familiarity-based (rapid, automatic) and recollection-based (slower, effortful) processes using confidence ratings or remember/know judgments. Neuroimaging consistently implicates the hippocampus, angular gyrus, and default mode network in successful recognition.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants study a list of items, then view a test list containing studied (old) items and unstudied (new) items and classify each as old or new. Optional: Items are studied in pairs and the old/new judgment is made on pairs, with rearranged pairs of studied items as lures.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: Depends on the variation
- Retention interval: Depends on the variation
- Studied material: Depends on the variation
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>
- Material: A studied list of words (or pictures or faces), and at test the studied items mixed with new ones.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Study list length
  - Encoding depth (levels of processing)
  - Retention interval
  - Confidence judgment
  - Response deadline
  - Study and test structure (continuous vs. separate lists)
- Measures:
  - Hit rate
  - False alarm rate
  - D-prime (discriminability)
  - Criterion (response bias)
  - Confidence ratings
  - ROC curves
  - ERP old/new effects (FN400, LPC)
  - RT

## Cognitive processes

Every variation of the task is designed to engage:

- [Recognition](../processes/long_term_memory.md#hed-recognition)
- [Recollection](../processes/long_term_memory.md#hed-recollection)
- [Familiarity](../processes/long_term_memory.md#hed-familiarity)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-associative-recognition"></span>Associative Recognition
  - Items are studied in pairs and the old/new judgment is made on pairs, with rearranged pairs of studied items as lures.
  - - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-pairs">pairs</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
* - <span id="variation-continuous-recognition"></span>Continuous Recognition

    Cognitive Atlas: [continuous recognition paradigm](https://www.cognitiveatlas.org/task/id/tsk_4a57abb9499c7)
  - Study and test are merged into one stream in which every item is judged new or repeated, and an item may repeat again later.
  - - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-merged">merged</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
* - <span id="variation-drm-deese-roediger-mcdermott-false-memory-variant"></span>DRM (Deese-Roediger-McDermott) False Memory Variant
  - Each study list is built from associates of one unpresented word, and that word is placed among the test items so its false-alarm rate can be measured.
  - - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
* - <span id="variation-forced-choice-recognition"></span>Forced-Choice Recognition
  - Each test trial shows a studied item beside one or more new items and the participant picks the studied one.
  - - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
* - <span id="variation-old-new-recognition-memory-task-original-form"></span>Old/New Recognition Memory Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
```

## Studies compared with this task

- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Item recognition with confidence judgments (PEERS Experiments 1-3): new variant; 8 differences (draft model)
- [Keles et al. (2024)](../papers/keles_2024_multimodal_single_neuron.md), Movie watching followed by a recognition memory test (EMU runs): base form; 4 differences (draft model)

## Key references

- Mandler, G. (1980). Recognizing: The judgment of previous occurrence. *Psychological Review*, 87(3), 252-271. ([DOI](https://doi.org/10.1037/0033-295x.87.3.252))
- Henson, R. N., Rugg, M. D., Shallice, T., Josephs, O., & Dolan, R. J. (1999). Recollection and familiarity in recognition memory: An event-related functional magnetic resonance imaging study. *Journal of Neuroscience*, 19(10), 3962-3972. ([DOI](https://doi.org/10.1523/jneurosci.19-10-03962.1999), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10234026/))
- Rugg, M. D., & Curran, T. (2007). Event-related potentials and recognition memory. *Trends in Cognitive Sciences*, 11(6), 251-257. ([DOI](https://doi.org/10.1016/j.tics.2007.04.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17481940/))

## Further references

- Wixted, J. T. (2007). Dual-process theory and signal-detection theory of recognition memory. *Psychological Review*, 114(1), 152-176. ([DOI](https://doi.org/10.1037/0033-295x.114.1.152), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17227185/))
- Rugg, M. D., & Vilberg, K. L. (2013). Brain networks underlying episodic memory retrieval. *Current Opinion in Neurobiology*, 23(2), 255-260. ([DOI](https://doi.org/10.1016/j.conb.2012.11.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23206590/))
- Wixted, J. T., & Mickes, L. (2014). A signal-detection-based diagnostic-feature-detection model of eyewitness identification. *Psychological Review*, 121(4), 588-607. ([DOI](https://doi.org/10.1037/a0035940), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24730600/))

## External links

- Cognitive Atlas: [recognition memory test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949d40)

- CogPO: [Cued Explicit Recognition Paradigm](http://www.wiki.cogpo.org/index.php?title=Cued_Explicit_Recognition_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Movie watching and recognition memory: depth-electrode macro iEEG from Keles et al. 2024 (DANDI 000623): [10.82901/nemar.nm000357](https://doi.org/10.82901/nemar.nm000357)
- Penn Electrophysiology of Encoding and Retrieval Study (PEERS): [10.82901/nemar.on004395](https://doi.org/10.82901/nemar.on004395)

