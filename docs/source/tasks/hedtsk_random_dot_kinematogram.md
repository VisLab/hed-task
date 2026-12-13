(hedtsk_random_dot_kinematogram)=
# Random Dot Kinematogram Task

**Family:** [Perceptual judgment and psychophysics tasks](families/perceptual_judgment.md)

**Also known as:** Dot Motion, Random Dot Kinematogram, RDK, Dot Motion Task

The random dot kinematogram presents a field of moving dots in which a variable proportion move coherently in one direction while the remainder move randomly. Participants judge the direction of coherent motion, and the proportion of coherently moving dots parametrically controls task difficulty. This paradigm is the foundational tool for studying perceptual decision-making and has been central to establishing the neural basis of evidence accumulation, linking single-neuron recordings in area MT/V5 and LIP to drift-diffusion models of choice. It bridges sensory processing and decision-making in a way no other paradigm does as cleanly.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A field of moving dots is displayed. a proportion move coherently in one direction while the rest move randomly. Participants judge the direction of coherent motion.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-noise-or-mask">noise or mask</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-random-dots">random dots</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-number-of-alternatives">number of alternatives</a>, <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>, <a href="vocabulary.html#setting-stimulus-intensity">stimulus intensity</a>
- Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, [Fixate Task](hedtsk_fixate.md) (Gaze is held on the fixation target while the main game is played)
- Material: A field of moving dots, a variable proportion moving coherently in one direction and the rest randomly.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Coherence level (% coherent dots)
  - Speed-accuracy instructions
  - Number of alternatives
  - Reward asymmetry
  - Stimulus duration (free response vs. fixed-duration interrogation)
- Measures:
  - Accuracy and RT as functions of coherence
  - Psychometric and chronometric functions
  - Drift rate and threshold parameters from diffusion model fits

## Cognitive processes

Every variation of the task is designed to engage:

- [Perceptual decision making](../processes/perceptual_decision_making_evidence_accumulation.md#hed-perceptual-decision-making)
- [Motion perception](../processes/face_and_object_perception.md#hed-motion-perception)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-multi-alternative-motion-discrimination"></span>Multi-Alternative Motion Discrimination

    Cognitive Atlas: [motion discrimination task](https://www.cognitiveatlas.org/task/id/trm_553fc63a54ae6) (close match)
  - The coherent motion can be in one of four or more directions and the participant indicates which, often with an eye movement.
  - - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>
* - <span id="variation-pulse-paradigm"></span>Pulse Paradigm
  - The display stays at zero or low coherence and a brief 100 ms burst of coherent motion is inserted at a chosen moment.
  - - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
* - <span id="variation-random-dot-kinematogram-task-original-form"></span>Random Dot Kinematogram Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
```

## Studies compared with this task

- [Pereira et al. (2020)](../papers/pereira_2020_disentangling_origins_confidence.md), Active condition: numerosity judgment followed by a confidence rating (dataset task label main): new task, compared with the base form; 10 differences (draft model)
- [Pereira et al. (2020)](../papers/pereira_2020_disentangling_origins_confidence.md), Simultaneous choice and confidence condition (follow-up experiment 1): new task, compared with the base form; 3 differences (draft model)

## Key references

- Britten, K. H., Shadlen, M. N., Newsome, W. T., & Movshon, J. A. (1992). The analysis of visual motion: A comparison of neuronal and psychophysical performance. *Journal of Neuroscience*, 12(12), 4745-4765. ([DOI](https://doi.org/10.1523/jneurosci.12-12-04745.1992), [PubMed](https://pubmed.ncbi.nlm.nih.gov/1464765/))
- Shadlen, M. N., & Newsome, W. T. (2001). Neural basis of a perceptual decision in the parietal cortex (area LIP) of the rhesus monkey. *Journal of Neurophysiology*, 86(4), 1916-1936. ([DOI](https://doi.org/10.1152/jn.2001.86.4.1916), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11600651/))
- Gold, J. I., & Shadlen, M. N. (2007). The neural basis of decision making. *Annual Review of Neuroscience*, 30, 535-574. ([DOI](https://doi.org/10.1146/annurev.neuro.29.051605.113038), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17600525/))

## Further references

- Ratcliff, R., Smith, P. L., Brown, S. D., & McKoon, G. (2016). Diffusion decision model: Current issues and history. *Trends in Cognitive Sciences*, 20(4), 260-281. ([DOI](https://doi.org/10.1016/j.tics.2016.01.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26952739/))
- Shooshtari, S. V., Sadrabadi, J. E., Azizi, Z., & Ebrahimpour, R. (2019). Confidence representation of perceptual decision by EEG and eye data in a random dot motion task. *Neuroscience*, 406, 510-527. ([DOI](https://doi.org/10.1016/j.neuroscience.2019.03.031), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30904664/))
- Steinemann, N. A., O'Connell, R. G., & Kelly, S. P. (2018). Decisions are expedited through multiple neural adjustments spanning the sensorimotor hierarchy. *Nature Communications*, 9, 3627. ([DOI](https://doi.org/10.1038/s41467-018-06117-0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30194305/))
- Turner, B. M., van Maanen, L., Forstmann, B. U., & Brown, S. D. (2018). Approaches to analysis in model-based cognitive neuroscience. *Journal of Mathematical Psychology*, 76, 65-79. ([DOI](https://doi.org/10.1016/j.neubiorev.2018.04.011), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29660415/))

## External links

- Cognitive Atlas: [dot motion task](https://www.cognitiveatlas.org/task/id/trm_4f244ad7dcde7)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Disentangling the origins of confidence in speeded perceptual judgments through multimodal imaging: [10.82901/nemar.on002158](https://doi.org/10.82901/nemar.on002158)

Datasets that may run the task, not yet checked:

- Meta-rdk: Raw EEG data: [10.82901/nemar.on004367](https://doi.org/10.82901/nemar.on004367)
- Meta-rdk: Preprocessed EEG data: [10.82901/nemar.on004368](https://doi.org/10.82901/nemar.on004368)
- Hierarchical Priors in Perceptual Uncertainty and Psychosis Proneness - A Random-Dot Kinematogram task with low- and high-level priors: [10.82901/nemar.on008083](https://doi.org/10.82901/nemar.on008083)

