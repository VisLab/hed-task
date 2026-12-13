(hedtsk_heartbeat_detection)=
# Heartbeat Detection Task

**Family:** [Metacognition, agency and interoception tasks](families/metacognition_and_interoception.md)

**Also known as:** Heartbeat Counting Task, Heartbeat Perception Task, Heartbeat Tracking Task, Schandry Task, Cardiac Interoceptive Accuracy Task, Whitehead Heartbeat Discrimination Task

The Heartbeat Detection Task is the standard paradigm for measuring interoceptive accuracy - the ability to perceive internal physiological signals. In the Schandry (1981) heartbeat counting variant, participants silently count their heartbeats during timed intervals (e.g., 25, 35, 45 seconds) without taking their pulse; an interoceptive accuracy score is computed from the discrepancy between counted and actual heartbeats (recorded via ECG or pulse oximetry). In the Whitehead heartbeat discrimination variant, participants judge whether an external stimulus (tone or light) is presented synchronously or asynchronously with their heartbeat; d-prime indexes perceptual sensitivity. Interoceptive accuracy is central to theories of emotion (the somatic marker hypothesis; Damasio, 1994), anxiety (interoceptive hypersensitivity models), and embodied cognition (predictive interoception). Individual differences in heartbeat detection correlate with emotional intensity, anxiety sensitivity, and decision-making quality. The paradigm has generated substantial methodological debate: the counting variant may partially reflect beliefs about heart rate rather than true perception, motivating the discrimination variant and newer alternatives.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants perceive their own heartbeats - either counting them during timed intervals (counting variant) or judging synchrony between external stimuli and cardiac events (discrimination variant) - while actual heartbeats are recorded physiologically.
- Game type: <a href="vocabulary.html#game-report-on-self">Report on yourself</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-block-duration">block duration</a>
- Material: The participant's own heartbeat and, in the discrimination form, a tone or light presented in or out of time with it.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Task variant (counting vs. discrimination)
  - Interval duration
  - Stimulus timing relative to R-wave (synchronous vs. delayed)
  - Attention condition (interoceptive focus vs. exteroceptive distraction)
  - Pharmacological manipulation (beta-blockers, isoproterenol)
  - Interoceptive signal (breathing resistance vs. heartbeat)
- Measures:
  - Interoceptive accuracy score (1 - |counted - actual| / actual)
  - Heartbeat discrimination d-prime
  - Confidence ratings (interoceptive sensibility)
  - Heart rate variability as a covariate
  - Heartbeat-evoked potential (HEP) amplitude as a neural index

## Cognitive processes

Every variation of the task is designed to engage:

- [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness)
- [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring)
- [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-confidence-accuracy-paradigm"></span>Confidence-Accuracy Paradigm
  - After each trial the participant also rates confidence in the answer.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-heartbeat-detection-task-original-form"></span>Heartbeat Detection Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-heartbeat-discrimination-whitehead"></span>Heartbeat Discrimination (Whitehead)
  - A train of tones locked to each heartbeat, either immediate or delayed, is played and the participant judges whether it was in time with their heart, instead of counting heartbeats.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-interoceptive-attention-manipulation"></span>Interoceptive Attention Manipulation
  - In alternating blocks the participant attends to the heartbeat or to an external tone or display while heart and brain responses are recorded, the listed attention-condition manipulation delivered with added stimuli and blocked trials.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-respiratory-interoception-variant"></span>Respiratory Interoception Variant
  - The participant breathes through a mouthpiece and reports on each breath whether an added resistance made it harder, the smallest detectable load being the measure.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
```

## Studies compared with this task

- [Pereira et al. (2020)](../papers/pereira_2020_disentangling_origins_confidence.md), Observation condition: confidence rating for an observed decision (dataset task label main): new task, compared with the base form; 2 differences (draft model)

## Key references

- Schandry, R. (1981). Heart beat perception and emotional experience. *Psychophysiology*, 18(4), 483-488. ([DOI](https://doi.org/10.1111/j.1469-8986.1981.tb02486.x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7267933/))
- Whitehead, W. E., Drescher, V. M., Heiman, P., & Blackwell, B. (1977). Relation of heart rate control to heartbeat perception. *Biofeedback and Self-Regulation*, 2(4), 371-392. ([DOI](https://doi.org/10.1007/bf00998623), [PubMed](https://pubmed.ncbi.nlm.nih.gov/612350/))
- Garfinkel, S. N., Seth, A. K., Barrett, A. B., Suzuki, K., & Critchley, H. D. (2015). Knowing your own heart: Distinguishing interoceptive accuracy from interoceptive sensibility. *Biological Psychology*, 104, 65-74. ([DOI](https://doi.org/10.1016/j.biopsycho.2014.11.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25451381/))

## Further references

- Murphy, J., Brewer, R., Catmur, C., & Bird, G. (2017). Interoception and psychopathology: A developmental neuroscience perspective. *Developmental Cognitive Neuroscience*, 23, 45-56. ([DOI](https://doi.org/10.1016/j.dcn.2016.12.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28081519/))
- Zamariola, G., Maurage, P., Luminet, O., & Corneille, O. (2018). Interoceptive accuracy scores from the heartbeat counting task are problematic: Evidence from simple bivariate correlations. *Biological Psychology*, 137, 12-17. ([DOI](https://doi.org/10.1016/j.biopsycho.2018.06.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29944964/))
- Desmedt, O., Luminet, O., & Corneille, O. (2018). The heartbeat counting task largely measures non-interoceptive processes: Better alternatives exist. *Biological Psychology*, 137, 80-84. ([DOI](https://doi.org/10.1016/j.biopsycho.2018.09.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30218689/))

## External links

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Disentangling the origins of confidence in speeded perceptual judgments through multimodal imaging: [10.82901/nemar.on002158](https://doi.org/10.82901/nemar.on002158)

