(hedtsk_stroop)=
# Stroop Task

**Family:** [Conflict and interference tasks](families/conflict_and_interference.md) (also [Language comprehension and production tasks](families/language.md))

**Also known as:** Stroop, Stroop Paradigm, Picture-Word Interference Task, PWI, Picture-Word Interference (PWI)

The participant responds to one feature of an item, such as its ink color, and ignores another part of it that is processed automatically, such as the meaning of the word. When the ignored part conflicts with the response, or carries emotional content, responses slow down; the slowing measures how well attention stays on the relevant feature. The slowing on conflicting trials is one of the most robust findings in cognitive psychology.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Each item has a feature the participant responds to and another part, or something shown just before it, that the participant must ignore. The participant responds to the relevant feature by a fixed rule.
- Compares: Trials on which the ignored part is of the kind under study (it conflicts with the response, or it carries emotional content) against trials on which it is neutral.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: Depends on the variation
- Cue: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Temporal structure: <a href="vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Kind of ignored content (conflicting, agreeing or neutral; emotional or neutral)
  - Proportion of conflicting trials
  - Blocked or mixed presentation
  - Trial sequence (the ignored part becomes the next trial's answer)
  - Response modality (vocal, manual)
  - Task rule (name, count, localize, compare)
  - Distractor relation to the picture name (related in meaning, similar in sound, unrelated)
  - Distractor modality (written vs. spoken)
- Measures:
  - Interference: slowing on trials whose ignored part is of the kind under study, against neutral trials
  - Facilitation (neutral - congruent)
  - Error rate
  - Conflict adaptation (Gratton effect)
  - Naming latency
  - Naming errors

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-color-shape-stroop"></span>Color-Shape Stroop
  - Objects with a strongly associated color, such as a banana, are shown in another color; the participant names the displayed color while the object's usual color interferes.
  - - Compares: Objects in an unusual color against objects in their usual color.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
* - <span id="variation-color-word-stroop"></span>Color-Word Stroop

    Cognitive Atlas: [color-word stroop task](https://www.cognitiveatlas.org/task/id/trm_4b1968619b00b)
  - Color words (RED, BLUE) are printed in a matching or a different ink color; the participant names the ink color aloud and ignores the word. Also known as the Color-Word Interference Test (CWIT).
  - - Compares: Incongruent words against congruent and neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading)
* - <span id="variation-counting-stroop"></span>Counting Stroop

    Cognitive Atlas: [counting Stroop task](https://www.cognitiveatlas.org/task/id/trm_4da631be60291)
  - A number word is printed one to four times; the participant reports by key press how many words there are and ignores the number the word names.
  - - Compares: Number words that name another count against neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 4 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading)
* - <span id="variation-disorder-specific-emotional-stroop"></span>Disorder-Specific Emotional Stroop
  - A word printed in color; the participant names the ink color and ignores the word, whose content is matched to the clinical concern of the group studied.
  - - Compares: Words related to the group's concern against neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-distractor">distractor</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Designed for: <a href="vocabulary.html#facet-designed-for-patients">patients</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
* - <span id="variation-emotional-stroop"></span>Emotional Stroop
  - A word printed in color; the participant names the ink color and ignores the word's meaning, which is threat-related, emotional or neutral. Also known as the Affective Stroop.
  - - Compares: Emotional or threat-related words against neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-distractor">distractor</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
* - <span id="variation-face-word-stroop"></span>Face-Word Stroop
  - An emotion word is written across a face showing an expression; the participant names the expression by key press and ignores the word, or the reverse.
  - - Compares: Face-word pairs naming different emotions against pairs naming the same emotion.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Face perception](../processes/face_and_object_perception.md#hed-face-perception)
* - <span id="variation-manual-button-press-stroop"></span>Manual (Button-Press) Stroop
  - Color words are printed in a matching or a different ink color; the participant reports the ink color by pressing one key per color.
  - - Compares: Incongruent words against congruent and neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading)
* - <span id="variation-numerical-stroop"></span>Numerical Stroop
  - Two digits of different physical sizes are shown; the participant picks by key press the numerically larger and ignores size, or the physically larger and ignores value.
  - - Compares: Pairs in which size and value disagree against pairs in which they agree.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
* - <span id="variation-pictorial-emotional-stroop"></span>Pictorial Emotional Stroop
  - An emotional or neutral picture carries a colored border or tint; the participant names the color and ignores the picture.
  - - Compares: Emotional pictures against neutral pictures.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-distractor">distractor</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
* - <span id="variation-picture-word-interference"></span>Picture-Word Interference

    Cognitive Atlas: [picture-word Stroop test](https://www.cognitiveatlas.org/task/id/trm_4dadbfd771a54) (close match)
  - A picture of an object is shown with a written or spoken word, and the participant names the picture aloud and ignores the word.
  - - Compares: Pictures with a distractor word related in meaning or similar in sound against pictures with an unrelated word.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-identify">identify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: a free response, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Also engages: [Naming](../processes/language_comprehension_and_production.md#hed-naming), [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access), [Language production](../processes/language_comprehension_and_production.md#hed-language-production), [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition), [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing), [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production)
* - <span id="variation-priming-stroop"></span>Priming Stroop
  - Each color word is preceded by a prime that is neutral, matches it or conflicts with it; the participant names the ink color.
  - - Compares: Incongruent against congruent words, after each kind of prime.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-feature-cue">feature cue</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading)
* - <span id="variation-spatial-stroop"></span>Spatial Stroop
  - A direction word or arrow appears at a position on the screen; the participant reports the position by key press and ignores the meaning, or the reverse.
  - - Compares: Items whose meaning and position disagree against items in which they agree.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-localize">localize</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Settings: <a href="vocabulary.html#setting-proportion-congruent">proportion congruent</a>
    - Also engages: [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring), [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict), [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition), [Reading](../processes/language_comprehension_and_production.md#hed-reading), [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention)
* - <span id="variation-subliminal-emotional-stroop"></span>Subliminal Emotional Stroop
  - An emotional or neutral word is flashed below awareness and then covered by a colored mask; the participant names the color of the mask.
  - - Compares: Masked emotional words against masked neutral words.
    - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-preceding-distractor">preceding distractor</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-microphone">microphone</a>
    - Also engages: [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture), [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
```

## Studies compared with this task

- [Anderson et al. (2025)](../papers/anderson_2025_high_density_multidistance.md), Word-color Stroop (WCS) task: new variant; 2 differences (draft model)
- [Clayson et al. (2025)](../papers/clayson_2023_registered_replication_report.md), Stroop task: base form; 2 differences (draft model)
- [Hajcak et al. (2003)](../papers/hajcak_2003_anxiety_error_related.md), Modified Stroop task (Gehring et al., 2000 version): base form; 2 differences (draft model)
- [Inzlicht et al. (2009)](../papers/inzlicht_2009_neural_markers_religious.md), Stroop task, Study 1: base form; 2 differences (draft model)
- [Inzlicht et al. (2009)](../papers/inzlicht_2009_neural_markers_religious.md), Stroop task, Study 2: base form; 2 differences (draft model)
- [Vidal et al. (2000)](../papers/vidal_2000_error_negativity_specific.md), Colour-word go/no-go choice reaction time task (Experiment I): new variant; 3 differences (draft model)
- [Vidal et al. (2000)](../papers/vidal_2000_error_negativity_specific.md), Three-choice word-meaning reaction time task (Experiment II, choice RT task): new task, compared with the base form; 3 differences (draft model)

## Key references

- Stroop, J. R. (1935). Studies of interference in serial verbal reactions. *Journal of Experimental Psychology*, 18(6), 643-662. ([DOI](https://doi.org/10.1037/h0054651))
- MacLeod, C. M. (1991). Half a century of research on the Stroop effect: An integrative review. *Psychological Bulletin*, 109(2), 163-203. ([DOI](https://doi.org/10.1037/0033-2909.109.2.163), [PubMed](https://pubmed.ncbi.nlm.nih.gov/2034749/))
- Wager, T. D., Sylvester, C. Y. C., Lacey, S. C., Nee, D. E., Franklin, M., & Jonides, J. (2005). Common and unique components of response inhibition revealed by fMRI. *NeuroImage*, 27(3), 323-337. ([DOI](https://doi.org/10.1016/j.neuroimage.2005.01.054), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16019232/))
- Williams, J. M. G., Mathews, A., & MacLeod, C. (1996). The emotional Stroop task and psychopathology. *Psychological Bulletin*, 120(1), 3-24. ([DOI](https://doi.org/10.1037/0033-2909.120.1.3), [PubMed](https://pubmed.ncbi.nlm.nih.gov/8711015/))
- Compton, R. J., Banich, M. T., Mohanty, A., et al. (2003). Paying attention to emotion: An fMRI investigation of cognitive and emotional Stroop tasks. *Cognitive, Affective, & Behavioral Neuroscience*, 3(2), 81-96. ([DOI](https://doi.org/10.3758/cabn.3.2.81), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12943324/))
- Etkin, A., Egner, T., Peraza, D. M., Kandel, E. R., & Hirsch, J. (2006). Resolving emotional conflict: A role for the rostral anterior cingulate cortex in modulating activity in the amygdala. *Neuron*, 51(6), 871-882. ([DOI](https://doi.org/10.1016/j.neuron.2006.07.029), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16982430/))
- Schriefers, H., Meyer, A. S., & Levelt, W. J. M. (1990). Exploring the time course of lexical access in language production: Picture-word interference studies. *Journal of Memory and Language*, 29(1), 86-102. ([DOI](https://doi.org/10.1016/0749-596x(90)90011-n))

## Further references

- Egetemeyer, J., Rehme, A. K., Liebhaber, N., Eickhoff, S. B., & Grefkes, C. (2024). Not all Stroop-type tasks are alike: Assessing the impact of stimulus material, task design, and cognitive demand via meta-analyses across neuroimaging studies. *Neuropsychology Review*, 34, 687-714. ([DOI](https://doi.org/10.1007/s11065-024-09647-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/39264479/))
- Servant, M., Montagnini, A., & Burle, B. (2014). Conflict tasks and the diffusion framework: Insight in model constraints based on psychological laws. *Cognitive Psychology*, 72, 162-195. ([DOI](https://doi.org/10.1016/j.cogpsych.2014.03.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24762975/))
- Algom, D., & Chajut, E. (2019). Reclaiming the Stroop effect back from control to input-driven attention and perception. *Frontiers in Psychology*, 10, 1683. ([DOI](https://doi.org/10.3389/fpsyg.2019.01683), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31428008/))
- Neumann, J., Lohmann, G., Derrfuss, J., & von Cramon, D. Y. (2005). Meta-analysis of functional imaging data using replicator dynamics. *Human Brain Mapping*, 25(1), 165-173. [Stroop neuroimaging meta-analysis] ([DOI](https://doi.org/10.1002/hbm.20133), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15846812/))
- Phaf, R. H., & Kan, K. J. (2007). The automaticity of emotional Stroop: A meta-analysis. *Journal of Behavior Therapy and Experimental Psychiatry*, 38(2), 184-199. ([DOI](https://doi.org/10.1016/j.jbtep.2006.10.008), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17112461/))
- Cisler, J. M., & Koster, E. H. (2010). Mechanisms of attentional biases toward threat in anxiety disorders. *Clinical Psychology Review*, 30(2), 203-216. ([DOI](https://doi.org/10.1016/j.cpr.2009.11.003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20005616/))
- Algom, D., Chajut, E., & Lev, S. (2004). A rational look at the emotional Stroop phenomenon: A generic slowdown, not a Stroop effect. *Journal of Experimental Psychology: General*, 133(3), 323-338. [Updated: Dalgleish, T. (2005). Putting some feeling into it - the conceptual and empirical relationships between the classic and emotional Stroop tasks: Comment on Algom et al. *Journal of Experimental Psychology: General*, 134(4), 585-591.] ([DOI](https://doi.org/10.1037/0096-3445.133.3.323), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15355142/))

## External links

- Cognitive Atlas: [Stroop task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949e27)

- BrainMap: [Stroop-Color](https://www.brainmap.org/taxonomy/paradigms/Stroop-Color.html) (provisional); CogPO: [Stroop Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Stroop_Task_Paradigm)

- BrainMap: [Stroop-Counting](https://www.brainmap.org/taxonomy/paradigms/Stroop-Counting.html) (variation [Counting Stroop](#variation-counting-stroop), provisional); CogPO: [Stroop Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Stroop_Task_Paradigm)

- BrainMap: [Stroop-Emotional](https://www.brainmap.org/taxonomy/paradigms/Stroop-Emotional.html) (variation [Emotional Stroop](#variation-emotional-stroop), provisional); CogPO: [Stroop Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Stroop_Task_Paradigm)

- BrainMap: [Stroop-Spatial](https://www.brainmap.org/taxonomy/paradigms/Stroop-Spatial.html) (variation [Spatial Stroop](#variation-spatial-stroop), provisional); CogPO: [Stroop Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Stroop_Task_Paradigm)

- BrainMap: [Stroop-Other](https://www.brainmap.org/taxonomy/paradigms/Stroop-Other.html) (close match, provisional); CogPO: [Stroop Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Stroop_Task_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Registered Replication Report of ERN/Pe Psychometrics: [10.82901/nemar.on004602](https://doi.org/10.82901/nemar.on004602)
- High-DensityvSparsefNIRS_WordColorStroop_Sparse_Anderson_2025: [10.82901/nemar.on006459](https://doi.org/10.82901/nemar.on006459)
- High-DensityvSparsefNIRS_WordColorStroop_HD_Anderson_2025: [10.82901/nemar.on006460](https://doi.org/10.82901/nemar.on006460)

Datasets that may run the task, not yet checked:

- iEEG on children during Stroop task: [10.82901/nemar.on004859](https://doi.org/10.82901/nemar.on004859)
- Picture-Word Interference Dataset: [10.82901/nemar.on005279](https://doi.org/10.82901/nemar.on005279)
- PWIe: [10.82901/nemar.on005932](https://doi.org/10.82901/nemar.on005932)

