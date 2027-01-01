# Zhang et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Zhang, G., Zhou, M., Zhen, S., Tang, S., Li, Z., &amp; Zhen, Z. (2025). A large-scale MEG and EEG dataset for object recognition in naturalistic scenes. Scientific Data, 12, 857.

**Paper:** DOI [10.1038/s41597-025-05174-7](https://doi.org/10.1038/s41597-025-05174-7); [full text read](https://doi.org/10.1038/s41597-025-05174-7)

**Datasets:** NEMAR [on005810](https://nemar.org/dataexplorer/detail?dataset_id=on005810); OpenNeuro [ds005810](https://openneuro.org/datasets/ds005810); NEMAR [on005811](https://nemar.org/dataexplorer/detail?dataset_id=on005811); OpenNeuro [ds005811](https://openneuro.org/datasets/ds005811)

**Model file:** `data/paper_models/zhang_2025_large_scale_meg.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published data descriptor (Scientific Data 12, 857); full text extracted from the PDF, and the page with Figure 1 looked at.
- **nod fmri paper** (paper; not read): The descriptor of the earlier fMRI experiment on the same participants and images (Gong et al. 2023, Scientific Data 10, 559), which the paper extends. Not read and not used.
- **task code** (task code; not read): The code of the experimental design, which the paper says is at https://github.com/BNUCNL/NaturalVisionProject. Not read and not used.

## Session structure

**MEG sessions, nine participants.** Four MEG sessions of the animacy judgment, 4000 images in all.

**Order of the parts:** not stated. Methods, MEG experiment: "Among the 30 participants, 9 completed 4 MEG sessions, each viewing a total of 4000 unique images (four images/category)." Methods, MEG experiment: "These four sessions comprised ses-ImageNet01 (2 runs), ses-ImageNet02 (2 runs), ses-ImageNet03 (8 runs), and ses-ImageNet04 (8 runs)." One task, repeated in every run. How the images were ordered within and across runs is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | animacy judgment of images | modeled below: **Animacy judgment of naturalistic images** | 20 runs of 200 trials: 2, 2, 8 and 8 runs in the four sessions. |

**MEG session, 21 participants.** One MEG session of the animacy judgment, 1000 images.

**Order of the parts:** not stated. Methods, MEG experiment: "The remaining 21 participants completed only 1 MEG session, namely ses-ImageNet01 (5 runs), and each viewed 1000 unique images (one image/category)." One task, repeated in every run. How the images were ordered within and across runs is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | animacy judgment of images | modeled below: **Animacy judgment of naturalistic images** | 5 runs of 200 trials. |

**EEG sessions, nine participants.** Four EEG sessions of the animacy judgment, 4000 images in all.

**Order of the parts:** not stated. Methods, EEG experiment: "Among the 19 participants, 9 completed 4 EEG sessions (ses-ImageNet01-04)," Methods, EEG experiment: "each consisting of eight runs and 4,000 unique images (four images/category) viewed per participant." One task, repeated in every run. How the images were ordered within and across runs is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | animacy judgment of images | modeled below: **Animacy judgment of naturalistic images** | 8 runs of 125 trials in each session. |

**EEG sessions, ten participants.** Two EEG sessions of the animacy judgment, 2000 images in all.

**Order of the parts:** not stated. Methods, EEG experiment: "The remaining 10 participants completed 2 EEG sessions (ses-ImageNet01-02), also with eight runs per session and 2,000 unique images (two images/category) viewed per participant." One task, repeated in every run. How the images were ordered within and across runs is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | animacy judgment of images | modeled below: **Animacy judgment of naturalistic images** | 8 runs of 125 trials in each session. |

**structural MRI.** A structural image of the head for every participant; nothing to do.

**Order of the parts:** not stated. Methods, MEG experiment: "Additionally, we also collected MRI structural images for each participant to facilitate source localization of MEG signals." When the image was taken relative to the MEG and EEG sessions is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | structural MRI | not modeled here | A measurement, not a task. |

## Animacy judgment of naturalistic images

Photographs of objects in natural scenes appear one after another, each for 0.8 seconds, followed by a fixation cross. For each photograph the participant presses a button to say whether the object in it is animate or not. No photograph is repeated within the MEG or within the EEG experiment.

**In the study:** NOD-MEG (30 participants) and NOD-EEG (19 of the same participants). The job, the images and the trial are the same; the display, the length of a run and the number of sessions differ.

**In the dataset:** [on005810](https://nemar.org/dataexplorer/detail?dataset_id=on005810) `ImageNet`, [on005811](https://nemar.org/dataexplorer/detail?dataset_id=on005811) `ImageNet`

### Relation to the catalog

**New task.** No catalog task asks for the category of a pictured object. Nearest by game is the Face Processing Task (hedtsk_face_processing), whose forms with a judgment on each face are the same game with the same kind of answer, but its material is faces and its comparison is faces against other images or face against face. The Rapid Serial Visual Presentation Task has a form about scene categories, but it is a fast stream with a target to detect. The Picture Naming Task shows pictures of objects but asks for their names. A general catalog task would be the classification of pictured objects or scenes by an instructed category.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | stated | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Methods, EEG experiment: "Consistent with the MEG experiment, participants were required to press a button to indicate whether the presented object was animate."<br>Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>On each picture the participant works out, from the picture and what they know of the object, whether the object is animate. That is a judgment by an instructed rule on every item, so the game is this one although the study is after the brain responses to the 1000 object categories and uses the judgments only to check engagement. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, MEG experiment: "Each trial of NOD-MEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>One picture is shown alone, and nothing in the description calls for a different answer. The scene around the object is part of the photograph and is not said to compete. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Fig. 1 caption: "(b) In the experiments, an image was presented for 0.8 seconds, followed by a fixation cross for 0.7 seconds, with a jitter of ± 0.2 seconds."<br>The trial is a picture and then a fixation cross; the cross says nothing about the next picture. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>The answer depends on the present picture alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>The usage notes say that the participant actively indicates animate or inanimate for each image, which is an answer on every trial. The methods sentence could also be read as one button pressed only for animate objects, which would be withhold_on_some; the paper names no buttons, and the task code or the recorded responses would settle it. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | stated | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>The answer is which of two categories the object belongs to. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Methods, EEG experiment: "Consistent with the MEG experiment, participants were required to press a button to indicate whether the presented object was animate."<br>The same question is asked in every run of both experiments; no other rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, MEG experiment: "Each trial of NOD-MEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>Methods, EEG experiment: "Each trial of NOD-EEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>Every picture is answered by its category, so every picture calls for the main response. The share of pictures with an animate object is not given. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>The answer is one of two allowed ones, animate or inanimate. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>One answer for each picture. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>An answer given by button on every picture has to be explained before the first one; the instructions themselves are not quoted. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Participants are asked to judge the pictures; nothing is described as won or lost. |
| Phases | none | inferred | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Methods, EEG experiment: "Consistent with the MEG experiment, participants were required to press a button to indicate whether the presented object was animate."<br>The same job runs throughout; no phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, MEG experiment: "Participants viewed the visual stimuli on the projection screen via a mirror reflection." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | stated | Methods, Stimuli: "a three-stage procedure was utilized to select 60,000 candidate stimuli from ImageNet Large Scale Visual Recognition Challenge 2012 (ILSVRC2012)"<br>Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Photographs from a set labelled by the object they show, and the question is about the object. The value scenes, a photograph of a place, was left out: the paper calls the images naturalistic scenes, but they were chosen by object category and not as places. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | stated | Methods, MEG experiment: "projected onto a screen with a resolution of 1024 × 768 pixels via a DLP projector"<br>Methods, EEG experiment: "displayed on a screen with a resolution of 1440 × 960 pixels"<br>Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>A projected image seen in a mirror (MEG) and a screen (EEG) are both the same value. The kind of button is not given. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | inferred | Methods, MEG experiment: "Each trial of NOD-MEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>Methods, EEG experiment: "Each trial of NOD-EEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>The program sets the length of the picture and of the fixation period, so the trials move on whether or not the participant answers. Whether a late answer was discarded is not stated, so deadline_trials is not listed; nor is it stated how animate and inanimate objects were ordered, so interleaved_trials is not listed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | inferred | Methods, Participants: "A total of 30 healthy participants (18 females, mean age ± standard deviation [SD], 21.23 ± 1.98 years) took part in the NOD-MEG experiment."<br>The mean age and its spread put the participants between about 18 and 30. |

### Settings and material

**Material:** Up to 57,000 colour photographs from ImageNet (ILSVRC2012), each showing an object of one of 1000 categories in a natural scene, near square, shown at 600 x 600 pixels (16 degrees of visual angle).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200 in an MEG run; 125 in an EEG run | trials | stated | Methods, MEG experiment: "Each run of the experiment consisted of 200 trials, lasting approximately 390 seconds."<br>Methods, EEG experiment: "Each run of the experiment consisted of 125 trials, lasting approximately 190 seconds." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | MEG: 4000 (9 participants) or 1000 (21 participants); EEG: 4000 (9 participants) or 2000 (10 participants) | images per participant | stated | Methods, MEG experiment: "Among the 30 participants, 9 completed 4 MEG sessions, each viewing a total of 4000 unique images (four images/category)."<br>Methods, MEG experiment: "The remaining 21 participants completed only 1 MEG session, namely ses-ImageNet01 (5 runs), and each viewed 1000 unique images (one image/category)."<br>Methods, EEG experiment: "each consisting of eight runs and 4,000 unique images (four images/category) viewed per participant."<br>Methods, EEG experiment: "The remaining 10 participants completed 2 EEG sessions (ses-ImageNet01-02), also with eight runs per session and 2,000 unique images (two images/category) viewed per participant."<br>No image is repeated within an experiment. The images come from 1000 object categories, one to four images from each. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 390 in an MEG run; about 190 in an EEG run | seconds | stated | Methods, MEG experiment: "Each run of the experiment consisted of 200 trials, lasting approximately 390 seconds."<br>Methods, EEG experiment: "Each run of the experiment consisted of 125 trials, lasting approximately 190 seconds." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | MEG: 4 (9 participants) or 1 (21 participants); EEG: 4 (9 participants) or 2 (10 participants) | sessions | stated | Methods, MEG experiment: "Among the 30 participants, 9 completed 4 MEG sessions, each viewing a total of 4000 unique images (four images/category)."<br>Methods, MEG experiment: "The remaining 21 participants completed only 1 MEG session, namely ses-ImageNet01 (5 runs), and each viewed 1000 unique images (one image/category)."<br>Methods, EEG experiment: "Among the 19 participants, 9 completed 4 EEG sessions (ses-ImageNet01-04),"<br>Methods, EEG experiment: "The remaining 10 participants completed 2 EEG sessions (ses-ImageNet01-02), also with eight runs per session and 2,000 unique images (two images/category) viewed per participant."<br>The number of sessions; how long a session lasted is not given. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A photograph of an object in a natural scene appears on the screen for 0.8 seconds. | stated | Methods, MEG experiment: "Each trial of NOD-MEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>Methods, EEG experiment: "Each trial of NOD-EEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms." |
| 2 | The participant decides whether the object is animate and presses a button to say so. | stated | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Methods, EEG experiment: "Consistent with the MEG experiment, participants were required to press a button to indicate whether the presented object was animate."<br>Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate" |
| 3 | A fixation cross is shown for 0.5 to 0.9 seconds, and then the next photograph appears. | inferred | Fig. 1 caption: "(b) In the experiments, an image was presented for 0.8 seconds, followed by a fixation cross for 0.7 seconds, with a jitter of ± 0.2 seconds."<br>Methods, MEG experiment: "Each trial of NOD-MEG lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 ± 200 ms."<br>The range is worked out from the mean and the spread the paper gives. |
| 4 | The run goes on in this way for 200 photographs in the MEG and 125 in the EEG. | stated | Methods, MEG experiment: "Each run of the experiment consisted of 200 trials, lasting approximately 390 seconds."<br>Methods, EEG experiment: "Each run of the experiment consisted of 125 trials, lasting approximately 190 seconds." |
| 5 | The participant does 5 or 20 runs in the MEG, and those who also took part in the EEG do 16 or 32 runs there, spread over one to four sessions. | inferred | Methods, MEG experiment: "These four sessions comprised ses-ImageNet01 (2 runs), ses-ImageNet02 (2 runs), ses-ImageNet03 (8 runs), and ses-ImageNet04 (8 runs)."<br>Methods, MEG experiment: "The remaining 21 participants completed only 1 MEG session, namely ses-ImageNet01 (5 runs), and each viewed 1000 unique images (one image/category)."<br>Methods, EEG experiment: "Among the 19 participants, 9 completed 4 EEG sessions (ses-ImageNet01-04),"<br>Methods, EEG experiment: "each consisting of eight runs and 4,000 unique images (four images/category) viewed per participant."<br>Methods, EEG experiment: "The remaining 10 participants completed 2 EEG sessions (ses-ImageNet01-02), also with eight runs per session and 2,000 unique images (two images/category) viewed per participant."<br>The totals are added up from the runs per session. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Category of the object: 1000 ImageNet categories, with one, two or four images of each per participant | stated | Methods, MEG experiment: "Among the 30 participants, 9 completed 4 MEG sessions, each viewing a total of 4000 unique images (four images/category)."<br>Methods, MEG experiment: "The remaining 21 participants completed only 1 MEG session, namely ses-ImageNet01 (5 runs), and each viewed 1000 unique images (one image/category)."<br>Methods, EEG experiment: "The remaining 10 participants completed 2 EEG sessions (ses-ImageNet01-02), also with eight runs per session and 2,000 unique images (two images/category) viewed per participant." |
| Animacy of the object: animate or inanimate, which sets the correct answer | inferred | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>Technical Validation, Recognition accuracy: "The average recognition accuracy for all participants was 83.69%, with no recognition accuracy lower than 70% in all sessions (Fig. 5a)."<br>The judgments are scored for accuracy, so each image has a correct answer. The paper does not say how the images were labelled for animacy and reports no comparison of animate with inanimate images. |
| Face or object in the image, labelled afterwards by a program | stated | Technical Validation, Temporal dynamics of face representation: "To this end, we first used InsightFace48 to label the stimuli image set into face or object categories." |
| Recording method: MEG or EEG, on the same images and, for 19 participants, the same people | stated | Methods, Stimuli: "Both the NOD-MEG and NOD-EEG experiments used the same stimuli as the NOD-fMRI data."<br>Methods, Participants: "Among them, 19 participants (8 females, mean age ± SD, 21.26 ± 2.00 years) were involved in the NOD-EEG experiment." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy of the animacy judgments for each participant and session, as a check of engagement | stated | Technical Validation, Recognition accuracy: "the recognition accuracy for each participant in each session was calculated to evaluate their task engagement"<br>Technical Validation, Recognition accuracy: "The average recognition accuracy for all participants was 83.69%, with no recognition accuracy lower than 70% in all sessions (Fig. 5a)." |
| How well the MEG or EEG pattern over the occipitotemporal sensors at each time point tells faces from objects (decoding accuracy) | stated | Technical Validation, Temporal dynamics of face representation: "we constructed a linear support vector machine (SVM) with the spatiotemporal patterns from occipitotemporal sensors at each time point as the input to perform face versus object decoding" |
| How alike the dissimilarities among the 1000 categories are in MEG, EEG and the earlier fMRI, at each time point | stated | Technical Validation, M/EEG-fMRI fusion analysis: "The Spearman correlation coefficients between the RDMs from fMRI, MEG, and EEG were computed at each time point to reveal the temporal dynamics of VTC processing naturalistic stimuli" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Abstract: "We believe that the NOD dataset will serve as a valuable resource for advancing our understanding of the cognitive and neural mechanisms underlying object recognition."<br>The object has to be recognized from the photograph before it can be judged, and recognition is what the authors study. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Usage Notes: "the task in NOD asked participants to actively indicate whether each presented image was animate or inanimate"<br>Each object is put into one of two broad categories. |
| [Semantic knowledge](../processes/language_comprehension_and_production.md#hed-semantic-knowledge) | coder | Methods, MEG experiment: "In the experiment, participants were asked to press a button to indicate whether the object presented in the image was animate."<br>Whether a thing is animate is known about it, not seen as a visual feature. |

### Participants and recording

**Participants:** n = 30. 30 healthy participants in the MEG experiment (18 females, mean age 21.23 years, SD 1.98); 19 of them (8 females, mean age 21.26 years, SD 2.00) also in the EEG experiment. All had normal or corrected-to-normal vision and no history of psychiatric or neurological disorders, and all had taken part in the earlier fMRI experiment.

**Recorded:** MEG (275-channel CTF whole-head system, 3 channels not used, 1200 Hz), EEG (64 channels, NeuroScan, 500 Hz), Structural MRI (T1w, 3 T)

### Game model limits

The answers describe the animacy judgment, which the study uses only to check engagement. What it is after, the brain responses to 1000 object categories, is said only in the manipulations and the measurements.

### Notes

Timing: each trial lasted approximately 1500 ms, with the stimulus presented for 800 ms, followed by a variable fixation period of 700 +/- 200 ms, in both experiments. Figure 1b shows the picture with ON 0.8 s and OFF 0.7 +/- 0.2 s; it shows no response screen, no cue and no feedback, and the figure legend, not the methods, says that the fixation period holds a cross. Familiarity: the participants had seen the same images in the earlier NOD-fMRI experiment, and 19 of them judged images in both the MEG and the EEG experiment; the usage notes warn that the later MEG and EEG recordings may show familiarity and repetition effects. Lengths that do not add up: 200 trials of about 1.5 s are 300 s, but an MEG run is said to last about 390 s; what fills the rest is not said. The EEG run does add up. Not stated: the wording of the instructions, whether there was one button or two and which hand, any time limit for an answer, whether speed was asked for, how animacy was defined and labelled, the share of animate images, the order of the images, whether the gaze was to be held, practice, feedback, breaks, payment, whether the MEG or the EEG came first and how long after the fMRI.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Animacy judgment of naturalistic images: 2 answers are still `assumed`
