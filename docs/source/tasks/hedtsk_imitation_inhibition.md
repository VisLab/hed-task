(hedtsk_imitation_inhibition)=
# Imitation-Inhibition Task

**Family:** [Conflict and interference tasks](families/conflict_and_interference.md)

**Also known as:** Automatic Imitation Task, Automatic Imitation, Brass Imitation Task, Stimulus-Response Compatibility Imitation Task, Action Observation Compatibility Task

The participant makes a simple instructed action while perceiving another person's action that is irrelevant to the task and that either matches the instructed action, differs from it, or is absent. Responses are faster and more accurate when the observed action matches, because perceiving an action activates the same movement; the cost of a mismatch shows how much that tendency has to be suppressed. The task is used to probe automatic imitation and the distinction between self and other.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: The participant makes an instructed action in response to a cue. At the same time the participant perceives another agent's action, which is irrelevant to the task and matches the instructed action, differs from it, or is absent.
- Compares: Trials on which the observed action differs from the instructed action against trials on which it matches it or is absent.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Cue: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: Depends on the variation
- Temporal structure: Depends on the variation
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Congruency (observed action matches vs. mismatches instructed action)
  - Agent type (human hand, robotic hand, non-biological stimulus)
  - Social context (in-group vs. out-group model)
  - Action type (finger lift, hand open/close, whole-arm movement)
  - Spatial compatibility control (orthogonal spatial arrangement to dissociate imitative from spatial compatibility)
  - Goal of the observed action (movement vs. goal dissociated)
  - Task instruction (imitate vs. move regardless, cued per trial)
- Measures:
  - Congruency effect (RT and error rate difference: incongruent minus congruent)
  - Interference effect (incongruent minus neutral)
  - Facilitation effect (neutral minus congruent)
  - Congruency effect magnitude as individual-difference measure
  - EEG mu-suppression as neural index of motor simulation

## Cognitive processes

Every variation of the task is designed to engage:

- [Imitation](../processes/social_cognition_and_strategic_social_choice.md#hed-imitation)
- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
- [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-controlled-imitation-reverse"></span>Controlled Imitation (Reverse)
  - On each trial the participant is told either to imitate the movement they see or to make the instructed movement regardless, while a video shows a hand lifting the same finger or a different finger.
  - - Compares: Trials on which the observed movement conflicts with the response against trials on which it agrees, under each of the two instructions.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-rule-cue">rule cue</a>
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-switches-on-cue">switches on cue</a>
    - Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting)
* - <span id="variation-finger-lift-imitation-inhibition"></span>Finger-Lift Imitation-Inhibition
  - A digit tells the participant which finger to lift while a video shows another person's hand lifting the same finger, lifting a different finger, or staying still. The participant ignores the video.
  - - Compares: A hand lifting a different finger than the instructed one against a hand lifting the same finger or staying still.
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-kinematic-paradigm-kilner"></span>Kinematic Paradigm (Kilner)
  - The participant repeatedly moves an arm back and forth while watching a person or a robot move an arm in the same direction or at right angles. The steadiness of the participant's own movement is measured.
  - - Compares: Variability of the participant's movement while watching movement in the same direction against watching movement at right angles.
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-continuous">continuous</a>
    - No answer is asked.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-motion-capture">motion capture</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>
    - Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-produce-movement">produce movement</a> (Continuous self-paced arm movements replace the cued finger lifts)
* - <span id="variation-vocal-stimulus-response-compatibility"></span>Vocal Stimulus-Response Compatibility
  - The participant hears a syllable while preparing to say a syllable aloud that is either the same or different. The heard syllable takes the place of the observed action.
  - - Compares: A heard syllable that differs from the instructed one against a heard syllable that matches it.
    - Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
    - Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-syllables">syllables</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
```

## Key references

- Brass, M., Bekkering, H., Wohlschlager, A., & Prinz, W. (2000). Compatibility between observed and executed finger movements: Comparing symbolic, spatial, and imitative cues. Brain and Cognition, 44(2), 124-143. ([DOI](https://doi.org/10.1006/brcg.2000.1225), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11041986/))
- Heyes, C. (2011). Automatic imitation. Psychological Bulletin, 137(3), 463-483. ([DOI](https://doi.org/10.1037/a0022288), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21280938/))

## Further references

- Cracco, E., Bardi, L., Desmet, C., Genschow, O., Rigoni, D., De Coster, L., Radkova, I., Deschrijver, E., & Brass, M. (2018). Automatic imitation: A meta-analysis. Psychological Bulletin, 144(5), 453-500. ([DOI](https://doi.org/10.1037/bul0000143), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29517262/))
- Genschow, O., van Den Bossche, S., Cracco, E., & Brass, M. (2017). Mimicry and automatic imitation are not correlated. PLoS ONE, 12(9), e0183784. ([DOI](https://doi.org/10.1371/journal.pone.0183784), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28877197/))
- Deschrijver, E., Wiersema, J. R., & Brass, M. (2017). Action-based touch observation in adults with high functioning autism. Social Cognitive and Affective Neuroscience, 12(2), 273-282. ([DOI](https://doi.org/10.1093/scan/nsw126))
- Kilner, J. M., Paulignan, Y., & Blakemore, S. J. (2003). An interference effect of observed biological movement on action. Current Biology, 13(6), 522-525. ([DOI](https://doi.org/10.1016/s0960-9822(03)00165-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12646137/))

## External links

- Cognitive Atlas: [action observation task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949846) (related match)

