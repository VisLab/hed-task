(hedtsk_facial_emotion_recognition)=
# Facial Expression Judgment Task

**Family:** [Emotion elicitation and regulation tasks](families/emotion.md) (also [Social cognition and social choice tasks](families/social_cognition_and_games.md))

**Also known as:** Facial Emotion Recognition Task, Ekman Faces Task, Facial Emotion Recognition, Reading the Mind in the Eyes Task, RMET, Eyes Test, Baron-Cohen Eyes Task, Reading the Mind in the Eyes Test, RMET Short Form, RMET Child Version

Participants see a face, or only the region around the eyes, in a photograph or a short video, and judge what it expresses. They choose a word for it from a fixed set, say whether two faces show the same expression, or rate the face on scales such as pleasantness and arousal. The states range from the six basic emotions (anger, disgust, fear, happiness, sadness, surprise) and a neutral face, as in Ekman and Friesen's Pictures of Facial Affect, to complex states such as "sarcastic" or "despondent", as in Baron-Cohen's Reading the Mind in the Eyes Test, where 36 photographs of the eye region each come with four words. Accuracy, response time or ratings are compared across states, expression intensities and the part of the face shown. The task is widely used in clinical research on autism, schizophrenia and mood disorders.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants see a face, or the region around the eyes, showing an emotion or another mental state. They judge what it expresses: they choose a word for it from a fixed set, say whether two faces match, or rate the face on a scale.
- Compares: Faces or eyes showing one emotion or mental state against faces or eyes showing another, in how accurately and quickly the state is judged.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
- Settings: <a href="vocabulary.html#setting-stimulus-intensity">stimulus intensity</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Emotion category
  - Expression intensity (morphed continua)
  - Presentation duration
  - Face race/gender
  - Stimulus format (dynamic video vs. still photograph)
  - Context cue (congruent or conflicting body posture or scene)
  - Number of items (typically 36)
  - Response options
  - Basic vs. complex mental states
- Measures:
  - Accuracy per emotion
  - Confusion matrices
  - Unbiased hit rate
  - RT
  - Total correct
  - Comparison to normative data
  - Errors by emotion category

## Cognitive processes

Every variation of the task is designed to engage:

- [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
- [Face perception](../processes/face_and_object_perception.md#hed-face-perception)
- [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-dimensional-ratings"></span>Dimensional Ratings
  - The participant places each face on continuous scales, such as how pleasant it looks and how aroused, instead of choosing an emotion category.
  - - Compares: Faces showing one emotion against another, in their pleasantness and arousal ratings.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
* - <span id="variation-dynamic-expressions"></span>Dynamic Expressions
  - The face is a short video that changes from a neutral face to the full expression, instead of a still photograph, and the participant names the emotion shown.
  - - Compares: Moving faces of one emotion against moving faces of other emotions, in accuracy and speed of naming.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
* - <span id="variation-dynamic-eyes"></span>Dynamic Eyes
  - Short video clips of the eye region in motion replace the still photographs, and the participant chooses among four mental-state words as before.
  - - Compares: The word that fits the moving eyes against the other three words offered.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-explicit-social-task">explicit social task</a>, <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)
* - <span id="variation-emotion-labeling"></span>Emotion Labeling
  - Photographs of faces, each showing one of six basic emotions or a neutral expression, appear one at a time and the participant picks the emotion shown from a fixed list.
  - - Compares: Faces of one emotion against faces of other emotions, in accuracy and response time for naming the emotion.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
* - <span id="variation-expression-matching"></span>Expression Matching
  - Two faces are shown and the participant says whether they show the same expression, or picks the face that matches a target face, instead of naming a category.
  - - Compares: Pairs of faces with the same expression against pairs with different expressions.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
* - <span id="variation-eye-region-photographs"></span>Eye-Region Photographs
  - Photographs show only the eye region of an actor, each with four mental-state words; the participant chooses the word that best describes what the person is thinking or feeling. The revised test has 36 items.
  - - Compares: The word that fits the eyes against the other three words offered.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-explicit-social-task">explicit social task</a>, <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)
* - <span id="variation-full-face-vs-eyes-only"></span>Full-Face vs. Eyes-Only
  - The participant chooses among the same kind of words for whole faces in one condition and for the eye region alone in another.
  - - Compares: Choices for whole faces against choices for the eye region alone.
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-explicit-social-task">explicit social task</a>, <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Also engages: [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)
```

## Studies compared with this task

- [Eimer et al. (2003)](../papers/eimer_2003_role_spatial_attention.md), Emotion task: new variant; 2 differences (draft model)

## Key references

- Ekman, P., & Friesen, W. V. (1976). *Pictures of Facial Affect*. Palo Alto, CA: Consulting Psychologists Press.
- Adolphs, R., Tranel, D., Damasio, H., & Damasio, A. (1994). Impaired recognition of emotion in facial expressions following bilateral damage to the human amygdala. *Nature*, 372(6507), 669-672. ([DOI](https://doi.org/10.1038/372669a0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7990957/))
- Baron-Cohen, S., Wheelwright, S., Hill, J., Raste, Y., & Plumb, I. (2001). The "Reading the Mind in the Eyes" test revised version: A study with normal adults, and adults with Asperger syndrome or high-functioning autism. *Journal of Child Psychology and Psychiatry*, 42(2), 241-251. ([DOI](https://doi.org/10.1111/1469-7610.00715), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11280420/))
- Adams, R. B., Rule, N. O., Franklin, R. G., et al. (2010). Cross-cultural reading the mind in the eyes: An fMRI investigation. *Journal of Cognitive Neuroscience*, 22(1), 97-108. ([DOI](https://doi.org/10.1162/jocn.2009.21187), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19199419/))
- Oakley, B. F. M., Brewer, R., Bird, G., & Catmur, C. (2016). Theory of mind is not theory of emotion: A cautionary note on the Reading the Mind in the Eyes Test. *Journal of Abnormal Psychology*, 125(6), 818-823. ([DOI](https://doi.org/10.1037/abn0000182), [PubMed](https://pubmed.ncbi.nlm.nih.gov/27505409/))

## Further references

- Calvo, M. G., & Nummenmaa, L. (2016). Perceptual and affective mechanisms in facial expression recognition: An integrative review. *Cognition and Emotion*, 30(6), 1081-1106. ([DOI](https://doi.org/10.1016/b978-0-12-800951-2.00016-9))
- Kret, M. E., & De Gelder, B. (2012). A review on sex differences in processing emotional signals. *Neuropsychologia*, 50(7), 1211-1221. ([DOI](https://doi.org/10.1016/j.neuropsychologia.2011.12.022), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22245006/))
- Dobs, K., Isik, L., Pantazis, D., & Kanwisher, N. (2019). How face perception unfolds over time. *Nature Communications*, 10(1), 1258. ([DOI](https://doi.org/10.1038/s41467-019-09239-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30890707/))
- Palermo, R., & Rhodes, G. (2007). Are you always on my mind? A review of how face perception and attention interact. *Neuropsychologia*, 45(1), 75-92. [Updated: Barrett, L. F., Adolphs, R., Marsella, S., Martinez, A. M., & Pollak, S. D. (2019). Emotional expressions reconsidered: Challenges to inferring emotion from human facial movements. *Psychological Science in the Public Interest*, 20(1), 1-68.] ([DOI](https://doi.org/10.1016/j.neuropsychologia.2006.04.025), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16797607/))
- Olderbak, S., Wilhelm, O., Olaru, G., et al. (2015). A psychometric analysis of the Reading the Mind in the Eyes test: Toward a brief form. *Frontiers in Psychology*, 6, 1503. ([DOI](https://doi.org/10.3389/fpsyg.2015.01503), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26500578/))
- Warrier, V., Grasby, K. L., Uzefovsky, F., et al. (2018). Genome-wide meta-analysis of cognitive empathy: Heritability and correlates with sex, neuropsychiatric conditions and cognition. *Molecular Psychiatry*, 23(6), 1402-1409. ([DOI](https://doi.org/10.1038/mp.2017.122))
- Vellante, M., Baron-Cohen, S., Melis, M., et al. (2013). The "Reading the Mind in the Eyes" test: Systematic review of psychometric properties and a validation study in Italy. *Cognitive Neuropsychiatry*, 18(4), 326-354. ([DOI](https://doi.org/10.1080/13546805.2012.721728), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23106125/))

## External links

- Cognitive Atlas: [Emotion Recognition Task](https://www.cognitiveatlas.org/task/id/trm_50f734f86b11a) (close match)

- CogPO: [Face Monitor or Discrimination Paradigm](http://www.wiki.cogpo.org/index.php?title=Face_Monitor_or_Discrimination_Paradigm) (close match)

