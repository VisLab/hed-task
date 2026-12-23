# Kanno et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Kanno, A., Kochi, R., Sakakura, K., Kitazawa, Y., Uda, H., Ueda, R., Sonoda, M., Lee, M.-H., Jeong, J.-W., Rothermel, R., Luat, A. F., &amp; Asano, E. (2025). Dynamic Causal Tractography Analysis of Auditory Descriptive Naming: An Intracranial Study of 106 Patients. NeuroImage, 317, 121319.

**Paper:** DOI [10.1016/j.neuroimage.2025.121319](https://doi.org/10.1016/j.neuroimage.2025.121319); [full text read](https://doi.org/10.1016/j.neuroimage.2025.121319)

**Datasets:** NEMAR [on005545](https://nemar.org/dataexplorer/detail?dataset_id=on005545); OpenNeuro [ds005545](https://openneuro.org/datasets/ds005545)

**Model file:** `data/paper_models/kanno_2025_dynamic_causal_tractography.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper (NeuroImage 2025); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material of the published paper (patient demographics table, electrode counts, figures, video); not available here.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on005545 (OpenNeuro ds005545): event codes of the auditory naming task and the reference.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv of dataset on005545: age, sex and handedness of 106 participants; checked against the paper.

**Tasks modeled:** Auditory descriptive naming (no dataset task label), Auditory questions during electrical stimulation mapping

## Session structure

**extraoperative iEEG monitoring stay.** Each patient spends 3-7 days in the epilepsy monitoring unit with implanted electrodes. During this stay the auditory descriptive naming task is recorded with iEEG, and clinical stimulation mapping, preceded by a practice session, is done as part of the presurgical evaluation.

**Order of the parts:** not stated. Methods 2.3, Intracranial EEG (iEEG) data acquisition: "patients were transferred to the epilepsy monitoring unit, where iEEG was continuously monitored with simultaneous video recording for 3-7 days" Methods 2.1, Participants: "required participants to be native English speakers with focal seizures who performed an auditory descriptive naming task during extraoperative iEEG recordings" Methods 2.8, Electrical stimulation mapping: "As part of the routine presurgical evaluation, we performed electrical stimulation mapping (Nakai et al., 2017)." The paper does not say whether the naming task was recorded before or after stimulation mapping, or on which day.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | auditory descriptive naming task, recorded with iEEG | modeled below: **Auditory descriptive naming (no dataset task label)** | Up to 100 questions; at least two hours after any seizure. |
| 2 | practice answering questions without stimulation | not modeled here | Immediately before stimulation mapping; questions the patient could not answer here were left out of mapping. |
| 3 | electrical stimulation mapping with auditory questions | modeled below: **Auditory questions during electrical stimulation mapping** | Clinical procedure; not in the dataset. |

## Auditory descriptive naming (no dataset task label)

The patient, awake and seated on a hospital bed, hears a short spoken question from a speaker, such as 'What flies in the sky?', and says aloud a one- or two-word answer naming the thing described. The examiner plays the next question once the patient has answered.

**In the study:** The task recorded with intracranial EEG and analyzed in the paper; run in the epilepsy monitoring unit during extraoperative iEEG monitoring.

**In the dataset:** [on005545](https://nemar.org/dataexplorer/detail?dataset_id=on005545) (no task label)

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
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Each spoken question is a stimulus and the patient applies one instructed job to it, name what is described, with no material studied earlier and nothing to work out over several steps; that is Respond under a rule. The answer comes from general knowledge, as in picture naming, which the catalog also models this way. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Each trial is a single spoken question; nothing is presented that favors another answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods 2.4, Auditory descriptive naming task: "Once a patient was confirmed to have verbalized an answer, the examiner delivered the next question."<br>No cue before the question is described; the examiner simply delivers the next question. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>The answer depends on the question just heard and the patient's general knowledge, not on anything studied earlier in the task. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Every question is to be answered aloud. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-identify">identify</a> | identify | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "each question began with either 'what', 'where', 'when', or 'who' and was designed to elicit one- or two-word answers with nouns (Kambara et al., 2018)."<br>The question describes a thing and the patient names it with a noun, as a picture is named in picture naming; the description stands in for the picture. The answer is open: the paper accepts any relevant noun, including a category name, so it is naming by description rather than producing an associate of a word. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>The patients were told to answer each question aloud. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>The same job, answer the question with a word, holds for every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods 2.4, Auditory descriptive naming task: "Up to 100 trials were delivered, with the duration of each question ranging from 1.2 to 2.4 seconds (median: 1.8 seconds)."<br>Methods 2.4, Auditory descriptive naming task: "Once a patient was confirmed to have verbalized an answer, the examiner delivered the next question."<br>README.md, lines 5-8: "Each EDF file is tagged for the auditory naming task with the following event codes:" (source: dataset readme)<br>Questions are delivered one at a time, each answered before the next. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Every question calls for the main response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "each question began with either 'what', 'where', 'when', or 'who' and was designed to elicit one- or two-word answers with nouns (Kambara et al., 2018)."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "each question began with either 'what', 'where', 'when', or 'who' and was designed to elicit one- or two-word answers with nouns (Kambara et al., 2018)."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned; the patients were asked to answer. |
| Phases | none | none | inferred | The task is a single run of question-answer trials; no practice or other phase is described for it. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>The questions are heard. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | pictures (differs) | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "Up to 100 trials were delivered, with the duration of each question ranging from 1.2 to 2.4 seconds (median: 1.8 seconds)."<br>Each stimulus is a spoken question, a short sentence, which is text in its spoken form. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | computer screen, microphone (differs) | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "We marked stimulus onset, stimulus offset, and response onset on iEEG signals using sound waves recorded with hands-free microphones (RadioShack 33-3012 Headset Microphone, RadioShack, Miami Beach, FL; Asano and Gotman, 2016)."<br>The questions come from a speaker; the spoken answers are recorded with a headset microphone, whose sound is recorded with the iEEG to mark the response onset. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials (differs) | stated | Methods 2.4, Auditory descriptive naming task: "Once a patient was confirmed to have verbalized an answer, the examiner delivered the next question."<br>Methods 2.4, Auditory descriptive naming task: "Consequently, intervals between patient responses and the onset of subsequent questions included in the iEEG analysis varied considerably both within and across patients (mean across patients: 9.6 seconds; standard deviation: 7.6 seconds)."<br>The next question waits until the patient has answered, and the gap varied widely; the run waits for the patient's answer, though it is the examiner who then starts the next question. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods 2.3, Intracranial EEG (iEEG) data acquisition: "patients were transferred to the epilepsy monitoring unit, where iEEG was continuously monitored with simultaneous video recording for 3-7 days"<br>Methods 2.4, Auditory descriptive naming task: "Patients were awake and comfortably seated on a bed in a room with minimized unwanted noises, and none had a seizure within two hours prior to the task."<br>The task was done on a bed in the patient's private room in the epilepsy monitoring unit, while the patient was under care with implanted electrodes. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results 3.1, Patient profiles: "A total of 106 patients with drug-resistant focal epilepsy, who met the inclusion and exclusion criteria, were included in the study (age range: 4-41 years; 49 females; 8 left-handed; 52 MRI-nonlesional cases)."<br>The ages run from 4 to 41 years, which spans the children, adolescent, young adult and adult ranges, and every participant is a patient with drug-resistant focal epilepsy. |

### Settings and material

**Material:** Up to 100 spoken questions beginning with what, where, when or who, each 1.2 to 2.4 s long and designed to be answered with one or two nouns.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | up to 100 | trials | stated | Methods 2.4, Auditory descriptive naming task: "Up to 100 trials were delivered, with the duration of each question ranging from 1.2 to 2.4 seconds (median: 1.8 seconds)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient sits awake on a hospital bed in a quiet room, with an investigator present. | stated | Methods 2.4, Auditory descriptive naming task: "Patients were awake and comfortably seated on a bed in a room with minimized unwanted noises, and none had a seizure within two hours prior to the task."<br>Methods 2.4, Auditory descriptive naming task: "an investigator was always present in the patient's private room during cognitive and sensorimotor tasks to directly monitor patient responses and accommodate requests between trials (e.g., offering rest breaks upon request)." |
| 2 | A spoken question, such as 'What flies in the sky?', is played from a speaker. | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')" |
| 3 | The patient says aloud a one- or two-word answer naming what the question describes; a headset microphone records it. | stated | Methods 2.4, Auditory descriptive naming task: "A series of questions were delivered via a speaker, and we instructed patients to overtly provide an answer (e.g., 'Bird' or 'Plane') for each question (e.g., 'What flies in the sky?')"<br>Methods 2.4, Auditory descriptive naming task: "each question began with either 'what', 'where', 'when', or 'who' and was designed to elicit one- or two-word answers with nouns (Kambara et al., 2018)."<br>Methods 2.4, Auditory descriptive naming task: "We marked stimulus onset, stimulus offset, and response onset on iEEG signals using sound waves recorded with hands-free microphones (RadioShack 33-3012 Headset Microphone, RadioShack, Miami Beach, FL; Asano and Gotman, 2016)." |
| 4 | Once the patient has answered, the examiner plays the next question; rest breaks are given on request. | stated | Methods 2.4, Auditory descriptive naming task: "Once a patient was confirmed to have verbalized an answer, the examiner delivered the next question."<br>Methods 2.4, Auditory descriptive naming task: "an investigator was always present in the patient's private room during cognitive and sensorimotor tasks to directly monitor patient responses and accommodate requests between trials (e.g., offering rest breaks upon request)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task. Question type (what, where, when, who) varies from item to item but is not analyzed as a condition. | inferred | Methods 2.4, Auditory descriptive naming task: "each question began with either 'what', 'where', 'when', or 'who' and was designed to elicit one- or two-word answers with nouns (Kambara et al., 2018)."<br>The paper compares no conditions of the task; its analyses relate brain activity to time points in the trial, to patient characteristics and to stimulation results. |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time, from the end of the question to the onset of the spoken answer | stated | Methods 2.4, Auditory descriptive naming task: "We defined the response time as the duration between stimulus offset and response onset." |
| Whether the answer was relevant to the question (irrelevant answers were excluded) | stated | Methods 2.4, Auditory descriptive naming task: "Trials were excluded from further iEEG analysis if a patient failed to provide a relevant answer. The investigator assessed the relevance of each answer."<br>Methods 2.4, Auditory descriptive naming task: "relevant answers included responses such as 'bird,' airplane,' or 'animal' to the question: 'What flies in the sky?'" |
| Intracranial high-gamma (70-110 Hz) amplitude aligned to question onset, question offset and response onset, and its coactivation across region pairs | stated | Methods 2.5, Time-frequency analysis: "We aligned the iEEG traces to stimulus onset, stimulus offset, and response onset to determine the percent change in high-gamma amplitude at 70-110 Hz compared to the average value during the baseline period" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Introduction: "auditory naming-related sensorimotor and cognitive functions include the perception and short-term storage of spoken sounds, semantic-syntactic analyses, lexical retrieval, form encoding, and response initiation and overt articulation"<br>The authors list perception of spoken sounds among the functions of auditory naming. |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | authors | Introduction: "auditory naming-related sensorimotor and cognitive functions include the perception and short-term storage of spoken sounds, semantic-syntactic analyses, lexical retrieval, form encoding, and response initiation and overt articulation"<br>The authors name semantic-syntactic analysis of the question. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | authors | Introduction: "auditory naming-related sensorimotor and cognitive functions include the perception and short-term storage of spoken sounds, semantic-syntactic analyses, lexical retrieval, form encoding, and response initiation and overt articulation"<br>The authors name lexical retrieval. |
| [Phonological encoding](../processes/language_comprehension_and_production.md#hed-phonological-encoding) | authors | Introduction: "auditory naming-related sensorimotor and cognitive functions include the perception and short-term storage of spoken sounds, semantic-syntactic analyses, lexical retrieval, form encoding, and response initiation and overt articulation"<br>The authors name form encoding. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Introduction: "To understand and answer spoken questions, the human brain transforms perceived sounds into meaning, mentally retrieves words relevant to the questions, and converts these words into overt articulation."<br>The answer is articulated aloud, which the authors name. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | catalog |  |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | catalog |  |

### Participants and recording

**Participants:** n = 106. 106 patients with drug-resistant focal epilepsy undergoing extraoperative intracranial EEG monitoring, native English speakers, ages 4-41 years, 49 female, 8 left-handed, 52 without an MRI-visible lesion; patients with right-hemispheric language dominance were excluded.

**Recorded:** Intracranial EEG from subdural grid and strip electrodes and depth electrodes (13,648 implanted, 7,792 artifact-free nonepileptic sites analyzed), 1000 Hz sampling, Sound from a headset microphone, recorded on the DC input of the iEEG system

### Game model limits

The rule value identify says that the patient names the thing; it does not say that the thing is reached through a spoken description rather than seen, which only the stimulus facets (auditory, text) carry. The examiner starts each question by hand after the answer, which self-paced trials covers only as waiting for the participant.

### Notes

The paper does not give the list of questions, how many each patient actually answered, the instructions' exact wording, whether speed was stressed, or any practice before the recorded task (a practice session is described only before stimulation mapping). It does not say how the speaker was placed or how loud the questions were. The order of this task and stimulation mapping within the monitoring stay is not stated. Dataset files against the paper: the dataset README cites the bioRxiv preprint (doi 10.1101/2025.03.07.641428) rather than the published NeuroImage paper; dataset_description.json lists 11 authors and omits Robert Rothermel, who is an author of the paper. participants.tsv agrees with the paper (106 rows, ages 4-41, 49 F, 8 Lt). The README says only that the files hold the auditory naming task with three event codes; it adds nothing on the procedure. Timing: stimulus duration 1.2-2.4 s (median 1.8) (length of the spoken question); between trials not fixed; mean across patients 9.6 (SD 7.6) s from the answer to the next question.

## Auditory questions during electrical stimulation mapping

While a pair of implanted electrodes delivers a few seconds of 50-Hz electrical stimulation, the patient is asked a spoken what, when, where or who question and tries to answer it aloud. Failure to hear, understand or answer, and other symptoms, are recorded for each stimulated site.

**In the study:** Clinical electrical stimulation mapping during the same monitoring stay; its results (the sites where stimulation caused language or speech symptoms) are related to the iEEG coactivation of the naming task.

### Relation to the catalog

**Base form of [Picture Naming Task](../tasks/hedtsk_picture_naming.md).** Naming to a spoken description, done during cortical stimulation for clinical language mapping; the catalog has no stimulation-mapping form of a naming task.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The patient's job is the same as in the naming task, answer a spoken question with a word, so it is Respond under a rule; the stimulation is applied to the patient from outside the game and is said by stimulus_type and the device. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>Nothing competes with the answer within the task; the stimulation can disrupt it, but that is applied from outside the game and is said by the stimulus facets. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | assumed | No cue before a question is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The answer depends on the question just heard. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>An answer is asked for on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-identify">identify</a> | identify | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The questions are of the same kind as in the recorded naming task, and the answer names what is described. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The patients were asked to answer the questions. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The job is the same on every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The paper speaks of each trial with its own question. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>Every question calls for an answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The answer is said aloud in the participant's own words, with no set of words to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>Methods 2.8, Electrical stimulation mapping: "Before initiating electrical stimulation mapping, the neuropsychologist conducted a practice session to confirm that the patient could readily answer a given auditory question during the baseline period. Questions that could not be answered during this period were excluded from electrical stimulation mapping."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned; the patients were asked to answer. |
| Phases | none | none | inferred | Methods 2.8, Electrical stimulation mapping: "Before initiating electrical stimulation mapping, the neuropsychologist conducted a practice session to confirm that the patient could readily answer a given auditory question during the baseline period. Questions that could not be answered during this period were excluded from electrical stimulation mapping."<br>The practice session without stimulation that comes first is a session part, not one of the phase values, which are for learning and closed-loop designs. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>The questions are heard. The cortical stimulation reaches the brain directly, not through a sense, so it adds no modality. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a>** | pictures (differs) | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds."<br>The material is spoken questions; trains of current through implanted electrode pairs are neuromodulation. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-examiner">examiner</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a>** | computer screen, microphone (differs) | inferred | Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds."<br>Methods 2.8, Electrical stimulation mapping: "(i) Auditory hallucination, defined as the perception of sounds at various pitches or alterations in the neuropsychologist's voice pitch."<br>Methods 2.8, Electrical stimulation mapping: "'I understood your question...you asked me what flies in the sky...but I could not tell you the answer,'"<br>The implanted electrodes deliver the stimulation. The questions are spoken live by the neuropsychologist, who also judges the answers: an auditory hallucination is defined by a change in the neuropsychologist's voice, and the patient in the paper's example addresses the examiner as the one who asked. Whether answers were also recorded with a microphone during mapping is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> (nearest value)** | fixed time trials (differs) | inferred | Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge."<br>Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds."<br>Methods 2.8, Electrical stimulation mapping: "an inability to provide a relevant answer within the 5-second stimulation interval"<br>Methods 2.8, Electrical stimulation mapping: "Brief hesitation was disregarded if the patient answered before stimulation offset."<br>Stimulation intensity is raised stepwise at a site until a response or an after-discharge appears, which is set by the clinicians' observation rather than by a fixed schedule or by the patient; no trial_structure value describes this, and the pacing of trials is not stated, so none is given. The nearest value, adaptive_trials, is for difficulty that follows the participant's scored performance, which is not quite what happens here. An answer counted only within the stimulation train of up to 5 s, which is deadline_trials; the stepwise escalation still has no value. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods 2.8, Electrical stimulation mapping: "As part of the routine presurgical evaluation, we performed electrical stimulation mapping (Nakai et al., 2017)."<br>Methods 2.8, Electrical stimulation mapping: "Electrode sites where stimulation reproducibly elicited clinical symptoms without inducing afterdischarges were prospectively identified and assessed at bedside by at least two investigators"<br>Mapping was part of routine presurgical evaluation, at the bedside. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Results 3.1, Patient profiles: "A total of 106 patients with drug-resistant focal epilepsy, who met the inclusion and exclusion criteria, were included in the study (age range: 4-41 years; 49 females; 8 left-handed; 52 MRI-nonlesional cases)."<br>The ages run from 4 to 41 years, which spans the children, adolescent, young adult and adult ranges, and every participant is a patient with drug-resistant focal epilepsy. |

### Settings and material

**Material:** Questions spoken by the neuropsychologist, beginning with what, when, where or who, limited to those the patient could answer in practice, given during trains of electrical stimulation of the cortex.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 50 | Hz (pulse rate of the train) | stated | Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 3, raised stepwise to at most 9 | mA | stated | Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge." |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | adjacent pairs of implanted electrodes, one pair at a time | - | stated | Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Without stimulation, the neuropsychologist checks in a practice session that the patient can answer each question; questions not answered are dropped. | stated | Methods 2.8, Electrical stimulation mapping: "Before initiating electrical stimulation mapping, the neuropsychologist conducted a practice session to confirm that the patient could readily answer a given auditory question during the baseline period. Questions that could not be answered during this period were excluded from electrical stimulation mapping." |
| 2 | A train of 50-Hz pulses is delivered to a pair of adjacent electrodes for up to 5 s, starting at 3 mA. | stated | Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds."<br>Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge." |
| 3 | During the train the patient hears a question and tries to answer it aloud. | stated | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'." |
| 4 | If the patient does not answer, the examiner asks why; the patient may also be asked to hum, repeat syllables, count or recite the alphabet at that site. | stated | Methods 2.8, Electrical stimulation mapping: "If a patient failed to verbalize an answer during stimulation, the reason was clarified through direct inquiry."<br>Methods 2.8, Electrical stimulation mapping: "Additional tasks, such as humming, syllable repetition, counting, and reciting the alphabet, were performed to further delineate the specific functional role of each cortical site where stimulation elicited clinical symptoms." |
| 5 | After a train with a paraphasic or nonsensical answer, the patient is asked to repeat the question; repeating it marks the symptom as expressive aphasia, failing marks it as receptive aphasia. | stated | Methods 2.8, Electrical stimulation mapping: "Paraphasic or nonsensical speech responses were classified as expressive aphasia if the patient successfully repeated the question immediately after stimulation but classified as receptive aphasia if the" |
| 6 | Intensity is raised stepwise up to 9 mA until a clinical response or an after-discharge appears; sites that reproducibly give symptoms are classified by two investigators. | stated | Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge."<br>Methods 2.8, Electrical stimulation mapping: "Electrode sites where stimulation reproducibly elicited clinical symptoms without inducing afterdischarges were prospectively identified and assessed at bedside by at least two investigators" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulated site: each pair of adjacent electrodes | stated | Methods 2.8, Electrical stimulation mapping: "We delivered a pulse train of repetitive electrical stimuli to adjacent electrode pairs, with a stimulus frequency of 50 Hz, a pulse duration of 0.3 ms, and a train duration of up to 5 seconds." |
| Stimulation intensity: 3 mA upward in steps to 9 mA | stated | Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge." |

| Measurement | Basis | Evidence |
|---|---|---|
| Stimulation-induced symptom at each site: auditory hallucination, receptive aphasia, expressive aphasia, speech arrest, face sensorimotor symptoms | stated | Methods 2.8, Electrical stimulation mapping: "We included the following as language- or speech-related symptoms:"<br>Results 3.5, Electrical stimulation mapping: "expressive aphasia, speech arrest, and face sensorimotor symptoms were observed at 50, 58, 146, 143, 518 sites, respectively." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | Methods 2.8, Electrical stimulation mapping: "During each trial, patients were asked to answer auditory questions beginning with 'what', 'when', 'where', or 'who'."<br>Receptive aphasia under stimulation is a failure to understand the question, so comprehension is what is tested at those sites. |
| [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access) | coder | Methods 2.8, Electrical stimulation mapping: "an inability to provide a relevant answer within the 5-second stimulation interval"<br>Expressive aphasia is scored when a relevant answer cannot be found, which tests word retrieval. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | coder | Methods 2.8, Electrical stimulation mapping: "Additional tasks, such as humming, syllable repetition, counting, and reciting the alphabet, were performed to further delineate the specific functional role of each cortical site where stimulation elicited clinical symptoms."<br>Speech arrest and the added humming and syllable tasks test the production of speech. |
| [Naming](../processes/language_comprehension_and_production.md#hed-naming) | catalog |  |

### Participants and recording

**Participants:** n = 106. The same 106 patients; the abstract says all underwent stimulation mapping. Stimulation was given at clinically chosen electrode pairs, not at every site.

**Recorded:** Observed symptoms at each stimulated site, assessed at the bedside by at least two investigators including a neuropsychologist; iEEG was monitored for after-discharges

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet trial_structure | `escalating_intensity` | The intensity of the stimulation at a site is raised step by step until the examiners observe a clinical response or an after-discharge; the steps follow the clinicians' observation, not a fixed schedule or a scored response. | Methods 2.8, Electrical stimulation mapping: "The stimulus intensity was initially set at 3 mA and increased stepwise up to 9 mA until investigators observed a clinical response or after-discharge."<br>adaptive_trials is the closest value, an ascending staircase, but it is defined by the participant's performance; here the clinicians decide on the step from what they observe, including after-discharges that are not performance at all. |

### Game model limits

The game model says what the patient was asked to do, answer a question aloud; the point of the procedure, finding which cortical sites disrupt the answer when stimulated, is said only by the stimulus type neuromodulation and the manipulations. The clinicians' stepwise raising of intensity is not a trial structure the vocabulary names, so trial_structure is empty with fit none and the gap is named under not_in_vocabulary.

### Notes

Coded from the paper's description of routine clinical mapping (Methods 2.8, citing Nakai et al., 2017); the details may be in that reference, which was not read. That the neuropsychologist spoke the questions during mapping is inferred from the definition of the auditory hallucination symptom (an alteration in the neuropsychologist's voice); the paper does not state it directly. The paper does not say how many trials or sites each patient had, the pacing, or whether answers were recorded. The paper's abstract says all 106 patients underwent stimulation mapping. This procedure is not in dataset on005545, whose files hold the naming task only. Timing: stimulus duration 0.3 ms (one pulse); response deadline up to 5 s (the stimulation train, within which a relevant answer counted).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Auditory descriptive naming (no dataset task label): 1 answers are still `assumed`
- Auditory descriptive naming (no dataset task label): 4 differences from the base form of hedtsk_picture_naming
- Auditory descriptive naming (no dataset task label):   facet stimulus_modality: ['auditory'], catalog ['visual']
- Auditory descriptive naming (no dataset task label):   facet stimulus_type: ['text'], catalog ['pictures']
- Auditory descriptive naming (no dataset task label):   facet task_io_device: ['loudspeaker', 'microphone'], catalog ['computer_screen', 'microphone']
- Auditory descriptive naming (no dataset task label):   facet trial_structure: ['self_paced_trials'], catalog ['fixed_time_trials']
- Auditory questions during electrical stimulation mapping: 3 answers are still `assumed`
- Auditory questions during electrical stimulation mapping: 1 answers use the nearest value
- Auditory questions during electrical stimulation mapping: 4 differences from the base form of hedtsk_picture_naming
- Auditory questions during electrical stimulation mapping:   facet stimulus_modality: ['auditory'], catalog ['visual']
- Auditory questions during electrical stimulation mapping:   facet stimulus_type: ['neuromodulation', 'text'], catalog ['pictures']
- Auditory questions during electrical stimulation mapping:   facet task_io_device: ['examiner', 'stimulator'], catalog ['computer_screen', 'microphone']
- Auditory questions during electrical stimulation mapping:   facet trial_structure: ['deadline_trials'], catalog ['fixed_time_trials']
