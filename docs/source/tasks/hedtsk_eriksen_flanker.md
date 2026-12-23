(hedtsk_eriksen_flanker)=
# Eriksen Flanker Task

**Family:** [Conflict and interference tasks](families/conflict_and_interference.md)

**Also known as:** Flanker, Flanker Task

The participant responds to a central target item and ignores the items that flank it. The flankers call for the same response as the target, for a different one, or for none. Responses are slower and less accurate when the flankers conflict with the target, and the size of that cost shows how well attention is focused on the target. Forms differ in what the items are: arrows, letters, colors, digits or emotional faces.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A target item is shown in the middle of a row of flanking items. The participant responds to the target by a fixed rule and ignores the flankers.
- Compares: Trials on which the flankers call for a different response than the target against trials on which they call for the same response or for none.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
- Response demand: Depends on the variation
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>, <a href="vocabulary.html#setting-spatial-separation">spatial separation</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Flanker congruency
  - Flanker-target distance
  - Proportion congruent
  - Response deadline
  - Stimulus type (arrows, letters, color patches, digits, emotional faces or pictures)
  - Added no-go signal on a minority of trials
  - Target display shown to one side (added location conflict)
- Measures:
  - RT and accuracy
  - Congruency effect (incongruent - congruent RT)
  - Delta plots (interference across RT distribution)
  - Conflict adaptation (Gratton effect)

## Cognitive processes

Every variation of the task is designed to engage:

- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-arrow-flanker"></span>Arrow Flanker
  - A row of five arrows is shown. The participant presses the key for the direction of the central arrow while the arrows on each side point the same way, point the other way, or are replaced by neutral marks.
  - - Compares: Flankers pointing the other way against flankers pointing the same way or neutral.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
* - <span id="variation-color-flanker"></span>Color Flanker
  - A central colored patch is shown between flanking patches. The participant responds to the color of the central patch while the flanking patches show the same color or the color assigned to the other response.
  - - Compares: Flanking patches in the other response's color against flanking patches in the same color.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
* - <span id="variation-combined-flanker-go-no-go"></span>Combined Flanker + Go/No-Go
  - A row of arrows is shown as in the arrow flanker, but on a minority of trials a feature of the display says that no response is to be made. Otherwise the participant responds to the central arrow and ignores the flankers.
  - - Compares: Trials on which the response is withheld, and trials with conflicting and with agreeing flankers on which it is made, against one another.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, on each item; the player is told beforehand. Left, right, or no press.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
* - <span id="variation-emotion-in-context"></span>Emotion-in-Context
  - A face showing an emotion is shown together with a body posture or a scene that shows the same emotion or a different one. The participant names the emotion of the face by key press and ignores the posture or scene.
  - - Compares: Faces with a context showing a different emotion against faces with a context showing the same emotion.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-intensity">stimulus intensity</a>
    - Also engages: [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Face perception](../processes/face_and_object_perception.md#hed-face-perception), [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization), [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)
* - <span id="variation-emotional-flanker"></span>Emotional Flanker
  - A central expressive face or picture is shown between flanking faces or pictures. The participant classifies the emotion of the central one while the flankers show the same emotion or a different one.
  - - Compares: Flankers showing a different emotion against flankers showing the same emotion.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
* - <span id="variation-hybrid-simon-flanker"></span>Hybrid Simon-Flanker
  - A colored shape appears at one side with flanking shapes around it. The participant responds to the color of the central shape and ignores both where it is and the flankers.
  - - Compares: Trials on which the location and the flankers conflict with the response against trials on which they agree with it.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-eccentricity">eccentricity</a>
* - <span id="variation-letter-flanker"></span>Letter Flanker
  - A row of letters is shown. The participant presses one key for the central letters assigned to it and the other key for the rest, while the flanking letters are assigned to the same key, to the other key, or to neither.
  - - Compares: Flanking letters assigned to the other key against flanking letters assigned to the same key or to neither.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
* - <span id="variation-numerical-flanker"></span>Numerical Flanker
  - A central digit is shown between flanking digits. The participant decides whether the central digit is larger or smaller than 5 while the flanking digits fall on the same side of 5 or on the other.
  - - Compares: Flanking digits on the other side of 5 against flanking digits on the same side.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
```

## Studies compared with this task

- [Clayson et al. (2025)](../papers/clayson_2023_registered_replication_report.md), Flanker task: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task A: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task B: base form; 2 differences (draft model)
- [Clayson et al. (2024)](../papers/clayson_2024_registered_report_twosite.md), Flanker task C: base form; 2 differences (draft model)
- [Dzianok and Kublik (2024)](../papers/dzianok_2024_pearl_neuro_database.md), Multi-source interference task (dataset label msit): new variant; 4 differences (draft model)
- [Folivi et al. (2025)](../papers/folivi_2025_cognitive_instability_aspect.md), Visual flanker task: base form; 1 difference (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_ern_significance_errors.md), Arrowhead flanker task with 5- or 100-point cues: new variant; 9 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_ern_significance_errors.md), Arrowhead flanker task under evaluation and control conditions: base form; 7 differences (draft model)
- [Hajcak and Foti (2008)](../papers/hajcak_2008_errors_aversive_defensive.md), Arrow flanker task with startle probes: new variant; 5 differences (draft model)
- [Hajcak and Foti (2008)](../papers/hajcak_2008_errors_aversive_defensive.md), Arrow flanker task without startle probes (comparison sample, footnote 1): base form; 3 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Flanker: base form; 2 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Flanker: base form; 2 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), flankers: base form; 2 differences (draft model)

## Key references

- Eriksen, B. A., & Eriksen, C. W. (1974). Effects of noise letters upon the identification of a target letter in a nonsearch task. *Perception & Psychophysics*, 16(2), 143-149. ([DOI](https://doi.org/10.3758/bf03203267))
- Botvinick, M. M., Braver, T. S., Barch, D. M., Carter, C. S., & Cohen, J. D. (2001). Conflict monitoring and cognitive control. *Psychological Review*, 108(3), 624-652. ([DOI](https://doi.org/10.1037/0033-295x.108.3.624), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11488380/))
- Egner, T., & Hirsch, J. (2005). Cognitive control mechanisms resolve conflict through cortical amplification of task-relevant information. *Nature Neuroscience*, 8(12), 1784-1790. ([DOI](https://doi.org/10.1038/nn1594), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16286928/))

## Further references

- White, C. N., Servant, M., & Logan, G. D. (2018). Testing the validity of conflict drift-diffusion models for use in estimating cognitive processes: A parameter-recovery study. *Psychonomic Bulletin & Review*, 25(1), 323-330. ([DOI](https://doi.org/10.3758/s13423-017-1271-2))
- Ulrich, R., Schröter, H., Leuthold, H., & Birngruber, D. (2015). Automatic and controlled stimulus processing in conflict tasks: Superimposed diffusion processes and delta functions. *Cognitive Psychology*, 78, 148-174. ([DOI](https://doi.org/10.1016/j.cogpsych.2015.02.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25909766/))
- Servant, M., & Logan, G. D. (2019). Dynamics of attentional focusing in the Eriksen flanker task. *Attention, Perception, & Psychophysics*, 81, 2710-2721. ([DOI](https://doi.org/10.3758/s13414-019-01796-3), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31250363/))
- Donner, T. H., Siegel, M., Fries, P., & Engel, A. K. (2009). Buildup of choice-predictive activity in human motor cortex during perceptual decision making. *Current Biology*, 19(18), 1581-1585. ([DOI](https://doi.org/10.1016/j.cub.2009.07.066), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19747828/))

## External links

- Cognitive Atlas: [Eriksen flanker task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949a4f)

- BrainMap: [Flanker](https://www.brainmap.org/taxonomy/paradigms/Flanker.html) (provisional); CogPO: [Flanker Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Flanker_Task_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- Registered Replication Report of ERN/Pe Psychometrics: [10.82901/nemar.on004602](https://doi.org/10.82901/nemar.on004602)
- A Polish Electroencephalography, Alzheimer's Risk-genes, Lifestyle and Neuroimaging (PEARL-Neuro) Database: [10.82901/nemar.on004796](https://doi.org/10.82901/nemar.on004796)
- Registered Report of ERN During Three Versions of a Flanker Task: [10.82901/nemar.on004883](https://doi.org/10.82901/nemar.on004883)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: [10.82901/nemar.on005863](https://doi.org/10.82901/nemar.on005863)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: An EEG dataset: [10.82901/nemar.on006018](https://doi.org/10.82901/nemar.on006018)
- PURSUE LRP/ERN Flanker: [10.82901/nemar.on007139](https://doi.org/10.82901/nemar.on007139)

