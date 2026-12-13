(hedtsk_visual_search)=
# Visual Search Task

**Family:** [Visual search and tracking tasks](families/visual_search_and_tracking.md)

**Also known as:** Feature Search, Conjunction Search

Visual Search Tasks present participants with a display containing multiple items among which they must locate a target. In feature search, the target is defined by a single distinctive feature (e.g., a red item among blue) and "pops out" preattentively, with search time independent of set size. In conjunction search, the target is defined by a combination of features (e.g., a red square among red triangles and green squares) requiring serial, attention-dependent search with RT increasing linearly with set size. The task measures search efficiency, reaction time slopes, and accuracy, providing insights into parallel versus serial attentional processing.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: An array of items is displayed. Participants search for a target defined by a feature or feature conjunction among distractors and indicate its presence/absence or identity.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: Depends on the variation
- Cue: Depends on the variation
- Reference: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-number-of-targets">number of targets</a>, <a href="vocabulary.html#setting-set-size">set size</a>, <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>, <a href="vocabulary.html#setting-target-probability">target probability</a>
- Material: An array of items with a target defined by one feature or by a conjunction of features among distractors (such as a red square among red triangles and green squares).

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Set size
  - Target-distractor similarity
  - Feature vs. conjunction target
  - Target prevalence
  - Display duration
  - Number of targets per display (multiple targets, with patch leaving)
  - Display type (real-world scene vs. simple array)
  - Target information before the display (feature cue or preview)
  - Irrelevant singleton distractor (color singleton vs. none)
  - Display onset (preview of half the distractors vs. simultaneous)
  - Memory set size (hybrid search through a memorized set)
- Measures:
  - RT x set size slope (search efficiency)
  - Intercept
  - Accuracy
  - Miss rate at low target prevalence

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention)
- [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
- [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-absent-trials-and-target-present-absent-ratio"></span>Absent Trials and Target-Present/Absent Ratio
  - Target prevalence is set per block, from 50 percent down to 2 percent.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-adaptive-choice-visual-search"></span>Adaptive Choice Visual Search
  - Two targets are always present, one per color, and the participant chooses which to look for while the color proportions drift; whether they switch to the easier target is the measure.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-additional-singleton-paradigm"></span>Additional-Singleton Paradigm
  - On some trials one distractor is unique on an irrelevant dimension (color) while the target is defined by shape, so a salient item that calls for no response draws attention.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-distractor">distractor</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
* - <span id="variation-guided-search-variants"></span>Guided Search Variants
  - Before the display the participant is told or shown what the target looks like, or sees part of the display in advance, so a feature cue precedes the search.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-feature-cue">feature cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
* - <span id="variation-hybrid-search-visual-memory"></span>Hybrid Search (Visual + Memory)
  - The participant first memorizes a set of possible targets (from a few to a hundred) and then searches each display for any of them.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory), [Recognition](../processes/long_term_memory.md#hed-recognition)
* - <span id="variation-multiple-target-search-foraging"></span>Multiple-Target Search (Foraging)
  - Each display holds several targets that the participant collects by clicking, deciding when to quit the display for a new one, so the job becomes localizing targets with a patch-leaving choice layered on top.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-mouse">mouse</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-choose-for-payoff">choose for payoff</a> (The player decides when to leave the display)
    - Also engages: [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)
* - <span id="variation-real-world-naturalistic-search"></span>Real-World/Naturalistic Search
  - The participant searches a photograph of a real scene (or a 3D environment) for a named object instead of an array of simple items.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition)
* - <span id="variation-visual-search-task-original-form"></span>Visual Search Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
```

## Studies compared with this task

- [Couperus et al. (2021)](../papers/couperus_2021_individual_differences_working.md), Visual search task (dataset label VisualSearch): new variant; 4 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Form discrimination task, experiment 1 (experiment 1a): new variant; 2 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Color discrimination task, experiment 1 (experiment 1b): new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Form discrimination task, experiment 2: new variant; 2 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Color discrimination task, experiment 2: new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Word discrimination task, target content condition, experiment 3: new variant; 3 differences (draft model)
- [Eimer (1996)](../papers/eimer_1996_n2pc_component_indicator.md), Word discrimination task, target location condition, experiment 3: new variant; 3 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Simple visual search: new variant; 4 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Simple visual search: new variant; 4 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), N2pc: new variant; 4 differences (draft model)
- [Langer et al. (2017)](../papers/langer_2017_hbn_eeg.md), Symbol search (dataset label symbolSearch): new variant; 5 differences (draft model)
- [Shirazi et al. (2024)](../papers/shirazi_2024_hbn_eeg_fair.md), Symbol Search (dataset label symbolSearch): new variant; 5 differences (draft model)

## Key references

- Treisman, A., & Gelade, G. (1980). A feature-integration theory of attention. *Cognitive Psychology*, 12(1), 97-136. ([DOI](https://doi.org/10.1016/0010-0285(80)90005-5), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7351125/))
- Behrmann, M., Geng, J. J., & Shomstein, S. (2004). Parietal cortex and attention. *Current Opinion in Neurobiology*, 14(2), 212-217. ([DOI](https://doi.org/10.1016/j.conb.2004.03.012), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15082327/))

## Further references

- Wolfe, J. M. (2021). Guided Search 6.0: An updated model of visual search. *Psychonomic Bulletin & Review*, 28, 1060-1092. ([DOI](https://doi.org/10.3758/s13423-020-01859-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/33547630/))
- Eckstein, M. P. (2011). Visual search: A retrospective. *Journal of Vision*, 11(5), 14. ([DOI](https://doi.org/10.1167/11.5.14), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22209816/))
- Luck, S. J., & Ford, M. A. (1998). On the role of selective attention in visual perception. *Proceedings of the National Academy of Sciences*, 95(3), 825-830. [Updated by: Liesefeld, H. R., & Müller, H. J. (2019). Distractor handling via dimension weighting. *Current Opinion in Psychology*, 29, 160-167.] ([DOI](https://doi.org/10.1073/pnas.95.3.825), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9448247/))
- Wolfe, J. M., & Horowitz, T. S. (2017). Five factors that guide attention in visual search. *Nature Human Behaviour*, 1, 0058. ([DOI](https://doi.org/10.1038/s41562-017-0058), [PubMed](https://pubmed.ncbi.nlm.nih.gov/36711068/))

## External links

- Cognitive Atlas: [visual search task](https://www.cognitiveatlas.org/task/id/trm_4f2447fe67fb9)

- CogPO: [Visual Distractor/Visual Attention Paradigm](http://www.wiki.cogpo.org/index.php?title=Visual_Distractor_or_Visual_Attention_Paradigm) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Healthy Brain Network EEG - Not for Commercial Use: [10.82901/nemar.nm000103](https://doi.org/10.82901/nemar.nm000103)
- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- Healthy Brain Network (HBN) EEG - Release 1: [10.82901/nemar.on005505](https://doi.org/10.82901/nemar.on005505)
- Healthy Brain Network (HBN) EEG - Release 2: [10.82901/nemar.on005506](https://doi.org/10.82901/nemar.on005506)
- Healthy Brain Network (HBN) EEG - Release 3: [10.82901/nemar.on005507](https://doi.org/10.82901/nemar.on005507)
- Healthy Brain Network (HBN) EEG - Release 4: [10.82901/nemar.on005508](https://doi.org/10.82901/nemar.on005508)
- Healthy Brain Network (HBN) EEG - Release 5: [10.82901/nemar.on005509](https://doi.org/10.82901/nemar.on005509)
- Healthy Brain Network (HBN) EEG - Release 6: [10.82901/nemar.on005510](https://doi.org/10.82901/nemar.on005510)
- Healthy Brain Network (HBN) EEG - Release 7: [10.82901/nemar.on005511](https://doi.org/10.82901/nemar.on005511)
- Healthy Brain Network (HBN) EEG - Release 8: [10.82901/nemar.on005512](https://doi.org/10.82901/nemar.on005512)
- Healthy Brain Network (HBN) EEG - Release 9: [10.82901/nemar.on005514](https://doi.org/10.82901/nemar.on005514)
- Healthy Brain Network (HBN) EEG - Release 10: [10.82901/nemar.on005515](https://doi.org/10.82901/nemar.on005515)
- Healthy Brain Network (HBN) EEG - Release 11: [10.82901/nemar.on005516](https://doi.org/10.82901/nemar.on005516)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: [10.82901/nemar.on005863](https://doi.org/10.82901/nemar.on005863)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: An EEG dataset: [10.82901/nemar.on006018](https://doi.org/10.82901/nemar.on006018)
- PURSUE N2pc Visual Search: [10.82901/nemar.on007137](https://doi.org/10.82901/nemar.on007137)

