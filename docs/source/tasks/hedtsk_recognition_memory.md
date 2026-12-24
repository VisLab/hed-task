(hedtsk_recognition_memory)=
# Recognition Memory Task

**Family:** [Recall and recognition memory tests](families/recall_and_recognition.md) (also [Perceptual judgment and psychophysics tasks](families/perceptual_judgment.md))

**Also known as:** Recognition Memory Test, Yes/No Recognition, Cambridge Face Memory Task, Cambridge Face Memory Test, CFMT, Cambridge Face Test, Cambridge Face Memory, CFMT+, CFMT-Australian, Short-Form CFMT, Mnemonic Similarity Task, MST, Mnemonic Discrimination Task, Pattern Separation Task, Mnemonic Similarity, Old/New Recognition Memory, Old/New Recognition

The participant studies items, such as words, pictures, faces or places, and is then tested with studied items mixed with others: new items, or lures that resemble a studied item. The participant judges each test item old or new (or old, similar or new), or picks the studied item from a set. How often studied items are accepted, and how often new items and lures are wrongly accepted, measures how well studied items are told from others; harder test items, such as a studied face in a new view, show how far the memory generalizes.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Items are studied, in a separate phase or within one continuous stream. At test studied items are mixed with new items or with lures that resemble studied items. The participant judges each test item as studied or not, or picks the studied item from a set.
- Compares: Studied items against new items or lures, in how often each is accepted as studied.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: Depends on the variation
- Retention interval: Depends on the variation
- Studied material: Depends on the variation
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: Depends on the variation
- Test form: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-list-length">list length</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Study list length
  - Encoding depth (levels of processing)
  - Retention interval
  - Confidence judgment
  - Response deadline
  - Study and test structure (continuous vs. separate lists)
  - Test phase difficulty (same view, novel view, contrast-degraded)
  - Number of target/distractor faces
  - Stimulus type (cars vs. faces)
  - Face orientation (inverted vs. upright)
  - Lure similarity (mnemonic similarity parameter)
  - Encoding depth
  - Number of items
  - Stimulus type (objects, scenes, faces)
  - Study and test structure (continuous vs. separate phases)
  - Judged attribute (item location vs. item identity)
- Measures:
  - Hit rate
  - False alarm rate
  - D-prime (discriminability)
  - Criterion (response bias)
  - Confidence ratings
  - ROC curves
  - ERP old/new effects (FN400, LPC)
  - RT
  - Total correct identifications across phases
  - Accuracy per phase
  - Comparison to prosopagnosia norms
  - Lure discrimination index (LDI: p('similar'|lure) - p('similar'|foil))
  - Recognition d-prime
  - Pattern separation score

## Cognitive processes

Every variation of the task is designed to engage:

- [Recognition](../processes/long_term_memory.md#hed-recognition)
- [Encoding](../processes/long_term_memory.md#hed-encoding)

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
* - <span id="variation-associative-recognition"></span>Associative Recognition
  - Items are studied in pairs. At test each pair is either as studied or a rearrangement of studied items, and the participant says whether it is old or new.
  - - Compares: Pairs as studied against rearranged pairs of studied items, in how often each is called old.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-pairs">pairs</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Recollection](../processes/long_term_memory.md#hed-recollection), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Retrieval](../processes/long_term_memory.md#hed-retrieval), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
* - <span id="variation-cfmt-cars"></span>CFMT-Cars
  - The participant studies target cars and then picks each one out among distractor cars in the same three test phases, as a control that does not involve faces.
  - - Compares: Identification of target cars in harder test phases against identification in the studied views.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Settings: <a href="vocabulary.html#setting-set-size">set size</a>
    - Also engages: [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition), [Face perception](../processes/face_and_object_perception.md#hed-face-perception), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception), [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition)
* - <span id="variation-cfmt-faces"></span>CFMT-Faces

    Cognitive Atlas: [Cambridge Face Memory Test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949912)
  - The participant studies six target faces, each shown in three views. In three test phases they then pick the target face out of a set of three, first in the studied views, then in new views and lighting, and last with noise added to the images.
  - - Compares: Identification of target faces in new views, new lighting and noise against identification in the studied views.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Settings: <a href="vocabulary.html#setting-set-size">set size</a>
    - Also engages: [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition), [Face perception](../processes/face_and_object_perception.md#hed-face-perception), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-continuous-mst"></span>Continuous MST
  - Pictures appear in one continuous stream, and as each appears the participant says whether it is new, a repeat of an earlier picture, or similar to an earlier picture.
  - - Compares: Pictures that resemble an earlier picture against repeated and new pictures.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-merged">merged</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity)
* - <span id="variation-continuous-recognition"></span>Continuous Recognition

    Cognitive Atlas: [continuous recognition paradigm](https://www.cognitiveatlas.org/task/id/tsk_4a57abb9499c7)
  - Items appear in one continuous stream, and for each item the participant says whether it is new or has appeared before. An item may repeat again later.
  - - Compares: Repeated items against new items, in how often each is called old.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-merged">merged</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Recollection](../processes/long_term_memory.md#hed-recollection), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Retrieval](../processes/long_term_memory.md#hed-retrieval), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
* - <span id="variation-drm-deese-roediger-mcdermott-false-memory-variant"></span>DRM (Deese-Roediger-McDermott) False Memory Variant
  - Each study list is made of words that are all associates of one word that is not shown. At test that word is mixed in with studied and new words, and the participant says which words were studied.
  - - Compares: The unshown associate against studied words and unrelated new words, in how often each is called old.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Recollection](../processes/long_term_memory.md#hed-recollection), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Retrieval](../processes/long_term_memory.md#hed-retrieval), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
* - <span id="variation-forced-choice-recognition"></span>Forced-Choice Recognition
  - Each test trial shows a studied item beside one or more new items, and the participant picks the one they studied.
  - - Compares: Studied items against the new items shown beside them, in how often the studied one is picked.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Recollection](../processes/long_term_memory.md#hed-recollection), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Retrieval](../processes/long_term_memory.md#hed-retrieval), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
* - <span id="variation-mst-for-faces"></span>MST for Faces
  - Faces are studied, and at test each face is judged as old, new or similar to a studied face, a similar face being a different person or the same face with one feature changed.
  - - Compares: Similar faces against repeated and new faces.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is not told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Face perception](../processes/face_and_object_perception.md#hed-face-perception)
* - <span id="variation-object-mst"></span>Object MST
  - Pictures of everyday objects are shown one at a time and the participant makes a quick judgment about each, not knowing that a memory test will follow. At test objects appear that are repeated, new, or similar to an earlier object, and the participant presses a key for old, similar or new.
  - - Compares: Similar lures against repeated and new objects, in how often a lure is called similar rather than old.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is not told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity)
* - <span id="variation-scene-mst"></span>Scene MST
  - Pictures of indoor and outdoor scenes are studied, and at test each scene is judged as old, new or a slightly altered version of a studied scene.
  - - Compares: Altered scenes against repeated and new scenes.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is not told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity)
* - <span id="variation-short-delay-vs-long-delay-mst"></span>Short-Delay vs. Long-Delay MST
  - Pictures of objects are studied, and the old, similar or new judgment is made either straight away or hours to a day later.
  - - Compares: Lure discrimination straight after study against lure discrimination hours or a day later.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-hours-or-days">hours or days</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is not told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity)
* - <span id="variation-spatial-mst"></span>Spatial MST
  - Objects are shown at positions on the screen. At test each object appears at the same position, at a slightly shifted one, or at a new one, and the participant says which.
  - - Compares: Objects at slightly shifted positions against objects at the same position and at new positions.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items-with-context">items with context</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-incidental-judgment">incidental judgment</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, asked later; the player is not told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Settings: <a href="vocabulary.html#setting-stimulus-similarity">stimulus similarity</a>
    - Also engages: [Pattern separation](../processes/long_term_memory.md#hed-pattern-separation), [Pattern completion](../processes/long_term_memory.md#hed-pattern-completion), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
* - <span id="variation-word-old-new-recognition"></span>Word Old/New Recognition
  - A list of words is shown one at a time. At test the studied words are mixed with new words, and the participant presses a key to say whether each word is old or new.
  - - Compares: Studied words against new words, in how often each is called old.
    - Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
    - Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a>
    - Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
    - Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
    - Test form: <a href="vocabulary.html#rule-study-then-test-test-form-old-new">old new</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, asked later; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>
    - Also engages: [Recollection](../processes/long_term_memory.md#hed-recollection), [Familiarity](../processes/long_term_memory.md#hed-familiarity), [Retrieval](../processes/long_term_memory.md#hed-retrieval), [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory)
```

## Studies compared with this task

- [Kahana et al. (2024)](../papers/kahana_2024_penn_electrophysiology_encoding.md), Item recognition with confidence judgments (PEERS Experiments 1-3): new variant; 10 differences (draft model)
- [Keles et al. (2024)](../papers/keles_2024_multimodal_single_neuron.md), Movie watching followed by a recognition memory test (EMU runs): new variant; 7 differences (draft model)

## Key references

- Mandler, G. (1980). Recognizing: The judgment of previous occurrence. *Psychological Review*, 87(3), 252-271. ([DOI](https://doi.org/10.1037/0033-295x.87.3.252))
- Henson, R. N., Rugg, M. D., Shallice, T., Josephs, O., & Dolan, R. J. (1999). Recollection and familiarity in recognition memory: An event-related functional magnetic resonance imaging study. *Journal of Neuroscience*, 19(10), 3962-3972. ([DOI](https://doi.org/10.1523/jneurosci.19-10-03962.1999), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10234026/))
- Rugg, M. D., & Curran, T. (2007). Event-related potentials and recognition memory. *Trends in Cognitive Sciences*, 11(6), 251-257. ([DOI](https://doi.org/10.1016/j.tics.2007.04.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17481940/))
- Duchaine, B., & Nakayama, K. (2006). The Cambridge Face Memory Test: Results for neurologically intact individuals and an investigation of its validity using inverted face stimuli and prosopagnosic participants. *Neuropsychologia*, 44(4), 576-585. ([DOI](https://doi.org/10.1016/j.neuropsychologia.2005.07.001), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16169565/))
- Kanwisher, N., McDermott, J., & Chun, M. M. (1997). The fusiform face area: A module in human extrastriate cortex specialized for face perception. *Journal of Neuroscience*, 17(11), 4302-4311. ([DOI](https://doi.org/10.1523/jneurosci.17-11-04302.1997), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9151747/))
- McKone, E., Kanwisher, N., & Duchaine, B. C. (2007). Can generic expertise explain special processing for faces? *Trends in Cognitive Sciences*, 11(1), 8-15. ([DOI](https://doi.org/10.1016/j.tics.2006.11.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17129746/))
- Kirwan, C. B., & Stark, C. E. L. (2007). Overcoming interference: An fMRI investigation of pattern separation in the medial temporal lobe. *Learning & Memory*, 14(9), 625-633. ([DOI](https://doi.org/10.1101/lm.663507), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17848502/))
- Stark, S. M., Yassa, M. A., Lacy, J. W., & Stark, C. E. L. (2013). A task to assess behavioral pattern separation (BPS) in humans: Data from healthy aging and mild cognitive impairment. *Neuropsychologia*, 51(12), 2442-2449. ([DOI](https://doi.org/10.1016/j.neuropsychologia.2012.12.014), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23313292/))
- Yassa, M. A., & Stark, C. E. L. (2011). Pattern separation in the hippocampus. *Trends in Neurosciences*, 34(10), 515-525. ([DOI](https://doi.org/10.1016/j.tins.2011.06.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21788086/))

## Further references

- Wixted, J. T. (2007). Dual-process theory and signal-detection theory of recognition memory. *Psychological Review*, 114(1), 152-176. ([DOI](https://doi.org/10.1037/0033-295x.114.1.152), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17227185/))
- Rugg, M. D., & Vilberg, K. L. (2013). Brain networks underlying episodic memory retrieval. *Current Opinion in Neurobiology*, 23(2), 255-260. ([DOI](https://doi.org/10.1016/j.conb.2012.11.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23206590/))
- Wixted, J. T., & Mickes, L. (2014). A signal-detection-based diagnostic-feature-detection model of eyewitness identification. *Psychological Review*, 121(4), 588-607. ([DOI](https://doi.org/10.1037/a0035940), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24730600/))
- Bobak, A. K., Pampoulov, P., & Bate, S. (2016). Detecting superior face recognition skills in a large sample of young British adults. *Quarterly Journal of Experimental Psychology*, 69(2), 253-263. ([DOI](https://doi.org/10.3389/fpsyg.2016.01378), [PubMed](https://pubmed.ncbi.nlm.nih.gov/27713706/))
- Bowles, D. C., McKone, E., Dawel, A., Duchaine, B., Palermo, R., Schmalzl, L., ... & Yovel, G. (2009). Diagnosing prosopagnosia: Effects of ageing, sex, and participant-stimulus ethnic match on the Cambridge Face Memory Test and Cambridge Face Perception Test. *Cognitive Neuropsychology*, 26(5), 423-455. ([DOI](https://doi.org/10.1080/02643290903343149), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19921582/))
- Russell, R., Duchaine, B., & Nakayama, K. (2009). Super-recognizers: People with extraordinary face recognition ability. *Psychonomic Bulletin & Review*, 16(2), 252-257. ([DOI](https://doi.org/10.3758/pbr.16.2.252), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19293090/))
- Wilmer, J. B., Germine, L., Chabris, C. F., Chatterjee, G., Williams, M., Loken, E., ... & Duchaine, B. (2010). Human face recognition ability is specific and highly heritable. *Proceedings of the National Academy of Sciences*, 107(11), 5238-5241. ([DOI](https://doi.org/10.1073/pnas.0913053107), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20176944/))
- Lacy, J. W., Yassa, M. A., Stark, S. M., Muftuler, L. T., & Stark, C. E. L. (2011). Distinct pattern separation related transfer functions in human CA3/dentate and CA1 revealed using high-resolution fMRI and variable mnemonic similarity. *Learning & Memory*, 18(1), 15-18. ([DOI](https://doi.org/10.1101/lm.1971111))
- Bakker, A., Kirwan, C. B., Miller, M., & Stark, C. E. L. (2008). Pattern separation in the human hippocampal CA3 and dentate gyrus. *Science*, 319(5870), 1640-1642. ([DOI](https://doi.org/10.1126/science.1152882), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18356518/))
- Stark, S. M., & Stark, C. E. L. (2017). Age-related deficits in the mnemonic similarity task for objects and scenes. *Behavioural Brain Research*, 333, 109-117. ([DOI](https://doi.org/10.1016/j.bbr.2017.06.049), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28673769/))
- Reagh, Z. M., & Yassa, M. A. (2014). Object and spatial mnemonic interference differentially engage lateral and medial entorhinal cortex in humans. *Proceedings of the National Academy of Sciences*, 111(40), E4264-E4273. ([DOI](https://doi.org/10.1073/pnas.1411250111), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25246569/))

## External links

- Cognitive Atlas: [recognition memory test](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949d40)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Movie watching and recognition memory: depth-electrode macro iEEG from Keles et al. 2024 (DANDI 000623): [10.82901/nemar.nm000357](https://doi.org/10.82901/nemar.nm000357)
- Penn Electrophysiology of Encoding and Retrieval Study (PEERS): [10.82901/nemar.on004395](https://doi.org/10.82901/nemar.on004395)

