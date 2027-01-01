# Habersetzer et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Habersetzer, T., Steuer, S., Radeloff, A., &amp; Meyer, B. T. (2025). MEG-SCANS - A comprehensive magnetoencephalography speech dataset with Stories, Chirps and Noisy Sentences. Scientific Data, 12, 1938.

**Paper:** DOI [10.1038/s41597-025-06397-4](https://doi.org/10.1038/s41597-025-06397-4); [full text read](https://doi.org/10.1038/s41597-025-06397-4)

**Datasets:** NEMAR [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468); OpenNeuro [ds006468](https://openneuro.org/datasets/ds006468)

**Model file:** `data/paper_models/habersetzer_2025_meg_scans_comprehensive.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published data descriptor (Scientific Data 12, 1938), full text extracted from the PDF, with Fig. 1 (the schematic of the session) seen in the PDF. The paper refers to no supplementary methods.

**Tasks modeled:** Speech reception threshold procedure (OLSA training and test list, words repeated aloud), Listening to noisy OLSA sentences (task-olsa), Up-chirps before each audiobook part (task-audiobook, first part of the recording), Listening to audiobooks with comprehension questions (task-audiobook)

## Session structure

**the single MEG session.** One visit: a hearing test, preparation, the threshold procedure and the noisy sentences, then two audiobooks of two parts each, with breaks between. A structural MRI follows, or is made on another day.

**Order of the parts:** fixed. Methods, Study Design: "The order of experimental blocks remained constant across all subjects." Fig. 1 caption: "Schematic of the experimental paradigm, detailing the sequence and content of the MEG measurement blocks." Methods, Study Design: "Prior to the MEG measurements, the pure-tone audiogram was measured" Methods, acoustic stimulation: "scan of the head was acquired for each subject at the end of the MEG experiment or during an additional appointment" Methods, Study Design, task-noise: "two empty-room MEG recordings, each lasting approximately three minutes, were acquired at the beginning and end of the experiment" Background &amp; Summary: "120 sentences in noise from the OLSA matrix test ( ≈10 min per participant)" The order of the blocks is stated to be the same for everyone; the order given here and the lengths in the notes are those of the schematic, which gives about 2.5 hours in all, except the 3 minutes of the empty-room recordings and the 10 minutes of the noisy sentences, which are from the text. The order of the sentences within the OLSA recording was random.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | pure-tone audiogram, a hearing test before the MEG | not modeled here | 10 min. Not modeled: the paper gives the equipment and the criterion for normal hearing, and not what the participant did. |
| 2 | preparation (electrodes, head coils, digitizing the head) | not modeled here | 30 min. Not a task. |
| 3 | empty-room recording | not modeled here | About 3 min of recording with nobody in the MEG. Not a task. |
| 4 | threshold procedure: a training list and a test list | modeled below: **Speech reception threshold procedure (OLSA training and test list, words repeated aloud)** | First part of the OLSA block, which is 20 min in all; a break follows. |
| 5 | 120 noisy sentences | modeled below: **Listening to noisy OLSA sentences (task-olsa)** | About 10 min; a break follows. |
| 6 | 60 up-chirps | modeled below: **Up-chirps before each audiobook part (task-audiobook, first part of the recording)** | At the start of each of the four audiobook parts. |
| 7 | audiobook I, two parts, three questions after each | modeled below: **Listening to audiobooks with comprehension questions (task-audiobook)** | 25 min with the chirps, the questions and a break between the parts; a break follows. |
| 8 | audiobook II, two parts, three questions after each | modeled below: **Listening to audiobooks with comprehension questions (task-audiobook)** | 25 min, laid out in the same way, with 60 up-chirps before each part. |
| 9 | empty-room recording | not modeled here | About 3 min of recording with nobody in the MEG. Not a task. |
| 10 | structural MRI | not modeled here | 10 min, at the end or on another day. Not a task. |

## Speech reception threshold procedure (OLSA training and test list, words repeated aloud)

The participant hears short German sentences in noise and after each one says aloud the words they understood. The level of the speech is adjusted from the answers until half of the words are understood.

**In the study:** MEG session, before the OLSA sentence presentation

### Relation to the catalog

**Variant "Speech-in-noise" of [Sensory Masking Task](../tasks/hedtsk_sensory_masking.md).** Sentences in noise, the words said back, with the level varied to find the threshold: the speech-in-noise variant. The differences the checker lists are of delivery only: the material is coded as text and not also as words, the paper does not say how the answers were taken down, and no pacing is stated.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>On every sentence the participant works out from the sound which words were said, by an instructed rule, and says them. The nearest other game is study_then_be_tested, because the sentence is over when it is repeated; what limits the answer is hearing the words in the noise and not keeping them, and the catalog has the same job, the speech-in-noise form of the masking task, as respond_based_on_rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-noise-or-mask">noise or mask</a> | noise or mask | inferred | Methods, Study Design, task-olsa: "L50 corresponds to the SNR at which a subject achieves a 50% probability of correct responses."<br>Methods, Study Design, task-olsa: "The sentences, spoken by a male speaker, were divided into six lists, each containing 20 sentences, and embedded within a continuous background noise stream."<br>The threshold is a signal-to-noise ratio, so the sentences of this procedure were heard in noise; the paper describes the noise itself for the sentence presentation that follows. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | The paper mentions no signal before a sentence and does not say that there was none. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The answer depends only on the sentence just heard. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The words of each sentence are to be repeated; a sentence of which nothing was understood would get no words, which is not a rule to hold back. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-identify">identify</a> | identify | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The participant says which words were heard. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The participants were told what to do. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>Methods, Study Design, task-olsa: "This adaptive procedure continuously adjusted the speech presentation level L to converge on each subject’s L50."<br>One instruction is given for the training list and the test list; only the speech level changes. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>Each sentence is followed by its own answer. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>Every sentence calls for an answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | inferred | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The participant says whatever words were understood. The matrix test draws its words from a fixed set, but the paper does not say that the participants knew the set or saw it, so categories is not supported. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The words are repeated for each sentence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>Repeating the words is the instruction. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Several words may be said for one sentence; the count of words understood gives the threshold. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Subjects: "were compensated for their time"<br>Nothing is said to be won or lost in the task; the payment for time is for taking part and is not a motivator. |
| Phases | none | none | inferred | Methods, Study Design, task-olsa: "This estimation employed an adaptive procedure using two lists of 20 sentences each (one for training, one for testing), conducted within the MEG."<br>One list is called training and one testing, but both ask for the same job and the training is practice, not the learning of a relation that the second list tests. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sentences are heard. The fixation cross on the screen is not task material. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-noise">noise</a>** | words, text, noise (differs) | inferred | Methods, Study Design, task-olsa: "This estimation employed an adaptive procedure using two lists of 20 sentences each (one for training, one for testing), conducted within the MEG."<br>Methods, Study Design, task-olsa: "L50 corresponds to the SNR at which a subject achieves a 50% probability of correct responses."<br>Spoken sentences in noise. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>** | computer screen, keys or buttons, headphones, microphone (differs) | inferred | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The sound reaches the ears through insert earphones, which is sound through headphones. How the spoken answers were taken down, by a person or through a microphone, is not stated, so no device is listed for the answer. The screen carried only the fixation cross. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>** | fixed time trials, adaptive trials (differs) | stated | Methods, Study Design, task-olsa: "This adaptive procedure continuously adjusted the speech presentation level L to converge on each subject’s L50."<br>The level follows the participant's answers. Whether the next sentence waited for the answer is not stated, so no pacing value is given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Methods, Subjects: "Twenty-four adults (16 females, 8 males; mean age = 25 years, SD = 3), all native speakers of German, were recruited from the University Campus Oldenburg."<br>A mean age of 25 years with a standard deviation of 3 places the group in young adulthood; the range is not given. |

### Settings and material

**Material:** Spoken German sentences from the Oldenburger Matrix Sentence Test, two lists of 20, heard in noise.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 | sentences (one training list and one test list of 20) | stated | Methods, Study Design, task-olsa: "This estimation employed an adaptive procedure using two lists of 20 sentences each (one for training, one for testing), conducted within the MEG." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | 50 | % correct (the point the adaptive procedure aims at) | stated | Methods, Study Design, task-olsa: "L50 corresponds to the SNR at which a subject achieves a 50% probability of correct responses."<br>Methods, Study Design, task-olsa: "This adaptive procedure continuously adjusted the speech presentation level L to converge on each subject’s L50." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in the MEG with insert earphones and hears a sentence in noise. | inferred | Methods, Study Design, task-olsa: "This estimation employed an adaptive procedure using two lists of 20 sentences each (one for training, one for testing), conducted within the MEG."<br>Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The general statement on sound delivery is taken to cover this procedure, which was run within the MEG. |
| 2 | The participant says aloud the words they understood from the sentence. | stated | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence." |
| 3 | The level of the speech is adjusted, and the next sentence follows, to the end of the list. | stated | Methods, Study Design, task-olsa: "This adaptive procedure continuously adjusted the speech presentation level L to converge on each subject’s L50." |
| 4 | One list is run for training and one for testing; the threshold from the test list sets the levels of the later sentence presentation. | stated | Methods, Study Design, task-olsa: "This estimation employed an adaptive procedure using two lists of 20 sentences each (one for training, one for testing), conducted within the MEG."<br>Data Records, Behavioral Data: "The latter SRT was specifically used during the OLSA MEG task to individualize stimulus presentation at target intelligibility levels." |
| 5 | The participant keeps the gaze on a fixation cross on the screen throughout. | stated | Methods, Study Design: "During the experiment, subjects were instructed to maintain their gaze on a fixation cross displayed on the screen." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Speech level relative to the noise, set by the adaptive procedure. | stated | Methods, Study Design, task-olsa: "This adaptive procedure continuously adjusted the speech presentation level L to converge on each subject’s L50." |

| Measurement | Basis | Evidence |
|---|---|---|
| Speech reception threshold: the signal-to-noise ratio at which half of the words are correctly identified, one for each of the two lists. | stated | Background &amp; Summary: "the signal-to-noise ratio (SNR) at which 50% of words are correctly identified by a listener"<br>Data Records, Behavioral Data: "Contains measured SRTs for the OLSA obtained during both training and the main test run." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Background &amp; Summary: "This combination enables a direct investigation of the link between neurophysiological responses and behavioral measures of speech comprehension."<br>The threshold is used as the behavioral measure of speech understanding. |
| [Masking](../processes/awareness_agency_and_metacognition.md#hed-masking) | catalog | Linked to hedtsk_sensory_masking. |
| [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition) | coder | Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>The words of each sentence have to be recognized one by one. |

### Participants and recording

**Participants:** n = 24. 24 adults (16 females, 8 males; mean age 25 years, SD 3), native speakers of German, normal hearing by pure-tone audiogram, no reported history of neurological disorders.

**Recorded:** Behavioral only: the threshold of each list. The procedure was run in the MEG, but the paper lists no MEG recording of it.

### Notes

No label of the dataset's recordings covers this procedure. The paper says that its results are stored as behavioral data under the label OlsaMatrixTest, which is not among the task labels of the dataset's record, so nothing is linked. Timing: the time between sentences in this procedure is not stated. Not stated in the paper: the rule by which the level changes, the starting level, how the answers were taken down and scored, whether participants saw or knew the word set, whether feedback was given, and what the noise was in this procedure as distinct from the presentation that follows. Repeating a sentence that is over could be read as study_then_be_tested under the working rule on words that are gone when they are said (provisional, 2026-12-23); that rule was made for text shown on a screen.

## Listening to noisy OLSA sentences (task-olsa)

The participant hears 120 short German sentences in a steady background noise while looking at a fixation cross. How well the sentences can be understood differs from list to list. The paper mentions no answer to these sentences.

**In the study:** MEG session, OLSA recording

**In the dataset:** [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468) `olsa`

### Relation to the catalog

**New task.** No catalog task is listening to speech with nothing asked. The nearest by material is the speech-in-noise variant of hedtsk_sensory_masking, where the words are reported; the nearest by game is hedtsk_mismatch_negativity, which needs a repeated standard with a rare deviant that the participant ignores.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Study Design, task-olsa: "Sentences during the following OLSA task were presented with an inter-stimulus interval (ISI) of at least 1 s, with an additional 200 ms jitter."<br>Methods, Study Design, task-olsa: "The SRT, denoted as L50, was individually estimated for each subject prior to the main sentence presentation."<br>Methods, Study Design, task-olsa: "The subjects were instructed to repeat the words they understood from each sentence."<br>Background &amp; Summary: "A brief, non-exhaustive overview of exemplary MEG datasets for passive listening tasks is presented in Table 1."<br>The paper describes presentation, timing and triggers for these sentences and no answer to them. The instruction to repeat the words is given for the threshold procedure before them. The gap is given as at least 1 s and is not said to wait for an answer. The list of behavioral data has the thresholds of the training and test lists and the percentage of correct audiobook answers, and nothing for these 120 sentences. The paper also places its dataset among passive listening datasets. If the participants were asked to repeat or remember the words here too, the game would be respond_based_on_rules or study_then_be_tested. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | Abstract: "Each subject listened to approximately one hour of stimuli, including two audiobooks, sentences from the Oldenburger Matrix Sentence Test (OLSA) for Speech Reception Threshold (SRT) assessment, and short up-chirps used to assess MEG signal quality."<br>The paper gives no instruction for these sentences beyond looking at the fixation cross. That the participants were to listen is taken from the wording of the abstract; the other value, none, would be right if nothing was said about the sound. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Study Design, task-olsa: "Sentences during the following OLSA task were presented with an inter-stimulus interval (ISI) of at least 1 s, with an additional 200 ms jitter."<br>Each sentence is one item with its own onset and a gap after it, although the background noise runs on. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Subjects: "were compensated for their time"<br>Nothing is said to be won or lost in the task; the payment for time is for taking part and is not a motivator. |
| Phases | none | inferred | Methods, Study Design, task-olsa: "120 German sentences from the Oldenburger Matrix Sentence Test28 were presented."<br>One kind of trial throughout; nothing is learned and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sentences and the noise are heard. The fixation cross on the screen is not task material. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-noise">noise</a> | stated | Methods, Study Design, task-olsa: "The sentences, spoken by a male speaker, were divided into six lists, each containing 20 sentences, and embedded within a continuous background noise stream."<br>Spoken sentences in a continuous background noise. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sound reaches the ears through insert earphones, which is sound through headphones. The screen carried only the fixation cross. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Methods, Study Design, task-olsa: "Sentences during the following OLSA task were presented with an inter-stimulus interval (ISI) of at least 1 s, with an additional 200 ms jitter."<br>Methods, Study Design, task-olsa: "Each list was presented at a fixed estimated target intelligibility level (20%, 40%, 50%, 60%, 80% and 95%)."<br>Methods, Study Design, task-olsa: "Sentence presentation order was randomized, and individual sentence onsets were precisely triggered."<br>The sentences follow at a set gap, and each list of 20 has one level. That the lists were played one after another is read from the text, which speaks of each list being presented at its level; the schematic names the six lists without showing their order. The sentence order is also said to be randomized, and if that was across the lists the value would be interleaved_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | inferred | Methods, Subjects: "Twenty-four adults (16 females, 8 males; mean age = 25 years, SD = 3), all native speakers of German, were recruited from the University Campus Oldenburg."<br>A mean age of 25 years with a standard deviation of 3 places the group in young adulthood; the range is not given. |

### Settings and material

**Material:** 120 spoken German sentences from the Oldenburger Matrix Sentence Test, one male speaker, in continuous noise made from the same speech material; the paper calls them meaningless sentences with a simple structure.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 | sentences (six lists of 20) | stated | Methods, Study Design, task-olsa: "120 German sentences from the Oldenburger Matrix Sentence Test28 were presented."<br>Methods, Study Design, task-olsa: "The sentences, spoken by a male speaker, were divided into six lists, each containing 20 sentences, and embedded within a continuous background noise stream." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 20, 40, 50, 60, 80, 95 | % estimated intelligibility (the signal-to-noise ratio is set for each participant) | stated | Methods, Study Design, task-olsa: "Each list was presented at a fixed estimated target intelligibility level (20%, 40%, 50%, 60%, 80% and 95%)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 65 | dB SPL (background noise) | stated | Methods, acoustic stimulation: "The background noise in the OLSA task was maintained at 65 dB SPL, as was the long-term sound level of the two audiobooks." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per participant, approximately | stated | Background &amp; Summary: "120 sentences in noise from the OLSA matrix test ( ≈10 min per participant)" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A continuous background noise plays through insert earphones. | stated | Methods, Study Design, task-olsa: "The sentences, spoken by a male speaker, were divided into six lists, each containing 20 sentences, and embedded within a continuous background noise stream."<br>Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones" |
| 2 | Sentences are played one after another in the noise, in random order, 20 at each of six levels of intelligibility. | stated | Methods, Study Design, task-olsa: "The sentences, spoken by a male speaker, were divided into six lists, each containing 20 sentences, and embedded within a continuous background noise stream."<br>Methods, Study Design, task-olsa: "Each list was presented at a fixed estimated target intelligibility level (20%, 40%, 50%, 60%, 80% and 95%)."<br>Methods, Study Design, task-olsa: "Sentence presentation order was randomized, and individual sentence onsets were precisely triggered." |
| 3 | The participant listens; no answer is asked. | inferred | Methods, Study Design, task-olsa: "Sentences during the following OLSA task were presented with an inter-stimulus interval (ISI) of at least 1 s, with an additional 200 ms jitter."<br>Background &amp; Summary: "A brief, non-exhaustive overview of exemplary MEG datasets for passive listening tasks is presented in Table 1."<br>The paper mentions no answer for these sentences. |
| 4 | The participant keeps the gaze on a fixation cross on the screen throughout. | stated | Methods, Study Design: "During the experiment, subjects were instructed to maintain their gaze on a fixation cross displayed on the screen." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Estimated intelligibility of the list: 20%, 40%, 50%, 60%, 80% or 95%, set through the signal-to-noise ratio from the participant's own threshold. | stated | Methods, Study Design, task-olsa: "Each list was presented at a fixed estimated target intelligibility level (20%, 40%, 50%, 60%, 80% and 95%)."<br>Methods, Study Design, task-olsa: "The corresponding SNRs required to achieve these intelligibility levels were estimated based on each subject’s fitted psychometric function34" |

| Measurement | Basis | Evidence |
|---|---|---|
| Correlation between the speech envelope of a sentence and the envelope reconstructed from the MEG by a decoder trained on the audiobooks, at each level. | stated | Technical Validation: "This trained decoder was then applied to unseen OLSA sentences to demonstrate a link between behaviorally measured speech intelligibility and MEG signals56." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Background &amp; Summary: "This combination enables a direct investigation of the link between neurophysiological responses and behavioral measures of speech comprehension."<br>The dataset links the brain response to these sentences with the understanding of speech. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | The response to the speech envelope in noise is what is measured. |
| [Masking](../processes/awareness_agency_and_metacognition.md#hed-masking) | coder | Methods, Study Design, task-olsa: "Each list was presented at a fixed estimated target intelligibility level (20%, 40%, 50%, 60%, 80% and 95%)."<br>The noise makes a set share of the words impossible to understand. |

### Participants and recording

**Participants:** n = 24. 24 adults (16 females, 8 males; mean age 25 years, SD 3), native speakers of German, normal hearing by pure-tone audiogram, no reported history of neurological disorders.

**Recorded:** MEG, Elekta Neuromag Triux, 306 sensors (204 planar gradiometers, 102 magnetometers), 1000 Hz, online band-pass 0.1 to 330 Hz, seated upright at 68 degrees; with ECG, vertical and horizontal EOG and five head position indicator coils.

### Game model limits

The model says only that sound is taken in with no answer. That the understanding of the sentences was graded from 20% to 95% is held in the settings and the manipulations and not in the game.

### Notes

Timing: the sentences came with an inter-stimulus interval (ISI) of at least 1 s, with an additional 200 ms jitter. Not stated in the paper: what the participants were told to do with these sentences, whether they answered, and whether the random order was within a list or across lists. For sub-01 a preliminary version of the paradigm was run, with EEG recorded at the same time.

## Up-chirps before each audiobook part (task-audiobook, first part of the recording)

Before each audiobook part begins, the participant hears 60 short rising sound sweeps, one every second or so, while looking at a fixation cross. Nothing is asked about them.

**In the study:** MEG session, start of each audiobook recording

**In the dataset:** [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468) `audiobook1`, [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468) `audiobook2`

### Relation to the catalog

**New task.** No catalog task is hearing one repeated simple sound with nothing asked, to record the evoked response. The nearest, hedtsk_mismatch_negativity, needs a rare deviant among the repeated sounds, and here every sound is the same.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Methods, Study Design, task-audiobook: "These up-chirps served as short transient stimuli, providing a well-understood baseline measurement to assess MEG signal quality."<br>The sweeps are played to get a well-known brain response, and no judgment of them is mentioned. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | Abstract: "Each subject listened to approximately one hour of stimuli, including two audiobooks, sentences from the Oldenburger Matrix Sentence Test (OLSA) for Speech Reception Threshold (SRT) assessment, and short up-chirps used to assess MEG signal quality."<br>The paper gives no instruction for the sweeps beyond looking at the fixation cross. That the participants were to listen is taken from the wording of the abstract; the other value, none, would be right if nothing was said about them. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Each sweep is one item with its own onset, and a gap of at least 1.1 s follows it. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Subjects: "were compensated for their time"<br>Nothing is said to be won or lost in the task; the payment for time is for taking part and is not a motivator. |
| Phases | none | inferred | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>One kind of event throughout; nothing is learned and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sweeps are heard. The fixation cross on the screen is not task material. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | stated | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Methods, Study Design, task-audiobook: "These up-chirps served as short transient stimuli, providing a well-understood baseline measurement to assess MEG signal quality."<br>A frequency sweep is a simple synthesized sound with no meaning of its own, which is what the value says, although its examples have steady pitch. The paper calls the sweeps short transient stimuli, so clicks, for brief ticks, is the other value; it would lose that the frequency rises. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sound reaches the ears through insert earphones, which is sound through headphones. The screen carried only the fixation cross. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | inferred | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>The sweeps come at a set gap with a small random addition, and no answer is waited for. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | inferred | Methods, Subjects: "Twenty-four adults (16 females, 8 males; mean age = 25 years, SD = 3), all native speakers of German, were recruited from the University Campus Oldenburg."<br>A mean age of 25 years with a standard deviation of 3 places the group in young adulthood; the range is not given. |

### Settings and material

**Material:** Short up-chirps: sounds whose frequency rises from 0.1 Hz to 10 kHz, at a comfortable listening level.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 60 | sweeps per audiobook block (240 per participant; 150 per block for sub-02, none for sub-01) | stated | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Background &amp; Summary: "240 short chirp stimuli, unless stated otherwise"<br>Data Records, Subject Data Integrity and Exceptions: "Furthermore, chirp stimuli were not included in sub-01’s audiobook recordings, and the audiobook2 recordings have been withheld due to distribution restrictions on the source audio."<br>Data Records, Subject Data Integrity and Exceptions: "However, the experimental paradigm for the chirp stimuli within the audiobook recordings involved 150 chirp presentations per block instead of the standard 60 used for all subsequent subjects." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | At the start of an audiobook block 60 short rising sweeps are played through insert earphones. | stated | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones" |
| 2 | The participant hears them; no answer is asked. | inferred | Methods, Study Design, task-audiobook: "These up-chirps served as short transient stimuli, providing a well-understood baseline measurement to assess MEG signal quality."<br>The paper mentions no answer to the sweeps. |
| 3 | The participant keeps the gaze on a fixation cross on the screen throughout. | stated | Methods, Study Design: "During the experiment, subjects were instructed to maintain their gaze on a fixation cross displayed on the screen." |
| 4 | The audiobook part follows in the same recording. | stated | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Fig. 1 caption: "Schematic of the experimental paradigm, detailing the sequence and content of the MEG measurement blocks." |

| Measurement | Basis | Evidence |
|---|---|---|
| Auditory evoked fields to the sweeps and the position of the dipoles fitted to them. | stated | Technical Validation: "Auditory evoked fields (AEFs) were computed from responses to chirp stimuli and analyzed with dipole fitting" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Methods, Study Design, task-audiobook: "These up-chirps served as short transient stimuli, providing a well-understood baseline measurement to assess MEG signal quality."<br>The evoked response of the auditory cortex to a simple sound is measured. |
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | coder | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>The sweeps have no content beyond their acoustic form. |

### Participants and recording

**Participants:** n = 23. The 24 adults of the study (16 females, 8 males; mean age 25 years, SD 3) without sub-01, whose recordings had no sweeps.

**Recorded:** MEG, Elekta Neuromag Triux, 306 sensors (204 planar gradiometers, 102 magnetometers), 1000 Hz, online band-pass 0.1 to 330 Hz, seated upright at 68 degrees; with ECG, vertical and horizontal EOG and five head position indicator coils.

### Game model limits

The model says only that sound is taken in with no answer. That the sweeps are a check of signal quality placed before the story, and not a task of interest to the participant, is said in the notes only.

### Notes

Timing: the sweeps came with an ISI of at least 1.1 s, plus 200 ms jitter. The sweeps and the story that follows are two entries because their games differ and they come one after the other in the same recording (provisional, 2026-12-21). Not stated in the paper: what the participants were told about the sweeps, and the length of one sweep.

## Listening to audiobooks with comprehension questions (task-audiobook)

The participant listens to two short stories by Edgar Allan Poe read in German, each about 20 minutes long and played in two parts, while looking at a fixation cross. After each part they answer three questions about what they heard.

**In the study:** MEG session, two audiobook recordings of two runs each

**In the dataset:** [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468) `audiobook1`, [on006468](https://nemar.org/dataexplorer/detail?dataset_id=on006468) `audiobook2`

### Relation to the catalog

**New variant of the variant "Cross-Modal Self-Paced Listening" of [Language Comprehension Task](../tasks/hedtsk_language_comprehension.md).** A story is heard, nothing is asked while it runs and questions about its content follow, which is the procedure of the catalog task. None of its variants is listening to a continuous story: the one compared with is the only heard form, but there each key press plays the next segment of a sentence. The missing form is continuous story listening with questions after each part.

The model differs from that variant on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | inferred | Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Background &amp; Summary: "A brief, non-exhaustive overview of exemplary MEG datasets for passive listening tasks is presented in Table 1."<br>The story is taken in with no judgment asked while it runs, and questions about its content follow every part. The paper does not say that the questions were announced; because they came after all four parts, the participant knew of them from the second part on at the latest, and the working rule counts questions after every run as known (provisional, 2026-12-18). If only the brain response counted, the game would be experience_passively, and the paper places its data among passive listening datasets. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Each part is heard once and has its own questions. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | inferred | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Fig. 1 caption: "Schematic of the experimental paradigm, detailing the sequence and content of the MEG measurement blocks."<br>The questions come straight after the part; the schematic shows nothing between them. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>The questions come after the part has ended. |
| Rule: *How long is it held?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-minutes">minutes</a> (default)** | seconds (differs) | inferred | Methods, Study Design, task-audiobook: "Two German public-domain audiobooks were presented, each approximately 20 min in duration."<br>Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>A part lasts about ten minutes, half of a story of about 20, so what is asked was heard up to minutes before; the paper does not give the delay itself. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-continuous-episode">continuous episode</a>** | items (differs) | inferred | Methods, Study Design, task-audiobook: "Two German public-domain audiobooks were presented, each approximately 20 min in duration."<br>Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>What is taken in is one continuous story, played in two parts, and not single items. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | assumed | The paper does not report what the participants were told about the stories; nothing points to a cue to forget. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Abstract: "Each subject listened to approximately one hour of stimuli, including two audiobooks, sentences from the Oldenburger Matrix Sentence Test (OLSA) for Speech Reception Threshold (SRT) assessment, and short up-chirps used to assess MEG signal quality."<br>Methods, Study Design: "During the experiment, subjects were instructed to maintain their gaze on a fixation cross displayed on the screen."<br>Listening is the only job; looking at the fixation cross is part of how the story is delivered. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-content-question">content question</a> | content question | inferred | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Three comprehension questions about the story follow each part. The paper does not say whether the questions were open or offered alternatives. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a>** | discrete trials (differs) | inferred | Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Each part of the story is heard without a break, and nothing in it marks a trial; the questions come after it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | assumed | Data Records, Behavioral Data: "After each of the four audiobook recordings, three comprehension questions were posed. The resulting data represent the percentage of correct answers."<br>The paper says only that the answers were scored as right or wrong. A set of alternatives is the usual form in the matched catalog task; free_response would be right if the questions were open, and the question list would settle it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>The questions come after each part of the story. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | **<a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a>** | told in advance (differs) | inferred | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>The paper does not say whether the participants were told of the questions before the first part. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Three questions after each of the four parts, twelve in all. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Subjects: "were compensated for their time"<br>Nothing is said to be won or lost in the task; the payment for time is for taking part and is not a motivator. |
| Phases | none | none | inferred | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Each part is heard and then asked about; study and test are the game itself and not phases of a session. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The stories are heard. How the questions were put, spoken or on the screen, is not stated. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | text | stated | Methods, Study Design, task-audiobook: "Two German public-domain audiobooks were presented, each approximately 20 min in duration."<br>Methods, Study Design, task-audiobook: "These audiobooks were narrated by members of the working group: one male speaker for each audiobook."<br>Spoken connected language. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>** | headphones, keys or buttons (differs) | stated | Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones"<br>The sound reaches the ears through insert earphones, which is sound through headphones. The device for the questions and answers is not stated. The screen is mentioned only for the fixation cross. |
| Facet: Trial structure | **none** | self paced trials (differs) | - |  |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Methods, Subjects: "Twenty-four adults (16 females, 8 males; mean age = 25 years, SD = 3), all native speakers of German, were recruited from the University Campus Oldenburg."<br>A mean age of 25 years with a standard deviation of 3 places the group in young adulthood; the range is not given. |

### Settings and material

**Material:** Two stories by Edgar Allan Poe in German, The Tell-Tale Heart and The Masque of the Red Death, each read by one male speaker and cut into two parts.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 10 | min per audiobook part, approximately (half of an audiobook of about 20 min; four parts) | inferred | Methods, Study Design, task-audiobook: "Two German public-domain audiobooks were presented, each approximately 20 min in duration."<br>Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Each audiobook of about 20 minutes was divided into two parts, and the paper calls a part a block; the length of a single part is not given. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 65 | dB SPL (long-term level) | stated | Methods, acoustic stimulation: "The background noise in the OLSA task was maintained at 65 dB SPL, as was the long-term sound level of the two audiobooks." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the sweeps, one part of a story is played through insert earphones. | stated | Methods, Study Design, task-audiobook: "At the beginning of each audiobook block, prior to the audiobook playback, 60 short frequency sweeps (up-chirps from 0.1 Hz to 10 kHz)35,36 were presented with an ISI of at least 1.1 s, plus 200 ms jitter."<br>Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, acoustic stimulation: "Acoustic stimulation was delivered diotically using foam tips via Tip-300 insert earphones" |
| 2 | The participant listens, with no judgment asked while the story runs. | inferred | Abstract: "Each subject listened to approximately one hour of stimuli, including two audiobooks, sentences from the Oldenburger Matrix Sentence Test (OLSA) for Speech Reception Threshold (SRT) assessment, and short up-chirps used to assess MEG signal quality."<br>Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>The only answers the paper mentions come after the part. |
| 3 | The participant keeps the gaze on a fixation cross on the screen throughout. | stated | Methods, Study Design: "During the experiment, subjects were instructed to maintain their gaze on a fixation cross displayed on the screen." |
| 4 | After the part the participant answers three questions about it. | stated | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions." |
| 5 | This is repeated for the second part and for both parts of the second story, with breaks between. | stated | Methods, Study Design, task-audiobook: "Each audiobook was divided into two parts for presentation."<br>Methods, Study Design: "Each subject underwent seven distinct MEG recordings, interspersed with brief breaks." |

| Measurement | Basis | Evidence |
|---|---|---|
| Correlation between the speech envelope and the envelope reconstructed from the MEG by a decoder trained for each participant. | stated | Technical Validation: "a linear decoding model for envelope reconstruction was trained and tested on audiobook data20,54,55" |
| Cross-correlation between speech onset envelopes and the MEG signals. | stated | Technical Validation: "a cross-correlation analysis between MEG signals and speech onset envelopes was conducted53" |
| Percentage of comprehension questions answered correctly. | stated | Data Records, Behavioral Data: "After each of the four audiobook recordings, three comprehension questions were posed. The resulting data represent the percentage of correct answers." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Abstract: "this resource offers a robust benchmark for large-scale encoding/ decoding analyses of temporally-resolved brain responses to speech"<br>The dataset is built for the study of the brain response to running speech. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | catalog | Methods, Study Design, task-audiobook: "After each audiobook part (i.e., after each block), subjects answered three comprehension questions."<br>Linked to hedtsk_language_comprehension; the questions check that the story was understood. |
| [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing) | coder | Methods, Study Design, task-audiobook: "Two German public-domain audiobooks were presented, each approximately 20 min in duration."<br>The material is a connected story of about 20 minutes. |

### Participants and recording

**Participants:** n = 24. 24 adults (16 females, 8 males; mean age 25 years, SD 3), native speakers of German, normal hearing by pure-tone audiogram, no reported history of neurological disorders.

**Recorded:** MEG, Elekta Neuromag Triux, 306 sensors (204 planar gradiometers, 102 magnetometers), 1000 Hz, online band-pass 0.1 to 330 Hz, seated upright at 68 degrees; with ECG, vertical and horizontal EOG and five head position indicator coils.

### Game model limits

The questions only accompany a listening task whose analysed measure is the brain response, and the game type gives them more weight than the paper does. The model does not say that the sweeps come before the story in the same recording.

### Notes

Timing: no times within a part are given; triggers were sent every second. Not stated in the paper: the instructions for listening, whether the questions were announced, their form, how they were put and answered, and which story came first. The listening level is the long-term level of the audiobooks. Sub-01 heard slightly modified preliminary versions of the audiobooks.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Speech reception threshold procedure (OLSA training and test list, words repeated aloud): 2 answers are still `assumed`
- Speech reception threshold procedure (OLSA training and test list, words repeated aloud): 3 differences from hedvar_sensory_masking__speech_in_noise
- Speech reception threshold procedure (OLSA training and test list, words repeated aloud):   facet stimulus_type: ['noise', 'text'], catalog ['noise', 'text', 'words']
- Speech reception threshold procedure (OLSA training and test list, words repeated aloud):   facet task_io_device: ['headphones'], catalog ['computer_screen', 'headphones', 'keys_or_buttons', 'microphone']
- Speech reception threshold procedure (OLSA training and test list, words repeated aloud):   facet trial_structure: ['adaptive_trials'], catalog ['adaptive_trials', 'fixed_time_trials']
- Listening to noisy OLSA sentences (task-olsa): 2 answers are still `assumed`
- Up-chirps before each audiobook part (task-audiobook, first part of the recording): 2 answers are still `assumed`
- Listening to audiobooks with comprehension questions (task-audiobook): answer 1: options is empty; the form 'categories' has a number of them
- Listening to audiobooks with comprehension questions (task-audiobook): 3 answers are still `assumed`
- Listening to audiobooks with comprehension questions (task-audiobook): 6 differences from hedvar_language_comprehension__cross_modal_self_paced_listening
- Listening to audiobooks with comprehension questions (task-audiobook):   rule retention_interval: 'minutes', catalog 'seconds'
- Listening to audiobooks with comprehension questions (task-audiobook):   rule studied_material: 'continuous_episode', catalog 'items'
- Listening to audiobooks with comprehension questions (task-audiobook):   rule temporal_structure: 'continuous', catalog 'discrete_trials'
- Listening to audiobooks with comprehension questions (task-audiobook):   game_answer told: 'not_stated', catalog 'told_in_advance'
- Listening to audiobooks with comprehension questions (task-audiobook):   facet task_io_device: ['headphones'], catalog ['headphones', 'keys_or_buttons']
- Listening to audiobooks with comprehension questions (task-audiobook):   facet trial_structure: [], catalog ['self_paced_trials']
