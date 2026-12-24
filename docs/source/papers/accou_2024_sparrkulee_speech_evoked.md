# Accou et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Accou, B., Bollens, L., Gillis, M., Verheijen, W., Van hamme, H., &amp; Francart, T. (2024). SparrKULee: A Speech-Evoked Auditory Response Repository from KU Leuven, Containing the EEG of 85 Participants. Data, 9, 94.

**Paper:** DOI [10.3390/data9080094](https://doi.org/10.3390/data9080094); [full text read](https://doi.org/10.3390/data9080094)

**Datasets:** NEMAR [nm000238](https://nemar.org/dataexplorer/detail?dataset_id=nm000238)

**Model file:** `data/paper_models/accou_2024_sparrkulee_speech_evoked.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): Dataset nm000238, README.md (whole file, including the notice added for the NEMAR re-host).
- **dataset sidecar listening** (dataset file; full text, 2026-12-09): Dataset nm000238, task-listeningActive_events.json (whole file); its TaskDescription and Instructions were added by the NEMAR re-host conversion.
- **dataset sidecar rest** (dataset file; full text, 2026-12-09): Dataset nm000238, task-restingState_events.json (whole file); its TaskDescription and Instructions were added by the NEMAR re-host conversion.
- **dataset description** (dataset file; full text, 2026-12-09): Dataset nm000238, dataset_description.json (whole file).
- **dataset participants** (dataset file; full text, 2026-12-09): Dataset nm000238, participants.tsv and participants.json (counted: 85 rows, 74 F and 11 M, 5 marked as excluded from the re-host).

**Tasks modeled:** Listening to stories and podcasts with a question after each (dataset label listeningActive), Resting state at the start and end of the EEG part (dataset label restingState), Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files)

## Session structure

**the single session (ses-shortstories01 or ses-varyingstories).** One visit of about four hours: consent and questionnaire, pure-tone audiometry, the Flemish matrix test, fitting of the EEG cap, a silent rest recording, 6 to 10 listening recordings of about 15 minutes in groups of three with breaks and an electrode scan between them, and a second silent rest recording.

**Order of the parts:** mixed. 2. Methods: "We defined a session as the complete set of trials and pre-screening activities that a participant underwent from the moment they entered the room until the moment they left." 2.2.2 EEG: "Each participant undertook one session." Table 2: "Fill in informed consent Fill in questionnaire Pure tone audiometry Speech audiometry (matrix test) Fit EEG equipment Listen to 3 stimuli First break Listen to 3 stimuli Second break Krios scan of EEG electrode positions Listen to 3 stimuli" Table 2, cumulative time (min): "5 10 25 50 65 115 120 170 175 185 245" Figure 1 caption: "Following the Flemish matrix test, the EEG part of the study started, consisting of multiple trials of EEG recording." 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState." 2.2.2 EEG: "The order of all the trials was randomized per participant." 2.2.2 EEG: "After three trials, the participants were asked if they wanted to have a short break." The frame is fixed by Table 2; the order of the listening recordings is randomized per participant. That the rest recordings come right before the first and after the last listening recording is inferred from the paper's start and end of the experiment and its example file tree.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | informed consent | not modeled here | 5 min. Not a task. |
| 2 | questionnaire on demographics, hearing, neurological history and learning disabilities | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 5 min; used to screen participants. |
| 3 | pure-tone audiometry (air conduction, Hughson-Westlake, 125-8000 Hz) | not modeled here | 15 min; excludes thresholds above 30 dB HL. Not modeled: no dataset label and no catalog task for audiometry; the paper gives only the method, the frequencies and the exclusion criterion. |
| 4 | Flemish matrix test | modeled below: **Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files)** | 25 min, three lists. |
| 5 | fitting the EEG cap | not modeled here | 15 min. Not a task. |
| 6 | silent rest recording (run-01) | modeled below: **Resting state at the start and end of the EEG part (dataset label restingState)** | Length not stated. |
| 7 | three listening recordings, each followed by a question | modeled below: **Listening to stories and podcasts with a question after each (dataset label listeningActive)** | 50 min by Table 2; recordings in random order. |
| 8 | break | not modeled here | 5 min, offered after three recordings. |
| 9 | three listening recordings, each followed by a question | modeled below: **Listening to stories and podcasts with a question after each (dataset label listeningActive)** | 50 min. |
| 10 | break | not modeled here | 5 min. |
| 11 | 3D scan of electrode positions (Polaris Krios) | not modeled here | 10 min. Not a task. |
| 12 | remaining listening recordings, each followed by a question | modeled below: **Listening to stories and podcasts with a question after each (dataset label listeningActive)** | Table 2 shows three; the text gives 6, 7, 8 or 10 recordings in all. |
| 13 | silent rest recording (run-02) | modeled below: **Resting state at the start and end of the EEG part (dataset label restingState)** | Length not stated. |

## Listening to stories and podcasts with a question after each (dataset label listeningActive)

The participant sits in a soundproof booth with insert earphones, eyes open, and listens to about 15 minutes of natural Dutch speech: a children's or adult audiobook, sometimes with steady speech-shaped noise added, or a popular-science podcast, sometimes with a video of the speaker. After each recording one question about its content is asked; 6 to 10 such recordings make up the session.

**In the study:** The EEG part of the single session, in both session types (ses-shortstories01 and ses-varyingstories).

**In the dataset:** [nm000238](https://nemar.org/dataexplorer/detail?dataset_id=nm000238) `listeningActive`

### Relation to the catalog

**New variant of the variant "Cross-Modal Self-Paced Listening" of [Language Comprehension Task](../tasks/hedtsk_language_comprehension.md).** A story or podcast is heard, nothing is asked while it runs and a question about its content follows, which is the procedure of the catalog task since its review of 2026-12-21. None of its variants is listening to continuous speech: the one compared with is the only heard form, but there each key press plays the next segment of a sentence. The missing form is continuous story listening with questions after each part, as in habersetzer_2025_meg_scans_comprehensive. Recoded 2026-12-18 from experience_passively, with the question as a report afterwards, to study_then_test (provisional); the relation brought in line with the catalog task on 2026-12-24.

The model differs from that variant on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | inferred | 2.3.1 EEG: "Participants were instructed to listen to the speech while seated and minimize muscle movements."<br>2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>2.2.2 EEG: "As the questions were not calibrated, they merely motivated the participant to pay attention to the stimulus, and no further analysis of the answers is provided."<br>Instructions: "Listen carefully to the presented fragment and then answer the question that follows." (source: dataset sidecar listening)<br>Provisional ruling of 2026-12-18: listening to material and then answering a question about its content is study_then_test when the participant knows the questions are coming. Here one question about the content follows every recording, and the events sidecar of the dataset tells the participant to listen and then answer the question that follows; the paper itself does not say what the participant was told, and the sidecar was written for the NEMAR re-host. The recording is the material, the question after it tests what was kept. Before this ruling the entry was coded experience_passively, with the question as a report afterwards. The paper says the questions only motivated the participant to pay attention and that the answers are not analysed, so the result may look forced. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | inferred | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>Each recording is heard once and followed by its own question; the 6 to 10 recordings are different material, not a repeat. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | inferred | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The question comes after the recording; the paper describes no other job between the two. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | inferred | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The recording plays first and the question follows it. |
| Rule: *How long is it held?* | **<a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a> (default)** | seconds (differs) | inferred | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The material is a recording of about 15 minutes and the question comes after it, so what is asked about was heard over minutes. That the test is announced (see game_type) is said in the list of answers. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | items | inferred | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>What is taken in is a continuous recording of natural speech of about 15 min, not single items; items is the nearest value. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | 2.3.1 EEG: "Participants were instructed to listen to the speech while seated and minimize muscle movements."<br>Instructions: "Listen carefully to the presented fragment and then answer the question that follows." (source: dataset sidecar listening)<br>The participant is told to listen, and (by the sidecar) that a question follows; nothing is cued to be forgotten. The wording of the instruction is not in the paper. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | inferred | 2.3.1 EEG: "Participants were instructed to listen to the speech while seated and minimize muscle movements."<br>The participant only listens to the recording; no judgment is made during it. |
| Rule: *What form does the test take?* | no value fits | forced choice | inferred | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>One question about the content of the recording follows each recording. The paper does not say whether it was open or multiple choice, so no value of test_form fits. See not_in_vocabulary. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-free-response">free response</a>** | categories (differs) | assumed | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The question about the recording is the test of what was kept, so its answer is the game's own. The paper does not say whether the question is open or multiple choice; an open question is assumed. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The question comes after the recording it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Instructions: "Listen carefully to the presented fragment and then answer the question that follows." (source: dataset sidecar listening)<br>2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>The events sidecar tells the participant to listen and then answer the question; it was written for the NEMAR re-host, and the paper is silent. A question after every recording is expected from the second one on. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | One question after each recording of about 15 minutes. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.2.2 EEG: "As the questions were not calibrated, they merely motivated the participant to pay attention to the stimulus, and no further analysis of the answers is provided."<br>Nothing is won or lost. The question is there to keep the participant attending, not as an outcome; the paper mentions no payment or reward tied to the answers. |
| Phases | none | none | inferred | Every recording is the same kind of listening; there is no learning, test or transfer phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | 2.4 Stimulus Preparation: "electromagnetically shielded insert phones (ER-3A, Etymotic; Fort Worth, TX, USA), binaurally at 62 dBA for each ear."<br>2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>Speech through insert phones in every recording; a video of the speaker only in the podcast-with-video recordings. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-noise">noise</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>** | text (differs) | stated | 2.2.2 EEG, list of stimulus categories: "Audiobooks made for children or adults."<br>2.2.2 EEG, list of stimulus categories: "Each episode of this podcast answers a scientific question, lasts around 15 min, and is narrated by a single speaker."<br>2.2.2 EEG, list of stimulus categories: "Audiobooks with noise made for children, to which speech-weighted noise was added, as explained below, to obtain an SNR of 5 dB."<br>2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>2.2.2 EEG, list of stimulus categories: "The video contains parts where the face of the speaker is visible."<br>Continuous spoken stories and podcasts are text in the auditory modality. Speech-weighted noise is added in the noise recordings. The video of the speaker, with the speaker's face visible in parts, is shown in the podcast-with-video recordings. The question after each recording is not listed as material. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | inferred | 2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>2.2.2 EEG, list of stimulus categories: "The video contains parts where the face of the speaker is visible."<br>Only in the podcast-with-video recordings, where the speaker is shown and the face is visible in parts. The audio-only recordings have no social aspect. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones, keys or buttons (differs) | inferred | 2.4 Stimulus Preparation: "electromagnetically shielded insert phones (ER-3A, Etymotic; Fort Worth, TX, USA), binaurally at 62 dBA for each ear."<br>2.4 Stimulus Preparation: "The auditory stimuli were presented using a laptop connected to a Fireface UC"<br>2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>Insert phones are counted as headphones (stated). The paper does not say on what the video was shown; a screen is inferred from the laptop running the stimulus software and from video being shown. The device used to answer the question is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | self paced trials (differs) | inferred | Figure 1 caption: "A trial was defined as an uninterrupted EEG measurement when a stimulus was playing. In this study, trials were approximately 15 min in length."<br>2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>2.2.3 Ses-Shortstories01: "Two out of ten trials were randomly chosen for each participant and presented in speech-weighted noise (SNR = 5 dB)."<br>Each recording is one uninterrupted stretch of speech of about 15 minutes with no trials inside it. Each condition (a stimulus category, noise or not, video or not) fills a whole recording, so conditions are run in blocks; the order of the recordings is random per participant. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Abstract: "comprising 64-channel EEG recordings from 85 young individuals with normal hearing"<br>2.1 Participants: "data were collected from 85 participants (74 females/11 males"<br>Young normal-hearing adults, 18 to 30 years by the inclusion criteria. |

### Settings and material

**Material:** Continuous Dutch speech: a reference children's audiobook narrated by a male speaker heard by everyone, other children's and adult audiobooks (some split into parts of about 15 min, some with speech-weighted noise at 5 dB SNR, a few pitch-shifted), and single-speaker popular-science podcasts from the series Universiteit van Vlaanderen, some shown with a video of the speaker; one content question after each recording.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 15 (one recording) | min | stated | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>Figure 1 caption: "A trial was defined as an uninterrupted EEG measurement when a stimulus was playing. In this study, trials were approximately 15 min in length." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 6, 7, 8 or 10 | recordings per participant | stated | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>2. Methods: "divided into 6 to 10 recordings (i.e., an uninterrupted period in which a participant listens to a stimulus)" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 62 | dBA per ear, binaural | stated | 2.4 Stimulus Preparation: "electromagnetically shielded insert phones (ER-3A, Etymotic; Fort Worth, TX, USA), binaurally at 62 dBA for each ear." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 5 | dB SNR (speech to speech-weighted noise) in the noise recordings | stated | 2.2.2 EEG, list of stimulus categories: "Audiobooks with noise made for children, to which speech-weighted noise was added, as explained below, to obtain an SNR of 5 dB."<br>2.2.3 Ses-Shortstories01: "Two out of ten trials were randomly chosen for each participant and presented in speech-weighted noise (SNR = 5 dB)." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 2 of 10 recordings in noise (ses-shortstories01) | recordings | stated | 2.2.3 Ses-Shortstories01: "Two out of ten trials were randomly chosen for each participant and presented in speech-weighted noise (SNR = 5 dB)."<br>The share of recordings of one type, noise, is set by the design; the paper does not give the share of noise or video recordings for ses-varyingstories. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 90-150 min of speech; about 245 min for the whole session by Table 2 | min | stated | 2. Methods: "presented with speech stimuli for a duration ranging between 90 and 150 min"<br>Table 2, cumulative time (min): "5 10 25 50 65 115 120 170 175 185 245" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a comfortable chair in a soundproof booth, wearing insert earphones, and is told to listen, to keep still and to keep the eyes open. | stated | 2.3.1 EEG: "in a triple-walled, soundproof booth equipped with a Faraday cage"<br>2.3.1 EEG: "They were seated in a comfortable chair in the middle of the booth."<br>2.3.1 EEG: "Participants were instructed to listen to the speech while seated and minimize muscle movements."<br>2.3.1 EEG: "The subjects were told to keep their eyes open during the measurement."<br>2.4 Stimulus Preparation: "electromagnetically shielded insert phones (ER-3A, Etymotic; Fort Worth, TX, USA), binaurally at 62 dBA for each ear." |
| 2 | A recording of about 15 minutes of continuous speech plays: an audiobook, an audiobook with added speech-weighted noise, a podcast, or a podcast with a video of the speaker on view. | stated | Figure 1 caption: "A trial was defined as an uninterrupted EEG measurement when a stimulus was playing. In this study, trials were approximately 15 min in length."<br>2.2.2 EEG, list of stimulus categories: "Audiobooks made for children or adults."<br>2.2.2 EEG, list of stimulus categories: "Audiobooks with noise made for children, to which speech-weighted noise was added, as explained below, to obtain an SNR of 5 dB."<br>2.2.2 EEG, list of stimulus categories: "Each episode of this podcast answers a scientific question, lasts around 15 min, and is narrated by a single speaker."<br>2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown." |
| 3 | After the recording, one question about its content is asked. | stated | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli." |
| 4 | This is repeated for 6 to 10 recordings in an order randomized per participant, with the offer of a short break after every three. | stated | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>2.2.2 EEG: "The order of all the trials was randomized per participant."<br>2.2.2 EEG: "After three trials, the participants were asked if they wanted to have a short break." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus category: audiobook (children or adults), audiobook with speech-weighted noise (5 dB SNR), podcast, podcast with video of the speaker; the dynamic range of the podcasts (with or without video) was compressed by their producers and that of the audiobooks was not, so the two go together | stated | 2.2.2 EEG, list of stimulus categories: "Audiobooks made for children or adults."<br>2.2.2 EEG, list of stimulus categories: "Audiobooks with noise made for children, to which speech-weighted noise was added, as explained below, to obtain an SNR of 5 dB."<br>2.2.2 EEG, list of stimulus categories: "Each episode of this podcast answers a scientific question, lasts around 15 min, and is narrated by a single speaker."<br>2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>2.2.2 EEG: "The dynamic range of the podcasts and podcasts with video was compressed by the producers of the stimuli, while that of the audiobooks was not." |
| Session type, between participants: ses-shortstories01 (ten parts of children's audiobooks, two of them in noise; 26 participants) or ses-varyingstories (reference audiobook, a 30-min audiobook in two parts, three to five podcasts; 59 participants) | stated | 2.2.2 EEG: "The dataset collection consisted of two main session types, ses-shortstories01 and ses-varyingstories, differing in the presented stimuli."<br>2.2.3 Ses-Shortstories01: "It includes ten different parts of audiobooks for children."<br>2.2.3 Ses-Shortstories01: "Two out of ten trials were randomly chosen for each participant and presented in speech-weighted noise (SNR = 5 dB)."<br>2.2.3 Ses-Shortstories01: "For this session type, data from 26 participants are available."<br>2.2.4 Ses-Varyingstories: "Ses-varyingstories had a fixed reference audiobook_1 (which was presented to all subjects), an audiobook of around 30 min split into two parts, and three to five different podcasts per participant, chosen to keep an even distribution of the sex of the speaker."<br>2.2.4 Ses-Varyingstories: "For the ses-varyingstories type, data from 59 participants are available." |
| Speaker sex (male or female narrator), balanced across podcasts in ses-varyingstories | stated | 2.2.3 Ses-Shortstories01: "Two audiobooks, audiobook_1 and audiobook_4, were narrated by male speakers, the other by female speakers."<br>2.2.4 Ses-Varyingstories: "Ses-varyingstories had a fixed reference audiobook_1 (which was presented to all subjects), an audiobook of around 30 min split into two parts, and three to five different podcasts per participant, chosen to keep an even distribution of the sex of the speaker." |
| Video of the speaker: present or absent (the same podcast heard with and without video is compared) | stated | 2.2.2 EEG, list of stimulus categories: "while video material of the speaker was shown."<br>2.6.1 Analysis: "No significant difference was found between the podcast presented with or without video." |
| Pitch: for 3 participants, audiobook_1 was cut in two halves and a pitch-shifted version of each half was used (whether they also heard the unshifted halves is not clear from the text) | stated | 2.2.3 Ses-Shortstories01: "Additionally, 3 subjects listened to a different version of audiobook_1."<br>2.2.3 Ses-Shortstories01: "a pitch-shifted version was created and used for each half" |
| Control: the first 5 min of audiobook_1 played with no insert phones in the ears, for one participant | stated | 2.2.3 Ses-Shortstories01: "Finally, there was one control condition in which the first 5 min of audiobook_1 was presented to a subject who had no insert phones inserted (audiobook_1_artefact)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Neural tracking of the speech envelope: correlation between the envelope and the envelope reconstructed from the EEG by a linear backward model, per recording and frequency band | stated | 2.6.1 Linear Forward/Backward Modeling: "The backward model was used to detect neural tracking in each recording" |
| Correlation between the EEG predicted from the envelope by a linear forward model and the recorded EEG, per channel | stated | 2.6.1 Linear Forward/Backward Modeling: "The forward model was used to visualize the EEG channels for which the stimulus-related activity could be best predicted." |
| Match-mismatch accuracy of a deep network that tells the speech segment heard during an EEG segment from an imposter segment | stated | 2.6.2 Non-Linear Models: Match-Mismatch Paradigm: "In this paradigm, the models were given three inputs: a segment of the EEG recording, the timematched stimulus envelope segment, and a mismatched (imposter) stimulus envelope segment." |
| Answers to the question after each recording: stored with the data but not analysed | stated | 2.2.2 EEG: "As the questions were not calibrated, they merely motivated the participant to pay attention to the stimulus, and no further analysis of the answers is provided."<br>3.1 Raw Data: "containing extra information about the experiment, such as the answers to the questions that were asked" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | 1. Summary: "In order to study the neural processing of speech"<br>The dataset is built to study how the brain processes running speech. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>Stories and podcasts are understood as language; the question checks comprehension. |
| [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing) | coder | The material is connected narrative and expository speech of about 15 minutes. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | 2.2.2 EEG: "As the questions were not calibrated, they merely motivated the participant to pay attention to the stimulus, and no further analysis of the answers is provided."<br>The participant must keep attending to 15 minutes of speech; the question exists to keep them attending. |

### Participants and recording

**Participants:** n = 85. 85 young normal-hearing adults (74 female, 11 male), mean age 21.4 (sd 1.9), 18-30 years, native speakers of Dutch/Flemish, hearing thresholds of 30 dB HL or better from 125 to 8000 Hz; 26 in ses-shortstories01 and 59 in ses-varyingstories. The data of 11 participants are under restricted access; the NEMAR re-host leaves out 5 participants.

**Recorded:** EEG, BioSemi ActiveTwo, 64 active Ag-AgCl electrodes (10-20 system) plus two mastoid electrodes, 8192 Hz; triggers every second from the audio interface for alignment with the stimulus. A 3D scan of electrode positions (Polaris Krios) for every participant.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `continuous_episode` | One continuous story, talk or film is taken in as a whole, and the test asks about its content (what happened, what was said) and not whether a single item was seen before. items describes single words or pictures. | 2.2.2 EEG: "All participants listened to 6, 7, 8, or 10 trials, each of approximately 15 min."<br>The recordings are continuous speech of about 15 minutes each, heard as a whole. |
| rule test_form | `content_question` | The test is a question about the content of the material (what happened, who did what), with open, yes/no or multiple-choice answers, and not a choice of the studied item or a judgment of whether an item was studied. | 2.2.2 EEG: "After each trial, a question about the stimulus content was asked to determine attention to and comprehension of all audio stimuli."<br>One question about what the recording said; its form is not stated in the paper. |

### Game model limits

The material is continuous natural speech, said only as the nearest value items, and the test is one question about its content, for which no value of test_form fits. The paper says the questions only keep the participant attentive and are not analysed, and that the participant knew a question would follow is shown only by the dataset sidecar; what distinguishes the recordings (audiobook or podcast, noise, video of the speaker) is in the manipulations.

### Notes

Does a question follow each story? Yes: after every recording one question about its content was asked, so it is the test of the game and the one line of the list of answers - a single question after 15 minutes of listening, of which the paper says that it only made the participant pay attention and that the answers are not analysed. Not stated in the paper: the wording of the instruction beyond listening and keeping still, the form of the question (open or multiple choice) and the device used to answer it, whether participants knew a question would come, whether the question falls inside the EEG recording, the display used for the video, any fixation mark during audio-only recordings, and feedback. Table 2 shows three blocks of three stimuli (nine) while the text says 6, 7, 8 or 10 trials; the table is presumably a typical schedule. The task description and instructions in task-listeningActive_events.json were filled in by the NEMAR re-host conversion (dataset_description.json, GeneratedBy), not by the authors; they agree with the paper except that they call the video silent, which the paper does not say. Dataset differences from the paper: README.md line 7 (and the Notes of dataset_description.json) says the re-host covers 11 session types, shortstories01 and varyingStories01..10, while the paper (3.1 Raw Data) gives ses-varyingstoriesxx with xx = 01 to 09, that is 10 session folders. README.md line 9 lists 5 excluded participants; the paper says 11 participants' data (107 recordings) are under restricted access. README.md lines 47-51 list three listening recordings without enough triggers to align with the stimulus, which the paper does not mention.

## Resting state at the start and end of the EEG part (dataset label restingState)

With the insert earphones in and nothing playing, the participant sits still in the booth with the eyes open, once before the first story and once after the last.

**In the study:** The silent recordings at the start and the end of the EEG part of the session.

**In the dataset:** [nm000238](https://nemar.org/dataexplorer/detail?dataset_id=nm000238) `restingState`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Silent rest recordings at the start and end of the EEG part; eyes open by the general instruction; their length and purpose are not given in the paper.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState."<br>2.3.1 EEG: "The participant was then instructed to sit still while EEG was recorded. The subjects were told to keep their eyes open during the measurement."<br>Instructions: "Sit quietly and relax. No action is required." (source: dataset sidecar rest)<br>Nothing is presented and nothing is asked: the participant sits through silence. The paper says, for the EEG measurement in general, that the participants were told to sit still and keep their eyes open, which is taken to cover the rest recordings, and the events sidecar gives the instruction to sit quietly and relax, so this is instructed rest - Hold a state - and not Be observed. The paper itself only names the recordings; the sidecar text was written for the NEMAR re-host. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Instructions: "Sit quietly and relax. No action is required." (source: dataset sidecar rest)<br>The participant is asked to sit quietly; nothing is won or lost. |
| Phases | none | none | inferred | One silent block; no phases. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState."<br>One uninterrupted silent recording at each end of the EEG part. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Abstract: "comprising 64-channel EEG recordings from 85 young individuals with normal hearing" |

### Settings and material

**Material:** None: silence with the earphones in.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the first listening recording, the participant sits still in the booth with the eyes open while nothing plays, and the EEG is recorded. | inferred | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState."<br>2.3.1 EEG: "The participant was then instructed to sit still while EEG was recorded. The subjects were told to keep their eyes open during the measurement."<br>The paper states the silent recording at the start; the instruction to sit still with the eyes open is given for the EEG measurement in general and is taken to cover the rest recordings. |
| 2 | After the last listening recording, the same silent recording is made again. | stated | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Position: start or end of the EEG part | stated | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState." |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG (the paper reports no analysis of these recordings) | inferred | 3.1 Raw Data: "When the participant listened to silence, which happened at the start and end of the experiment, the task was restingState."<br>The paper's validation uses only the listening recordings; the events sidecar says the rest recordings serve as a baseline, which the paper does not say. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog | Linked to hedtsk_rest. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog | Linked to hedtsk_rest. |

### Participants and recording

**Participants:** n = 85. The same 85 participants; the paper does not say whether every session has both rest recordings.

**Recorded:** EEG, BioSemi ActiveTwo, 64 channels plus mastoids, 8192 Hz, as for the listening recordings.

### Notes

The paper mentions these recordings only in 3.1 Raw Data, to explain the task label, and in its example file tree; it does not give their length, the instruction, or any analysis of them. The eyes-open instruction is stated in the paper for the measurement in general and is taken to apply here. The task description and instruction in task-restingState_events.json were filled in by the NEMAR re-host conversion (dataset_description.json, GeneratedBy), not by the authors. Dataset difference from the paper: task-restingState_events.json line 30 says the rest recordings were used as a baseline for the speech-evoked response analyses; the paper describes no analysis that uses them. The sidecar says no auditory stimulus was presented, the paper that the participant listened to silence; these agree.

## Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files)

The participant hears short Dutch sentences of five words (name, verb, number, color, object) in noise through insert earphones and after each one picks the words heard from a grid of ten choices per word, plus a blank. The noise level adapts so as to find the signal-to-noise ratio at which half the speech is understood.

**In the study:** Behavioral screening before the EEG part of the session.

**In the dataset:** [nm000238](https://nemar.org/dataexplorer/detail?dataset_id=nm000238) `listeningActive`

### Relation to the catalog

**Variant "Speech-in-noise" of [Sensory Masking Task](../tasks/hedtsk_sensory_masking.md).** Sentences in noise, identified word by word, with an adaptive threshold: the speech-in-noise variant of the masking task. The checker's three differences are small: the variant lists words as well as text (here the words come in fixed five-word sentences, coded as text); the response device is not stated in the paper, so only the earphones are listed; and the next sentence is taken to wait for the answer (self-paced) where the variant has fixed-time trials.

The model differs from that variant on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option."<br>2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech"<br>Each sentence is answered on its own by saying which words were heard, under an instructed rule, and the answer depends only on the sentence just heard. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-noise-or-mask">noise or mask</a> | noise or mask | stated | 2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech"<br>2.2.1 Behavioral: "The last SNR value was used as an estimate of the SRT."<br>The sentences are heard in noise at a signal-to-noise ratio that the adaptive procedure changes. The kind of noise is not described for this test. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | assumed | No cue before a sentence is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>The answer is the sentence just heard. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>An answer follows every sentence. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-identify">identify</a> | identify | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option."<br>The participant says which words were heard, by picking them in the matrix. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | inferred | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>Participants were asked to indicate the sentence heard. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>The same job after every sentence; only the noise level changes. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]."<br>One sentence, then an answer. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>Every sentence is answered. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-categories">categories</a>** | free response (differs) | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option."<br>Each word is picked from a closed set shown in a matrix. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 11 | open | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option."<br>Ten words and a blank for each of the five places in the sentence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>The answer follows every sentence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option."<br>The answer is given on every sentence in a matrix the participant has to be shown, so the participant knew of it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Five picks for each sentence, one for each word. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no reward. |
| Phases | none | none | inferred | 2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]."<br>Two lists are for training and one for evaluation, but the job is the same in all three; that is practice, not a phase with a different rule. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | 2.2.1 Behavioral: "The lists were presented to the participants using electromagnetically shielded Ethymotic ER-3A insert phones, binaurally at 62 dBA for each ear." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-noise">noise</a>** | words, text, noise (differs) | inferred | 2.2.1 Behavioral: "Each sentence had a fixed syntactic structure of 5 words: name, verb, numeral, color, and object"<br>2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech"<br>Spoken five-word sentences, heard in noise (the threshold is a signal-to-noise ratio). The matrix of answer words is the response display, not material. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>** | computer screen, keys or buttons, headphones, microphone (differs) | stated | 2.2.1 Behavioral: "The lists were presented to the participants using electromagnetically shielded Ethymotic ER-3A insert phones, binaurally at 62 dBA for each ear."<br>Insert phones. The paper does not say how the words were chosen in the matrix (screen and mouse, touch screen, or an examiner). |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | fixed time trials, adaptive trials (differs) | inferred | 2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]."<br>2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>The adaptive procedure of Brand and Kollmeier sets the signal-to-noise ratio of each sentence from the answers. That the next sentence waits for the answer is inferred. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Abstract: "comprising 64-channel EEG recordings from 85 young individuals with normal hearing" |

### Settings and material

**Material:** Sentences of the Flemish matrix test: five words in a fixed order (name, verb, numeral, color, object), drawn from ten choices per position, heard in noise.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 3 lists of 20 sentences (2 for training, 1 for evaluation) | sentences | stated | 2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 62 | dBA per ear, binaural | stated | 2.2.1 Behavioral: "The lists were presented to the participants using electromagnetically shielded Ethymotic ER-3A insert phones, binaurally at 62 dBA for each ear." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | 50% of speech understood (the speech reception threshold the procedure converges on) | - | stated | 2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant hears a five-word sentence in noise through insert earphones in both ears. | stated | 2.2.1 Behavioral: "Each sentence had a fixed syntactic structure of 5 words: name, verb, numeral, color, and object"<br>2.2.1 Behavioral: "The lists were presented to the participants using electromagnetically shielded Ethymotic ER-3A insert phones, binaurally at 62 dBA for each ear." |
| 2 | The participant indicates the sentence heard by choosing one of ten words, or a blank, for each of the five positions in a matrix. | stated | 2.2.1 Behavioral: "After each sentence, participants were asked to indicate the heard sentence using a 5"<br>2.2.1 Behavioral: "matrix containing ten possibilities for each word and a blank option." |
| 3 | The signal-to-noise ratio of the next sentence is adapted to the answers; three lists of 20 sentences are run in random order, two for training and one for evaluation. | stated | 2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]."<br>2.2.1 Behavioral: "The order of the three lists was randomized across participants." |
| 4 | The last signal-to-noise ratio is taken as the speech reception threshold. | stated | 2.2.1 Behavioral: "The last SNR value was used as an estimate of the SRT." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Signal-to-noise ratio, set adaptively from sentence to sentence | stated | 2.2.1 Behavioral: "The test consisted of 3 lists (2 for training, 1 for evaluation) of 20 sentences following the adaptive procedure of Brand et al. [38]."<br>2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech" |

| Measurement | Basis | Evidence |
|---|---|---|
| Speech reception threshold (dB SNR for 50% of the speech understood) | stated | 2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech"<br>2.2.1 Behavioral: "The last SNR value was used as an estimate of the SRT." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | catalog | 2.2.1 Behavioral: "speech reception threshold (SRT, the signal-to-noise ratio (SNR) at which 50% speech"<br>Linked to the speech-in-noise variant. |
| [Masking](../processes/awareness_agency_and_metacognition.md#hed-masking) | catalog | Linked to hedtsk_sensory_masking. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog | Linked to hedtsk_sensory_masking. |

### Participants and recording

**Participants:** n = 85. The same 85 participants; mean threshold -8.9 dB SNR (sd 0.6).

**Recorded:** Behavioral only; no EEG during the matrix test (the EEG cap is fitted afterwards).

### Notes

Modeled because the paper describes it and its behavioral files carry the dataset label listeningActive. Not stated: the type of masking noise in this test, the starting signal-to-noise ratio and step rule (only a citation to Brand and Kollmeier), the device used to pick the words, and feedback. The paper uses the threshold to describe the sample, not as a criterion for inclusion.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Listening to stories and podcasts with a question after each (dataset label listeningActive): 2 answers are still `assumed`
- Listening to stories and podcasts with a question after each (dataset label listeningActive): 1 answers use the nearest value
- Listening to stories and podcasts with a question after each (dataset label listeningActive): 1 answers have no value that fits
- Listening to stories and podcasts with a question after each (dataset label listeningActive): 6 differences from hedvar_language_comprehension__cross_modal_self_paced_listening
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   rule retention_interval: 'minutes', catalog 'seconds'
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   game_answer form: 'free_response', catalog 'categories'
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   facet stimulus_type: ['faces', 'noise', 'text', 'video'], catalog ['text']
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   facet task_io_device: ['computer_screen', 'headphones'], catalog ['headphones', 'keys_or_buttons']
- Listening to stories and podcasts with a question after each (dataset label listeningActive):   facet trial_structure: ['blocked_trials', 'continuous_recording'], catalog ['self_paced_trials']
- Resting state at the start and end of the EEG part (dataset label restingState): 0 differences from the base form of hedtsk_rest
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files): 3 answers are still `assumed`
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files): 4 differences from hedvar_sensory_masking__speech_in_noise
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files):   game_answer form: 'categories', catalog 'free_response'
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files):   facet stimulus_type: ['noise', 'text'], catalog ['noise', 'text', 'words']
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files):   facet task_io_device: ['headphones'], catalog ['computer_screen', 'headphones', 'keys_or_buttons', 'microphone']
- Flemish matrix test (speech reception threshold in noise; dataset label listeningActive, beh files):   facet trial_structure: ['adaptive_trials', 'self_paced_trials'], catalog ['adaptive_trials', 'fixed_time_trials']
