(hedtsk_delayed_match_to_sample)=
# Delayed Match-to-Sample Task

**Family:** [Short-term and working memory tasks](families/working_memory_span.md)

**Also known as:** DMTS, DMS, Delayed Match-to-Sample

A sample stimulus is shown and then removed. After a delay the participant chooses, from several alternatives, the one that matches the sample. The delay, the number of alternatives, and what happens during the delay are varied to show how well a single item is held in memory and what disturbs it.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A sample stimulus is shown and then removed. After a delay of seconds, test stimuli are shown. The participant chooses the one that matches the sample.
- Compares: Choices after a longer delay, with more alternatives or with something to distract during the delay against choices after a short, empty delay.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: Depends on the variation
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Delay duration
  - Sample complexity
  - Number of test alternatives
  - Interference during delay
  - Remembered attribute (location vs. identity)
  - Test rule (choose the non-match vs. the match)
- Measures:
  - Accuracy (proportion correct)
  - RT
  - Decay function across delay intervals

## Cognitive processes

Every variation of the task is designed to engage:

- [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance)
- [Recognition](../processes/long_term_memory.md#hed-recognition)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-dmts-with-distraction-during-delay"></span>DMTS with Distraction During Delay
  - Other pictures, sounds or a short second job fill the delay between the sample and the choice, and the participant then chooses the picture that matches the sample.
  - - Compares: Delays filled with distraction against empty delays.
    - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-distraction">distraction</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
* - <span id="variation-dmts-with-object-complexity-manipulation"></span>DMTS with Object Complexity Manipulation
  - The samples range from simple colored shapes to detailed patterns that are hard to name. After the delay the participant chooses the one that matches.
  - - Compares: Complex samples against simple samples.
    - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
* - <span id="variation-picture-dmts"></span>Picture DMTS
  - A picture or pattern is shown and then removed. After a delay of a few seconds several pictures appear and the participant presses a key for the one that matches the first.
  - - Compares: Choices after a longer delay against choices after a shorter one.
    - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
* - <span id="variation-spatial-dmts"></span>Spatial DMTS
  - The place where the sample was shown has to be remembered, not what it looked like. After the delay the participant indicates where the sample was, or chooses between places.
  - - Compares: Memory for the place of the sample against memory for its identity, at different delays.
    - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, asked later; the player is told beforehand. In some versions the participant points to the remembered place instead of choosing between places.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
```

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

