# Kochi et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Kochi, R., Kanno, A., Uda, H., Hatano, K., Endo, H., Cools, M., Rothermel, R., Luat, A. F., &amp; Asano, E. (2026). Whole-Brain Dynamic Causal Tractography Atlas of Auditory and Visual Speech Networks Derived From Intracranial Neurophysiologic Data. Neurology, 106(2), e214448.

**Paper:** DOI [10.1212/WNL.0000000000214448](https://doi.org/10.1212/WNL.0000000000214448); [full text read](https://doi.org/10.1212/WNL.0000000000214448)

**Datasets:** NEMAR [on006233](https://nemar.org/dataexplorer/detail?dataset_id=on006233); OpenNeuro [ds006233](https://openneuro.org/datasets/ds006233)

**Model file:** `data/paper_models/kochi_2026_whole_brain_dynamic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper (Neurology 2026); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the published paper (eFigures 1-12, eTables 1-2: patient flow, demographics, electrode coverage, tract templates; videos); not available here.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of dataset on006233 (OpenNeuro ds006233): participant count, event codes and reference.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json of dataset on006233: dataset name and authors.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of dataset on006233: age, sex and handedness of 108 participants; checked against the paper.

**Tasks modeled:** Picture naming, Auditory naming

## Session structure

**extraoperative iEEG monitoring stay.** Each patient, with implanted intracranial electrodes, undergoes video-iEEG monitoring. During this stay the patient does the auditory naming task, the picture naming task or both, and clinical electrical stimulation mapping is done.

**Order of the parts:** not stated. Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center" Methods, iEEG: "After electrode placement, patients underwent video-iEEG monitoring using the Nihon Kohden system" Results, Patient profiles on response time: "Of these, 119 completed the auditory naming task, 108 completed the picture naming task, and 102 completed both." Methods, Stimulation: "We performed stimulation mapping using 50-Hz pulse trains through adjacent electrode pairs." The paper does not say in which order the two naming tasks and stimulation mapping were done, or on which days.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | auditory naming task, recorded with iEEG | modeled below: **Auditory naming** | 119 of 125 patients; up to 100 prompts. |
| 2 | picture naming task, recorded with iEEG | modeled below: **Picture naming** | 108 of 125 patients; up to 60 pictures. 102 patients did both tasks. |
| 3 | electrical stimulation mapping while answering wh-questions or naming objects | not modeled here | Clinical procedure; not in the dataset and not modeled here. |

## Picture naming

The patient, a person with epilepsy and implanted electrodes, sees a grayscale picture of an object, such as a cat, on a monitor and names it aloud. The picture stays on the screen until the patient starts to answer.

**In the study:** One of the two naming tasks recorded with intracranial EEG during extraoperative monitoring; 108 of the 125 patients completed it.

**In the dataset:** [on006233](https://nemar.org/dataexplorer/detail?dataset_id=on006233) (no task label)

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** The job is the standard one: name a pictured object aloud, with naming latency measured. The computed differences are the pacing (the picture stays on until the patient answers, where the catalog's base form is coded as fixed-time trials) and the clinical setting of an intracranial recording; neither changes what the patient does, so the task is not taken as a variant.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Each picture is a stimulus and the patient applies one instructed job to it, say its name, with no material studied earlier and nothing to work out over several steps; that is Respond based on rules, as the catalog models picture naming. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Each trial presents one item to name; nothing is presented that favours a different answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | No cue or warning before a picture is described; the paper says only that images were shown. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The answer depends on the item in front of the patient and general knowledge, not on anything studied earlier in the task. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>A spoken answer is asked for on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The patient names each pictured object, such as a cat, aloud: the rule asks which thing the picture shows, by name. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods, Tasks: "Patients performed auditory and picture naming tasks."<br>Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The patients performed a naming task whose job, name the item aloud, they must have been told; the paper does not give the instructions. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The same job holds on every trial; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Methods, Tasks: "Response time was measured from stimulus to response onset. Trials without appropriate responses were excluded."<br>README.md, line 3: "contains intracranial EEG recordings from 108 individuals who performed an picture‑naming task" (source: dataset readme)<br>README.md, line 7: "501 – response onset" (source: dataset readme)<br>Up to 60 pictures are shown one at a time, each named aloud, and trials are excluded one by one, so the task is a series of discrete trials. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Every item calls for the main response, a spoken name. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The answer is asked aloud on every trial, so the participant knew of it; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned. |
| Phases | none | none | assumed | No practice or other phase is described for the task; it is a single series of naming trials. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The pictures are seen on a monitor. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | pictures | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>The material is grayscale images of nameable things. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | computer screen, microphone | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset."<br>The images are shown on a monitor and the spoken answers are recorded with a microphone, which marks response onset. The photosensor only marks stimulus timing for the recording and is not part of what the patient uses. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials (differs) | inferred | Discussion: "In picture naming, visual stimuli remained present until response onset, producing sustained high-gamma activity in bilateral occipital regions."<br>Methods, Tasks: "Response time was measured from stimulus to response onset. Trials without appropriate responses were excluded."<br>The picture stays on until the patient starts to answer, so a trial lasts until the patient responds. How the next picture is started, and after how long, is not stated. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | inferred | Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>Methods, iEEG: "After electrode placement, patients underwent video-iEEG monitoring using the Nihon Kohden system"<br>The task was done by patients with implanted electrodes during extraoperative video-iEEG monitoring at a hospital; the paper does not describe the room, but the patients were under care in the monitoring unit. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results, Patient profiles on response time: "We found 125 eligible patients (age 5–49 years; 61 female patients"<br>Methods, Participants: "native English speakers aged 4 years or older completing"<br>Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>The paper gives ages 5 to 49 years for all 125 patients, which spans the children, adolescent, young adult and adult ranges; every participant is a patient with focal epilepsy. The paper does not give the age range of the subset who did this task. |

### Settings and material

**Material:** Up to 60 grayscale images of nameable objects and animals (the paper's example is a cat), shown one at a time on a monitor.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 60 | trials (pictures) | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient, with implanted intracranial electrodes, is recorded during extraoperative video-iEEG monitoring. | stated | Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>Methods, iEEG: "After electrode placement, patients underwent video-iEEG monitoring using the Nihon Kohden system" |
| 2 | A grayscale picture of an object is shown on a monitor. | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud." |
| 3 | The patient names the object aloud; a microphone records the answer. | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud."<br>Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset." |
| 4 | The picture stays on until the patient starts to answer. | stated | Discussion: "In picture naming, visual stimuli remained present until response onset, producing sustained high-gamma activity in bilateral occipital regions." |
| 5 | Up to 60 pictures are named in this way. | stated | Methods, Tasks: "In the picture task, up to 60 grayscale images ... were shown on a monitor, and patients named each aloud." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task; response time varies from trial to trial and is analyzed by sorting each patient's trials into 6 speed categories, which is a measure, not a manipulation. | inferred | Methods, Neural correlates of within-individual variability in response times: "trials were sorted by response time into 6 categories to control for interpatient variability."<br>The paper compares no conditions of the picture task; its analyses relate brain activity to time in the trial, response speed, patient characteristics and stimulation results. |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time, from picture onset to the onset of the spoken answer | stated | Methods, Tasks: "Response time was measured from stimulus to response onset. Trials without appropriate responses were excluded." |
| Whether the answer was appropriate (trials without an appropriate response were excluded) | stated | Methods, Tasks: "Response time was measured from stimulus to response onset. Trials without appropriate responses were excluded." |
| Intracranial high-gamma (70-110 Hz) amplitude aligned to stimulus onset and response onset, and its coactivation between regions joined by a white matter tract | stated | Methods, Time-frequency analysis: "We analyzed high-gamma (70–110 Hz) amplitude using a bipolar montage"<br>Methods, Time-frequency analysis: "iEEG traces were aligned to stimulus onset, stimulus offset, and response onset in the auditory task, and to stimulus and response onsets in the picture task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Abstract, Discussion: "Rapid visual object recognition seems to rely on early occipito-temporal coactivation with minimal Broca area involvement."<br>The authors relate fast picture naming to rapid visual object recognition. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | authors | Discussion: "coactivation involving these regions likely reflects lexical retrieval processes."<br>Discussion: "such as perception, semantic analysis, lexical retrieval, and articulation"<br>For picture naming the authors take coactivation of left posterior fusiform, inferior temporal and precentral regions to reflect lexical retrieval. The authors name lexical retrieval among the naming stages that the white matter pathways support. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Discussion: "such as perception, semantic analysis, lexical retrieval, and articulation"<br>Discussion: "suggesting that these late dynamics reflect speech initiation networks."<br>The authors name articulation as a naming stage and relate coactivation before the response to speech initiation. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | catalog |  |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 108. 108 of 125 patients with drug-resistant focal epilepsy undergoing extraoperative intracranial EEG at Detroit Medical Center, native English speakers aged 4 years or older; the whole group was 5-49 years old with 61 females. Patients with hearing or visual impairments, major brain malformations, previous epilepsy surgery or right-hemispheric language dominance were excluded. 102 patients did both naming tasks.

**Recorded:** Intracranial EEG from platinum disk or depth electrodes placed intracranially, video-iEEG monitoring with a Nihon Kohden system, 1000 Hz sampling; only artifact-free nonepileptic sites analyzed, Microphone and photosensor signals marking stimulus onset and response onset; 8,515 artifact-free nonepileptic sites analyzed for picture naming

### Notes

The paper's Methods give the picture task in two sentences and refer to its references 7 and 10 for details, which were not read; the supplement (eFigure 1, eTables 1-2: patient flow and demographics) was not available. The paper does not state the instructions, any practice, whether speed was stressed, the size or source of the pictures, how long the gap between trials was or how the next picture was started, the age range or sex counts of the 108 picture-naming patients, or the order of the two naming tasks. That the picture stays on until the answer comes from the Discussion. Electrical stimulation mapping (50-Hz trains through adjacent electrode pairs, during which patients answered wh-questions or named objects) is reported in the paper and used for its symptom maps, but it is not in the dataset and is given no task entry here; the paper refers to its earlier publications for the details. Dataset files against the paper: README.md line 5 says each EDF file is tagged for the 'auditory naming task', while README.md line 3, dataset_description.json line 2 and the paper's counts (108 picture-naming patients) make this the picture-naming dataset; the event codes (401 stimulus onset, 501 response onset, no offset code) fit picture naming, whose response time the paper measures from stimulus onset. README.md line 10 cites the paper under another title ('Naming is Shaped by Early Facilitative and Late Compensatory Neural Interactions: An Intracranial Study of 125 Patients') rather than the published Neurology title. participants.tsv has 108 rows, which agrees with the paper's 108; its ages run 5-49 years (the paper gives 5-49 for all 125), 52 are female, 8 left-handed and 1 'Ambidextrous', a value participants.json does not define; the paper gives no sex or handedness counts for this subset. Timing: stimulus duration until response onset the picture stays on until the patient starts to speak.

## Auditory naming

The patient hears a short spoken question, such as 'What flies in the sky?', and answers aloud with a brief noun naming the thing described.

**In the study:** The other naming task recorded with intracranial EEG during extraoperative monitoring; 119 of the 125 patients completed it. Its data are in OpenNeuro ds006234, which is not on NEMAR, so this entry links to no dataset.

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** Naming to a spoken description instead of to a picture, as in hed-task data/paper_models/kanno_2025_dynamic_causal_tractography.json for the same laboratory's task; no variant of the catalog task has spoken descriptions, and the catalog has no separate auditory naming task.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Each spoken prompt is a stimulus and the patient applies one job to it, name what is described, with no material studied earlier; that is Respond based on rules, as for picture naming. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Each trial presents one item to name; nothing is presented that favours a different answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | No cue or warning before a spoken prompt is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>The answer depends on the item in front of the patient and general knowledge, not on anything studied earlier in the task. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>A spoken answer is asked for on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Each spoken prompt describes a thing (what flies in the sky) and the patient answers with a noun naming it; the description stands in for the picture of picture naming, so the rule asks which thing is meant, by name. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods, Tasks: "Patients performed auditory and picture naming tasks."<br>Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>The patients performed a naming task whose job, name the item aloud, they must have been told; the paper does not give the instructions. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>The same job holds on every trial; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset."<br>Up to 100 spoken prompts are given, each with its own stimulus offset, response onset and response time, so the task is a series of discrete trials. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Every item calls for the main response, a spoken name. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>The answer is asked aloud on every trial, so the participant knew of it; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned. |
| Phases | none | none | assumed | No practice or other phase is described for the task; it is a single series of question-answer trials. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Discussion: "In auditory naming, patients heard speech only during stimulus presentation, with no auditory input during later stages."<br>The prompts are heard. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | pictures (differs) | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Each prompt is a spoken question, a short sentence, which is text in its spoken form. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | computer screen, microphone (differs) | assumed | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset."<br>The spoken answers are recorded with a microphone, which the paper states. How the prompts were played is not stated in this paper, and timed playback with marked onset and offset fits headphones as well as a loudspeaker; the loudspeaker is assumed from the same laboratory's task as modeled in kanno_2025_dynamic_causal_tractography.json, not from a statement here. |
| Facet: Trial structure | **none** | fixed time trials (differs) | assumed | This paper does not say how the next prompt was started or how long the gap was; no value is given rather than guessing. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | inferred | Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>Methods, iEEG: "After electrode placement, patients underwent video-iEEG monitoring using the Nihon Kohden system"<br>The task was done by patients with implanted electrodes during extraoperative video-iEEG monitoring at a hospital; the paper does not describe the room, but the patients were under care in the monitoring unit. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results, Patient profiles on response time: "We found 125 eligible patients (age 5–49 years; 61 female patients"<br>Methods, Participants: "native English speakers aged 4 years or older completing"<br>Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>The paper gives ages 5 to 49 years for all 125 patients, which spans the children, adolescent, young adult and adult ranges; every participant is a patient with focal epilepsy. The paper does not give the age range of the subset who did this task. |

### Settings and material

**Material:** Up to 100 spoken questions (the paper's example is 'What flies in the sky?') designed to be answered with a brief noun.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 100 | trials (spoken prompts) | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient, with implanted intracranial electrodes, is recorded during extraoperative video-iEEG monitoring. | stated | Methods, Participants: "auditory or picture naming tasks during extraoperative iEEG at Detroit Medical Center"<br>Methods, iEEG: "After electrode placement, patients underwent video-iEEG monitoring using the Nihon Kohden system" |
| 2 | A spoken question describing a thing is played. | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Discussion: "In auditory naming, patients heard speech only during stimulus presentation, with no auditory input during later stages." |
| 3 | The patient answers aloud with a brief noun; a microphone records the answer. | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses."<br>Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset." |
| 4 | Up to 100 questions are answered in this way. | stated | Methods, Tasks: "In the auditory task, up to 100 spoken prompts ... elicited brief noun responses." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task; trials are sorted afterwards into 6 response-time categories for analysis, which is a measure, not a manipulation. | inferred | Methods, Neural correlates of within-individual variability in response times: "trials were sorted by response time into 6 categories to control for interpatient variability."<br>The paper compares no conditions of the auditory task. |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time, from the end of the spoken question to the onset of the spoken answer | stated | Methods, Tasks: "Stimulus and response timings were identified using a photosensor and microphone; response time was defined as the interval from stimulus offset to response onset." |
| Whether the answer was appropriate (trials without an appropriate response were excluded) | stated | Methods, Tasks: "Response time was measured from stimulus to response onset. Trials without appropriate responses were excluded." |
| Intracranial high-gamma (70-110 Hz) amplitude aligned to stimulus onset, stimulus offset and response onset, and its coactivation between regions joined by a white matter tract | stated | Methods, Time-frequency analysis: "We analyzed high-gamma (70–110 Hz) amplitude using a bipolar montage"<br>Methods, Time-frequency analysis: "iEEG traces were aligned to stimulus onset, stimulus offset, and response onset in the auditory task, and to stimulus and response onsets in the picture task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | coder | Results, Cortical high-gamma modulations and functional coactivation during auditory naming: "On hearing stimuli, high-"<br>The prompt is heard as speech, and the authors describe superior temporal activation on hearing it; the paper names perception as a stage without saying speech perception. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Discussion: "Coactivation around stimulus offset correlated with stimulation-induced receptive and expressive aphasia, suggesting involvement in semantic analysis and lexical retrieval."<br>The authors relate coactivation around the end of the spoken prompt to semantic analysis. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | authors | Discussion: "such as perception, semantic analysis, lexical retrieval, and articulation"<br>The authors name lexical retrieval among the naming stages that the white matter pathways support. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Discussion: "such as perception, semantic analysis, lexical retrieval, and articulation"<br>Discussion: "suggesting that these late dynamics reflect speech initiation networks."<br>The authors name articulation as a naming stage and relate coactivation before the response to speech initiation. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | catalog |  |

### Participants and recording

**Participants:** n = 119. 119 of the same 125 patients with drug-resistant focal epilepsy (whole group 5-49 years, 61 females); 102 did both naming tasks.

**Recorded:** Intracranial EEG from platinum disk or depth electrodes placed intracranially, video-iEEG monitoring with a Nihon Kohden system, 1000 Hz sampling; only artifact-free nonepileptic sites analyzed, Microphone and photosensor signals marking stimulus onset, stimulus offset and response onset; 9,109 artifact-free nonepileptic sites analyzed for auditory naming

### Game model limits

The rule value identify says that the patient names a thing; that the thing is reached through a spoken description rather than seen is carried only by the stimulus facets (auditory, text). The pacing of trials is not given in this paper, so trial_structure is left empty.

### Notes

Modeled from the paper alone: the paper's data-availability statement names OpenNeuro ds006234 for these data, which is not on NEMAR and was not read, so the entry has no dataset link. The paper describes the task in one sentence and refers to its references 7 and 10; the same laboratory's task is described more fully in kanno_2025_dynamic_causal_tractography.json (spoken through a speaker, the examiner starting each question after the answer), but none of that is taken as evidence here. This paper does not state how the prompts were played, the instructions, any practice, the pacing or gap between trials, the length of the prompts, or the age range of the 119 auditory-naming patients. Electrical stimulation mapping (50-Hz trains through adjacent electrode pairs, during which patients answered wh-questions or named objects) is reported in the paper and used for its symptom maps, but it is not in the dataset and is given no task entry here; the paper refers to its earlier publications for the details.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Picture naming: 4 answers are still `assumed`
- Picture naming: 1 differences from the base form of hedtsk_picture_naming
- Picture naming:   facet trial_structure: ['self_paced_trials'], catalog ['fixed_time_trials']
- Auditory naming: 6 answers are still `assumed`
- Auditory naming: 4 differences from the base form of hedtsk_picture_naming
- Auditory naming:   facet stimulus_modality: ['auditory'], catalog ['visual']
- Auditory naming:   facet stimulus_type: ['text'], catalog ['pictures']
- Auditory naming:   facet task_io_device: ['loudspeaker', 'microphone'], catalog ['computer_screen', 'microphone']
- Auditory naming:   facet trial_structure: [], catalog ['fixed_time_trials']
