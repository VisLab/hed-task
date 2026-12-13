(hedtsk_free_recall)=
# Free Recall Task

**Family:** [Recall and recognition memory tests](families/recall_and_recognition.md)

**Also known as:** Recall Task

Participants study a list of items (typically words) presented sequentially, then attempt to recall all items in any order during an extended recall period. Performance is analyzed via serial position curves showing primacy effects (enhanced recall of early items, attributed to long-term memory consolidation) and recency effects (enhanced recall of recent items, attributed to short-term memory). Clustering analyses examine whether semantically or contextually related items are recalled together, revealing the organization of memory search. The task engages prefrontal, parietal, and temporal memory networks.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants study a list of items (words, pictures) presented one at a time, then recall as many as possible in any order after the last item. Optional: After many lists have each been studied and recalled, the participant is asked without warning to recall every word from every list. Optional: The same list is recalled several times in succession without being studied again.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: Depends on the variation
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: Depends on the variation
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-free-recall">free recall</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>, <a href="vocabulary.html#setting-presentation-rate">presentation rate</a>
- Material: A list of words (or pictures) presented one at a time, its semantic organization varied.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - List length
  - Presentation rate
  - Semantic organization
  - Encoding task (deep vs. shallow)
  - Retention interval (immediate vs. delayed)
  - Distractor interval (after every study item vs. before recall only)
- Measures:
  - Total items recalled
  - Serial position curve (primacy, recency)
  - Temporal clustering
  - Semantic clustering

## Cognitive processes

Every variation of the task is designed to engage:

- [Recall](../processes/long_term_memory.md#hed-recall)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
- [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing)
- [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-delayed-free-recall-dfr"></span>Delayed Free Recall (DFR)
  - A filled delay of 15 to 30 seconds of mental arithmetic is inserted between the end of the list and recall.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-distraction">distraction</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
* - <span id="variation-externalized-free-recall"></span>Externalized Free Recall
  - The participant says every word that comes to mind, including ones they believe are wrong, and flags each one they reject.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
* - <span id="variation-final-free-recall"></span>Final Free Recall
  - After many lists have each been studied and recalled, the participant is unexpectedly asked to recall every word from every list.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-interference-list">interference list</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-surprise">surprise</a>
* - <span id="variation-free-recall-task-original-form"></span>Free Recall Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
```

## Studies compared with this task

- [Colyer and Kahana (2025)](../papers/colyer_2025_phase_consistency_dynamics.md), Delayed free recall of unrelated word lists (FR1): the variant "Delayed Free Recall (DFR)"; 2 differences (draft model)
- [Colyer and Kahana (2025)](../papers/colyer_2025_phase_consistency_dynamics.md), Delayed free recall of categorized word lists (catFR1): the variant "Delayed Free Recall (DFR)"; 2 differences (draft model)
- [Dougherty et al. (2024)](../papers/dougherty_2024_neural_correlates_memory.md), Courier task delivery day with immediate free recall: new variant; 9 differences (draft model)
- [Dougherty et al. (2024)](../papers/dougherty_2024_neural_correlates_memory.md), Cumulative free recall: new variant; 6 differences (draft model)
- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Immediate free recall of word lists with encoding tasks (PEERS Experiments 1-3): new variant; 10 differences (draft model)
- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Final free recall of all lists of the session (PEERS Experiments 1-3): the variant "Final Free Recall"; 7 differences (draft model)
- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Delayed free recall of word lists (PEERS Experiment 4): the variant "Delayed Free Recall (DFR)"; 8 differences (draft model)
- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Long-delay final free recall (PEERS Experiment 5): new variant; 7 differences (draft model)

## Key references

- Polyn, S. M., Natu, V. S., Cohen, J. D., & Norman, K. A. (2005). Category-specific cortical activity precedes retrieval during memory search. *Science*, 310(5749), 1963-1966. ([DOI](https://doi.org/10.1126/science.1117645), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16373577/))
- Sederberg, P. B., Gauthier, L. V., Terushkin, V., Miller, J. F., Barnathan, J. A., & Kahana, M. J. (2006). Oscillatory correlates of the primacy effect in episodic memory. *NeuroImage*, 32(3), 1422-1431. ([DOI](https://doi.org/10.1016/j.neuroimage.2006.04.223), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16814568/))

## Further references

- Kahana, M. J. (2012). *Foundations of Human Memory*. Oxford University Press. [Updated: Kahana, M. J. (2020). Computational models of memory search. *Annual Review of Psychology*, 71, 107-138.]
- Polyn, S. M., Norman, K. A., & Kahana, M. J. (2009). A context maintenance and retrieval model of organizational processes in free recall. *Psychological Review*, 116(1), 129-156. ([DOI](https://doi.org/10.1037/a0014420), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19159151/))
- Lohnas, L. J., Polyn, S. M., & Kahana, M. J. (2015). Expanding the scope of memory search: Modeling intralist and interlist effects in free recall. *Psychological Review*, 122(2), 337-363. ([DOI](https://doi.org/10.1037/a0039036), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25844876/))
- Morton, N. W., Sherrill, K. R., & Preston, A. R. (2017). Memory integration constructs maps of space, time, and concepts. *Current Opinion in Behavioral Sciences*, 17, 161-168. ([DOI](https://doi.org/10.1016/j.cobeha.2017.08.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28924579/))

## External links

- Cognitive Atlas: [recall test](https://www.cognitiveatlas.org/task/id/trm_4f2411c91ae5e) (close match)

- CogPO: [Free Word List Recall Paradigm](http://www.wiki.cogpo.org/index.php?title=Free_Word_List_Recall_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Penn Electrophysiology of Encoding and Retrieval Study (PEERS): [10.82901/nemar.on004395](https://doi.org/10.82901/nemar.on004395)
- Spatial memory and non-invasive closed-loop stimulus timing: [10.82901/nemar.on004706](https://doi.org/10.82901/nemar.on004706)
- Delayed Free Recall of Word Lists: [10.82901/nemar.on004789](https://doi.org/10.82901/nemar.on004789) (variation [Delayed Free Recall (DFR)](#variation-delayed-free-recall-dfr))
- Categorized Free Recall: Delayed Free Recall of Word Lists Organized by Semantic Categories: [10.82901/nemar.on004809](https://doi.org/10.82901/nemar.on004809) (variation [Delayed Free Recall (DFR)](#variation-delayed-free-recall-dfr))

Datasets that may run the task, not yet checked:

- pyFR: Delayed Free Recall of Word Lists, Preliminary Cognitive Electrophysiology Study: [10.82901/nemar.on004865](https://doi.org/10.82901/nemar.on004865)
- Free Recall of Word Lists with Repeated Items: [10.82901/nemar.on005411](https://doi.org/10.82901/nemar.on005411)
- Free Recall with Open-Loop Stimulation at Encoding: [10.82901/nemar.on005489](https://doi.org/10.82901/nemar.on005489)
- Categorized Free Recall with Open-Loop Stimulation at Encoding: [10.82901/nemar.on005491](https://doi.org/10.82901/nemar.on005491)
- Free Recall with Closed-Loop Stimulation at Encoding (Encoding Classifier): [10.82901/nemar.on005557](https://doi.org/10.82901/nemar.on005557)
- Categorized Free Recall with Closed-Loop Stimulation at Encoding (Encoding Classifier): [10.82901/nemar.on005558](https://doi.org/10.82901/nemar.on005558)
- ltpDelayRepFRReadOnly: [10.82901/nemar.on005857](https://doi.org/10.82901/nemar.on005857)

