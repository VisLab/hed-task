# He et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

He, T., Wei, M., Wang, R., Wang, R., Du, S., Cai, S., Tao, W., &amp; Li, H. (2025). VocalMind: A Stereotactic EEG Dataset for Vocalized, Mimed, and Imagined Speech in Tonal Language. Scientific Data, 12, 657.

**Paper:** DOI [10.1038/s41597-025-04741-2](https://doi.org/10.1038/s41597-025-04741-2); [full text read](https://doi.org/10.1038/s41597-025-04741-2)

**Datasets:** NEMAR [nm000251](https://nemar.org/dataset/nm000251); Zenodo [14696348](https://doi.org/10.5281/zenodo.14696348)

**Model file:** `data/paper_models/he_2025_vocalmind_stereotactic_eeg.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published data descriptor; full text extracted from the PDF. It has no supplement.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000251: task names and the BIDS conversion.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv of NEMAR dataset nm000251: one row, all values n/a.
- **dataset description** (dataset file; full text, 2026-12-04): dataset_description.json of NEMAR dataset nm000251: licence, funding, conversion notes.

**Tasks modeled:** Vocalized speech (dataset label vocalized), Mimed speech (dataset label mimed), Imagined speech (dataset label imagined)

## Session structure

**recording.** After a training session and several practice sessions, the participant did the three speech-mode tasks, each in rounds of the 20 words (six repetitions) and of the 100 sentences (two repetitions), with pauses allowed between rounds. Only the formal recording is in the dataset.

**Order of the parts:** not stated. Methods, Participants: "Prior to the experiment, the participant underwent a training session to ensure a comprehensive understanding of the procedures and tasks involved." Methods, Experiment Protocol: "Prior to the formal data collection, participants engaged in several practice sessions to become familiar with the tasks." Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds." Methods, Experiment Protocol: "The experiment consisted of tasks for three speech modes: Vocalized Speech, Mimed Speech, and Imagined Speech, each involving both words and sentences." Summary: "three tasks corresponding to the speech modes:" (source: dataset readme) The paper does not say in what order the speech modes or the word and sentence rounds came, nor whether everything was recorded on one day.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | training session and practice of the three tasks | not modeled here | Not in the dataset. |
| 2 | vocalized speech | modeled below: **Vocalized speech (dataset label vocalized)** | Word rounds (6) and sentence rounds (2); position in the order not stated. |
| 3 | mimed speech | modeled below: **Mimed speech (dataset label mimed)** | Word rounds (6) and sentence rounds (2); position in the order not stated. |
| 4 | imagined speech | modeled below: **Imagined speech (dataset label imagined)** | Word rounds (6) and sentence rounds (2); position in the order not stated. |

## Vocalized speech (dataset label vocalized)

A Mandarin word or sentence appears on the screen and the participant reads it aloud, slowly and clearly, while his voice is recorded. Words are shown for 3 s; a sentence is shown for 1 s to prepare and then turns green, and he reads it within 5 s.

**In the study:** One of three speech-mode tasks run with the same 20 words and 100 sentences, in rounds of words or sentences; the paper does not give the order of the rounds.

**In the dataset:** [nm000251](https://nemar.org/dataexplorer/detail?dataset_id=nm000251) `vocalized`

### Relation to the catalog

**New task.** The catalog has no task of reading text aloud for its articulation. Picture Naming and the pronunciation variant of Affective Priming have a spoken response, but they are Respond under a rule tasks whose measure is naming latency or accuracy; here the speech itself is recorded and reconstructed, with no time pressure (speak slowly). Mimed speech in this paper has the same game type and differs only in that no sound is made.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Methods, Experiment Protocol: "Participants were instructed to read the displayed words or sentences aloud"<br>Methods, Experiment Protocol: "Please read the words or sentences aloud. Speak slowly, and pronounce each character clearly and fully."<br>Methods, Data Acquisition: "A high-quality microphone, i.e. JABRA speakerphone, and an sEEG recording system are connected to the computer. The speech signals were sampled at 48kHz, and recorded via OBS Studio software."<br>The participant says a displayed text aloud. The display gives the words to say, so the cue names the movement and nothing has to be worked out: Make a movement, with speech as the movement (provisional ruling of 2026-12-23). In Picture Naming, which is Respond under a rule, the player has to work out what to say. The audio of the spoken word or sentence is recorded and is the target the decoder reconstructs. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-speech">speech</a> | inferred | The participant reads the displayed word or sentence aloud. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a> | inferred | The word appearing, or the sentence turning green, is the signal to speak; the participant speaks slowly and clearly at his own speed. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | inferred | The text shown on each trial says what to say. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Each word or sentence is one trial with its own time window. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is won or lost, and no payment or reward is mentioned. The participant follows the displayed instruction for the vocalized mode. |
| Phases | none | inferred | No phase is described. The recordings were used afterwards, offline, to train and test a decoder; no later phase uses a decoder while the participant plays, so calibration and closed_loop_use do not apply. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>The words and sentences are shown on the screen; nothing is presented by sound. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a> | inferred | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Single words and sentences of 5 to 8 characters are shown. That they are shown in Chinese characters is inferred from the sentence length being counted in characters and the instruction to pronounce each character; the paper does not say whether pinyin was shown as well (Fig. 2 gives a word as pinyin with an English gloss). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | stated | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>Methods, Data Acquisition: "A high-quality microphone, i.e. JABRA speakerphone, and an sEEG recording system are connected to the computer. The speech signals were sampled at 48kHz, and recorded via OBS Studio software."<br>The text is shown on the computer screen and the voice is recorded with a microphone (a speakerphone) connected to the same computer. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition."<br>Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds."<br>Each word has a fixed 3-s window and each sentence a fixed 1-s preparation and 5-s window, so the trials come at a set pace. A round holds the full set of words or of sentences for one speech mode, so words and sentences are run in separate blocks. The participant could pause only between rounds. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>Methods, Participants: "Data collection was conducted under the supervision of medical professionals."<br>The paper does not say where the recordings were made. The participant was a neurosurgical patient with depth electrodes implanted for epilepsy treatment, recorded under the supervision of medical staff, so a hospital setting is inferred. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>One participant, 22, an epilepsy patient with implanted sEEG electrodes. |

### Settings and material

**Material:** 20 Mandarin words covering the four tones and 100 sentences of 5 to 8 characters from the WenetSpeech corpus, shown as text on a screen; the sentence text turns green when it is time to speak.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 6 per word, 2 per sentence, per speech mode | repetitions | stated | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 word trials and 200 sentence trials | trials | inferred | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "Due to an error during reading, one word was repeated five times."<br>20 words times 6 and 100 sentences times 2. One word was repeated only five times; the paper does not say which word or in which speech mode; vocalized trials with mispronunciations were later excluded, number not stated. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 20 words, 100 sentences | items | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "Additionally, 100 sentences were chosen from the WenetSpeech corpus" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the formal recording the participant had a training session and several practice sessions on the tasks. | stated | Methods, Participants: "Prior to the experiment, the participant underwent a training session to ensure a comprehensive understanding of the procedures and tasks involved."<br>Methods, Experiment Protocol: "Prior to the formal data collection, participants engaged in several practice sessions to become familiar with the tasks." |
| 2 | The instruction for the speech mode is shown on the screen. | stated | Methods, Experiment Protocol: "Participants were instructed to read the displayed words or sentences aloud"<br>Methods, Experiment Protocol: "Please read the words or sentences aloud. Speak slowly, and pronounce each character clearly and fully."<br>Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously." |
| 3 | Word rounds: each of the 20 words is shown in turn for 3 s, and the participant reads it aloud while it is shown; a round is the full set of words once, and each word comes six times. | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 4 | Sentence rounds: each sentence is shown for 1 s to prepare, then its text turns green and the participant reads it aloud within 5 s; a round is the full set of 100 sentences once, and each sentence comes twice. | stated | Methods, Experiment Protocol: "Each sentence was initially displayed on the screen for 1 second to allow the participant to prepare, followed by a 5-second interval for reading once the sentence text turned green."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 5 | The participant may pause between rounds. | stated | Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Unit spoken: word (3-s window), sentence (1-s preparation, then a 5-s window) | stated | Methods, Experiment Protocol: "The experiment consisted of tasks for three speech modes: Vocalized Speech, Mimed Speech, and Imagined Speech, each involving both words and sentences."<br>Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period." |
| Item: 20 words chosen to cover all four Mandarin tones; 100 sentences of 5 to 8 characters | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Technical Validation, Decoding Spectrograms of Speech: "we ensured the inclusion of exactly one sample for each of the 20-word classes." |

| Measurement | Basis | Evidence |
|---|---|---|
| Speech audio recorded at 48 kHz, downsampled to 16 kHz and turned into 80-bin mel-spectrograms | stated | Methods, Data Acquisition: "A high-quality microphone, i.e. JABRA speakerphone, and an sEEG recording system are connected to the computer. The speech signals were sampled at 48kHz, and recorded via OBS Studio software."<br>Methods, Data Preprocessing: "to downsample the recordings to 16 kHz and extract mel-spectrograms." |
| Mispronunciations, found by reviewing the audio after recording; those trials were excluded | stated | Methods, Experiment Protocol: "Following data collection, the audio quality of the vocalized speech was reviewed, and trials with mispronunciations were excluded." |
| sEEG high gamma amplitude (70-150 Hz) and low-frequency signal (below 100 Hz), both at 200 Hz, normalized per electrode within each 3-s word or 5-s sentence trial | stated | Methods, Data Preprocessing: "neural oscillations in the 70-150 Hz frequency range, was extracted by band-pass filtering the signals."<br>Methods, Data Preprocessing: "To obtain low-frequency signals, a low-pass anti-aliasing filter with a cutoff frequency of 100 Hz was applied" |
| Decoding of the speech mel-spectrogram from the sEEG (reference: the recorded speech of the same trial), scored by mel-cepstral distance, correlation, correlation after dynamic time warping, pitch RMSE and pitch correlation over six-fold cross-validation | stated | Technical Validation: "We evaluated the resulting mel-spectrograms using five metrics" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Abstract: "totaling over one hour of intracranial neural recordings related to speech production."<br>The authors describe all the recordings as related to speech production. |
| [Vocal-motor control](../processes/motor_preparation_timing_and_execution.md#hed-vocal-motor-control) | coder | The participant is asked to pronounce each character clearly and fully, which is control of the articulators. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | The words and sentences are read from the screen. |
| [Language production](../processes/language_comprehension_and_production.md#hed-language-production) | coder | Spoken words and sentences are produced, though their content is given, not generated. |

### Participants and recording

**Participants:** n = 1. One 22-year-old male native Mandarin speaker with intact language functions, a neurosurgical patient with epilepsy implanted with sEEG electrodes for clinical reasons.

**Recorded:** sEEG (9 shafts in the right hemisphere, 140 contacts, 1000 Hz; 30 contacts with epileptiform discharges excluded), Audio (microphone, 48 kHz)

### Game model limits

The rule answers say that the participant speaks a cued text when signalled. They do not say that the voice recorded is the target to be reconstructed from the brain activity. Words and sentences, which have different timing, are one entry.

### Notes

Not stated: the order of the speech modes and of the word and sentence rounds, whether all were recorded in one session, the gap between trials, whether pinyin was shown with the characters, and how many trials were excluded for mispronunciation. The 3-s figure for words is called both a presentation time (Fig. 2) and an interval between repetitions (Methods); taken here as one 3-s window per word. Check of the total: 120 words x 3 s plus 200 sentences x 5 s is about 22.7 min per mode, 68 min for three modes, close to the 67.85 min the paper reports, so the 1-s preparation is not in the data. The dataset README names the task vocalized. participants.tsv gives n/a for age and sex; the paper gives 22 and male. The dataset files give the licence as CC BY 4.0; the paper's licence line (CC BY-NC-ND 4.0) is for the article, and the paper does not state the dataset's licence. Timing: stimulus duration 3 s per word; 1 (preparation) then 5 (speaking window, text green) per sentence.

## Mimed speech (dataset label mimed)

A Mandarin word or sentence appears on the screen and the participant mouths it: he moves his mouth and face as if speaking but makes no sound. Words are shown for 3 s; a sentence is shown for 1 s to prepare and then turns green, and he mouths it within 5 s.

**In the study:** One of three speech-mode tasks run with the same 20 words and 100 sentences, in rounds of words or sentences; the paper does not give the order of the rounds.

**In the dataset:** [nm000251](https://nemar.org/dataexplorer/detail?dataset_id=nm000251) `mimed`

### Relation to the catalog

**New task.** The catalog has no speech articulation task. Mimed speech has the same game type (Make a movement) as vocalized speech and differs only in that the voice is not used; the two could be one task with voicing as a condition. It is kept as its own entry because the paper and the dataset (task-mimed) treat it as a separate task run in separate rounds, and because its measurements differ (no audio). The paper also calls it covert or silently attempted speech; it is not imagined speech.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-produce-movement">Make a movement</a> | inferred | Methods, Experiment Protocol: "Participants were instructed to silently articulate the words or sentences without producing sound"<br>Methods, Experiment Protocol: "Please silently articulate the words or sentences. Move your mouth and face as if speaking, but do not make any sound."<br>Background &amp; Summary: "This involves the silent articulation of speech without producing sound"<br>Data Records: "No audio recordings were available for the mimed and imagined speech modes, as these modes do not produce any vocal output."<br>Mouthing is a real articulatory movement made without voice. The boundary of Imagine performing an action sends a movement that is really made to Make a movement, so mimed speech is not imagined speech. The movement itself is not recorded (there is no audio, video or EMG); what is measured is the brain activity while it is made, in the same way as for an attempted movement, which the same boundary also assigns to Make a movement. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-produce-movement-movement-speech">speech</a> | inferred | The participant mouths the displayed word or sentence without sound; the value covers speech aloud or mouthed. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-produce-movement-pacing-cued-start">cued start</a> | inferred | The word appearing, or the sentence turning green, is the signal to start; the participant mouths it at his own speed. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-produce-movement-selection-cued">cued</a> | inferred | The text shown on each trial says what to mouth. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Each word or sentence is one trial with its own time window. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is won or lost, and no payment or reward is mentioned. The participant follows the displayed instruction for the mimed mode. |
| Phases | none | inferred | No phase is described. The recordings were used afterwards, offline, to train and test a decoder; no later phase uses a decoder while the participant plays, so calibration and closed_loop_use do not apply. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>The words and sentences are shown on the screen; nothing is presented by sound. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a> | inferred | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Single words and sentences of 5 to 8 characters are shown. That they are shown in Chinese characters is inferred from the sentence length being counted in characters and the instruction to pronounce each character; the paper does not say whether pinyin was shown as well (Fig. 2 gives a word as pinyin with an English gloss). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>Fig. 3 caption: "Note that audio data for the mimed and imagined speech is not available, as no recordings were made for these speech modes."<br>The text is shown on the computer screen. Nothing was recorded from the microphone in this mode, so it is not a device of this task. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition."<br>Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds."<br>Each word has a fixed 3-s window and each sentence a fixed 1-s preparation and 5-s window, so the trials come at a set pace. A round holds the full set of words or of sentences for one speech mode, so words and sentences are run in separate blocks. The participant could pause only between rounds. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>Methods, Participants: "Data collection was conducted under the supervision of medical professionals."<br>The paper does not say where the recordings were made. The participant was a neurosurgical patient with depth electrodes implanted for epilepsy treatment, recorded under the supervision of medical staff, so a hospital setting is inferred. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>One participant, 22, an epilepsy patient with implanted sEEG electrodes. |

### Settings and material

**Material:** 20 Mandarin words covering the four tones and 100 sentences of 5 to 8 characters from the WenetSpeech corpus, shown as text on a screen; the sentence text turns green when it is time to speak.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 6 per word, 2 per sentence, per speech mode | repetitions | stated | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 word trials and 200 sentence trials | trials | inferred | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "Due to an error during reading, one word was repeated five times."<br>20 words times 6 and 100 sentences times 2. One word was repeated only five times; the paper does not say which word or in which speech mode; vocalized trials with mispronunciations were later excluded, number not stated. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 20 words, 100 sentences | items | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "Additionally, 100 sentences were chosen from the WenetSpeech corpus" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the formal recording the participant had a training session and several practice sessions on the tasks. | stated | Methods, Participants: "Prior to the experiment, the participant underwent a training session to ensure a comprehensive understanding of the procedures and tasks involved."<br>Methods, Experiment Protocol: "Prior to the formal data collection, participants engaged in several practice sessions to become familiar with the tasks." |
| 2 | The instruction for the speech mode is shown on the screen. | stated | Methods, Experiment Protocol: "Participants were instructed to silently articulate the words or sentences without producing sound"<br>Methods, Experiment Protocol: "Please silently articulate the words or sentences. Move your mouth and face as if speaking, but do not make any sound."<br>Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously." |
| 3 | Word rounds: each of the 20 words is shown in turn for 3 s, and the participant mouths it without sound while it is shown; a round is the full set of words once, and each word comes six times. | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 4 | Sentence rounds: each sentence is shown for 1 s to prepare, then its text turns green and the participant mouths it without sound within 5 s; a round is the full set of 100 sentences once, and each sentence comes twice. | stated | Methods, Experiment Protocol: "Each sentence was initially displayed on the screen for 1 second to allow the participant to prepare, followed by a 5-second interval for reading once the sentence text turned green."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 5 | The participant may pause between rounds. | stated | Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Unit spoken: word (3-s window), sentence (1-s preparation, then a 5-s window) | stated | Methods, Experiment Protocol: "The experiment consisted of tasks for three speech modes: Vocalized Speech, Mimed Speech, and Imagined Speech, each involving both words and sentences."<br>Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period." |
| Item: 20 words chosen to cover all four Mandarin tones; 100 sentences of 5 to 8 characters | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Technical Validation, Decoding Spectrograms of Speech: "we ensured the inclusion of exactly one sample for each of the 20-word classes." |

| Measurement | Basis | Evidence |
|---|---|---|
| sEEG high gamma amplitude (70-150 Hz) and low-frequency signal (below 100 Hz), both at 200 Hz, normalized per electrode within each 3-s word or 5-s sentence trial | stated | Methods, Data Preprocessing: "neural oscillations in the 70-150 Hz frequency range, was extracted by band-pass filtering the signals."<br>Methods, Data Preprocessing: "To obtain low-frequency signals, a low-pass anti-aliasing filter with a cutoff frequency of 100 Hz was applied" |
| Decoding of the speech mel-spectrogram from the sEEG (reference: the vocalized speech of the same word or sentence, which the decoder is also trained on, as mimed speech has no audio; DTW alignment is used for the DTW correlation and the pitch metrics), scored by mel-cepstral distance, correlation, correlation after dynamic time warping, pitch RMSE and pitch correlation over six-fold cross-validation | stated | Technical Validation: "We evaluated the resulting mel-spectrograms using five metrics"<br>Technical Validation, Decoding Spectrograms of Speech: "Due to the absence of ground truth for mimed and imagined speech, vocalized speech data for the same target words or sentences was used to train the models for mimed and imagined speech decoding."<br>Technical Validation: "Since mimed and imagined speech lack ground truth mel-spectrograms, we used the vocalized speech mel-spectrogram of the same word or sentence as a reference."<br>Technical Validation: "after aligning the predicted and reference f0 values with DTW" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Abstract: "totaling over one hour of intracranial neural recordings related to speech production."<br>The authors describe all the recordings as related to speech production. |
| [Vocal-motor control](../processes/motor_preparation_timing_and_execution.md#hed-vocal-motor-control) | coder | The articulators are moved as in speech, without voicing. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | The words and sentences are read from the screen. |

### Participants and recording

**Participants:** n = 1. One 22-year-old male native Mandarin speaker with intact language functions, a neurosurgical patient with epilepsy implanted with sEEG electrodes for clinical reasons.

**Recorded:** sEEG (9 shafts in the right hemisphere, 140 contacts, 1000 Hz; 30 contacts with epileptiform discharges excluded)

### Game model limits

The rule answers say that the participant speaks a cued text when signalled; that it is mouthed without sound is said only by the summary and the procedure. The model also does not say that the movement itself is not recorded, only the brain activity during it, and that the same words and sentences are used as in the vocalized entry.

### Notes

Not stated: the order of the speech modes and of the rounds, whether the participant actually made no sound (no audio was recorded to check), and how the movement was monitored. Game type: the movement itself is not recorded, only the brain activity during it, which the boundary of Make a movement includes. The dataset README names the task mimed and agrees with the paper. participants.tsv gives n/a for age and sex; the paper gives 22 and male. Timing: stimulus duration 3 s per word; 1 (preparation) then 5 (speaking window, text green) per sentence.

## Imagined speech (dataset label imagined)

A Mandarin word or sentence appears on the screen and the participant imagines saying it, without any sound or movement of the mouth or face. Words are shown for 3 s; a sentence is shown for 1 s to prepare and then turns green, and he imagines saying it within 5 s.

**In the study:** One of three speech-mode tasks run with the same 20 words and 100 sentences, in rounds of words or sentences; the paper does not give the order of the rounds.

**In the dataset:** [nm000251](https://nemar.org/dataexplorer/detail?dataset_id=nm000251) `imagined`

### Relation to the catalog

**New task.** The catalog has no task of imagined speech; its two tasks of the game type Imagine performing an action are the Motor Imagery Task and the Episodic Future Thinking Task. The motor imagery paradigm of Lee et al. 2019 (lee_2019_openbmi_bci.json) is the nearest modeled task, with imagined_action moving instead of speaking.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-action">Imagine performing an action</a> | stated | Methods, Experiment Protocol: "Participants were instructed to imagine speaking the words or sentences without any overt articulation or sound productions."<br>Methods, Experiment Protocol: "Please imagine saying the words or sentences. Do not make any sound or actual orofacial movements; instead, imagine completing the speaking movement in your mind."<br>The participant imagines an action on a cue without doing it outwardly, nothing is produced or scored, and the measure is the recording made meanwhile. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-action-imagined-action-speaking">speaking</a> | stated | Methods, Experiment Protocol: "Please imagine saying the words or sentences. Do not make any sound or actual orofacial movements; instead, imagine completing the speaking movement in your mind."<br>Background &amp; Summary: "In this dataset, we focus on the latter, also known as speech motor imagery."<br>The participant imagines saying the displayed word or sentence; the authors call it speech motor imagery. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Each word or sentence is one trial with its own time window. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing is won or lost, and no payment or reward is mentioned. The participant follows the displayed instruction for the imagined mode. |
| Phases | none | inferred | No phase is described. The recordings were used afterwards, offline, to train and test a decoder; no later phase uses a decoder while the participant plays, so calibration and closed_loop_use do not apply. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>The words and sentences are shown on the screen; nothing is presented by sound. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a> | inferred | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Single words and sentences of 5 to 8 characters are shown. That they are shown in Chinese characters is inferred from the sentence length being counted in characters and the instruction to pronounce each character; the paper does not say whether pinyin was shown as well (Fig. 2 gives a word as pinyin with an English gloss). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously."<br>Fig. 3 caption: "Note that audio data for the mimed and imagined speech is not available, as no recordings were made for these speech modes."<br>The text is shown on the computer screen. Nothing was recorded from the microphone in this mode. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition."<br>Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds."<br>Each word has a fixed 3-s window and each sentence a fixed 1-s preparation and 5-s window, so the trials come at a set pace. A round holds the full set of words or of sentences for one speech mode, so words and sentences are run in separate blocks. The participant could pause only between rounds. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>Methods, Participants: "Data collection was conducted under the supervision of medical professionals."<br>The paper does not say where the recordings were made. The participant was a neurosurgical patient with depth electrodes implanted for epilepsy treatment, recorded under the supervision of medical staff, so a hospital setting is inferred. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Participants: "The participant in this study was a 22-year-old male neurosurgical patient"<br>One participant, 22, an epilepsy patient with implanted sEEG electrodes. |

### Settings and material

**Material:** 20 Mandarin words covering the four tones and 100 sentences of 5 to 8 characters from the WenetSpeech corpus, shown as text on a screen; the sentence text turns green when it is time to speak.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 6 per word, 2 per sentence, per speech mode | repetitions | stated | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 word trials and 200 sentence trials | trials | inferred | Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "Due to an error during reading, one word was repeated five times."<br>20 words times 6 and 100 sentences times 2. One word was repeated only five times; the paper does not say which word or in which speech mode; vocalized trials with mispronunciations were later excluded, number not stated. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 20 words, 100 sentences | items | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "Additionally, 100 sentences were chosen from the WenetSpeech corpus" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the formal recording the participant had a training session and several practice sessions on the tasks. | stated | Methods, Participants: "Prior to the experiment, the participant underwent a training session to ensure a comprehensive understanding of the procedures and tasks involved."<br>Methods, Experiment Protocol: "Prior to the formal data collection, participants engaged in several practice sessions to become familiar with the tasks." |
| 2 | The instruction for the speech mode is shown on the screen. | stated | Methods, Experiment Protocol: "Participants were instructed to imagine speaking the words or sentences without any overt articulation or sound productions."<br>Methods, Experiment Protocol: "Please imagine saying the words or sentences. Do not make any sound or actual orofacial movements; instead, imagine completing the speaking movement in your mind."<br>Methods, Data Acquisition: "Instructions were displayed on the computer screen, and both sEEG and audio signals were recorded simultaneously." |
| 3 | Word rounds: each of the 20 words is shown in turn for 3 s, and the participant imagines saying it while it is shown; a round is the full set of words once, and each word comes six times. | stated | Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period."<br>Methods, Experiment Protocol: "the participant repeated each of the 20 words six times per speech mode, with a 3-second interval between repetitions."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 4 | Sentence rounds: each sentence is shown for 1 s to prepare, then its text turns green and the participant imagines saying it within 5 s; a round is the full set of 100 sentences once, and each sentence comes twice. | stated | Methods, Experiment Protocol: "Each sentence was initially displayed on the screen for 1 second to allow the participant to prepare, followed by a 5-second interval for reading once the sentence text turned green."<br>Methods, Experiment Protocol: "For sentences, each of the 100 sentences was repeated twice per speech mode."<br>Methods, Experiment Protocol: "was defined as completing the full set of words or sentences for a given speech mode in one repetition." |
| 5 | The participant may pause between rounds. | stated | Methods, Experiment Protocol: "To minimize fatigue and maintain focus, the participant could pause the experiment between rounds." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Unit spoken: word (3-s window), sentence (1-s preparation, then a 5-s window) | stated | Methods, Experiment Protocol: "The experiment consisted of tasks for three speech modes: Vocalized Speech, Mimed Speech, and Imagined Speech, each involving both words and sentences."<br>Fig. 2 caption: "Each word is presented for 3 seconds, and each sentence includes a 1-second preparation cue followed by a 5-second task period." |
| Item: 20 words chosen to cover all four Mandarin tones; 100 sentences of 5 to 8 characters | stated | Methods, Experiment Protocol: "A set of 20 words was selected to cover a diverse range of phonetic features, covering all four tones in Mandarin Chinese."<br>Methods, Experiment Protocol: "These sentences, ranging from 5 to 8 characters, represented varied syntactic structures and semantic content."<br>Technical Validation, Decoding Spectrograms of Speech: "we ensured the inclusion of exactly one sample for each of the 20-word classes." |

| Measurement | Basis | Evidence |
|---|---|---|
| sEEG high gamma amplitude (70-150 Hz) and low-frequency signal (below 100 Hz), both at 200 Hz, normalized per electrode within each 3-s word or 5-s sentence trial | stated | Methods, Data Preprocessing: "neural oscillations in the 70-150 Hz frequency range, was extracted by band-pass filtering the signals."<br>Methods, Data Preprocessing: "To obtain low-frequency signals, a low-pass anti-aliasing filter with a cutoff frequency of 100 Hz was applied" |
| Decoding of the speech mel-spectrogram from the sEEG (reference: the vocalized speech of the same word or sentence, which the decoder is also trained on, as imagined speech has no audio; DTW alignment is used for the DTW correlation and the pitch metrics), scored by mel-cepstral distance, correlation, correlation after dynamic time warping, pitch RMSE and pitch correlation over six-fold cross-validation | stated | Technical Validation: "We evaluated the resulting mel-spectrograms using five metrics"<br>Technical Validation, Decoding Spectrograms of Speech: "Due to the absence of ground truth for mimed and imagined speech, vocalized speech data for the same target words or sentences was used to train the models for mimed and imagined speech decoding."<br>Technical Validation: "Since mimed and imagined speech lack ground truth mel-spectrograms, we used the vocalized speech mel-spectrogram of the same word or sentence as a reference."<br>Technical Validation: "after aligning the predicted and reference f0 values with DTW" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | authors | Abstract: "totaling over one hour of intracranial neural recordings related to speech production."<br>Background &amp; Summary: "In this dataset, we focus on the latter, also known as speech motor imagery."<br>The authors describe all the recordings as related to speech production and call this mode speech motor imagery; the planning of speech, not its articulation, is engaged. |
| [Phonological encoding](../processes/language_comprehension_and_production.md#hed-phonological-encoding) | coder | Imagining saying a given word or sentence calls for assembling its sound form, including the tones the decoder is tested on. |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | The words and sentences are read from the screen. |

### Participants and recording

**Participants:** n = 1. One 22-year-old male native Mandarin speaker with intact language functions, a neurosurgical patient with epilepsy implanted with sEEG electrodes for clinical reasons.

**Recorded:** sEEG (9 shafts in the right hemisphere, 140 contacts, 1000 Hz; 30 contacts with epileptiform discharges excluded)

### Notes

Not stated: the order of the speech modes and of the rounds, and how the absence of movement was checked. The Background says imagined speech can be imagining hearing or imagining reading and that the dataset focuses on 'the latter, also known as speech motor imagery'; read literally that is imagined reading, but the instruction (imagine saying, imagine completing the speaking movement) makes it imagined speaking, which is what is coded. The process list has no motor or speech imagery process. The dataset README names the task imagined and agrees with the paper. participants.tsv gives n/a for age and sex; the paper gives 22 and male. Timing: stimulus duration 3 s per word; 1 (preparation) then 5 (speaking window, text green) per sentence.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Vocalized speech (dataset label vocalized): 1 answers are still `assumed`
- Mimed speech (dataset label mimed): 1 answers are still `assumed`
- Imagined speech (dataset label imagined): 1 answers are still `assumed`
