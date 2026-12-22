# Jacques et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Jacques, C., Jonas, J., Colnat-Coulbois, S., &amp; Rossion, B. (2026). Concurrent category-selective neural activity across the ventral occipitotemporal cortex supports a nonhierarchical view of human visual recognition. eLife, 15, RP109640 (Reviewed Preprint v1).

**Paper:** DOI [10.7554/eLife.109640.1](https://doi.org/10.7554/eLife.109640.1); [full text read](https://doi.org/10.7554/eLife.109640.1)

**Datasets:** NEMAR [nm000487](https://nemar.org/dataexplorer/detail?dataset_id=nm000487); OSF [2qzym](https://osf.io/2qzym/)

**Model file:** `data/paper_models/jacques_2026_concurrent_category_selective.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The eLife Reviewed Preprint v1, with the eLife assessment and the public reviews; full text extracted from the PDF.
- **supplement** (supplement; not read): The supplementary material the paper cites (Table S1, Figures S1-S7, supplementary results): the anatomical parcellation and further timing analyses. Not available as text; the stimulation procedure is in the main Methods.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000487, a derivative repackaging of the authors' OSF release: what the files hold and the sampling rates.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of NEMAR dataset nm000487: age at SEEG, sex, handedness, reference contact, sequence length, sampling rate and number of sequences per participant.

## Session structure

**SEEG recording during presurgical evaluation.** While implanted with depth electrodes for epilepsy surgery planning, the participant watches 70-s sequences of rapidly changing images, doing the fixation-cross color-change job during each. Participants saw between 2 and 8 or more sequences (2 for 69 of them, 4 for 55). The paper does not say whether the sequences were run in one sitting.

**Order of the parts:** fixed. Methods, Procedure: "Among the 140 participants, participants viewed either 2 sequences (69 participants), 3 sequences (6 participants), 4 sequences (55 participants), 5 sequences (1 participant), 6 sequences (3 participants), 8 or more sequences (6 participants)." There is one task, repeated as sequences of the same kind, so there is no order of parts to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | fast periodic visual stimulation sequences | modeled below: **Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces)** | 2 to 8 or more sequences of 70 s each, the number varying by participant. |

## Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces)

Photographs of objects flash up six per second at the center of the screen for about a minute, and every fifth one is a face. The participant keeps the eyes on a small black cross in the middle of the images and watches for the moments when it briefly turns red; nothing is asked about the images.

**In the study:** The only task of the study.

**In the dataset:** [nm000487](https://nemar.org/dataexplorer/detail?dataset_id=nm000487) `fpvsfaces`

### Relation to the catalog

**New variant of [Face Processing Task](../tasks/hedtsk_face_processing.md).** Faces are contrasted with non-face objects to locate face-selective cortex while a simple job keeps attention, which is the inclusion test of the Face Processing Task; the catalog's base form is respond_to_rule, as this model is since 2026-12-21. It is a new variant because the faces are not in blocks but inserted periodically into a rapid 6 Hz stream of objects (fast periodic visual stimulation, frequency tagging), the face-selective response is read out at the face frequency, and the cover job is on the fixation cross rather than a repetition detection on the images. No variant of the catalog has this form. Proposed variant name: Fast Periodic Visual Stimulation (faces among objects).

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Discussion, section 1: "observers perform an orthogonal task, are unaware of the periodicity of face stimulation and unable to determine it due to the rapid base stimulation rate."<br>The participant's instructed job is to fixate the cross at the center of the images and detect its brief color changes. Watching for and picking out a change is responding to a rule, so the game is respond_to_rule; the stream of objects and faces, whose responses the study measures, is the watched material and not a game. Recoded 2026-12-21 from experience_passively with this job as a combined respond_to_rule game, by the decided rule that a participant told to watch and pick out certain things plays respond_to_rule and the watched material is not a game (MODEL.md; Kay, 2026-12-21). |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Discussion, section 1: "observers perform an orthogonal task, are unaware of the periodicity of face stimulation and unable to determine it due to the rapid base stimulation rate."<br>The images are not to be judged; the paper does not treat them as competing with the cross. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Nothing announces a color change. |
| Rule: *Is something held in mind to compare against?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default)** | held in mind (differs) | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Each moment of the cross is judged on its own: black or red. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default)** | withhold on some (differs) | assumed | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>The paper does not say how a detection was reported; a press for each color change is assumed. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | stated | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Detect the color changes of the cross. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>The participants were instructed to detect the changes. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>The same job in every sequence. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-continuous">continuous</a>** | discrete trials (differs) | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>The cross is on screen throughout a sequence and changes at unannounced moments. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Brief changes of 500 ms in a 70 s sequence; how many is not stated. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>Something is asked of the participant (fixate the cross and detect its color changes), so the answer is not nothing_asked; no payment, reward or feedback is mentioned anywhere in the paper; the participants are patients taking part during their clinical evaluation. |
| Phases | none | none | inferred | Every sequence is of the same kind; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Procedure: "Participants viewed continuous sequences of natural images of objects" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a> | pictures, faces | stated | Methods, Stimuli: "Two hundred grayscale natural images of various non-face objects (from 14 non-face categories: cats, dogs, horses, birds, flowers, fruits, vegetables, houseplants, phones, chairs, cameras, dishes, guitars, lamps) and 50 grayscale natural images of faces were used"<br>Photographs of objects and animals are pictures; the photographs of faces are faces. The images are faded in and out by a sinusoidal contrast modulation at 6 Hz, but each cycle shows a new photograph, so this is a rapid stream of pictures rather than a flickering_pattern; the rate is given under settings. The fixation cross, whose color change is the target of the second job, is a fixation mark and is left out. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | social stimuli | stated | Methods, Stimuli: "50 grayscale natural images of faces"<br>Human faces are social stimuli; nothing about them is judged. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | inferred | Methods, HFB time-domain preprocessing: "This corresponds to 4 frames at 120Hz screen refresh rate"<br>The images are shown on a screen with a 120 Hz refresh rate. How the color changes of the fixation cross were reported (a button, a key, or not at all) is not stated, so no response device is listed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>** | fixed time trials, blocked trials (differs) | stated | Methods, Procedure: "Participants viewed continuous sequences of natural images of objects presented at a fast rate of 6 Hz"<br>Each 70-s sequence is an unbroken stream with no trial boundaries; faces and objects are mixed within it by a fixed periodic schedule, not by trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | inferred | Methods, Participants: "undergoing clinical intracerebral evaluation with depth electrodes (stereotactic electroencephalography or SEEG, Figure 1A ) for refractory partial epilepsy."<br>Methods, Procedure: "No participant had seizures in the 2 hours preceding the recordings."<br>The participants are patients implanted with depth electrodes during presurgical evaluation, whose seizures are being monitored, so the recordings were made on the hospital ward where they are under care. The paper does not name the room. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | inferred | Methods, Participants: "The study included 140 participants (71 females, mean age: 33.0±9.2 years; 123 right-handed, 3 ambidextrous) undergoing clinical intracerebral evaluation with depth electrodes (stereotactic electroencephalography or SEEG, Figure 1A ) for refractory partial epilepsy."<br>participants.tsv, rows sub-115, sub-125, sub-132: "sub-132	14	F	L" (source: dataset participants)<br>All participants have refractory partial epilepsy, a group defined by a diagnosis, so patients. The paper gives only the mean age and SD (33.0, 9.2), which spans young adults and adults. The paper gives no range; participants.tsv gives ages 14 to 56, with three participants aged 14, 15 and 16, so adolescents is added from the dataset file. |

### Settings and material

**Material:** Grayscale photographs of 200 non-face objects from 14 categories and of 50 faces, varying in size, viewpoint, lighting and background, shown at the center of the screen with a small black fixation cross on top.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 6 (stimulus onset asynchrony 167 ms) | images per s | stated | Methods, Procedure: "Participants viewed continuous sequences of natural images of objects presented at a fast rate of 6 Hz (i.e., stimulus onset asynchrony of 167ms) through sinusoidal contrast modulation." |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 6 (sinusoidal contrast modulation, one image per cycle) | Hz | stated | Methods, Procedure: "presented at a fast rate of 6 Hz (i.e., stimulus onset asynchrony of 167ms) through sinusoidal contrast modulation." |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 1.2 (a face as every 5th image) | Hz | stated | Methods, Procedure: "Images of faces appear periodically as every 5th stimulus, so that neural activity that is common to faces and nonface stimuli is manifested at 6 Hz and harmonics, while differential (i.e., selective) reliable activity to faces are expressed at 1.2 Hz (i.e., 6 Hz/5)"<br>The face frequency is the periodicity of the contrasting category within the stream. |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.2 (every 5th image a face, fixed position in the cycle) | proportion of images | stated | Methods, Procedure: "Images of faces appear periodically as every 5th stimulus"<br>The faces are not a response target, but they are the rare item of the stream, which this setting covers. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 70 (66 at full contrast plus 2 of fade-in and 2 of fade-out) | s per sequence | stated | Methods, Procedure: "A stimulation sequence lasted 70 s: 66 s of stimulation at full-contrast flanked by 2 s of fade-in and fade-out, where contrast gradually increased or decreased, respectively." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | full contrast, with contrast ramped up over the first 2 s and down over the last 2 s | contrast | stated | Methods, Procedure: "66 s of stimulation at full-contrast flanked by 2 s of fade-in and fade-out, where contrast gradually increased or decreased, respectively."<br>Methods, Stimuli: "Images were equalized for mean pixel luminance and contrast" |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 200 object images (14 categories) and 50 face images | images | stated | Methods, Stimuli: "Two hundred grayscale natural images of various non-face objects (from 14 non-face categories: cats, dogs, horses, birds, flowers, fruits, vegetables, houseplants, phones, chairs, cameras, dishes, guitars, lamps) and 50 grayscale natural images of faces were used"<br>Methods, Procedure: "All images were randomly selected from their respective categories (face and nonface), with the constrain that no image could be immediately repeated." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A sequence starts: images fade in over 2 s. | stated | Methods, Procedure: "A stimulation sequence lasted 70 s: 66 s of stimulation at full-contrast flanked by 2 s of fade-in and fade-out, where contrast gradually increased or decreased, respectively." |
| 2 | Grayscale photographs appear at the center of the screen six per second, each one fading in and out (sinusoidal contrast); every fifth image is a face and the rest are objects, animals or plants, drawn at random with no image repeated back to back. | stated | Methods, Procedure: "Participants viewed continuous sequences of natural images of objects presented at a fast rate of 6 Hz (i.e., stimulus onset asynchrony of 167ms) through sinusoidal contrast modulation."<br>Methods, Procedure: "Images of faces appear periodically as every 5th stimulus"<br>Methods, Procedure: "All images were randomly selected from their respective categories (face and nonface), with the constrain that no image could be immediately repeated." |
| 3 | Throughout the sequence the participant keeps the eyes on a small black cross at the center of the images and watches for it to turn red for half a second. | stated | Methods, Procedure: "During a sequence, participants were instructed to fixate a small black cross which was presented continuously at the center of the stimuli and to detect brief (500 ms) color-changes (black to red) of this fixation-cross." |
| 4 | After 66 s at full contrast the images fade out over 2 s, ending the 70-s sequence. The participant sees 2 to 8 or more sequences. | stated | Methods, Procedure: "Among the 140 participants, participants viewed either 2 sequences (69 participants), 3 sequences (6 participants), 4 sequences (55 participants), 5 sequences (1 participant), 6 sequences (3 participants), 8 or more sequences (6 participants)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Image category within the stream: face (every 5th image, 1.2 Hz), non-face object (the other images, 6 Hz base rate) | stated | Methods, Procedure: "Images of faces appear periodically as every 5th stimulus, so that neural activity that is common to faces and nonface stimuli is manifested at 6 Hz and harmonics, while differential (i.e., selective) reliable activity to faces are expressed at 1.2 Hz (i.e., 6 Hz/5)" |

| Measurement | Basis | Evidence |
|---|---|---|
| Face-selective high-frequency broadband (30-160 Hz) response at each SEEG contact: Z-score of the summed 1st-4th harmonics of 1.2 Hz against 25 neighbouring bins on each side, significant at Z &gt; 3.1 | stated | Abstract: "Face-selective high frequency broadband (30-160 Hz) neural activity is distributed across the VOTC"<br>Methods, HFB frequency-domain processing: "the FFT spectrum was cut into 4 segments centered at the face frequency and harmonics, from the 1st until the 4th (1.2 Hz until 4.8 Hz), and surrounded by 25 neighboring bins on each side"<br>Methods, HFB frequency-domain processing: "A contact was considered as showing a faceselective response in HFB if the Z-score at the frequency bin of face stimulation exceeded 3.1" |
| Face-selective amplitude at each face-selective contact: sum of the baseline-subtracted amplitudes at the 1st-14th harmonics of 1.2 Hz, excluding 6 and 12 Hz | stated | Methods, Quantification of response amplitudes: "at the face frequency from the 1st until the 14th harmonic (1.2 Hz until 16.8 Hz), excluding the 5th and 10th harmonics (6 Hz and 12 Hz) that coincided with the base frequency" |
| Proportion of face-selective contacts by region and hemisphere, and the share of face-exclusive contacts (face-selective with no significant response at 6 Hz) | stated | Results: "The proportion of faceselective contacts was significantly larger in the right (6.5%, 234/3598) than in the left hemisphere"<br>Results: "Face-exclusive contacts composed 38% of all face-selective contacts (169/444)" |
| General visual response at 6 Hz and harmonics, and the face-selectivity index (face-selective relative to overall visual response) | stated | Results, Increase in selectivity: "that reflects the magnitude of the face-selective response relative to the overall visual responsiveness of the cortex around the recording contact." |
| Time course of the face-selective response after each face (6 Hz response filtered out): onset and offset latency, temporal overlap and correlation between regions | stated | Results, Concurrent face-selective activity across VOTC: "Timing was characterized by 4 parameters: (1) latency of response onset and (2) offset, as well as (3) response overlap and (4) response correlation across VOTC regions" |
| Functional connectivity between face-selective regions: lagged correlation of single-trial face-selective amplitude | stated | Results, Concurrent functional connectivity between face-selective regions: "we estimated the functional connectivity between pairs of main face-selective regions (IOG, latFG, antFG+) by correlating single-trial face-selective amplitude measured in different VOTC regions" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Discussion: "Faces are used as the key target category for visual recognition"<br>The study measures face-selective neural activity as the marker of visual recognition of faces. |
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Title: "supports a nonhierarchical view of human visual recognition" |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Discussion, section 1: "supporting an initial fast feedforward sweep of activity for rapid face categorization"<br>The face-selective response is read as the neural categorization of an image as a face, without an explicit categorization response. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Methods, Procedure: "to detect brief (500 ms) color-changes (black to red) of this fixation-cross."<br>The cover job asks for watching the fixation cross for rare brief changes over 70 s; this belongs to the combined job, not to the images. |

### Participants and recording

**Participants:** n = 140. 140 patients with refractory partial epilepsy undergoing presurgical SEEG evaluation (71 female; mean age 33.0, SD 9.2 years; 123 right-handed, 3 ambidextrous), each with at least one electrode in the ventral occipito-temporal cortex. The dataset participants.tsv gives ages 14 to 56 and a different handedness breakdown (see notes).

**Recorded:** SEEG (intracerebral depth electrodes, 5-15 contacts each; 11121 contacts in the ventral occipito-temporal cortex across participants; sampled at 500 or 512 Hz)

### Game model limits

Respond under a rule describes the job on the fixation cross. The defining design of this task - a face inserted as every fifth image of a 6 Hz stream so that the face response is tagged at 1.2 Hz - is the watched material and is said only by the settings presentation_rate and stimulus_frequency. The paper gives little about the detection job itself (how it was reported, how many changes, performance).

### Notes

Not stated in the paper: how the fixation-cross color changes were reported (button or not), how many changes a sequence held and when, the detection performance, the screen size and viewing distance, the image size, whether the sequences of one participant were run in one sitting, payment, and practice. The paper says the HFB onset was shifted by 33 ms to allow for the sinusoidal fade-in of each image. The supplement (Table S1, Figures S1-S7) was not available as text. The Figure 1B caption (paper line 83) says a sequence lasts 65 s and gives the face interval as 0.835 s; the Methods (line 301) say 70 s, of which 66 s at full contrast, and the analysis window is 79 face cycles, about 65.8 s (line 329). Dataset files that differ from the paper: (1) participants.tsv lines 2-3 (sub-001, sub-002) give a sequence_length of 50 s, where the paper says a sequence lasted 70 s; (2) participants.tsv has 123 R, 13 L, 4 n/a and no A in the handedness column (n/a at lines 47, 48, 58, 129), where the paper reports 123 right-handed and 3 ambidextrous; (3) README.md line 7 and participants.tsv (lines 5, 8, 70: sub-004, sub-007, sub-069) give 3 files sampled at 256 Hz, where the paper says recordings were sampled at 500 or 512 Hz; (4) README.md line 3 and dataset_description.json line 2 date the paper 2025, where the Reviewed Preprint is dated January 22, 2026. participants.tsv agrees with the paper on 140 participants, 71 female, mean age (32.99) and the number of sequences per participant (69, 6, 55, 1, 3 and 6); it adds an age range of 14 to 56 that the paper does not give. Timing: stimulus duration 500 ms (color change of the fixation cross, second job).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces): 1 answers are still `assumed`
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces): 5 differences from the base form of hedtsk_face_processing
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces):   rule reference: 'none', catalog 'held_in_mind'
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces):   rule response_demand: 'always_respond', catalog 'withhold_on_some'
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces):   rule temporal_structure: 'continuous', catalog 'discrete_trials'
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces):   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'keys_or_buttons']
- Fast periodic visual stimulation with faces every fifth image (dataset label fpvsfaces):   facet trial_structure: ['continuous_recording'], catalog ['blocked_trials', 'fixed_time_trials']
