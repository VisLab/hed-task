# Verwoert et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-07 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Verwoert, M., Ottenhoff, M. C., Goulis, S., Colon, A. J., Wagner, L., Tousseyn, S., van Dijk, J. P., Kubben, P. L., &amp; Herff, C. (2022). Dataset of Speech Production in intracranial Electroencephalography. Scientific Data, 9(1), 434.

**Paper:** DOI [10.1038/s41597-022-01542-9](https://doi.org/10.1038/s41597-022-01542-9); [full text read](https://doi.org/10.1038/s41597-022-01542-9)

**Datasets:** NEMAR [nm000371](https://nemar.org/dataset/nm000371); OSF [nrgx6](https://doi.org/10.17605/OSF.IO/NRGX6)

**Model file:** `data/paper_models/verwoert_2022_dataset_speech_production.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-07): The published data descriptor; full text extracted from the PDF. No supplement was obtained; the descriptor puts its methods in the main text.
- **dataset readme** (dataset file; full text, 2026-12-07): README.md of NEMAR dataset nm000371: cohort, task, acquisition, the instruction quoted from the source events sidecar, and the conversion notes.
- **dataset participants** (dataset file; full text, 2026-12-07): participants.tsv and participants.json of NEMAR dataset nm000371: age, sex, contact and shaft counts per participant.
- **dataset description** (dataset file; full text, 2026-12-07): dataset_description.json of NEMAR dataset nm000371: BIDS version, licence, funding and conversion notes.

## Session structure

**recording session.** One run of the word-reading task per participant, about 300 s long: 100 words, each shown for 2 s and read aloud, each followed by a 1-s fixation cross. No other task, practice or rest period is described.

**Order of the parts:** fixed. Methods, Experimental design: "This was repeated for a total of 100 words, resulting in a total recording time of 300 seconds for each participant." There is one task in one run, so there is no order of parts to set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | reading single words aloud | modeled below: **Reading single words aloud (dataset label wordProduction)** | 100 words, about 300 s. |

## Reading single words aloud (dataset label wordProduction)

A Dutch word appears on a laptop screen for 2 seconds and the participant reads it aloud once; a fixation cross follows for 1 second. This is repeated for 100 words while the brain activity and the participant's voice are recorded.

**In the study:** The only task of the study, run once by each of the 10 patients with implanted sEEG electrodes.

**In the dataset:** [nm000371](https://nemar.org/dataexplorer/detail?dataset_id=nm000371) `wordProduction`

### Relation to the catalog

**New task.** The catalog has no task of reading words aloud for their articulation. The nearest catalog tasks with a spoken response are Picture Naming (hedtsk_picture_naming) and the Pronunciation/Naming variant of Affective Priming (hedvar_priming__pronunciation_naming), in which the target word is read aloud; both are Respond under a rule tasks (rule_asks identify) whose measures are naming latency, errors or a priming effect on them. Here no latency or accuracy is measured: the speech itself is recorded and reconstructed from brain activity, with a window set long enough for slow speakers. The same kind of task is the vocalized speech task of he_2025_vocalmind_stereotactic_eeg.json, also coded Make a movement and new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Methods, Experimental design: "One random word from the stimulus library ... was presented on the screen for a duration of 2 seconds during which the participant read the word aloud once. This relatively large window accounts for differences in word length and pronunciation speed."<br>Technical Validation: "We validate the recorded data by demonstrating that a spectral representation of speech can be reconstructed from the neural recordings using a simple linear regression model."<br>Abstract: "Speech production is an intricate process involving a large number of muscles and cognitive processes."<br>The participant says each displayed word aloud. The display gives the words to say, so the cue names the movement and nothing has to be worked out: Make a movement, with speech as the movement (provisional ruling of 2026-12-23). Respond under a rule with rule_asks identify, as in Picture Naming, is for a task where the player has to work out what to say, such as the name of a picture. The audio is recorded with the brain activity, the 2-s window is set long so that slow speakers fit, and nothing is timed or scored. This follows the coding of vocalized speech in he_2025_vocalmind_stereotactic_eeg.json. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-speech">speech</a> | inferred | Each word is read aloud once. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a> | inferred | The word appearing is the signal to speak; the 2-s display is long enough for slow speakers and is in the settings. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | inferred | The word shown says what to say. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Experimental design: "was presented on the screen for a duration of 2 seconds during which the participant read the word aloud once"<br>Methods, Experimental design: "After the word, a fixation cross was displayed for 1 second."<br>Each word is one trial, and a fixation cross separates it from the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is won or lost, and no payment or reward is mentioned; the paper says only that participants joined voluntarily. |
| Phases | none | inferred | No phase is described. The decoding was done offline after the recording; no decoder was used while the participant was reading, so calibration and closed_loop_use do not apply. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Experimental design: "In this study, participants were asked to read aloud words that were shown to them on a laptop screen (Fig. 1)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | stated | Methods, Experimental design: "One random word from the stimulus library (the Dutch IFA corpus"<br>Methods, Experimental design: "extended with the numbers one to ten in word form"<br>The numbers one to ten are written as words, so they are words, not numbers shown as digits. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | stated | Methods, Experimental design: "In this study, participants were asked to read aloud words that were shown to them on a laptop screen (Fig. 1)."<br>Methods, Data acquisition: "We used the onboard microphone of the recording notebook (HP Probook) to record audio at 48 kHz." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | stated | Methods, Experimental design: "was presented on the screen for a duration of 2 seconds during which the participant read the word aloud once"<br>Methods, Experimental design: "After the word, a fixation cross was displayed for 1 second."<br>Methods, Experimental design: "was presented on the screen for a duration of 2 seconds during which the participant read the word aloud once. This relatively large window accounts for differences in word length and pronunciation speed."<br>Each word stays for 2 s and is followed by 1 s of fixation, so the program sets the pace; 100 words take 300 s. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | Methods, Participants: "Participants were implanted with sEEG electrodes (Table 1) as part of the clinical therapy for their epilepsy."<br>Methods, Participants: "Data recording was conducted under the supervision of experienced healthcare staff."<br>The paper does not say where the recording was made. The participants were patients with implanted depth electrodes during clinical monitoring, recorded under the supervision of healthcare staff, so a hospital ward is inferred. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "A total of 10 participants suffering from pharmaco-resistant epilepsy participated in our"<br>Methods, Participants: "mean age 32 years (range 16–50 years); 5 male, 5 female"<br>The age range 16 to 50 spans adolescents, young adults and adults; all participants are patients with epilepsy. The ages in participants.tsv (16, 20, 20, 22, 24, 36, 43, 46, 47, 50) agree. |

### Settings and material

**Material:** Single Dutch words drawn at random from the IFA corpus, plus the numbers one to ten written as words, shown one at a time on a laptop screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 100 | words | stated | Methods, Experimental design: "This was repeated for a total of 100 words, resulting in a total recording time of 300 seconds for each participant." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 300 | s | stated | Methods, Experimental design: "This was repeated for a total of 100 words, resulting in a total recording time of 300 seconds for each participant." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A Dutch word, drawn at random from the stimulus library, appears on the laptop screen for 2 s. | stated | Methods, Experimental design: "One random word from the stimulus library ... was presented on the screen for a duration of 2 seconds" |
| 2 | While the word is shown, the participant reads it aloud once. | stated | Methods, Experimental design: "during which the participant read the word aloud once"<br>Task: "Instruction (source sidecar): "Speak the word presented on the screen out-loud"." (source: dataset readme) |
| 3 | A fixation cross is shown for 1 s. | stated | Methods, Experimental design: "After the word, a fixation cross was displayed for 1 second." |
| 4 | This repeats for 100 words, about 300 s in all. | stated | Methods, Experimental design: "This was repeated for a total of 100 words, resulting in a total recording time of 300 seconds for each participant." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Word read: drawn at random from the Dutch IFA corpus extended with the numbers one to ten in word form (no designed conditions) | stated | Methods, Experimental design: "One random word from the stimulus library (the Dutch IFA corpus"<br>The only thing that changes from trial to trial is the word; the paper sets up no conditions to compare. |

| Measurement | Basis | Evidence |
|---|---|---|
| Audio of the spoken word (48 kHz, pitch-shifted for anonymity), turned into a 23-band log-mel spectrogram | stated | Methods, Data acquisition: "We used the onboard microphone of the recording notebook (HP Probook) to record audio at 48 kHz."<br>Technical Validation, Feature extraction: "The resulting spectrogram is then compressed into a log-mel representation71 using 23 triangular filter banks." |
| Envelope of broadband high-frequency activity (70-170 Hz) at each sEEG contact | stated | Technical Validation, Feature extraction: "We extract the Hilbert envelope of the broadband high-frequency activity (70–170 Hz) for each contact" |
| Pearson correlation between the original and the reconstructed speech spectrogram (linear regression decoder, 10-fold cross-validation) | stated | Technical Validation, Results: "We evaluate the spectral reconstructions in terms of Pearson correlation coefficient between the spectral coefficients of the spectrogram of the original speech and the reconstructed spectrogram." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Abstract: "Speech production is an intricate process involving a large number of muscles and cognitive processes."<br>The dataset is presented as a dataset of speech production. |
| [Vocal-motor control](../processes/motor_preparation_timing_and_execution.md#hed-vocal-motor-control) | coder | Saying the word aloud requires controlling the articulators and voice, which the paper calls a large number of muscles. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | The words are read from the screen. |
| [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition) | coder | Each printed word must be recognized before it is spoken. |

### Participants and recording

**Participants:** n = 10. 10 patients with pharmaco-resistant epilepsy implanted with sEEG electrodes for clinical monitoring, mean age 32 years (range 16-50), 5 male and 5 female, all native speakers of Dutch.

**Recorded:** Stereotactic EEG (sEEG), 1103 recorded contacts in 10 participants, recorded at 1024 or 2048 Hz and downsampled to 1024 Hz, Audio of the participant's voice, 48 kHz, laptop microphone

### Game model limits

The rule answers say that a cued word is spoken when it appears. They do not say that the voice recorded is the target to be reconstructed from the brain activity. No latency or accuracy is scored.

### Notes

The paper does not state: the exact instruction (the dataset README gives one from the source events sidecar), any practice, how many distinct words the stimulus library holds or whether a word could repeat, whether mispronounced or missed words were checked or excluded, where in the hospital the recording was made, time since implantation, medication, handedness, or payment. The game type is a judgment: reading aloud could be coded Respond under a rule with rule_asks identify, as the catalog codes naming tasks, but nothing is scored and the speech itself is the measure, so Make a movement was chosen. Places where a dataset file differs from the paper: (1) README.md line 22 gives 5-19 shafts per participant and participants.tsv line 3 gives 19 shafts for sub-02, while the paper says in its Background that between 5 and 15 shafts are typically implanted (a general statement, not about this cohort; the paper gives no per-participant shaft count). (2) README.md line 50 says the source release's sidecar named the manufacturer BrainProducts, while the paper says Micromed amplifiers were used; the NEMAR sidecar was corrected to Micromed. (3) dataset_description.json line 3 gives BIDSVersion 1.10.0, while the paper says the data follow BIDS 1.7.0; the NEMAR copy is a re-release. (4) README.md line 48 says the iEEG is stored as BrainVision files (NWB for sub-06 and sub-09), while the paper describes NWB files; the README says this is a lossless re-encoding. Age, sex, contact counts, word timing and the number of words agree. Timing: stimulus duration 2 s per word; response deadline 2 s (the word stays on screen while it is read); between trials 1 s (fixation cross).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Reading single words aloud (dataset label wordProduction): 1 answers are still `assumed`
