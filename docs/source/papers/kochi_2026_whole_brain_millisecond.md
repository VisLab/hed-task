# Kochi et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Kochi, R., Kanno, A., Uda, H., Hatano, K., Sonoda, M., Endo, H., Cools, M., Rothermel, R., Luat, A. F., &amp; Asano, E. (2026). Whole-brain millisecond-scale effective connectivity of auditory and visual naming. NeuroImage, 340, 122236.

**Paper:** DOI [10.1016/j.neuroimage.2026.122236](https://doi.org/10.1016/j.neuroimage.2026.122236); [full text read](https://doi.org/10.1016/j.neuroimage.2026.122236)

**Datasets:** NEMAR [on006910](https://nemar.org/dataexplorer/detail?dataset_id=on006910); OpenNeuro [ds006910](https://openneuro.org/datasets/ds006910); NEMAR [on006914](https://nemar.org/dataexplorer/detail?dataset_id=on006914); OpenNeuro [ds006914](https://openneuro.org/datasets/ds006914)

**Model file:** `data/paper_models/kochi_2026_whole_brain_millisecond.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper (NeuroImage 2026); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the published paper (eFigure 1 flow of patients, eTable 1 patient profiles, eResults); not available here.
- **dataset readme on006910** (dataset file; full text, 2026-12-10): README.md of dataset on006910 (OpenNeuro ds006910): the auditory naming task, its event codes and the reference.
- **dataset readme on006914** (dataset file; full text, 2026-12-10): README.md of dataset on006914 (OpenNeuro ds006914): the visual naming task, its event codes and the reference.
- **dataset description** (dataset file; full text, 2026-12-10): dataset_description.json of on006910 ('Auditory Naming EC') and on006914 ('Visual Naming EC'): names and author lists, checked against the paper.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv of on006910 (121 rows) and on006914 (110 rows): age, sex and handedness, checked against the paper.
- **kochi 2026 dynamic** (other; full text, 2026-12-11): A companion paper on the same naming tasks and patient cohort, the 'Kochi et al., 2026' this paper refers to for the paradigms: Kochi, R., Kanno, A., Uda, H., Hatano, K., Endo, H., Cools, M., Rothermel, R., Luat, A. F., &amp; Asano, E. (2026). Whole-Brain Dynamic Causal Tractography Atlas of Auditory and Visual Speech Networks Derived From Intracranial Neurophysiologic Data. Neurology, 106(2), e214448. https://doi.org/10.1212/WNL.0000000000214448. Full text extracted from the PDF; read for how long the picture stayed up.

**Tasks modeled:** Auditory naming, Picture naming

## Session structure

**extraoperative iEEG monitoring stay.** Each patient is monitored with implanted electrodes and video-iEEG. During the stay the patient does the auditory naming task, the picture naming task, or both (104 of 127 did both), and clinical electrical stimulation mapping is done.

**Order of the parts:** not stated. Methods 2.1, Participants: "Eligible participants were native English speakers, four years of age or older, who completed auditory or visual naming tasks during extraoperative iEEG at the Detroit Medical Center (eFigure 1)." Results 3.1, Impact of patient profiles on response time and neural measures: "We found 127 eligible patients (age 5-49 years; 61 females; eTable 1); 121 completed the auditory task, 110 the visual task, and 104 completed both." Methods 2.11, Electrical stimulation: "Electrical stimulation mapping was performed in all patients." The paper does not say in which order the two tasks and stimulation mapping were done, or on which days.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | auditory naming task, recorded with iEEG | modeled below: **Auditory naming** | Up to 100 questions; 121 patients. |
| 2 | picture naming task, recorded with iEEG | modeled below: **Picture naming** | Up to 60 pictures; 110 patients. |
| 3 | electrical stimulation mapping: 50-Hz stimulation of neighboring electrode pairs while the patient answers wh-questions or names objects | not modeled here | Clinical procedure done in all patients; not in the datasets and not modeled. |

## Auditory naming

The patient hears a short spoken question, such as 'What flies in the sky?', and answers aloud with a noun naming the thing described. Up to 100 questions are given.

**In the study:** One of the two naming tasks recorded with intracranial EEG during extraoperative monitoring; 121 of the 127 patients did it.

**In the dataset:** [on006910](https://nemar.org/dataexplorer/detail?dataset_id=on006910) (no task label)

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** Naming to a spoken description instead of to a picture: the same job of naming a thing with a noun, reached through an auditory question. No variant of the catalog task has spoken descriptions, and the catalog has no separate auditory or descriptive naming task.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Each spoken question is a stimulus and the patient applies one instructed job to it, name what is described, with no material studied earlier and nothing to work out over several steps; that is Respond based on rules, as picture naming is in the catalog. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Each trial is one spoken question with nothing presented that favours another answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | The paper describes no cue or warning before a question; it is silent, so the default is taken. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The answer depends on the question just heard and the patient's general knowledge, not on anything studied earlier in the task. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Methods 2.5, Tasks: "Trials lacking valid responses were excluded from analysis."<br>Every question calls for a spoken noun; trials without a valid answer were dropped from analysis, not designed as no-response trials. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The question describes a thing and the patient answers with a noun that names it, as a picture is named in picture naming; the spoken description stands in for the picture. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The questions required noun answers, which implies the patients were told to answer; the instruction itself is not quoted. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The same job, answer the question with a noun, holds for every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Methods 2.6, Time-frequency analysis: "iEEG recordings were aligned to stimulus onset, stimulus offset, and response onset during auditory naming, and to stimulus and response onsets during visual naming."<br>The questions come one at a time, each with its own onset, offset and response, to which the recordings are aligned. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Every question calls for the main response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The answer is asked aloud on every trial, so the participant knew of it; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned. |
| Phases | none | none | assumed | A single run of question-answer trials; no practice or other phase is described. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The questions are spoken and heard. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | pictures (differs) | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Each stimulus is a spoken question, a short sentence, which is text in its spoken form. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | computer screen, microphone (differs) | assumed | Methods 2.5, Tasks: "Stimulus and response onsets were tracked with a photosensor and microphone, and response latency was calculated from the end of the auditory cue to the response onset."<br>The microphone that recorded the spoken answers is stated. How the questions were played is not stated in this paper; a loudspeaker is assumed as the usual way to present recorded speech at the bedside, so the answer as a whole is assumed. The paper does not say what the photosensor tracked in the auditory task. |
| Facet: Trial structure | **none** | fixed time trials (differs) | assumed | The paper does not say what started each question: a fixed schedule, the patient's answer, or the examiner. No value is coded. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods 2.1, Participants: "Eligible participants were native English speakers, four years of age or older, who completed auditory or visual naming tasks during extraoperative iEEG at the Detroit Medical Center (eFigure 1)."<br>Methods 2.4, iEEG: "Patients were monitored with video-iEEG with signals digitized at 1000 Hz (Kochi et al., 2026)."<br>The task was done during extraoperative intracranial monitoring of patients at a hospital, with video-iEEG running, which is a clinical setting. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results 3.1, Impact of patient profiles on response time and neural measures: "We found 127 eligible patients (age 5-49 years; 61 females; eTable 1); 121 completed the auditory task, 110 the visual task, and 104 completed both."<br>Methods 2.1, Participants: "From January 2007 through December 2024, we recruited individuals with focal seizures who fulfilled the eligibility criteria (Kochi et al., 2026)."<br>The patients were 5 to 49 years old, which spans the children, adolescent, young adult and adult ranges, and all were patients with focal seizures undergoing intracranial monitoring. |

### Settings and material

**Material:** Up to 100 spoken questions, each describing a thing and answered with a brief noun (for example 'What flies in the sky?').

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 100 | spoken questions | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient, with intracranial electrodes implanted, is monitored with video-iEEG at the hospital. | stated | Methods 2.1, Participants: "Eligible participants were native English speakers, four years of age or older, who completed auditory or visual naming tasks during extraoperative iEEG at the Detroit Medical Center (eFigure 1)."<br>Methods 2.4, iEEG: "Patients were monitored with video-iEEG with signals digitized at 1000 Hz (Kochi et al., 2026)." |
| 2 | A spoken question that describes a thing, such as 'What flies in the sky?', is played. | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses." |
| 3 | The patient answers aloud with a brief noun naming what was described; a microphone records the answer. | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>Methods 2.5, Tasks: "Stimulus and response onsets were tracked with a photosensor and microphone, and response latency was calculated from the end of the auditory cue to the response onset." |
| 4 | The next question follows; up to 100 questions are given. | stated | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task. | inferred | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The paper compares no conditions of the task; its analyses relate brain activity to time points in the trial, to response times and to stimulation results. |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time, from the end of the spoken question to the onset of the spoken answer (median across patients 1.46 s) | stated | Methods 2.5, Tasks: "Stimulus and response onsets were tracked with a photosensor and microphone, and response latency was calculated from the end of the auditory cue to the response onset."<br>Results 3.1, Impact of patient profiles on response time and neural measures: "The median response times, averaged across patients, were 1.46 and 1.38 s for auditory and visual naming, respectively (eTable 1)." |
| Whether the answer was valid (trials without a valid answer were excluded) | stated | Methods 2.5, Tasks: "Trials lacking valid responses were excluded from analysis." |
| Intracranial high-gamma (70-110 Hz) amplitude aligned to question onset, question offset and response onset, and the transfer-entropy information flow between connected regions derived from it | stated | Methods 2.6, Time-frequency analysis: "High-gamma amplitude in the 70-110 Hz range was extracted using a bipolar montage between adjacent electrode contacts."<br>Methods 2.6, Time-frequency analysis: "iEEG recordings were aligned to stimulus onset, stimulus offset, and response onset during auditory naming, and to stimulus and response onsets during visual naming."<br>Methods 2.8, Accelerating and decelerating flows: "This binary time series served as input to the 'Delayed Transfer Entropy' algorithm (Ito et al., 2011) to estimate directional information flow between ROI pairs." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name perception as the first phase; for spoken questions this is perception of speech. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name semantic access. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name lexical retrieval. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name response planning and articulatory execution. |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | coder | Methods 2.5, Tasks: "For the auditory condition, up to 100 spoken questions (e.g., ...) required brief noun responses."<br>The patient must understand a spoken question, a sentence, before naming what it describes. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | catalog |  |

### Participants and recording

**Participants:** n = 121. 121 of 127 patients with focal seizures undergoing extraoperative intracranial EEG at the Detroit Medical Center (whole cohort: ages 5-49, 61 female), native English speakers; patients with sensory deficits, earlier epilepsy surgery, major malformations or right-hemisphere language dominance were excluded.

**Recorded:** Intracranial EEG from platinum disk (subdural) or depth electrodes, 1000 Hz sampling, with video; 9178 artifact-free nonepileptic sites analyzed for auditory naming, Microphone recording of the spoken answers to mark response onset

### Game model limits

The rule value identify says that the patient names the thing; it does not say that the thing is reached through a spoken description rather than seen, which only the stimulus facets (auditory, text) carry.

### Notes

The paper says the onsets were tracked with a photosensor and microphone in one sentence for both tasks; the photosensor presumably marks the picture onset of the visual task, and how the spoken questions were played and marked is not said. The question offset event (402) in the dataset matches the paper's response latency measured from the end of the question. The paper gives the tasks in two sentences each and refers to earlier papers (Kochi et al., 2026; Sonoda et al., 2022), which were not read; the supplement (eFigure 1, eTable 1, eResults) was not available. Not stated: the instructions' wording, how the stimuli were played or timed, how long a stimulus stayed up, the time between trials and what started the next trial, any practice, the order of the two tasks for the 104 patients who did both, and the order of the tasks and stimulation mapping in the monitoring stay. The main text has no task figure (the PDF's figures are all results). Electrical stimulation mapping (50 Hz, answering wh-questions or naming objects) was done in all patients and its symptoms are related to the information flows; it is not in the datasets, so it has no entry and is only a session part. Dataset files against the paper: the README (line 3 and lines 10-11) cites 'Kochi et al., (2025)' with the title 'Whole-Brain Millisecond-Scale Effective Connectivity Atlases of Speech', while the published paper is 2026 and titled 'Whole-brain millisecond-scale effective connectivity of auditory and visual naming'. Otherwise the files agree with the paper: 121 rows in on006910 and 110 in on006914 participants.tsv, 127 distinct participants, 104 in both, ages 5-49, 61 female; the authors in dataset_description.json match the paper's ten authors.

## Picture naming

The patient sees a grayscale picture of a thing, such as a dog, on a screen and names it aloud. Up to 60 pictures are shown.

**In the study:** One of the two naming tasks recorded with intracranial EEG during extraoperative monitoring; the paper also calls it visual naming. 110 of the 127 patients did it.

**In the dataset:** [on006914](https://nemar.org/dataexplorer/detail?dataset_id=on006914) (no task label)

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** Pictures named aloud one at a time, the base form. The trial pacing, fixed_time_trials in the catalog record, is not stated in the paper and is left uncoded, and the recording was made in a clinical setting (the catalog lists no environment); the checker lists both as differences, neither of which changes what the patient does.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Each picture is a stimulus and the patient applies one instructed job to it, say its name, with nothing studied earlier; that is Respond based on rules, the game type of picture naming in the catalog. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Each trial is one picture with nothing presented that favours another name. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | The paper describes no cue or warning before a picture; it is silent, so the default is taken. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The name depends on the picture in front of the patient, not on anything studied earlier. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Methods 2.5, Tasks: "Trials lacking valid responses were excluded from analysis."<br>Every picture is to be named aloud; trials without a valid answer were dropped from analysis. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The patient says the name of the object pictured. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Pictures were presented for overt naming, which implies the patients were told to name them. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The same job, name the picture, holds for every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Methods 2.6, Time-frequency analysis: "iEEG recordings were aligned to stimulus onset, stimulus offset, and response onset during auditory naming, and to stimulus and response onsets during visual naming."<br>Pictures come one at a time, each with its own onset and response, to which the recordings are aligned. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Every picture calls for the main response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The answer is asked aloud on every trial, so the participant knew of it; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned. |
| Phases | none | none | assumed | A single run of naming trials; no practice or other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The pictures are seen on a screen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | pictures | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The stimuli are grayscale pictures of things, such as a dog. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | computer screen, microphone | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Methods 2.5, Tasks: "Stimulus and response onsets were tracked with a photosensor and microphone, and response latency was calculated from the end of the auditory cue to the response onset."<br>The pictures are shown on a screen and the spoken names are recorded with a microphone; a photosensor on the screen marks stimulus onset. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials (differs) | inferred | Methods 2.6, Time-frequency analysis: "iEEG recordings were aligned to stimulus onset, stimulus offset, and response onset during auditory naming, and to stimulus and response onsets during visual naming."<br>Discussion: "Persistent occipital coactivation near response onset may obscure such associations, whereas transient accelerating flows more precisely index motor initiation."<br>README.md, lines 5-7, event codes: "Each EDF file is tagged for the visual naming task with the following event codes: ... 401 – stimulus onset ... 501 – response onset" (source: dataset readme on006914)<br>Discussion: "In picture naming, visual stimuli remained present until response onset, producing sustained high-gamma activity in bilateral occipital regions." (source: kochi 2026 dynamic)<br>This paper aligns the picture recordings only to stimulus onset and response onset, while the auditory recordings also have a stimulus offset; the visual dataset likewise marks no picture offset, and the authors attribute occipital activity near response onset to the picture. The companion paper on the same task and cohort, to which this paper refers for the paradigms, states that the picture stayed up until the patient began to answer, so a trial lasts until the patient responds. What started the next picture, and after how long, is not stated in either paper. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods 2.1, Participants: "Eligible participants were native English speakers, four years of age or older, who completed auditory or visual naming tasks during extraoperative iEEG at the Detroit Medical Center (eFigure 1)."<br>Methods 2.4, iEEG: "Patients were monitored with video-iEEG with signals digitized at 1000 Hz (Kochi et al., 2026)."<br>The task was done during extraoperative intracranial monitoring of patients at a hospital, with video-iEEG running, which is a clinical setting. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results 3.1, Impact of patient profiles on response time and neural measures: "We found 127 eligible patients (age 5-49 years; 61 females; eTable 1); 121 completed the auditory task, 110 the visual task, and 104 completed both."<br>Methods 2.1, Participants: "From January 2007 through December 2024, we recruited individuals with focal seizures who fulfilled the eligibility criteria (Kochi et al., 2026)."<br>The patients were 5 to 49 years old, which spans the children, adolescent, young adult and adult ranges, and all were patients with focal seizures undergoing intracranial monitoring. |

### Settings and material

**Material:** Up to 60 grayscale pictures of nameable things (for example a dog).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 60 | pictures | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient, with intracranial electrodes implanted, is monitored with video-iEEG at the hospital. | stated | Methods 2.1, Participants: "Eligible participants were native English speakers, four years of age or older, who completed auditory or visual naming tasks during extraoperative iEEG at the Detroit Medical Center (eFigure 1)."<br>Methods 2.4, iEEG: "Patients were monitored with video-iEEG with signals digitized at 1000 Hz (Kochi et al., 2026)." |
| 2 | A grayscale picture of a thing, such as a dog, appears on a screen. | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset." |
| 3 | The patient names it aloud; a microphone records the answer. | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Methods 2.5, Tasks: "Stimulus and response onsets were tracked with a photosensor and microphone, and response latency was calculated from the end of the auditory cue to the response onset." |
| 4 | The next picture follows; up to 60 pictures are shown. | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task. | inferred | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>The paper compares no conditions of the task; its analyses relate brain activity to time points in the trial, to response times and to stimulation results. |

| Measurement | Basis | Evidence |
|---|---|---|
| Naming latency, from picture onset to the onset of the spoken name (median across patients 1.38 s) | stated | Methods 2.5, Tasks: "In the visual condition, up to 60 grayscale pictures (e.g., ...) were presented on a screen for overt naming, with response latency defined from stimulus onset to response onset."<br>Results 3.1, Impact of patient profiles on response time and neural measures: "The median response times, averaged across patients, were 1.46 and 1.38 s for auditory and visual naming, respectively (eTable 1)." |
| Whether the answer was valid (trials without a valid answer were excluded) | stated | Methods 2.5, Tasks: "Trials lacking valid responses were excluded from analysis." |
| Intracranial high-gamma (70-110 Hz) amplitude aligned to picture onset and response onset, and the transfer-entropy information flow between connected regions derived from it | stated | Methods 2.6, Time-frequency analysis: "High-gamma amplitude in the 70-110 Hz range was extracted using a bipolar montage between adjacent electrode contacts."<br>Methods 2.6, Time-frequency analysis: "iEEG recordings were aligned to stimulus onset, stimulus offset, and response onset during auditory naming, and to stimulus and response onsets during visual naming."<br>Methods 2.8, Accelerating and decelerating flows: "This binary time series served as input to the 'Delayed Transfer Entropy' algorithm (Ito et al., 2011) to estimate directional information flow between ROI pairs." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name perception as the first phase; for pictures this is recognizing the object. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name semantic access. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name lexical retrieval. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Introduction: "we delineated distinct phases of modality-specific speech processing ... including perception, semantic access, lexical retrieval, response planning, and articulatory execution."<br>The authors name response planning and articulatory execution. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | catalog |  |

### Participants and recording

**Participants:** n = 110. 110 of 127 patients with focal seizures undergoing extraoperative intracranial EEG at the Detroit Medical Center (whole cohort: ages 5-49, 61 female), native English speakers; 104 patients did both naming tasks.

**Recorded:** Intracranial EEG from platinum disk (subdural) or depth electrodes, 1000 Hz sampling, with video; 8585 artifact-free nonepileptic sites analyzed for visual naming, Photosensor for picture onset and microphone for response onset

### Notes

The paper calls the task visual naming and picture naming; the dataset calls it visual naming. Its events (401 stimulus onset, 501 response onset) match the paper's alignment to stimulus and response onsets. The paper gives the tasks in two sentences each and refers to earlier papers (Kochi et al., 2026; Sonoda et al., 2022), which were not read when the model was first coded; the supplement (eFigure 1, eTable 1, eResults) was not available. This paper only hints that the picture stayed up until the answer (it aligns the picture recordings to stimulus and response onsets only, and the visual dataset marks no picture offset); the companion paper on the same tasks (Kochi et al., 2026, Neurology), read later for this point, states it. Not stated: the instructions' wording, how the stimuli were played or timed, the time between trials and what started the next trial, any practice, the order of the two tasks for the 104 patients who did both, and the order of the tasks and stimulation mapping in the monitoring stay. The main text has no task figure (the PDF's figures are all results). Electrical stimulation mapping (50 Hz, answering wh-questions or naming objects) was done in all patients and its symptoms are related to the information flows; it is not in the datasets, so it has no entry and is only a session part. Dataset files against the paper: the README (line 3 and lines 10-11) cites 'Kochi et al., (2025)' with the title 'Whole-Brain Millisecond-Scale Effective Connectivity Atlases of Speech', while the published paper is 2026 and titled 'Whole-brain millisecond-scale effective connectivity of auditory and visual naming'. Otherwise the files agree with the paper: 121 rows in on006910 and 110 in on006914 participants.tsv, 127 distinct participants, 104 in both, ages 5-49, 61 female; the authors in dataset_description.json match the paper's ten authors.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Auditory naming: 6 answers are still `assumed`
- Auditory naming: 4 differences from the base form of hedtsk_picture_naming
- Auditory naming:   facet stimulus_modality: ['auditory'], catalog ['visual']
- Auditory naming:   facet stimulus_type: ['text'], catalog ['pictures']
- Auditory naming:   facet task_io_device: ['loudspeaker', 'microphone'], catalog ['computer_screen', 'microphone']
- Auditory naming:   facet trial_structure: [], catalog ['fixed_time_trials']
- Picture naming: 4 answers are still `assumed`
- Picture naming: 1 differences from the base form of hedtsk_picture_naming
- Picture naming:   facet trial_structure: ['self_paced_trials'], catalog ['fixed_time_trials']
