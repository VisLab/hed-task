(hedtsk_serial_reaction_time)=
# Serial Reaction Time Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md) (also [Motor performance and speeded response tasks](families/motor_performance.md))

**Also known as:** SRTT, Serial RT, Serial Reaction Time

A stimulus appears at one of several locations and the participant responds as fast as possible with the response that matches its location. Unknown to them, the locations follow a repeating sequence in some blocks and a random order in others. Faster responses to the repeating sequence than to random order show that the sequence was learned, often without awareness of it.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A stimulus appears at one of several locations, in a repeating sequence that the participant is not told about. The participant responds to each location with the matching response as fast as possible. Blocks with the sequence alternate with blocks in random order. Optional: afterwards the participant is asked whether a sequence was noticed, asked to reproduce it, or shown fragments to recognize.
- Compares: Responses to a repeating sequence against responses to random order.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-hidden-regularity">hidden regularity</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Sequence length and complexity
  - Sequence vs. random blocks
  - Explicit vs. implicit instruction
  - Secondary task (dual-task interference)
  - Sequence structure (probabilistic vs. deterministic)
- Measures:
  - RT slowing when sequence is replaced by random order (sequence learning effect)
  - Explicit sequence knowledge (generation task, recognition)
  - Offline consolidation gains

## Cognitive processes

Every variation of the task is designed to engage:

- [Motor sequence learning](../processes/motor_preparation_timing_and_execution.md#hed-motor-sequence-learning)
- [Implicit memory](../processes/implicit_and_statistical_learning.md#hed-implicit-memory)
- [Procedural memory](../processes/implicit_and_statistical_learning.md#hed-procedural-memory)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)
- [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-alternating-serial-reaction-time-asrt"></span>Alternating Serial Reaction Time (ASRT)
  - Positions that follow a fixed sequence alternate item by item with random positions, so the regularity spans every other element, and the participant presses the matching key for each.
  - - Compares: Responses to the positions that follow the sequence against the random positions between them.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-arm-reaching-foot-stepping-srtt"></span>Arm-Reaching/Foot-Stepping SRTT
  - The responses are reaches to targets or steps onto floor pads instead of finger presses, as the targets light up in a repeating sequence or a random order.
  - - Compares: Response times for the repeating sequence against random order, in arm or foot movements.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-motion-capture">motion capture</a>, <a href="vocabulary.html#facet-task-io-device-pedal">pedal</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-cross-modal-srtt"></span>Cross-Modal SRTT
  - The cues are tones of different pitches, each mapped to a key, instead of visual positions, or the sense used for the cues switches between learning and test.
  - - Compares: Response times for the repeating sequence against random order, within one sense and across senses.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-keypress-srtt"></span>Keypress SRTT
  - A symbol appears at one of several screen locations, each mapped to a key, and the participant presses the matching key as fast as possible. The locations follow a repeating sequence in some blocks and a random order in others.
  - - Compares: Response times in blocks with the repeating sequence against blocks in random order.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
```

## Key references

- Nissen, M. J., & Bullemer, P. (1987). Attentional requirements of learning: Evidence from performance measures. *Cognitive Psychology*, 19(1), 1-32. ([DOI](https://doi.org/10.1016/0010-0285(87)90002-8))
- Robertson, E. M. (2007). The serial reaction time task: Implicit motor skill learning? *Journal of Neuroscience*, 27(38), 10073-10075. ([DOI](https://doi.org/10.1523/jneurosci.2747-07.2007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17881512/))
- Grafton, S. T., Hazeltine, E., & Ivry, R. B. (1995). Functional mapping of sequence learning in normal humans. *Journal of Cognitive Neuroscience*, 7(4), 497-510. ([DOI](https://doi.org/10.1162/jocn.1995.7.4.497), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23961907/))

## Further references

- Janacsek, K., & Nemeth, D. (2012). Predicting the future: From implicit learning to consolidation. *International Journal of Psychophysiology*, 83(2), 213-221. ([DOI](https://doi.org/10.1016/j.ijpsycho.2011.11.012), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22154521/))
- Abrahamse, E. L., Jiménez, L., Verwey, W. B., & Clegg, B. A. (2010). Representing serial action and perception. *Psychonomic Bulletin & Review*, 17(5), 603-623. ([DOI](https://doi.org/10.3758/pbr.17.5.603), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21037157/))
- Siegert, R. J., Taylor, K. D., Weatherall, M., & Abernethy, D. A. (2006). Is implicit sequence learning impaired in Parkinson's disease? A meta-analysis. *Neuropsychology*, 20(4), 490-495. [Updated: Clark, G. M., Lum, J. A., & Ullman, M. T. (2014). A meta-analysis and meta-regression of serial reaction time task performance in Parkinson's disease. *Neuropsychology*, 28(6), 945-958.] ([DOI](https://doi.org/10.1037/0894-4105.20.4.490), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16846267/))

## External links

- Cognitive Atlas: [serial reaction time task](https://www.cognitiveatlas.org/task/id/trm_4f241c735e7f6)

- CogPO: [Sequence Recall/Learning Paradigm](http://www.wiki.cogpo.org/index.php?title=Sequence_Recall_or_Learning_Paradigm) (close match)

