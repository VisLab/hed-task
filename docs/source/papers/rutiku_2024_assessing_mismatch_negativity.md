# Rutiku et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Rutiku, R., Fiscone, C., Massimini, M., &amp; Sarasso, S. (2024). Assessing mismatch negativity (MMN) and P3b within-individual sensitivity — A comparison between the local–global paradigm and two specialized oddball sequences. European Journal of Neuroscience, 59(5), 842-859.

**Paper:** DOI [10.1111/ejn.16302](https://doi.org/10.1111/ejn.16302); [full text read](https://doi.org/10.1111/ejn.16302)

**Datasets:** NEMAR [on005429](https://nemar.org/dataexplorer/detail?dataset_id=on005429); OpenNeuro [ds005429](https://openneuro.org/datasets/ds005429)

**Model file:** `data/paper_models/rutiku_2024_assessing_mismatch_negativity.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published paper; full text extracted from the PDF, and the page with Figure 1.
- **supplement** (supplement; not read): Supporting information SI.1 to SI.6: random against predictable deviants, individual counts, separate analyses of the four deviant types and further comparisons; not available.

**Tasks modeled:** Optimum-1 (for MMN), Learning-oddball (for P3b), The local-global paradigm (for the local and global effect)

## Session structure

**single session.** EEG during three sound paradigms with rests between them, about 70 min, and an additional sound paradigm that is not part of this study; about 85 min of recording in all.

**Order of the parts:** counterbalanced. 2.3 Overall procedure: "The order of the three oddball paradigms was balanced across participants." 2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement." 2.3 Overall procedure: "They were asked to remain eyes-open during the sound sequences, but could freely rest between paradigms and report their impressions." 2.3 Overall procedure: "In all, the three oddball paradigms took ca. 70 min to complete." 2.3 Overall procedure: "Together with an additional paradigm of auditory scene segregation (not related to the purpose of the study at hand) the total recording time added up to ca. 85 min." The order of the three paradigms was balanced; the place of the additional paradigm is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Optimum-1 | modeled below: **Optimum-1 (for MMN)** | 13.38 min; order balanced across participants. |
| 2 | learning-oddball | modeled below: **Learning-oddball (for P3b)** | 11.53 min on average; order balanced across participants. |
| 3 | local-global paradigm | modeled below: **The local-global paradigm (for the local and global effect)** | 33.33 min on average, with a break halfway; order balanced across participants. |
| 4 | paradigm of auditory scene segregation | not modeled here | Only named in the paper, which does not say what the participants did; not modeled. Its place in the session is not stated. |

## Optimum-1 (for MMN)

The participant watches a silent movie with subtitles while a stream of short chords plays through headphones. Every second chord differs from the standard in pitch, loudness, length or direction. The participant is told not to pay attention to the sounds and to follow the movie, and gives a short summary of the movie at the end.

**In the dataset:** [on005429](https://nemar.org/dataexplorer/detail?dataset_id=on005429) `Optimum1`

### Relation to the catalog

**New variant of the variant "Multi-Feature MMN (Optimum)" of [Mismatch Negativity Task](../tasks/hedtsk_mismatch_negativity.md).** The sound sequence and the instruction to ignore the sounds are those of the Multi-Feature MMN (Optimum). The one difference of the job is the movie: the participant is asked for a summary of it afterwards, so the combined game is study_then_be_tested and not experience_passively.

The model differs from that variant on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | Experience passively | stated | Figure 1 caption: "The task of the participant is to watch a movie with subtitles and not pay any attention to the sound sequence."<br>2.4 Behavioral performance: "There was no task for the Optimum-1 paradigm besides watching a movie."<br>2.2.1 Optimum-1 (for MMN): "Participants were asked to concentrate on the movie and give a short summary of what they had seen after the paradigm was finished."<br>The sounds are what the recording is about, and the participant is told to ignore them and is never asked about them. The summary that is asked for is about the movie, so watching the movie is a second job and not the main game. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | none | stated | Figure 1 caption: "The task of the participant is to watch a movie with subtitles and not pay any attention to the sound sequence."<br>The participant is told to ignore the sounds. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | 2.2.1 Optimum-1 (for MMN): "All sounds were separated by a fixed ISI of 500 ms."<br>Each chord is one item with its own onset, and a silent gap of 500 ms follows it. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper names no payment, reward or outcome that depends on what the participant does. |
| Phases | none | none | inferred | The run has one phase; nothing is trained and then tested. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Figure 1 caption: "The task of the participant is to watch a movie with subtitles and not pay any attention to the sound sequence."<br>2.2.1 Optimum-1 (for MMN): "A movie with Italian subtitles was played without sound on a separate laptop for the duration of the Optimum-1 paradigm."<br>The sounds are heard and the movie is seen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | tones (differs) | stated | 2.2.1 Optimum-1 (for MMN): "The standard sounds were chords of 523, 1046, and 1569 Hz"<br>2.2.1 Optimum-1 (for MMN): "A movie with Italian subtitles was played without sound on a separate laptop for the duration of the Optimum-1 paradigm."<br>The chords are synthesized from three partials, so they are tones and not music. The movie is video and its subtitles are text. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | stated | 2.3 Overall procedure: "binaurally via noise-blocking Sennheiser headphones (CX 3.00) at 15% of maximum volume"<br>2.2.1 Optimum-1 (for MMN): "A movie with Italian subtitles was played without sound on a separate laptop for the duration of the Optimum-1 paradigm."<br>The movie was shown on a laptop. The summary was given to the experimenter in a form the paper does not state. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | fixed time trials, interleaved trials | inferred | 2.2.1 Optimum-1 (for MMN): "All sounds were separated by a fixed ISI of 500 ms."<br>2.2.1 Optimum-1 (for MMN): "Standard and deviant sounds were presented alternately."<br>The program sets the pace, and the four kinds of deviant are mixed in one sequence. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | 2.1 Participants: "Their age ranged from 20 to 49 years (m = 28, SD = 9)."<br>20 to 49 years spans both values. |

### Settings and material

**Material:** Three-partial chords of 50 ms, a standard alternating with deviants of four kinds (pitch, loudness, duration, direction), and a silent movie with Italian subtitles.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 12.5 for each of four deviant types; 50 for all deviants together | % of sounds | stated | 2.2.1 Optimum-1 (for MMN): "Thus, each deviant type constituted 12.5% of all trials (i.e., 180 trials)."<br>2.2.1 Optimum-1 (for MMN): "Standard and deviant sounds were presented alternately."<br>The total follows from the strict alternation. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 1450 (720 standards and 720 deviants after 10 opening standards) | sounds | stated | 2.2.1 Optimum-1 (for MMN): "The total number of sounds for this paradigm was 1450."<br>2.2.1 Optimum-1 (for MMN): "The paradigm started with 10 standard sounds to introduce habituation."<br>The split follows from 180 trials for each of four types and the 10 opening sounds. |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | pitch: 609, 1218, 1827 Hz or 450, 900, 1350 Hz against 523, 1046, 1569 Hz; loudness: 15% softer; duration: 27 ms shorter than 50 ms; direction: left or right against front | - | stated | 2.2.1 Optimum-1 (for MMN): "The standard sounds were chords of 523, 1046, and 1569 Hz"<br>2.2.1 Optimum-1 (for MMN): "Half of the frequency deviants were higher than the standards (a chord of 609, 1218, and 1827 Hz) and the other half were lower than the standards (a chord of 450, 900, and 1350 Hz)."<br>2.2.1 Optimum-1 (for MMN): "The intensity deviants were 15% softer compared with the standards. The duration deviants were 27 ms shorter than the standards."<br>2.2.1 Optimum-1 (for MMN): "The location deviants consisted of sounds coming either from the left or the right (with equal probability) whereas the standards always came from the front." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | ca. 70 | dB | stated | 2.3 Overall procedure: "at 15% of maximum volume (corresponding to ca. 70 dB)" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 13.38 | min | stated | 2.2.1 Optimum-1 (for MMN): "The total duration of the Optimum-1 task was 13.38 min."<br>One unbroken run. |

### Combined games

- study then be tested, throughout. The participant follows a silent movie with subtitles for the whole run and gives a short summary of it afterwards, as asked. The sounds, which are measured, are to be ignored.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is asked to concentrate on a silent movie with subtitles, not to attend to the sounds, and to give a short summary of the movie afterwards. | inferred | Figure 1 caption: "The task of the participant is to watch a movie with subtitles and not pay any attention to the sound sequence."<br>2.2.1 Optimum-1 (for MMN): "A movie with Italian subtitles was played without sound on a separate laptop for the duration of the Optimum-1 paradigm."<br>2.2.1 Optimum-1 (for MMN): "Participants were asked to concentrate on the movie and give a short summary of what they had seen after the paradigm was finished."<br>2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement."<br>The movie and the instruction not to attend to the sounds are stated. That the summary was announced is inferred: one sentence asks for both the concentration on the movie and the summary, and the instructions came before each paradigm. Section 2.4 can be read the other way, that the summary was asked for only after the run. |
| 2 | Ten standard chords play first. | stated | 2.2.1 Optimum-1 (for MMN): "The paradigm started with 10 standard sounds to introduce habituation." |
| 3 | Standard and deviant chords then alternate. Each deviant differs from the standard in one feature: pitch, loudness, duration or direction. | stated | 2.2.1 Optimum-1 (for MMN): "Standard and deviant sounds were presented alternately."<br>2.2.1 Optimum-1 (for MMN): "Each deviant type differed from the standard in only one dimension." |
| 4 | When the sounds have ended, the participant gives a short summary of the movie. | stated | 2.4 Behavioral performance: "After the paradigm had finished, participants were asked to give a short recap of what they had seen and all participants were able to describe the movie accurately in a couple of sentences." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sound: standard, deviant | stated | 2.5.3 Experimental conditions: "Two experimental conditions were created for the Optimum-1 paradigm." |
| Kind of deviant: frequency (higher or lower), intensity, duration, location (left or right) | stated | Figure 1 caption: "Four types of deviant sounds are tested — frequency deviants, intensity deviants, duration deviants, and location deviants." |

| Measurement | Basis | Evidence |
|---|---|---|
| Mismatch negativity: response to deviants against standards, 0-400 ms after onset, tested for each participant and for the group | stated | 2.5.4 Inferential analysis: "The MMN and the local effect were assessed within the time window of 0–400 ms after stimulus onset." |
| Whether the summary of the movie was accurate, as a check that the movie was followed | stated | 2.4 Behavioral performance: "After the paradigm had finished, participants were asked to give a short recap of what they had seen and all participants were able to describe the movie accurately in a couple of sentences." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | catalog |  |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog |  |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | catalog |  |
| [Pitch perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-pitch-perception) | catalog |  |

### Participants and recording

**Participants:** n = 15. Fifteen healthy participants (six male; three left-handed; the first author among them), 20 to 49 years old (mean 28, SD 9), with normal hearing and no history of audiological or neurological disorders. All did all three paradigms.

**Recorded:** EEG (62 channels, BrainAmp, 2500 Hz, forehead reference), horizontal eye movements (two electrodes at the outer canthi)

### Game model limits

The combined game says only that the movie is taken in and tested; what the test is (a short free summary) has no place in a combined game or in the list of answers. The kinds of deviant, which define this paradigm, show only in the manipulations and settings. The memory for sounds that the authors say the response reflects has no process of its own in the list of processes.

### Notes

Not stated: which movie was shown, whether its length matched the run, and whether the summary was spoken or written. The wording leaves open whether the summary was announced before the run; it is read as announced, because the request stands in one sentence with the instruction to concentrate on the movie. Section 2.4 words the request as made after the run had finished, which speaks for the other reading; the two agree if the summary was announced first and collected afterwards. The movie was silent because its sound was off; whether it held people or emotional scenes is not stated, so the social and emotional facets are empty. Timing: sounds of 50 ms, including a rise and fall time of 5 ms, separated by a fixed ISI of 500 ms.

## Learning-oddball (for P3b)

Short chords play one at a time through headphones, mostly the same one and now and then a higher one. The participant attends to the sounds, silently counts the higher ones and reports the total at the end. Half of the time the higher chords come at regular places in the stream.

**In the dataset:** [on005429](https://nemar.org/dataexplorer/detail?dataset_id=on005429) `LearningOddball`

### Relation to the catalog

**Variant "Active Counting vs. Button-Press Response" of [Oddball Task](../tasks/hedtsk_oddball.md).** The silent count of rare tones reported at the end. The regular spacing of half of the deviants is an addition that the game does not show; the paper sets its effect aside.

The model does not differ from that variant on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>2.2.2 Learning-oddball (for P3b): "They were asked to report the number of deviants after the paradigm had finished."<br>The participant judges every sound by an instructed rule and counts those that meet it. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>All sounds are attended and only one kind of deviant is mixed with the standards. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | 2.2.2 Learning-oddball (for P3b): "Stimuli consisted of standard sounds and one type of deviant sound."<br>The stream holds only standards and deviants, and the paper describes no signal before a target. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | 2.2.2 Learning-oddball (for P3b): "They were of higher pitch than the standard sounds (chords of 609, 1218, and 1827 Hz) but identical in every other respect."<br>The deviant always has the same higher pitch, so each sound can be recognized for what it is. The other reading, that each sound is compared with a remembered standard, would give held_in_mind; the instruction as worded to the participants would settle it. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-covert-response">covert response</a> | covert response | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>The deviants are counted silently and one number is reported afterwards; nothing is done for a single item. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-count">count</a> | count | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement."<br>The counting rule is instructed. That half of the deviants come at regular places is a second matter, and the paper does not say whether participants were told of it. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>One instruction holds for the run; only the spacing of the deviants changes. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | 2.2.2 Learning-oddball (for P3b): "All sounds were separated by a randomly chosen ISI between 800 and 1200 ms."<br>One sound at a time, each with its own onset, about one a second. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | 2.2.2 Learning-oddball (for P3b): "The cycle of eight unpredictable and eight predictable deviants was repeated six times — for a total of 96 deviant trials (14.1% of all trials)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>2.2.2 Learning-oddball (for P3b): "They were asked to report the number of deviants after the paradigm had finished."<br>The answer is a count with no fixed set of allowed values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | 2.2.2 Learning-oddball (for P3b): "They were asked to report the number of deviants after the paradigm had finished."<br>One total is asked after the run. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants."<br>2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement."<br>The instruction to count was given before the sounds began. That a total would be asked is taken to follow from it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The total number of deviants, reported once after the run of about 11.5 minutes. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper names no payment, reward or outcome that depends on what the participant does. |
| Phases | none | none | inferred | The run has one phase; nothing is trained and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | tones | stated | 2.2.2 Learning-oddball (for P3b): "The standard sounds were the same as in the Optimum-1 paradigm (chords of 523, 1046, and 1569 Hz)."<br>Chords synthesized from three partials. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | headphones | stated | 2.3 Overall procedure: "binaurally via noise-blocking Sennheiser headphones (CX 3.00) at 15% of maximum volume"<br>No response device is used while the sounds play. How the count was reported is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | 2.2.2 Learning-oddball (for P3b): "All sounds were separated by a randomly chosen ISI between 800 and 1200 ms."<br>The program sets the pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | 2.1 Participants: "Their age ranged from 20 to 49 years (m = 28, SD = 9)."<br>20 to 49 years spans both values. |

### Settings and material

**Material:** Three-partial chords of 50 ms: a frequent standard and a rare chord of higher pitch.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 14.1 | % of sounds | stated | 2.2.2 Learning-oddball (for P3b): "The cycle of eight unpredictable and eight predictable deviants was repeated six times — for a total of 96 deviant trials (14.1% of all trials)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 682 (96 deviants) | sounds | stated | 2.2.2 Learning-oddball (for P3b): "The total number of sounds for this paradigm was 682."<br>2.2.2 Learning-oddball (for P3b): "The cycle of eight unpredictable and eight predictable deviants was repeated six times — for a total of 96 deviant trials (14.1% of all trials)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | 609, 1218 and 1827 Hz against 523, 1046 and 1569 Hz | Hz | stated | 2.2.2 Learning-oddball (for P3b): "The standard sounds were the same as in the Optimum-1 paradigm (chords of 523, 1046, and 1569 Hz)."<br>2.2.2 Learning-oddball (for P3b): "They were of higher pitch than the standard sounds (chords of 609, 1218, and 1827 Hz) but identical in every other respect." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | ca. 70 | dB | stated | 2.3 Overall procedure: "at 15% of maximum volume (corresponding to ca. 70 dB)" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 11.53 on average | min | stated | 2.2.2 Learning-oddball (for P3b): "The total duration of the learning-oddball task was 11.53 min on average."<br>One unbroken run. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to concentrate on the sounds and count the deviants. | stated | 2.2.2 Learning-oddball (for P3b): "Participants were instructed to concentrate on the sounds and count the number of deviants." |
| 2 | At least 10 standard chords play first. | stated | 2.2.2 Learning-oddball (for P3b): "The paradigm always started out with at least 10 standard sounds to introduce habituation." |
| 3 | Eight deviants come at irregular places, with 2 to 10 standards (never 6) between them; the next eight always come after six standards. This cycle runs six times. | stated | 2.2.2 Learning-oddball (for P3b): "The paradigm started out with eight deviants randomly separated by two to 10 (with the exception of six) standards. The following eight deviants were always separated by six standards."<br>2.2.2 Learning-oddball (for P3b): "The cycle of eight unpredictable and eight predictable deviants was repeated six times — for a total of 96 deviant trials (14.1% of all trials)." |
| 4 | After the run the participant reports the number of deviants. | stated | 2.2.2 Learning-oddball (for P3b): "They were asked to report the number of deviants after the paradigm had finished." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sound: standard, deviant | stated | 2.5.3 Experimental conditions: "For the learning-oddball paradigm, two conditions were created as well." |
| Spacing of the deviants: irregular, regular (always six standards between them) | stated | 2.2.2 Learning-oddball (for P3b): "The paradigm started out with eight deviants randomly separated by two to 10 (with the exception of six) standards. The following eight deviants were always separated by six standards." |

| Measurement | Basis | Evidence |
|---|---|---|
| P3b: response to deviants against standards, 0-700 ms after onset, tested for each participant and for the group | stated | 2.5.4 Inferential analysis: "The P3b and the global effect were assessed within the time window of 0–700 ms after stimulus onset." |
| Counting error: the reported against the actual number of deviants | stated | 2.4 Behavioral performance: "For the learning-oddball, 94.6 out of the actual 96 deviants were counted on average." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | authors | 1 Introduction: "it is considered a domain-general marker for accessconsciousness"<br>The authors take the P3b as a marker of conscious access. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog | Linked to the counting variant. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog | Linked to the counting variant. |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog | Linked to the counting variant. |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | coder | 2.2.2 Learning-oddball (for P3b): "They were of higher pitch than the standard sounds (chords of 609, 1218, and 1827 Hz) but identical in every other respect."<br>Deviants differ from standards only in pitch. |

### Participants and recording

**Participants:** n = 15. Fifteen healthy participants (six male; three left-handed; the first author among them), 20 to 49 years old (mean 28, SD 9), with normal hearing and no history of audiological or neurological disorders. All did all three paradigms.

**Recorded:** EEG (62 channels, BrainAmp, 2500 Hz, forehead reference), horizontal eye movements (two electrodes at the outer canthi)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule target_predictability | `regular_or_irregular` | Whether the place of the next target in a stream can be foreseen from what came before: never, always, or in some stretches of the run. Neither target_stimulus_rate (how often) nor rule_source (where the counting rule comes from) says it. | 2.2.2 Learning-oddball (for P3b): "The paradigm started out with eight deviants randomly separated by two to 10 (with the exception of six) standards. The following eight deviants were always separated by six standards."<br>2.2.2 Learning-oddball (for P3b): "This regularity made them increasingly predictable"<br>The regularity concerns when the targets come and not what the participant does with them. The nearest idea among the candidates is cand_census__respond_under_a_rule__regularity_awareness, which is about knowing of a regularity. |

### Game model limits

The game does not say that half of the deviants come at regular places and could be foreseen; that shows only in the manipulations and in the row under not_in_vocabulary.

### Notes

Not stated: whether participants were told that some deviants come at regular places, and how the count was reported. The paper found no effect of the regular spacing and analyses all deviants together. Timing: sounds of the same form as in Optimum-1 (50 ms), separated by a randomly chosen ISI between 800 and 1200 ms.

## The local-global paradigm (for the local and global effect)

Short chords play through headphones in quick groups of five. In each block one group is played most of the time, and a group that differs from it in the last chord comes now and then. The participant silently counts the rare groups and reports the count after every four blocks. The usual group may itself end on a different chord, so the rare group is sometimes the one with five equal chords.

**In the dataset:** [on005429](https://nemar.org/dataexplorer/detail?dataset_id=on005429) `LocalGlobal`

### Relation to the catalog

**New variant of the variant "Active Counting vs. Button-Press Response" of [Oddball Task](../tasks/hedtsk_oddball.md).** An oddball with a silent count, in which the rare item is a group of five sounds that is rare only by contrast with the usual group of its block, and in which a deviant sound within the group is crossed with the rarity of the group. The catalog has no such form of the Oddball Task. hedvar_mismatch_negativity__complex_pattern_mmn has a pattern as the regularity, but there the sounds are ignored.

The model differs from that variant on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>2.2.3 The local-global paradigm: "They reported how many deviants they had counted after every four blocks."<br>The participant judges every group of five sounds by an instructed rule and counts those that meet it. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>1 Introduction: "Locally deviant sounds are not taskrelevant and should only evoke the early MMN response"<br>2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound."<br>The other value considered is distractor, because a fifth chord that stands out is not task-relevant as a local deviant and can draw attention. But a distractor is something the player must ignore, and the fifth chord cannot be ignored: it is the only thing that tells the usual group of a block from the rare one, and the participant is told to concentrate on the sounds. No feature calls for a different response under the counting rule, so irrelevant_dimension does not fit either. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Figure 1 caption: "There are two different quintlets."<br>Figure 1 caption: "The task of the participant is to continuously pay attention to the sound sequence and to count the global deviant quintlets."<br>The stream holds only the two groups of a block, and the paper describes no signal before a target. |
| Rule: *Is something held in mind to compare against?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-held-in-mind">held in mind</a>** | none (differs) | inferred | 2.2.3 The local-global paradigm: "In another block, AAAAB would be the global standard and AAAAA would be the global deviant."<br>2.2.3 The local-global paradigm: "Each block began with the presentation of at least 10 standard quintlets to establish their regularity."<br>Which group is the rare one changes from block to block, so a group can be judged only against the usual group of the block, which the participant keeps in memory. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-covert-response">covert response</a> | covert response | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>The deviants are counted silently and one number is reported afterwards; nothing is done for a single item. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-count">count</a> | count | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement."<br>The rule to count the rare groups is instructed. Which group is rare in a block is learned from its opening groups; the paper does not say that it was announced. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>2.2.3 The local-global paradigm: "In another block, AAAAB would be the global standard and AAAAA would be the global deviant."<br>The rule is always to count the rare groups. Which group is rare changes between blocks, which is a change of target and not of rule. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | 2.2.3 The local-global paradigm: "The groups or “quintlets” were in turn separated by a variable interval of 800 to 1100 ms (in 50-ms steps)."<br>The item is the group of five, and the groups are separated by about a second. Within a group the sounds come fast, but no sound is answered on its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | 2.2.3 The local-global paradigm: "In each block (eight in total), one quintlet was designated to be the standard and this quintlet was played 80% of the time."<br>2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>2.2.3 The local-global paradigm: "They reported how many deviants they had counted after every four blocks."<br>The answer is a count with no fixed set of allowed values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | 2.2.3 The local-global paradigm: "They reported how many deviants they had counted after every four blocks."<br>The count is asked twice, after blocks 4 and 8. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)."<br>2.3 Overall procedure: "Participants were given specific instructions for each paradigm prior to its commencement."<br>The instruction to count was given before the sounds began. That a total would be asked is taken to follow from it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The number of rare groups of five, reported after every four blocks. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper names no payment, reward or outcome that depends on what the participant does. |
| Phases | none | none | inferred | The run has one phase; nothing is trained and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | tones | stated | 2.2.3 The local-global paradigm: "The stimuli were chords of either 350, 700, and 1400 Hz (hereafter sound A) or 500, 1000, and 2000 Hz (hereafter sound B)."<br>Chords synthesized from three partials. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | headphones | stated | 2.3 Overall procedure: "binaurally via noise-blocking Sennheiser headphones (CX 3.00) at 15% of maximum volume"<br>No response device is used while the sounds play. How the count was reported is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | 2.2.3 The local-global paradigm: "The groups or “quintlets” were in turn separated by a variable interval of 800 to 1100 ms (in 50-ms steps)."<br>2.2.3 The local-global paradigm: "Each of the four possible combinations of global standards and global deviants was presented for two blocks. Block order was randomized."<br>The program sets the pace, and which group is the usual one is set for each block. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | 2.1 Participants: "Their age ranged from 20 to 49 years (m = 28, SD = 9)."<br>20 to 49 years spans both values. |

### Settings and material

**Material:** Groups of five three-partial chords of 50 ms made from two chords, A and B: five equal chords, or four equal chords and a different fifth.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % of groups of five | stated | 2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound."<br>By design; the counts reported (207 of 1121) give 18.5%. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 1121 on average in 8 blocks (207 global deviants, 914 global standards) | groups of five sounds | stated | 2.2.3 The local-global paradigm: "Thus, there were a total of 207 global deviants and 914 global standards, on average, for the entire local–global task."<br>2.2.3 The local-global paradigm: "The total number of quintlets for this paradigm was 1121 on average" |
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 5 | sounds in a group | stated | 2.2.3 The local-global paradigm: "These stimuli were presented in groups of five with 150 ms SOA."<br>The length of the sequence that is one item. |
| <a href="../tasks/vocabulary.html#setting-stimulus-similarity">stimulus similarity</a> | 350, 700 and 1400 Hz against 500, 1000 and 2000 Hz | Hz | stated | 2.2.3 The local-global paradigm: "The stimuli were chords of either 350, 700, and 1400 Hz (hereafter sound A) or 500, 1000, and 2000 Hz (hereafter sound B)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | ca. 70 | dB | stated | 2.3 Overall procedure: "at 15% of maximum volume (corresponding to ca. 70 dB)" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 33.33 on average, including a short break | min | stated | 2.2.3 The local-global paradigm: "The total duration of the local–global task was 33.33 min on average (including a short break)."<br>The length of the whole run of eight blocks. The first four took about 15 minutes; no length is given for a single block. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to concentrate on the sounds and count the rare groups of five. | stated | 2.2.3 The local-global paradigm: "Participants were instructed to concentrate on the sounds and count the rarely occurring quintlets (i.e., task-relevant deviants)." |
| 2 | A block begins with at least 10 of the usual groups. | stated | 2.2.3 The local-global paradigm: "Each block began with the presentation of at least 10 standard quintlets to establish their regularity." |
| 3 | The usual group then comes 80% of the time, and a group that differs in the fifth sound comes 20% of the time, with at least two usual groups between rare ones. | stated | 2.2.3 The local-global paradigm: "In each block (eight in total), one quintlet was designated to be the standard and this quintlet was played 80% of the time."<br>2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound."<br>2.2.3 The local-global paradigm: "separated by at least two standards" |
| 4 | Eight blocks run in random order, two for each of four pairings of usual and rare group, with 5 s of silence between blocks and a longer break after the fourth. | stated | 2.2.3 The local-global paradigm: "Each of the four possible combinations of global standards and global deviants was presented for two blocks. Block order was randomized."<br>2.2.3 The local-global paradigm: "Experimental blocks were separated by 5 s of silence to signify block change."<br>2.2.3 The local-global paradigm: "There was also an additional break between blocks 4 and 5" |
| 5 | After every four blocks the participant reports how many rare groups were counted. | stated | 2.2.3 The local-global paradigm: "They reported how many deviants they had counted after every four blocks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Fifth sound of the group (local): same as the first four, different | stated | 2.2.3 The local-global paradigm: "The last sound could either be the same as the first four sounds or different. If the last sound was different it was automatically a local deviant." |
| Place of the group in the block (global): usual (80%), rare (20%) | stated | 2.2.3 The local-global paradigm: "Global deviance depended on the experimental block."<br>2.2.3 The local-global paradigm: "In each block (eight in total), one quintlet was designated to be the standard and this quintlet was played 80% of the time." |
| Chord that begins the group: A, B | stated | 2.2.3 The local-global paradigm: "The stimuli were chords of either 350, 700, and 1400 Hz (hereafter sound A) or 500, 1000, and 2000 Hz (hereafter sound B)."<br>2.2.3 The local-global paradigm: "The first four sounds in each quintlet were always the same" |

| Measurement | Basis | Evidence |
|---|---|---|
| Local effect: response to the fifth sound when it differs against when it is the same, 0-400 ms after its onset | stated | 2.5.4 Inferential analysis: "The MMN and the local effect were assessed within the time window of 0–400 ms after stimulus onset." |
| Global effect: response to rare against usual groups, 0-700 ms after the onset of the fifth sound | stated | 2.5.4 Inferential analysis: "The P3b and the global effect were assessed within the time window of 0–700 ms after stimulus onset."<br>2.5.2 Preprocessing: "Note that the last sound in each quintlet was considered as stimulus onset for the local–global paradigm." |
| Counting error: the reported against the actual number of rare groups | stated | 2.4 Behavioral performance: "the local–global paradigm, the average counting error was 8.9% (sd = 6, range = 1 to 22%)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | authors | 1 Introduction: "it is considered a domain-general marker for accessconsciousness"<br>The authors take the P3b as a marker of conscious access. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog | Linked to the counting variant. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog | Linked to the counting variant. |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog | Linked to the counting variant. |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | coder | 2.2.3 The local-global paradigm: "The stimuli were chords of either 350, 700, and 1400 Hz (hereafter sound A) or 500, 1000, and 2000 Hz (hereafter sound B)."<br>The groups differ only in the pitch of the fifth chord. |
| [Pattern recognition](../processes/face_and_object_perception.md#hed-pattern-recognition) | coder | 2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound."<br>The rare item is a pattern of five sounds and not a single sound. |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | coder | 2.2.3 The local-global paradigm: "Each block began with the presentation of at least 10 standard quintlets to establish their regularity."<br>The usual group of the block has to be kept in mind as the standard. |

### Participants and recording

**Participants:** n = 15. Fifteen healthy participants (six male; three left-handed; the first author among them), 20 to 49 years old (mean 28, SD 9), with normal hearing and no history of audiological or neurological disorders. All did all three paradigms.

**Recorded:** EEG (62 channels, BrainAmp, 2500 Hz, forehead reference), horizontal eye movements (two electrodes at the outer canthi)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule regularity_carried_by | `pattern_of_items` | What it is that repeats in a stream and is broken by the rare event: a single item or a pattern of several items, or both at once. It would tell a single-tone oddball from one in which the rare event is a rare sequence of familiar tones. | 1 Introduction: "The local–global paradigm has two levels of deviance."<br>2.2.3 The local-global paradigm: "The remaining 20% consisted of quintlets with a different 5th sound."<br>The same gap is recorded for the Mismatch Negativity Task as the candidate cand_uncaptured__mismatch_negativity_task__complex_pattern_mmn; this is a second task with it. |

### Game model limits

The game does not say that the stream has two regularities at once, one within the group of five and one across groups, although the crossing of the two is the point of the paradigm. The local effect is a response to a feature the participant is not asked about, and it shows only in the manipulations and measurements. That the rare group is known only from the opening of the block is said by the rule reference in a rough way.

### Notes

Not stated: whether the rare group of a block was named to the participants, whether the count was one total for the four blocks or one for each, how the count was reported, and whether there was practice. The figure and its caption show the groups AAAAA and AAAAB only; by the text the first four sounds may also be B, and there are four pairings of usual and rare group. A task of another paper that is also called local-global (brandmeyer_2020_closed_loop_frontal) uses large letters made of small ones and is not this task. Timing: chords of 50 ms (including 5 ms rise and fall times) in groups of five with 150 ms SOA; groups separated by a variable interval of 800 to 1100 ms (in 50-ms steps); 5 s of silence between blocks.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Optimum-1 (for MMN): 2 answers are still `assumed`
- Optimum-1 (for MMN): 4 differences from hedvar_mismatch_negativity__multi_feature_mmn_optimum
- Optimum-1 (for MMN):   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- Optimum-1 (for MMN):   facet stimulus_type: ['text', 'tones', 'video'], catalog ['tones']
- Optimum-1 (for MMN):   facet task_io_device: ['computer_screen', 'headphones'], catalog ['headphones']
- Optimum-1 (for MMN):   combined_with: [('study_then_be_tested', 'throughout')], catalog [('experience_passively', 'throughout')]
- Learning-oddball (for P3b): not_in_vocabulary name 'target_predictability' is not a rule of respond_based_on_rules
- Learning-oddball (for P3b): 2 answers are still `assumed`
- Learning-oddball (for P3b): 0 differences from hedvar_oddball__active_counting_vs_button_press_response
- The local-global paradigm (for the local and global effect): not_in_vocabulary name 'regularity_carried_by' is not a rule of respond_based_on_rules
- The local-global paradigm (for the local and global effect): 2 answers are still `assumed`
- The local-global paradigm (for the local and global effect): 2 differences from hedvar_oddball__active_counting_vs_button_press_response
- The local-global paradigm (for the local and global effect):   rule reference: 'held_in_mind', catalog 'none'
- The local-global paradigm (for the local and global effect):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
