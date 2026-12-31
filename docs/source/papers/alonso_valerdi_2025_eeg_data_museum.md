# Alonso-Valerdi et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-11 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Alonso-Valerdi, L. M., Rosado-Aíza, J. P., Domínguez-Morales, F. J., Pech-Canul, T. Y., Vázquez-Rodríguez, P. G., Navas-Reascos, G., &amp; Ibarra-Zárate, D. I. (2025). EEG data of museum visitors experiencing visual and audiovisual simulations of Edzná, an archaeological site in Mexico. Data in Brief, 61, 111855.

**Paper:** DOI [10.1016/j.dib.2025.111855](https://doi.org/10.1016/j.dib.2025.111855); [full text read](https://doi.org/10.1016/j.dib.2025.111855)

**Datasets:** NEMAR [on005628](https://nemar.org/dataexplorer/detail?dataset_id=on005628); OpenNeuro [ds005628](https://openneuro.org/datasets/ds005628)

**Model file:** `data/paper_models/alonso_valerdi_2025_eeg_data_museum.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-11): The published data article; full text extracted from the PDF, with Figures 2 and 5 looked at in the PDF.
- **supplement** (supplement; not read): Supplementary material: the registration form and the UEQ in full. Not available; it holds the questionnaires, not the procedure.
- **dataset readme** (dataset file; full text, 2026-12-11): README.md of dataset on005628 (OpenNeuro ds005628), NEMAR copy.
- **dataset participants** (dataset file; full text, 2026-12-11): participants.tsv and participants.json of dataset on005628, NEMAR copy: 102 rows, sub-1 to sub-51 and sub-1p to sub-51p, with a column Group.
- **dataset sidecar** (dataset file; full text, 2026-12-11): task-Edzna_events.json of dataset on005628, NEMAR copy: an empty list.

**Tasks modeled:** Baseline recording, Visual and audiovisual simulation of Edzna

## Session structure

**museum session.** One session of about 25 minutes at MOSTLA or the MARCO museum, with the times printed in Figure 5: welcome (30 s), informative flyer (1 min), registration and informed consent (1.5 min), fitting of the EEG cap (4 min), a one-minute baseline, the first video (6 min), the UEQ (1.5 min), the second video (6 min), the UEQ (1.5 min), dismounting and farewell (1 min), and preparation and file renaming (1 min). The blocks add up to 25 min.

**Order of the parts:** mixed. 4.7 Experimental procedure: "The experimental session lasted approximately 25 min" Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure." 4.7 Experimental procedure: "Note that the sequence of V and AV simulations were randomized for each participant." The baseline always comes first; the order of the visual and audiovisual versions is randomized per participant.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | registration form (demographics) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Figure 5: registration and informed consent, 1.5 min. Answers are in metadata.xlsx; no EEG. |
| 2 | baseline | modeled below: **Baseline recording** | 1 min; run 1. |
| 3 | first and second video, each followed by the UEQ | modeled below: **Visual and audiovisual simulation of Edzna** | 6 min per video and 1.5 min per UEQ (Figure 5); order randomized; runs 2 and 3. |

## Baseline recording

Seated and fitted with the EEG cap, the participant is recorded at rest for one minute before the simulations begin.

**In the study:** First EEG recording of the single session, before the two simulations.

**In the dataset:** [on005628](https://nemar.org/dataexplorer/detail?dataset_id=on005628) `Edzna`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** A one-minute baseline, shorter than the usual three to ten minutes of the catalog task. Eye state is not stated.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Specifications table, Data collection: "Firstly, participants were prepared for EEG recoding, and then, their resting state was recorded."<br>4.7 Experimental procedure: "Then, a one-minute baseline EEG recording"<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>The paper calls the first recording the resting state and a one-minute baseline; nothing is presented and nothing is reported, so it is an instructed rest, which is Hold a state. The paper does not give the instruction itself; that the participant was asked to rest is inferred from the words resting state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | 4.7 Experimental procedure: "Then, a one-minute baseline EEG recording"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). One unbroken one-minute recording with no trials. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward is mentioned; the participant rests because asked to, which the paper implies but does not state. |
| Phases | none | none | inferred | A single one-minute recording with no phases. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | 4.1 Sample: "A convenience sample of 51 participants (30 females and 21 males) was recruited for this study. All participants were of Mexican nationality and ranged in age from 15 to 81 years."<br>Ages 15 to 81 span adolescents, young adults, adults and older adults; the paper gives no age distribution. |

### Settings and material

**Material:** None; the participant sits at rest.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 | min | stated | 4.7 Experimental procedure: "Then, a one-minute baseline EEG recording"<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>The text says one minute; Figure 5 prints Basal register 1 min. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is fitted with the eight-channel dry-electrode EEG cap. At MOSTLA the participant sits in a low chair, feet on the ground; at MARCO the seating is not described. | stated | Specifications table, Data collection: "Firstly, participants were prepared for EEG recoding, and then, their resting state was recorded."<br>4.5 MOSTLA: First experimental environment: "To ensure viable data acquisition, participants were seated in low-height chairs that allowed their feet to remain in contact with the ground." |
| 2 | EEG is recorded for one minute at rest. | stated | 4.7 Experimental procedure: "Then, a one-minute baseline EEG recording"<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure." |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (8 channels, 250 Hz) as the baseline for the two simulation recordings | stated | Abstract: "EEG data were recorded for three conditions: (1) baseline, (2) visual-only, and (3) audiovisual experiences."<br>Specifications table, Data collection: "This device features eight dry electrodes (Fz, C3, Cz, C4, Pz, PO7, Oz, and PO8) arranged according to the 10–20 international system at a sampling rate of 250 Hz." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 51. 51 museum visitors (30 female, 21 male), all Mexican, aged 15 to 81; 26 local, the rest national visitors or temporary inhabitants; none reported psychological disorders.

**Recorded:** EEG (8 dry electrodes, Unicorn Hybrid Black, 250 Hz)

### Notes

The paper does not state the instruction for the baseline, whether the eyes were open or closed, whether the VR headset and headphones were already worn, or whether the lights were off (stated for MOSTLA only). The dataset README says a baseline measurement was taken before exposure, which agrees with the paper. Discrepancy: the paper (section 3) says each participant folder holds three EEG files, one per condition, while the dataset README (README.md line 28) says each EEG file contains data segmented into the three phases; the mirror holds no subject files to settle which. participants.tsv has a column Group with the values 1 (sub-1 to sub-19), 10 (sub-20 to sub-35) and 11 (sub-36 to sub-51), described in participants.json only as a participant group label; the paper names no groups. The paper (section 3) lists a workstation number among the setup conditions in metadata.xlsx; Group may be that number (not confirmed: the paper does not tie the number to the column, and metadata.xlsx in the mirror is empty). The split 19 / 16 / 16 is the same in the raw and preprocessed copies.

## Visual and audiovisual simulation of Edzna

Seated and wearing a VR headset and headphones, the participant watches a six-minute virtual-reality video that carries them through six scenes of the Mayan site Edzna, once silent and once with ancient instrument sounds and voices; after each version they rate it on the stimulation and novelty items of the User Experience Questionnaire.

**In the study:** Second and third EEG recordings of the single session: the visual-only and the audiovisual version of the simulation, in random order.

**In the dataset:** [on005628](https://nemar.org/dataexplorer/detail?dataset_id=on005628) `Edzna`

### Relation to the catalog

**New task.** No catalog task covers watching an immersive video of a place for its own sake; the closest Experience passively tasks (affective picture viewing) use emotional pictures in trials.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Specifications table, Data collection: "Afterwards, participants were exposed to visual and audiovisual experiences of the archaeological site simulation. After each simulation, participants responded to the UEQ."<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.2 Questionnaires: "an experience designed primarily for emotional engagement and aesthetic appreciation rather than task-oriented interaction"<br>The participant is exposed to the simulation and asked nothing while it runs; the measure is the EEG and the questionnaire rating that follows, which is Experience passively with a rating afterwards, in the list of answers. The paper does not say that the rating was announced before the first video; if it was, the game would be another type. Figure 5 calls each simulation a video of six minutes that every subject must watch, so the path through the site is set by the video and is not the participant's: it is not Find the way, and no goal or path is measured. The dataset README speaks of exploring the site and the paper's background of interacting with the exhibition, but nothing in the paper describes the participant moving through the world or acting in it; at most, a headset lets them look around. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper gives no instruction for the simulation; being exposed to an experience meant for aesthetic appreciation is taken as attend. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.7 Experimental procedure: "Note that the sequence of V and AV simulations were randomized for each participant."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each version is one unbroken six-minute video with no trials; the two versions are separate recordings. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Specifications table, Data collection: "The items on the UEQ were presented as pairs of opposite terms"<br>Specifications table, Data collection: "with responses rated on a 5-point Likert scale"<br>4.2 Questionnaires: "The UEQ was applied twice, once after each simulation, AV or V."<br>Pairs of opposite adjectives, each rated on five steps. The items rate the simulation, not the participant's state, and the paper does not say that they were announced, so they are an answer beyond a game of watching. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *How many categories or scale steps is the answer picked from?* | 5 | stated | Specifications table, Data collection: "with responses rated on a 5-point Likert scale" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Specifications table, Data collection: "Afterwards, participants were exposed to visual and audiovisual experiences of the archaeological site simulation. After each simulation, participants responded to the UEQ."<br>4.2 Questionnaires: "The UEQ was applied twice, once after each simulation, AV or V."<br>The questionnaire follows the video it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a> | inferred | Specifications table, Data collection: "Afterwards, participants were exposed to visual and audiovisual experiences of the archaeological site simulation. After each simulation, participants responded to the UEQ."<br>4.7 Experimental procedure: "First, visitors at MARCO or MOSTLA were informed about the procedure"<br>The visitors were informed about the procedure, but the paper does not say that they were told of the questionnaire. Before the second video they had already filled it in once. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-opinion-of-item">opinion of item</a>: note | The items on how stimulating and how novel the simulation was (User Experience Questionnaire), after each of the two videos. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No reward is mentioned. |
| Phases | none | inferred | Two versions in random order; no learning or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Abstract: "EEG data were recorded for three conditions: (1) baseline, (2) visual-only, and (3) audiovisual experiences."<br>4.7 Experimental procedure: "archaeological simulations of Edzná. In the audiovisual condition, each video scene included the playback of three distinct ancient sounds (refer to Table 3)."<br>Visual in both versions; auditory in the audiovisual version. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-music">music</a> | inferred | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.7 Experimental procedure: "archaeological simulations of Edzná. In the audiovisual condition, each video scene included the playback of three distinct ancient sounds (refer to Table 3)."<br>Table 3 (the scenes and sounds are listed in the table): "Sound reproduction during the audiovisual archaeological simulation."<br>Figure 5 calls each simulation a video and the dataset README links each to an online video, so the material is a prerecorded moving image (video); the participant does not drive the view, so the scenes-plus-virtual-world coding meant for a world the participant moves through is not used. Table 3 lists the sounds: ocarina, flute, tunkul, whistle, drum, rattle and an Edzna whistle, which are musical instruments (music), and voices, which the paper does not describe further (speech, chant or crowd), so no value is given for them. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | Specifications table, Data collection: "Participants wore virtual reality headset and headphones to immerse themselves in the archaeological site simulation."<br>4.4 Software and miscellaneous: "Additionally, headphones and VR headsets were employed to reproduce archaeological site simulations."<br>Figure 2 (the device is shown in the figure; the extracted text holds only its caption): "Miscellaneous materials for experimental set-up at the exhibition site."<br>A VR headset and headphones are stated; Figure 2 shows the headset as MERGE 360 VR lenses, a viewer for 360-degree video, and stereo headphones. That turning the head changes the view is inferred from the 360 headset; the paper does not say it. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> (nearest value) | inferred | Specifications table, Data collection: "Participants wore virtual reality headset and headphones to immerse themselves in the archaeological site simulation."<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>README.md, Brief overview: "The immersive experience allowed participants to explore the site without needing to physically being there" (source: dataset readme)<br>The material is a simulation of the site seen through a VR headset, which is what virtual_world says is shown. But virtual_world is defined as a world the participant moves through or acts in, and here a video carries the participant along a set path; the participant can at most look around. The paper does not say whether the simulation is computer-generated or filmed. The gap is named in not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | stated | 4.1 Sample: "A convenience sample of 51 participants (30 females and 21 males) was recruited for this study. All participants were of Mexican nationality and ranged in age from 15 to 81 years."<br>Ages 15 to 81 span adolescents, young adults, adults and older adults; the paper gives no age distribution. |

### Settings and material

**Material:** A six-minute virtual-reality video of six scenes of the archaeological site of Edzna, shown silent (visual) or with three binaural ancient sounds per scene - ocarina, flute, tunkul, whistle, Edzna whistle, drum, rattle and voices (audiovisual).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6 | min per version (visual, audiovisual) | stated | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>Figure 5 prints 6 min for the first video and 6 min for the second. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 6 video scenes; 9 distinct sounds (18 playbacks, 3 per scene) in the audiovisual version | video scenes; sounds | stated | Table 3 (the scenes and sounds are listed in the table): "Sound reproduction during the audiovisual archaeological simulation."<br>4.7 Experimental procedure: "archaeological simulations of Edzná. In the audiovisual condition, each video scene included the playback of three distinct ancient sounds (refer to Table 3)."<br>Table 3 lists six video scenes (Main Plaza 1 to 3, Great Acropolis 1 and 2, Small Acropolis), each with three sounds; the 18 playbacks are drawn from 9 distinct sounds counted from the table: Ocarina 1, Ocarina 2, Flute, Tunkul, Whistle, Edzna Whistle, Drum, Rattle and Voices. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant wears the EEG cap, a VR headset and headphones. At MOSTLA the participant sits in a low chair, feet on the ground; at MARCO the seating is not described. | stated | 4.5 MOSTLA: First experimental environment: "To ensure viable data acquisition, participants were seated in low-height chairs that allowed their feet to remain in contact with the ground."<br>Specifications table, Data collection: "Participants wore virtual reality headset and headphones to immerse themselves in the archaeological site simulation." |
| 2 | The first video, visual-only or audiovisual by random choice, plays for six minutes; the participant watches and listens. | stated | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.7 Experimental procedure: "Note that the sequence of V and AV simulations were randomized for each participant." |
| 3 | The participant fills in the Spanish UEQ items on stimulation and novelty (about 1.5 min). | stated | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.2 Questionnaires: "The UEQ was applied twice, once after each simulation, AV or V."<br>4.2 Questionnaires: "For this database, the hedonic qualities (stimulation and novelty) were only included as a second questionnaire to evaluate museum visitor experience." |
| 4 | The other version plays for six minutes. | stated | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.7 Experimental procedure: "Note that the sequence of V and AV simulations were randomized for each participant." |
| 5 | The participant fills in the UEQ items again. | stated | Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure."<br>4.2 Questionnaires: "The UEQ was applied twice, once after each simulation, AV or V." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sound: visual-only, audiovisual (binaural ancient sounds added) | stated | Abstract: "EEG data were recorded for three conditions: (1) baseline, (2) visual-only, and (3) audiovisual experiences."<br>2. Background: "we therefore implemented binaural sound in the AV experience." |
| Order of the two versions: randomized per participant | stated | 4.7 Experimental procedure: "Note that the sequence of V and AV simulations were randomized for each participant."<br>3. Data Description: "Then, audiovisual (AV) and visual (V) simulations were randomized for each participant" |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG during each version (8 channels, 250 Hz) | stated | Abstract: "EEG data were recorded for three conditions: (1) baseline, (2) visual-only, and (3) audiovisual experiences."<br>Specifications table, Data collection: "This device features eight dry electrodes (Fz, C3, Cz, C4, Pz, PO7, Oz, and PO8) arranged according to the 10–20 international system at a sampling rate of 250 Hz." |
| UEQ stimulation and novelty scales after each version (items averaged per scale) | stated | 4.2 Questionnaires: "For this database, the hedonic qualities (stimulation and novelty) were only included as a second questionnaire to evaluate museum visitor experience."<br>4.2 Questionnaires: "The UEQ was applied twice, once after each simulation, AV or V." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The participant takes in the visual scenes of the simulation. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | 2. Background: "we therefore implemented binaural sound in the AV experience."<br>The audiovisual version adds binaural sounds, whose effect the study is about. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | The dataset README names engagement and attention as what the data serve to study; the paper speaks of immersion. |

### Participants and recording

**Participants:** n = 51. 51 museum visitors (30 female, 21 male), all Mexican, aged 15 to 81; 27 wore corrective lenses; none reported psychological disorders.

**Recorded:** EEG (8 dry electrodes, Unicorn Hybrid Black, 250 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet experimental_environment | `presented_virtual_world` | A computer-generated or 360-degree recorded world shown around the participant along a path the program sets, so that the participant is carried through it and can only look around, as against virtual_world, which the participant moves through or acts in. Defined by the participant having no control over the movement through the world. Another task in it: a passive virtual-reality ride or fly-through used to study presence or motion sickness. No candidate in data/vocabulary_candidates.json is the same idea. | Specifications table, Data collection: "Participants wore virtual reality headset and headphones to immerse themselves in the archaeological site simulation."<br>Figure 5 (the timings are printed in the figure; the extracted text holds only its caption): "Experimental procedure." |

### Game model limits

The environment is given as virtual_world with fit nearest: the site is a simulation seen through a VR headset, but the participant is carried through it by a video and does not move or act in it (proposed value presented_virtual_world). Experience passively says nothing about how immersive the presentation is or about the binaural rendering of the sounds, which is the point of the comparison.

### Notes

Not stated in the paper: the instruction given before each video, whether the participant could turn the head to look around, whether the simulation is computer-generated or filmed, whether the headphones were worn and silent during the visual-only version, and what the voices in Table 3 are. The questionnaires (registration form and UEQ) are not EEG recordings; the UEQ answers are in metadata.xlsx and are modeled here as the rating after each version, and the registration form gets no entry. The dataset README (README.md line 23) says the experience allowed participants to explore the site; the paper describes two six-minute videos and no movement by the participant. The paper (section 3) says three EEG files per participant, one per condition; the README (README.md line 28) says each EEG file contains data segmented into the three phases; the mirror holds no subject files to settle which. The sidecar task-Edzna_events.json is an empty list, and metadata.xlsx in the mirror is an empty file, so the order of the two versions for each participant could not be read.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Baseline recording: 1 answers are still `assumed`
- Baseline recording: 0 differences from the base form of hedtsk_rest
- Visual and audiovisual simulation of Edzna: 2 answers are still `assumed`
- Visual and audiovisual simulation of Edzna: 1 answers use the nearest value
