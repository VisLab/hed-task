(hedtsk_directed_forgetting)=
# Directed Forgetting Task

**Family:** [Memory control and prospective memory tasks](families/memory_control.md)

**Also known as:** DF Task, Item-Method DF, List-Method DF

Participants study items (typically words) under instructions that each item should either be remembered or forgotten. In the item method, a remember or forget cue follows each individual item. In the list method, a single cue midway through the study phase instructs participants to forget everything studied so far. On a subsequent memory test, recall and recognition of forget-cued items is impaired relative to remember-cued items. The paradigm provides the primary laboratory tool for studying intentional forgetting and memory control, with theoretical implications for understanding inhibitory control over memory, context change, and selective rehearsal.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Items are presented one at a time or in lists. After each item (item method) or after a full list (list method), a cue instructs the participant to remember or forget it. A final test probes all items. Optional: The final test is old/new recognition among new words rather than free recall. Optional: At test the participant also says which cue each recognized word received or which list it came from.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-or-forget-by-cue">remember or forget by cue</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Material: Lists of words, each word (or the list) followed by a cue to remember or to forget it.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Remember vs. forget cues
  - Item vs. list method
  - Retention interval
  - Item type (words, pictures, emotional content)
  - Study task (performing the action vs. reading the phrase)
- Measures:
  - Recall/recognition accuracy for remember-cued vs. forget-cued items
  - Directed forgetting effect (remember advantage)
  - Intrusion of forget items

## Cognitive processes

Every variation of the task is designed to engage:

- [Directed forgetting](../processes/long_term_memory.md#hed-directed-forgetting)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
- [Metacognitive control](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-control)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-cumulative-directed-forgetting"></span>Cumulative Directed Forgetting
  - Several lists are studied in a row, each followed by its own remember or forget cue, before one final test.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-directed-forgetting-of-actions-spt"></span>Directed Forgetting of Actions (SPT)
  - The items are action phrases that the participant performs with real objects at study, before each is cued to be remembered or forgotten, instead of only reading them.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-text">text</a>, <a href="vocabulary.html#facet-stimulus-type-real-objects">real objects</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-directed-forgetting-task-original-form"></span>Directed Forgetting Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-directed-forgetting-with-source-memory"></span>Directed Forgetting with Source Memory
  - At test the participant also says which cue each recognized word received or which list it came from, so the test is a source judgment rather than plain recall.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-source-attribution">source attribution</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Source memory](../processes/long_term_memory.md#hed-source-memory)
* - <span id="variation-emotional-directed-forgetting"></span>Emotional Directed Forgetting
  - Emotional words or pictures are studied alongside neutral ones and the forgetting effect is compared across valence.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-list-method-directed-forgetting"></span>List-Method Directed Forgetting
  - The cue comes once after a whole first list instead of after each item, a second list is studied, and the final test covers both lists.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-recognition-vs-recall-test"></span>Recognition vs. Recall Test
  - The final test is old/new recognition among new words rather than free recall.
  - - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Recognition](../processes/long_term_memory.md#hed-recognition)
```

## Key references

- Bjork, R. A. (1970). Positive forgetting: The noninterference of items intentionally forgotten. *Journal of Verbal Learning and Verbal Behavior*, 9(3), 255-268. ([DOI](https://doi.org/10.1016/s0022-5371(70)80059-7))

## Further references

- Anderson, M. C., & Hanslmayr, S. (2014). Neural mechanisms of motivated forgetting. *Trends in Cognitive Sciences*, 18(6), 279-292. ([DOI](https://doi.org/10.1016/j.tics.2014.03.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24747000/))
- Pastötter, B., & Bäuml, K.-H. T. (2014). Distinct slow and fast cortical theta dynamics in episodic memory retrieval. *NeuroImage*, 94, 155-161. ([DOI](https://doi.org/10.1016/j.neuroimage.2014.03.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24632089/))
- Sahakyan, L., Delaney, P. F., Foster, N. L., & Abushanab, B. (2013). List-method directed forgetting in cognitive and clinical research: A theoretical and methodological review. *Psychology of Learning and Motivation*, 59, 131-189. ([DOI](https://doi.org/10.1016/b978-0-12-407187-2.00004-6))
- Fellner, M.-C., Waldhauser, G. T., & Axmacher, N. (2020). Tracking selective rehearsal and active inhibition of memory traces in directed forgetting. *Current Biology*, 30(13), 2638-2644. ([DOI](https://doi.org/10.1016/j.cub.2020.04.091), [PubMed](https://pubmed.ncbi.nlm.nih.gov/32442462/))

## External links

- Cognitive Atlas: [directed forgetting task](https://www.cognitiveatlas.org/task/id/trm_4da87f383435b)

