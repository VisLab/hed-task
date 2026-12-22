(hedtsk_anti_saccade)=
# Anti-Saccade Task

**Family:** [Response inhibition and stopping tasks](families/response_inhibition.md)

**Also known as:** AST, Antisaccade, Anti-Saccade

The participant fixates a central point while a stimulus appears suddenly in the periphery, and must look away from it, to the mirror-opposite place, instead of at it. Looking at the stimulus is the reflexive response and has to be suppressed; the share of errors toward the stimulus and the time taken to look away measure voluntary control over eye movements. Forms add a control in which the participant looks toward the stimulus.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: The participant holds gaze on a central fixation point. A stimulus appears in the periphery and the participant moves their eyes by a rule that is set in advance or cued: usually to the mirror-opposite place (antisaccade), or toward the stimulus (prosaccade).
- Compares: Eye movements made away from the stimulus (antisaccades) against eye movements made toward it (prosaccades).
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Cue: Depends on the variation
- Reference: Depends on the variation
- Response demand: Depends on the variation
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: Depends on the variation
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-eccentricity">eccentricity</a>
- Combined with: <a href="vocabulary.html#how-chained">chained</a>, <a href="vocabulary.html#game-hold-state">hold state</a> (Gaze is held on the fixation target until the peripheral target appears)

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Prosaccade vs. antisaccade blocks or interleaved trials
  - Cue eccentricity
  - Gap vs. overlap conditions
  - Response release (delayed go signal vs. immediate)
  - Cue type (emotional face or picture vs. dot)
  - Memory delay before the saccade (memory-guided vs. visually guided)
  - Second cue or target jump during saccade planning (double step)
- Measures:
  - Saccade direction errors (% erroneous prosaccades on antisaccade trials)
  - Saccade latency
  - Corrective saccade latency

## Cognitive processes

Every variation of the task is designed to engage:

- [Antisaccade](../processes/motor_preparation_timing_and_execution.md#hed-antisaccade)
- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
- [Saccade](../processes/motor_preparation_timing_and_execution.md#hed-saccade)
- [Executive attention](../processes/inhibitory_control_and_conflict_monitoring.md#hed-executive-attention)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-blocked-pro-anti-saccade"></span>Blocked Pro/Anti-Saccade
  - Look-toward trials and look-away trials are run in separate blocks, so the rule is fixed within each block.
  - - Compares: Blocks in which the participant looks away against blocks in which the participant looks toward.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-changes-by-block">changes by block</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-dot-anti-saccade"></span>Dot Anti-Saccade
  - A central point is fixated and a dot appears suddenly at the left or the right. The participant looks to the mirror-opposite side.
  - - Compares: Saccades away from the dot against reflexive saccades toward it, which are the errors.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-double-step-anti-saccade"></span>Double-Step Anti-Saccade
  - A second stimulus appears, or the target jumps, while the first look is being planned or has begun, and the participant must redirect the look.
  - - Compares: Looks after a jump or a second stimulus against looks without one.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Motor planning](../processes/motor_preparation_timing_and_execution.md#hed-motor-planning)
* - <span id="variation-emotional-anti-saccade"></span>Emotional Anti-Saccade
  - The stimulus that appears in the periphery is an emotional face or picture instead of a dot, and the participant looks to the mirror-opposite side.
  - - Compares: Looks away from emotional stimuli against looks away from neutral ones.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
* - <span id="variation-interleaved-pro-anti-saccade"></span>Interleaved Pro/Anti-Saccade
  - Look-toward and look-away trials are mixed in one block, and on each trial a cue, often the color of the fixation point, says which to do.
  - - Compares: Look-away trials against look-toward trials, mixed in one block.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-rule-cue">rule cue</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-switches-on-cue">switches on cue</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting)
* - <span id="variation-memory-guided-anti-saccade"></span>Memory-Guided Anti-Saccade

    Cognitive Atlas: [memory guided saccade task](https://www.cognitiveatlas.org/task/id/trm_4f2457d94fd93)
  - The stimulus disappears, and after a delay and a signal the participant looks to the remembered mirror-opposite location.
  - - Compares: Looks away made from memory against looks away made while the stimulus is visible.
    - Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-respond-opposite">respond opposite</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
* - <span id="variation-prosaccade-control-condition"></span>Prosaccade (Control Condition)

    Cognitive Atlas: [visually guided saccade task](https://www.cognitiveatlas.org/task/id/trm_4f24108555294) (close match)
  - The same display as the anti-saccade task, but the participant looks toward the dot.
  - - Compares: Saccades toward the dot, as the baseline for saccades away from it in the other forms.
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
```

## Key references

- Hallett, P. E. (1978). Primary and secondary saccades to goals defined by instructions. *Vision Research*, 18(11), 1279-1296. ([DOI](https://doi.org/10.1016/0042-6989(78)90218-3), [PubMed](https://pubmed.ncbi.nlm.nih.gov/726270/))
- Munoz, D. P., & Everling, S. (2004). Look away: The anti-saccade task and the voluntary control of eye movement. *Nature Reviews Neuroscience*, 5(3), 218-228. ([DOI](https://doi.org/10.1038/nrn1345), [PubMed](https://pubmed.ncbi.nlm.nih.gov/14976521/))
- Everling, S., & Fischer, B. (1998). The antisaccade: A review of basic research and clinical findings. *Neuropsychologia*, 36(9), 885-899. ([DOI](https://doi.org/10.1016/s0028-3932(98)00020-7), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9740362/))

## Further references

- Hutton, S. B., & Ettinger, U. (2006). The antisaccade task as a research tool in psychopathology: A critical review. *Psychophysiology*, 43(3), 302-313. [Updated: Amador, S. C., Hood, A. J., Schiess, M. C., Izor, R., & Sereno, A. B. (2006). Dissociating cognitive deficits involved in voluntary eye movement dysfunctions in Parkinson's disease patients. *Neuropsychologia*, 44(8), 1475-1482.] ([DOI](https://doi.org/10.1111/j.1469-8986.2006.00403.x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16805870/))
- Antoniades, C. A., Ettinger, U., Gaymard, B., et al. (2013). An internationally standardised antisaccade protocol. *Vision Research*, 84, 1-5. ([DOI](https://doi.org/10.1016/j.visres.2013.02.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23474300/))
- Crawford, T. J., Higham, S., Renvoize, T., Patel, J., Dale, M., Surber, A., & Smeeton, R. (2005). Inhibitory control of saccadic eye movements and cognitive impairment in Alzheimer's disease. *Biological Psychiatry*, 57(9), 1052-1060. [Updated context: Kaufman, L. D., Pratt, J., Levine, B., & Black, S. E. (2012). Executive deficits detected in mild Alzheimer's disease patients using the antisaccade task. *Brain and Behavior*, 2(1), 15-21.] ([DOI](https://doi.org/10.1016/j.biopsych.2005.01.017), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15860346/))
- Munoz, D. P., Armstrong, I. T., Hampton, K. A., & Moore, K. D. (2003). Altered control of visual fixation and saccadic eye movements in attention-deficit hyperactivity disorder. *Journal of Neurophysiology*, 90(1), 503-514. [Updated: Wiecki, T. V., Antoniades, C. A., Golla, A., et al. (2016). A computational cognitive biomarker for early-stage Huntington's disease. *PLoS ONE*, 11(2), e0148409.] ([DOI](https://doi.org/10.1152/jn.00192.2003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12672781/))

## External links

- Cognitive Atlas: [antisaccade/prosaccade task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949869)

- BrainMap: [Anti-Saccades](https://www.brainmap.org/taxonomy/paradigms/Anti-Saccades.html) (provisional); CogPO: [Anti-Saccades Paradigm](http://www.wiki.cogpo.org/index.php?title=Anti-Saccades_Paradigm)

- BrainMap: [Saccades](https://www.brainmap.org/taxonomy/paradigms/Saccades.html) (close match, variation [Prosaccade (Control Condition)](#variation-prosaccade-control-condition), provisional); CogPO: [Saccades Paradigm](http://www.wiki.cogpo.org/index.php?title=Saccades_Paradigm)

