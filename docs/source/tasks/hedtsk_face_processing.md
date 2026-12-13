(hedtsk_face_processing)=
# Face Processing Task

**Family:** [Perceptual judgment and psychophysics tasks](families/perceptual_judgment.md)

**Also known as:** FFA Localizer, Face Localizer

The participant looks at faces and at other kinds of images while their brain activity is recorded, usually in blocks of one kind at a time, and the brain's response to faces is compared with its response to the other images, or to one kind of face with another. The task finds the regions of the brain that respond most to faces and shows what they respond to.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Faces and other kinds of images (houses, objects, scrambled images) are shown while brain activity is recorded. While viewing, the participant does a simple repetition-detection job. Brain responses to the different kinds of image are compared.
- Compares: Brain responses to faces against responses to other images, or to one kind of face against another.
- Game type: <a href="vocabulary.html#game-experience-passively">Experience passively</a>
- Instruction: <a href="vocabulary.html#rule-experience-passively-instruction-attend">attend</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-block-duration">block duration</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Stimulus category (faces, objects, scrambled, scenes, inverted faces, face parts)
  - Block duration
  - Task (1-back, passive viewing)
  - Stimulus format (dynamic video vs. still photograph)
  - Identity repetition between faces (adaptation)
  - Face familiarity (known or famous vs. unknown)
- Measures:
  - FMRI contrast (faces > objects) identifying FFA, OFA, STS
  - Extent and magnitude of face-selective activation
  - Lateralization index

## Cognitive processes

Every variation of the task is designed to engage:

- [Face perception](../processes/face_and_object_perception.md#hed-face-perception)
- [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Report after: <a href="vocabulary.html#rule-experience-passively-report-after-none">none</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Combined with: <a href="vocabulary.html#how-throughout">throughout</a>, <a href="vocabulary.html#game-respond-to-rule">respond to rule</a> (A repetition-detection job is done on the items while they are viewed)

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-dynamic-face-localizer"></span>Dynamic Face Localizer
  - Blocks of short video clips of moving faces alternate with blocks of clips of moving objects. The participant watches and presses a key when a clip repeats.
  - - Compares: Blocks of moving faces against blocks of moving objects.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-face-localizer"></span>Face Localizer
  - Blocks of face photographs alternate with blocks of other things, such as houses, cars or scrambled images. The participant watches and presses a key when an image repeats.
  - - Compares: Blocks of faces against blocks of non-face objects or scrambled images.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-familiar-vs-unfamiliar-faces"></span>Familiar vs. Unfamiliar Faces
  - Some of the faces are of people the participant knows or of famous people, and the others are strangers. The participant views them and does a simple repetition-detection job.
  - - Compares: Faces of known or famous people against faces of unknown people.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Also engages: [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition)
* - <span id="variation-identity-adaptation"></span>Identity Adaptation
  - Faces are shown in pairs or short runs in which the person stays the same or changes from one face to the next. The participant views them and does a simple repetition-detection job.
  - - Compares: A face of the same person as the one before against a face of a new person, in the size of the response.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Also engages: [Face identity recognition](../processes/face_and_object_perception.md#hed-face-identity-recognition)
```

## Studies compared with this task

- [Bukach et al. (2021)](../papers/bukach_2021_open_science_path.md), N170 face perception (dataset label FacePerception): new variant; 1 difference (draft model)
- [Jacques et al. (2026)](../papers/jacques_2026_concurrent_category_selective.md), Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces): new variant; 3 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), N170: new variant; 1 difference (draft model)
- [Wakeman and Henson (2015)](../papers/wakeman_2015_multimodal_faces.md), FacePerception: new variant; 3 differences (draft model)

## Key references

- Kanwisher, N., McDermott, J., & Chun, M. M. (1997). The fusiform face area: A module in human extrastriate cortex specialized for face perception. *Journal of Neuroscience*, 17(11), 4302-4311. ([DOI](https://doi.org/10.1523/jneurosci.17-11-04302.1997), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9151747/))
- Grill-Spector, K., Knouf, N., & Kanwisher, N. (2004). The fusiform face area subserves face perception, not generic within-category identification. *Nature Neuroscience*, 7(5), 555-562. ([DOI](https://doi.org/10.1038/nn1224), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15077112/))
- Haxby, J. V., Hoffman, E. A., & Gobbini, M. I. (2000). The distributed human neural system for face perception. *Trends in Cognitive Sciences*, 4(6), 223-233. ([DOI](https://doi.org/10.1016/s1364-6613(00)01482-0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10827445/))

## Further references

- Weiner, K. S., & Grill-Spector, K. (2012). The improbable simplicity of the fusiform face area. *Trends in Cognitive Sciences*, 16(5), 251-254. ([DOI](https://doi.org/10.1016/j.tics.2012.03.003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22481071/))
- Pitcher, D., Walsh, V., & Duchaine, B. (2011). The role of the occipital face area in the cortical face perception network. *Experimental Brain Research*, 209(4), 481-493. ([DOI](https://doi.org/10.1007/s00221-011-2579-1), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21318346/))
- Grill-Spector, K., Weiner, K. S., Kay, K., & Gomez, J. (2017). The functional neuroanatomy of human face perception. *Annual Review of Vision Science*, 3, 167-196. ([DOI](https://doi.org/10.1146/annurev-vision-102016-061214), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28715955/))

## External links

- CogPO: [Face Monitor or Discrimination Paradigm](http://www.wiki.cogpo.org/index.php?title=Face_Monitor_or_Discrimination_Paradigm) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- s500-literature-164: Face-selective SEEG across the ventral occipito-temporal cortex in 140 participants, fast periodic visual stimulation (Jacques et al., 2025) (derivative): [10.82901/nemar.nm000487](https://doi.org/10.82901/nemar.nm000487)
- Face processing MEEG dataset with HED annotation: [10.82901/nemar.on003645](https://doi.org/10.82901/nemar.on003645)
- PURSUE N170 Face Perception: [10.82901/nemar.on007096](https://doi.org/10.82901/nemar.on007096)

