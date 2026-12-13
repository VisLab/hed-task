(hedtsk_intentional_binding)=
# Intentional Binding Task

**Family:** [Metacognition, agency and interoception tasks](families/metacognition_and_interoception.md)

**Also known as:** Temporal Binding Task, Action-Effect Binding Task, Libet Clock Binding Task, Interval Estimation Agency Task

The Intentional Binding Task (Haggard, Clark, & Kalogeras, 2002) measures the implicit sense of agency through perceived temporal shifts between voluntary actions and their sensory consequences. Participants watch a rotating clock hand (Libet clock) and make voluntary key presses that produce a tone after a fixed delay (typically 250 ms). In separate blocks, they report either the perceived time of their action (action binding: judged time shifts toward the tone) or the perceived time of the tone (effect binding: judged time shifts toward the action). The net temporal compression between action and effect - intentional binding - is taken as an implicit, pre-reflective marker of the sense of agency. Involuntary actions (e.g., TMS-induced movements) or externally triggered tones produce temporal repulsion rather than binding, establishing the specificity of the effect to voluntary agency. The paradigm has become the standard implicit measure of sense of agency, complementing explicit agency judgments. It is sensitive to disorders of agency including schizophrenia (reduced binding, especially in patients with passivity experiences), functional neurological disorder, and anarchic hand syndrome. Computational accounts link binding to motor prediction: the forward model predicts sensory consequences of voluntary actions, and the match between prediction and outcome generates the binding effect.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants make voluntary actions (key presses) that produce delayed sensory effects (tones) while monitoring a Libet clock. They report the perceived time of either the action or the effect in separate blocks.
- Game type: <a href="vocabulary.html#game-report-on-self">Report on yourself</a>
- Incentive: Depends on the variation
- Sign: Depends on the variation
- Earned by: Depends on the variation
- What: Depends on the variation
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-reward-probability">reward probability</a>
- Material: A rotating clock hand (Libet clock) and a tone that follows the key press after a fixed delay.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Action type (voluntary vs. involuntary/TMS-induced vs. passive observation)
  - Action-effect interval (150, 250, 450, 650 ms)
  - Effect probability (certain vs. uncertain)
  - Causal belief (participant told action causes vs. does not cause effect)
  - Outcome valence (positive vs. negative vs. neutral tone)
  - Social agency (self-caused vs. other-caused)
- Measures:
  - Action binding (shift of perceived action time toward the effect)
  - Effect binding (shift of perceived effect time toward the action)
  - Overall intentional binding (action binding + effect binding)
  - Interval estimation (judged action-effect interval vs. actual)
  - Binding magnitude as individual-difference variable

## Cognitive processes

Every variation of the task is designed to engage:

- [Sense of agency](../processes/awareness_agency_and_metacognition.md#hed-sense-of-agency)
- [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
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
* - <span id="variation-intentional-binding-task-original-form"></span>Intentional Binding Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-interval-estimation-method"></span>Interval Estimation Method
  - No clock is shown; after each key press and tone the participant estimates or reproduces the interval between them, instead of reporting a time point.
  - - Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-involuntary-action-control-tms"></span>Involuntary Action Control (TMS)
  - The finger movement is produced by a magnetic pulse to motor cortex rather than by the participant's decision, the action-type manipulation at its involuntary level, delivered with a brain stimulator.
  - - Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-outcome-valence-manipulation"></span>Outcome Valence Manipulation
  - The press produces a pleasant, unpleasant or neutral sound, or wins or loses money, and binding is compared across outcomes.
  - - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Earned by: <a href="vocabulary.html#motivator-earned-by-nothing">nothing</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-social-intentional-binding"></span>Social Intentional Binding
  - Another person presses the key and the participant judges the timing of that person's action and its tone, or two people act together, so the reported event is someone else's action rather than one's own.
  - - Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Also engages: [Self-other distinction](../processes/social_cognition_and_strategic_social_choice.md#hed-self-other-distinction)
```

## Key references

- Haggard, P., Clark, S., & Kalogeras, J. (2002). Voluntary action and conscious awareness. Nature Neuroscience, 5(4), 382-385. ([DOI](https://doi.org/10.1038/nn827), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11896397/))
- Moore, J. W., & Obhi, S. S. (2012). Intentional binding and the sense of agency: A review. Consciousness and Cognition, 21(1), 546-561. ([DOI](https://doi.org/10.1016/j.concog.2011.12.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22240158/))
- Wolpe, N., Haggard, P., Siebner, H. R., & Rowe, J. B. (2013). Cue integration and the perception of action in intentional binding. Experimental Brain Research, 229(3), 467-474. ([DOI](https://doi.org/10.1007/s00221-013-3419-2), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23371752/))

## Further references

- Voss, M., Moore, J., Hauser, M., Gallinat, J., Heinz, A., & Haggard, P. (2010). Altered awareness of action in schizophrenia: A specific deficit in predicting action consequences. Brain, 133(10), 3104-3112. ([DOI](https://doi.org/10.1093/brain/awq152), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20685805/))
- Borhani, K., Beck, B., & Haggard, P. (2017). Choosing, doing, and controlling: Implicit sense of agency over somatosensory events. Psychological Science, 28(7), 882-893. ([DOI](https://doi.org/10.1177/0956797617697693), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28488908/))
- Suzuki, K., Lush, P., Seth, A. K., & Roseboom, W. (2019). Intentional binding without intentional action. Psychological Science, 30(6), 842-853. ([DOI](https://doi.org/10.1177/0956797619842191), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31023161/))

## External links

- Cognitive Atlas: [Interval Estimation Task](https://www.cognitiveatlas.org/task/id/tsk_YShVp2KOuWrSS) (related match)

