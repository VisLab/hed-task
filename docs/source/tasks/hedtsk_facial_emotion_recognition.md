(hedtsk_facial_emotion_recognition)=
# Facial Emotion Recognition Task

**Family:** [Emotion elicitation and regulation tasks](families/emotion.md)

**Also known as:** Ekman Faces Task, Facial Emotion Recognition

Participants view photographs of facial expressions (typically from the Ekman and Friesen Pictures of Facial Affect or similar validated sets) and identify the emotion portrayed. The standard set includes six basic emotions (anger, disgust, fear, happiness, sadness, surprise) plus neutral. Accuracy and RT are measured across emotion categories. The task engages a network including the amygdala (particularly for fear), fusiform face area, superior temporal sulcus, and prefrontal cortex. It is widely used in clinical research on schizophrenia, autism, and mood disorders.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants view face photographs displaying basic emotions and identify the expressed emotion from a fixed set (happy, sad, angry, fearful, disgusted, surprised, neutral).
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Competitor: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
- Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-stimulus-intensity">stimulus intensity</a>
- Material: Photographs of faces of varying race and gender showing one of six basic emotions or a neutral expression, from validated sets such as Ekman and Friesen's.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Emotion category
  - Expression intensity (morphed continua)
  - Presentation duration
  - Face race/gender
  - Stimulus format (dynamic video vs. still photograph)
  - Context cue (congruent or conflicting body posture or scene)
- Measures:
  - Accuracy per emotion
  - Confusion matrices
  - Unbiased hit rate
  - RT

## Cognitive processes

Every variation of the task is designed to engage:

- [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
- [Face perception](../processes/face_and_object_perception.md#hed-face-perception)
- [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
- [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-dimensional-ratings"></span>Dimensional Ratings
  - The participant places each face on continuous scales (pleasantness, arousal) instead of choosing an emotion category.
  - - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
* - <span id="variation-dynamic-expressions"></span>Dynamic Expressions
  - The face is a short video unfolding from neutral to full expression instead of a still photograph.
  - - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>
* - <span id="variation-emotion-in-context"></span>Emotion-in-Context
  - A body posture or scene that agrees or conflicts with the expression accompanies the face, so there is now a neighbouring item to disregard while labelling the face.
  - - Competitor: <a href="vocabulary.html#rule-respond-to-rule-competitor-neighbouring-items">neighbouring items</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Also engages: [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control)
* - <span id="variation-expression-matching"></span>Expression Matching
  - The participant decides whether two faces show the same expression, or picks the match to a target face, instead of naming a category.
  - - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
* - <span id="variation-facial-emotion-recognition-task-original-form"></span>Facial Emotion Recognition Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
```

## Studies compared with this task

- [Eimer et al. (2003)](../papers/eimer_2003_role_spatial_attention.md), Emotion task: new variant; 2 differences (draft model)

## Key references

- Ekman, P., & Friesen, W. V. (1976). *Pictures of Facial Affect*. Palo Alto, CA: Consulting Psychologists Press.
- Adolphs, R., Tranel, D., Damasio, H., & Damasio, A. (1994). Impaired recognition of emotion in facial expressions following bilateral damage to the human amygdala. *Nature*, 372(6507), 669-672. ([DOI](https://doi.org/10.1038/372669a0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7990957/))

## Further references

- Calvo, M. G., & Nummenmaa, L. (2016). Perceptual and affective mechanisms in facial expression recognition: An integrative review. *Cognition and Emotion*, 30(6), 1081-1106. ([DOI](https://doi.org/10.1016/b978-0-12-800951-2.00016-9))
- Kret, M. E., & De Gelder, B. (2012). A review on sex differences in processing emotional signals. *Neuropsychologia*, 50(7), 1211-1221. ([DOI](https://doi.org/10.1016/j.neuropsychologia.2011.12.022), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22245006/))
- Dobs, K., Isik, L., Pantazis, D., & Kanwisher, N. (2019). How face perception unfolds over time. *Nature Communications*, 10(1), 1258. ([DOI](https://doi.org/10.1038/s41467-019-09239-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30890707/))
- Palermo, R., & Rhodes, G. (2007). Are you always on my mind? A review of how face perception and attention interact. *Neuropsychologia*, 45(1), 75-92. [Updated: Barrett, L. F., Adolphs, R., Marsella, S., Martinez, A. M., & Pollak, S. D. (2019). Emotional expressions reconsidered: Challenges to inferring emotion from human facial movements. *Psychological Science in the Public Interest*, 20(1), 1-68.] ([DOI](https://doi.org/10.1016/j.neuropsychologia.2006.04.025), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16797607/))

## External links

- Cognitive Atlas: [Emotion Recognition Task](https://www.cognitiveatlas.org/task/id/trm_50f734f86b11a) (close match)

- CogPO: [Face Monitor or Discrimination Paradigm](http://www.wiki.cogpo.org/index.php?title=Face_Monitor_or_Discrimination_Paradigm) (close match)

