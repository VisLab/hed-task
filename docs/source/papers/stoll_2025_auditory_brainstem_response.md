# Stoll et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Stoll, T. J., Vandjelovic, N. D., Polonenko, M. J., Li, N. R. S., Lee, A. K. C., &amp; Maddox, R. K. (2025). The auditory brainstem response to natural speech is not affected by selective attention. PLoS Biology, 23(10), e3003407.

**Paper:** DOI [10.1371/journal.pbio.3003407](https://doi.org/10.1371/journal.pbio.3003407); [full text read](https://doi.org/10.1371/journal.pbio.3003407)

**Datasets:** NEMAR [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434); OpenNeuro [ds006434](https://openneuro.org/datasets/ds006434)

**Model file:** `data/paper_models/stoll_2025_auditory_brainstem_response.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF, including the supporting-information captions.
- **dataset readme** (dataset file; full text, 2026-12-09): Dataset on006434 (OpenNeuro ds006434), README.md (whole file).
- **dataset participants** (dataset file; full text, 2026-12-09): Dataset on006434 (OpenNeuro ds006434), participants.tsv and participants.json (whole files).

**Tasks modeled:** Experiment 1: attend one of two audiobooks mixed in both ears (diotic), Experiment 2: attend one of two audiobooks, one in each ear (dichotic), Experiment 3: passive listening to the stimuli of Forte and colleagues

## Session structure

**Experiment 1 session.** One EEG session of about 2 hours, Rochester. Pure-tone audiometry confirmed normal hearing. For the 14 subjects with the eardrum electrode: tympanometry, ear canal flushed, scalp electrodes placed, eardrum electrode placed, 5 min of clicks to confirm its signal; then the 120 trials with a longer break every 12; tympanometry again at the end.

**Order of the parts:** fixed. Methods, Experiment 1, Subjects: "which was confirmed by pure-tone audiometry." Methods, Experiment 1, EEG recording: "Tympanometry was completed before the experiment to confirm an intact eardrum and aerated middle ear space. Tympanometry was also completed after the experiment to again verify an intact eardrum." Methods, Experiment 1, EEG recording: "The electrode was placed at the start of the experiment." Methods, Experiment 1, EEG recording: "Five minutes of clicks at 70, 80, and 90 dB peSPL at 20 stim/s with random timing were presented, and the responses were used to confirm a signal from the eardrum electrode was present." Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break." Supporting information, S6 Fig caption: "To address the possibility of the 2-hour experiment time impacting results" The paper says the eardrum electrode and the click check come at the start and tympanometry before and after; when the audiometry was done is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | pure-tone audiometry (hearing screen) | not modeled here | When it was done is not stated. |
| 2 | tympanometry, eardrum electrode placement and 5 min of clicks at 70, 80 and 90 dB peSPL to confirm the eardrum signal | not modeled here | 14 of 28 subjects. |
| 3 | diotic selective listening | modeled below: **Experiment 1: attend one of two audiobooks mixed in both ears (diotic)** | 120 trials of 64 s, self-started; a longer break every 12. |
| 4 | tympanometry after the experiment | not modeled here | Eardrum-electrode subjects only. |

**Experiment 2 session.** One EEG session, Seattle, with different subjects: pure-tone audiometry and 60 trials of dichotic listening.

**Order of the parts:** fixed. Methods, Experiment 2, Subjects: "which was confirmed by pure-tone audiometry." Methods, Experiment 2, Stimuli: "Sixty trials of stimuli were presented, resulting in a total of 64 min of stimuli presented to each subject. One subject completed only 44 trials, a total 48 min of stimuli." A single task; the paper does not say when the audiometry was done.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | pure-tone audiometry (hearing screen) | not modeled here | When it was done is not stated. |
| 2 | dichotic selective listening | modeled below: **Experiment 2: attend one of two audiobooks, one in each ear (dichotic)** | 60 trials of 64 s (one subject 44). |

**Experiment 3 session.** One EEG session, Rochester: 32 trials of passive listening while the participant watches videos or reads. Whether the subjects overlap with Experiment 1 is not stated.

**Order of the parts:** fixed. Methods, Experiment 3, Experimental design: "Additionally, trial order was randomized so subjects could not follow along with the stories." Methods, Experiment 3, Stimuli: "Stimuli varied in length and were zero-padded for equal trial length, totaling just over 90 min of audio presented to subjects over 32 trials." Methods, Experiment 3, Subjects: "All subjects met the criteria described under the diotic experiment and were compensated in the same way." The session has one part, so the order of its parts is fixed; the randomized order is that of the story segments within the task, kept in the part's note. The screening of Experiment 1 applied.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | passive listening to the stories of Forte and colleagues | modeled below: **Experiment 3: passive listening to the stimuli of Forte and colleagues** | 32 trials, segments in random order, each repeated four times. |

## Experiment 1: attend one of two audiobooks mixed in both ears (diotic)

Two audiobooks, one read by a man and one by a woman, play at once, mixed into both ears. Before each 64-s trial the participant is told which narrator to follow, and a blue or magenta fixation dot keeps reminding them; after the trial they answer two multiple-choice questions about the story and are told whether they were right.

**In the study:** Experiment 1 (diotic stimuli), 28 subjects at the University of Rochester; dataset task exp1Diotic.

**In the dataset:** [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434) `exp1DioticCortex`, [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434) `exp1DioticSubcortex`

### Relation to the catalog

**New task.** No catalog task is listening to one of two concurrent speech streams. Nearest is hedtsk_language_comprehension (also experience_passively with report_after comprehension_question), but its inclusion test needs sentences with a temporary syntactic ambiguity read word by word; here two continuous audiobooks are heard at once, one attended by a cue on each trial. hedtsk_mismatch_negativity is passive listening with no instruction and tones. Proposed new task: selective listening to one of two talkers (competing-speech or cocktail-party listening). Recoded 2026-12-18 from experience_passively with report_after comprehension_question to study_then_test (provisional).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | inferred | Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break."<br>Provisional ruling of 2026-12-18: listening to material and then answering questions about its content is study_then_test when the participant knows the questions are coming. Questions follow every trial, the participant gets feedback on the answers, and every 12 trials sees the score on the comprehension questions, so the participant knows that questions come. Before this ruling the entry was coded experience_passively with report_after comprehension_question. The paper says the questions keep the participant engaged and are not analysed, so the result may look forced. The cue to attend to one of the two talkers is said only through study_instruction (nearest, see not_in_vocabulary). |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | inferred | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>Each 64-s segment is played twice, once attended and once ignored, and tested after each play; it is studied as the attended story once, so the answer is one. The paper says that the repeat is for counterbalancing. |
| Rule: *Is a judgment about one's own memory added?* | <a href="../tasks/vocabulary.html#rule-study-then-test-inserted-judgment-none">none</a> (default) | inferred | No judgment about the participant's own memory is asked; the participant is told whether the answers were right. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | inferred | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>The questions follow the trial; the paper describes no other job between the two. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | inferred | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>The 64-s trial plays first and the questions follow it. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | inferred | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>Each trial lasts 64 seconds and the questions come at its end, so the material is held for seconds to a minute. The test is announced (see game_type). |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | inferred | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>What is taken in is a 64-s stretch of a continuous story, not single items; items is the nearest value. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) (nearest value) | inferred | Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>The participant is told on each trial to attend to one of two stories heard at once, and not to the other. remember_all, told to remember everything presented, is the nearest value: it does not say that only one source is to be taken in. This is the one place where the rule answers say the instruction. See not_in_vocabulary. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | inferred | Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>The participant only listens to the cued story; no judgment is made while it plays. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a> (nearest value) | inferred | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>Multiple-choice questions about the story follow each trial. forced_choice is the nearest value: the alternatives are answers about the story, not studied items. See not_in_vocabulary. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Nothing is won or lost. Right-or-wrong feedback on the questions and the running score every 12 trials are feedback, and the hourly payment is for taking part. |
| Phases | none | inferred | One kind of trial throughout; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Experiment 1, Experimental design: "Sounds were presented using ER-2 insert earphones"<br>Methods, Experiment 1, Experimental design: "a fixation dot was displayed which was blue or magenta (luminance matched) to indicate the subject should attend the male or female narrator, respectively."<br>The stories are heard; the color of the fixation dot that says whom to attend, and the questions, are seen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | Results, Selective attention impacts cortical but not subcortical encoding of speech: "We presented subjects simultaneously with one audiobook read by a male narrator [41] and another read by a female narrator [42] and asked them to attend to one or the other story in each trial."<br>Methods, Experiment 1, Experimental design: "a fixation dot was displayed which was blue or magenta (luminance matched) to indicate the subject should attend the male or female narrator, respectively."<br>Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>The material is two spoken stories (text, heard). The cue that says what to do on a trial is the colored fixation dot (shapes) and the instruction at the start of the trial. The questions are multiple choice; that they are written on the screen is inferred from the questions being presented by the experiment script. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | inferred | Methods, Experiment 1, Experimental design: "Sounds were presented using ER-2 insert earphones"<br>Methods, Experiment 1, Experimental design: "a fixation dot was displayed which was blue or magenta (luminance matched) to indicate the subject should attend the male or female narrator, respectively."<br>Methods, Experiment 1, Experimental design: "Subjects pressed a key to start each trial so that they could take breaks between trials whenever they felt it necessary."<br>Methods, Experiment 1, Experimental design: "The experiment was controlled using custom Python scripts and open-source software [72] to present the stimuli and questions."<br>Insert earphones are headphones. The fixation dot is shown on a display, taken to be a computer screen. A key starts each trial; how the multiple-choice answers were given is not stated, and keys are assumed. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Methods, Experiment 1, Experimental design: "Subjects pressed a key to start each trial so that they could take breaks between trials whenever they felt it necessary."<br>Results, Selective attention impacts cortical but not subcortical encoding of speech: "The stories were ordered such that subjects could follow along, with each stimulus played twice (once attended, once ignored), so they would not miss sections of the story (see Table 1)."<br>The participant starts each trial with a key press. Which narrator is attended changes from trial to trial within the run (the cued narrator changes every four trials, with runs of two at the first and last trials, Table 1), so the two conditions are interleaved rather than blocked. Within a trial the speech is continuous. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>, <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | stated | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break."<br>Right-or-wrong feedback after each trial's questions, and a progress update with the overall score every 12 trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Experiment 1, Subjects: "We recruited 28 subjects (9 male, 19 female) for the diotic experiment with a mean age and standard deviation of 24 ± 4.8 years (range 18–38)."<br>Ages 18 to 38, mean 24. |

### Settings and material

**Material:** Two English audiobooks, The Alchemyst (male narrator) and A Wrinkle in Time (female narrator, pitch lowered halfway toward the male's), resynthesized as 'peaky' speech that sounds nearly natural, with pauses cut to 0.5 s, cut into 64-s segments and summed into both ears.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 120 | trials | stated | Methods, Experiment 1, Stimuli: "Over 120 trials, a total of 128 min of stimuli were presented." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 12 | trials between longer breaks | stated | Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 (each story segment once attended, once ignored) | presentations | stated | Results, Selective attention impacts cortical but not subcortical encoding of speech: "The stories were ordered such that subjects could follow along, with each stimulus played twice (once attended, once ignored), so they would not miss sections of the story (see Table 1)."<br>Supporting information, S6 Fig caption: "In order to ensure counterbalancing, all stimuli were presented exactly twice" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 68 combined (65 each story) | dB SPL | stated | Methods, Experiment 1, Stimuli: "the male and female speech were summed together to be presented diotically at 68 dB SPL (i.e., each stimulus at 65 dB)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 128 min of stimuli; an experiment of about 2 hours | min | stated | Methods, Experiment 1, Stimuli: "Over 120 trials, a total of 128 min of stimuli were presented."<br>Supporting information, S6 Fig caption: "To address the possibility of the 2-hour experiment time impacting results" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a sound-isolated, electrically shielded room wearing insert earphones; in 14 of the 28 an electrode rests on the eardrum. | stated | Methods, Experiment 1, Experimental design: "Subjects were seated in a comfortable chair in a sound-isolated and electrically shielded room"<br>Methods, Experiment 1, Experimental design: "Sounds were presented using ER-2 insert earphones"<br>Methods, Experiment 1, Subjects: "Fourteen of these subjects (4 male, 10 female) had the eardrum electrode in place during the experiment" |
| 2 | At the start of each trial the participant is told to attend to the male or the female narrator, and a fixation dot, blue for the male and magenta for the female, stays on to remind them. | stated | Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>Methods, Experiment 1, Experimental design: "a fixation dot was displayed which was blue or magenta (luminance matched) to indicate the subject should attend the male or female narrator, respectively." |
| 3 | The participant presses a key to start the trial, taking a break first if wanted. | stated | Methods, Experiment 1, Experimental design: "Subjects pressed a key to start each trial so that they could take breaks between trials whenever they felt it necessary." |
| 4 | For 64 s the two stories play at once, mixed into both ears; the participant follows the cued story and ignores the other. The stories continue from trial to trial, the last 4 s of one trial repeating at the start of the next. | stated | Results, Selective attention impacts cortical but not subcortical encoding of speech: "The stimuli were presented diotically by adding the audio together and presenting the same audio in both ears."<br>Methods, Experiment 1, Stimuli: "The stories were then split into 64 s intervals, with 1 s cosine fade-in/fade-out."<br>Methods, Experiment 1, Stimuli: "The last 4 s of a trial were repeated as the first 4 s of the next trial, so that subjects could follow along more easily." |
| 5 | After the trial the participant answers two multiple-choice questions about the story and is told whether the answers were right. | stated | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct." |
| 6 | Every 12 trials the participant sees their progress and overall score and takes a longer break. | stated | Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Attended narrator: male, female (cued on each trial; the cued narrator changes every four trials, with runs of two at the first and last trials, Table 1) | stated | Table 1: "Table 1. Stimulus presentation structure."<br>Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>Results, Selective attention impacts cortical but not subcortical encoding of speech: "The stories were ordered such that subjects could follow along, with each stimulus played twice (once attended, once ignored), so they would not miss sections of the story (see Table 1)." |
| Attention to a given story segment: attended, ignored (every segment is played once in each role) | stated | Results, Selective attention impacts cortical but not subcortical encoding of speech: "The stories were ordered such that subjects could follow along, with each stimulus played twice (once attended, once ignored), so they would not miss sections of the story (see Table 1)."<br>Supporting information, S6 Fig caption: "In order to ensure counterbalancing, all stimuli were presented exactly twice" |

| Measurement | Basis | Evidence |
|---|---|---|
| Compound action potential of the auditory nerve from the eardrum electrode: peak size and latency (12 subjects) | stated | Introduction: "we simultaneously acquired the compound action potential (CAP) of the auditory nerve, the auditory brainstem response (ABR), and later cortical responses."<br>Methods, Experiment 1, Response calculation: "The peak value and latency of the CAP and ABR wave V were determined by applying a zero-phase low-pass filter with a cutoff of 500 Hz to each subjects’ average response waveform" |
| Auditory brainstem response (wave V) to attended and ignored speech, derived with a temporal response function on an auditory nerve model regressor: peak size and latency | stated | Methods, Experiment 1, Response calculation: "We used the auditory nerve model (ANM) regressor as described previously [38] to determine the responses in conjunction with our peaky speech stimuli [37] for improved SNR [39]."<br>Methods, Experiment 1, Response calculation: "The peak value and latency of the CAP and ABR wave V were determined by applying a zero-phase low-pass filter with a cutoff of 500 Hz to each subjects’ average response waveform" |
| Cortical responses to attended and ignored speech from 32 electrodes | stated | Results, Selective attention impacts cortical but not subcortical encoding of speech: "Cortical responses were calculated in the same manner as the ABR, but with the recordings of 32 electrodes across the scalp and after applying a low-pass filter at 20 Hz" |
| Peak of the complex cross-correlation between the speech fundamental waveform and the EEG (the measure of Forte and colleagues) | stated | Methods, Experiment 1, Response calculation: "We additionally computed the complex cross-correlation metric described in Forte and colleagues [7] by modifying our analysis pipeline." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Title: "The auditory brainstem response to natural speech is not affected by selective attention"<br>The title and the design are about selective attention to one of two talkers. |
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Title: "The auditory brainstem response to natural speech is not affected by selective attention"<br>The material and the responses studied are to natural speech. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Encoding of sound along the auditory pathway is what is measured. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>The participant follows the story well enough to answer questions about it. |

### Participants and recording

**Participants:** n = 28. 28 subjects (9 male, 19 female), ages 18-38, mean 24; normal hearing; English as primary language. 14 had the eardrum electrode, of whom 2 were excluded from the CAP analysis.

**Recorded:** EEG (32 active channels for cortical responses; passive FCz-to-earlobe channels for subcortical responses; 25 kHz), Eardrum electrode (14 of 28 subjects)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `continuous_episode` | One continuous story, talk or film is taken in as a whole, and the test asks about its content (what happened, what was said) and not whether a single item was seen before. items describes single words or pictures. | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>Stretches of continuous audiobook speech are heard as a whole. |
| rule study_instruction | `attend_cued_source` | The player is cued on each trial to take in only one of several sources heard or shown at the same time (one talker of two, one story of two), and the later test is about that source only; study_instruction has no value for taking in one source out of several. | Methods, Experiment 1, Experimental design: "At the beginning of each trial, subjects were instructed to attend to either the male or female speaker."<br>On each trial the participant is told which of two stories to follow. |
| rule test_form | `content_question` | The test is a question about the content of the material (what happened, who did what), with open, yes/no or multiple-choice answers, and not a choice of the studied item or a judgment of whether an item was studied. | Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>Multiple-choice questions about the story that follows each trial. |

### Game model limits

Two stories play at once and the participant is cued to follow one; the rules say this only through study_instruction, with the nearest value remember_all and a proposed value. The paper does not say which story the questions are about, and says they only keep the participant engaged and are not analysed; the material is continuous speech and the test a question about content, said through the nearest values items and forced_choice.

### Notes

Not stated in the paper: the wording of the instructions, how the multiple-choice answers were given and how many options each had, the comprehension scores themselves, practice trials, and the exact order of audiometry, electrode placement, the click check and the task. The comprehension questions serve to keep the participant engaged and are not analysed. Dataset differences: the README (README.md:30) lists 12 subjects with the eardrum electrode, where the paper says 14 had it in place and 2 were excluded from the CAP analysis; the 12 listed are presumably those analysed (a guess). participants.tsv (lines 26-53) agrees with the paper: 28 subjects, 9 male, ages 18-38. Timing: stimulus duration 64 s (1 s fade in and out; the last 4 s repeated at the start of the next trial) per trial.

## Experiment 2: attend one of two audiobooks, one in each ear (dichotic)

The same two audiobooks play at once, now one in each ear. Before each 64-s trial the participant is told which story to follow by the story name, the narrator's sex and the side; after the trial they answer three questions about it.

**In the study:** Experiment 2 (dichotic stimuli), 24 subjects at the University of Washington; dataset task exp2Dichotic.

**In the dataset:** [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434) `exp2DichoticCortex`, [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434) `exp2DichoticSubcortex`

### Relation to the catalog

**New task.** No catalog task is listening to one of two concurrent speech streams. Nearest is hedtsk_language_comprehension (also experience_passively with report_after comprehension_question), but its inclusion test needs sentences with a temporary syntactic ambiguity read word by word; here two continuous audiobooks are heard at once, one attended by a cue on each trial. hedtsk_mismatch_negativity is passive listening with no instruction and tones. Proposed new task: selective listening to one of two talkers (competing-speech or cocktail-party listening). Here the two talkers come to separate ears. Recoded 2026-12-18 from experience_passively with report_after comprehension_question to study_then_test (provisional).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break."<br>Provisional ruling of 2026-12-18: listening to material and then answering questions about its content is study_then_test when the participant knows the questions are coming. Questions follow every trial, the participant gets feedback on the answers, and every 12 trials sees the score on the comprehension questions, so the participant knows that questions come. Before this ruling the entry was coded experience_passively with report_after comprehension_question. The paper says the questions keep the participant engaged and are not analysed, so the result may look forced. The cue to attend to one of the two talkers is said only through study_instruction (nearest, see not_in_vocabulary). The design is that of the diotic experiment with one story in each ear and three questions instead of two. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | inferred | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>Each 64-s segment is played twice, once attended and once ignored, and tested after each play; it is studied as the attended story once, so the answer is one. The paper says that the repeat is for counterbalancing. |
| Rule: *Is a judgment about one's own memory added?* | <a href="../tasks/vocabulary.html#rule-study-then-test-inserted-judgment-none">none</a> (default) | inferred | No judgment about the participant's own memory is asked; the participant is told whether the answers were right. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>The questions follow the trial; the paper describes no other job between the two. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>The 64-s trial plays first and the questions follow it. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>Each trial lasts 64 seconds and the questions come at its end, so the material is held for seconds to a minute. The test is announced (see game_type). |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | inferred | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>What is taken in is a 64-s stretch of a continuous story, not single items; items is the nearest value. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) (nearest value) | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>The participant is told on each trial to attend to one of two stories heard at once, and not to the other. remember_all, told to remember everything presented, is the nearest value: it does not say that only one source is to be taken in. This is the one place where the rule answers say the instruction. See not_in_vocabulary. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>The participant only listens to the cued story; no judgment is made while it plays. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a> (nearest value) | inferred | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>Multiple-choice questions about the story follow each trial. forced_choice is the nearest value: the alternatives are answers about the story, not studied items. See not_in_vocabulary. The paper does not give the form of the three questions of this experiment; it says the design was the same as Experiment 1. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | The design is the same as Experiment 1: nothing is won or lost, the feedback on the questions is feedback, and the hourly payment is for taking part. |
| Phases | none | inferred | One kind of trial throughout; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 2, Stimuli: "Here, the original (nonpeaky) audio was used, and sounds were presented dichotically."<br>The stories are heard; the cue is shown on the screen as in Experiment 1. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | stated | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial."<br>README.md, Experiment 2 - dichotic stimuli: "with cues given before they started the trial and through a fixation dot with an arrow which remained for the duration of the trial." (source: dataset readme)<br>The material is two spoken stories (text). The cue names the story, the narrator's sex and the side; the dataset README says it was shown as a fixation dot with an arrow (shapes and symbols). The arrow is stated only by the dataset README. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 2, Stimuli: "stimuli were resampled to 24,414 Hz to match the native rate of the real-time processor used to present the stimuli (RP2.1, Tucker Davis Technologies, Alachua, FL, USA)."<br>The paper names the real-time processor that played the sounds but not the transducers; separate sounds in each ear need headphones, and the rest of the design is said to be that of Experiment 1 (insert earphones, a screen for the cue, a key to start each trial). |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "specific audiobook on each trial, now with an added directional cue. The same trial order was used so that subjects could follow the stories."<br>The design and trial order are those of Experiment 1: the participant starts each trial, and the attended story changes between trials within the run. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>, <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>The design is said to be the same as Experiment 1, which gave feedback on the questions after each trial and a score every 12 trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Experiment 2, Subjects: "Data was recorded from 24 subjects (7 male, 17 female) with a mean age and standard deviation of 28 ± 6.9 years (range 19–45)."<br>Ages 19 to 45, mean 28. |

### Settings and material

**Material:** The same two audiobooks as Experiment 1, unprocessed (the female voice at its natural pitch), high-pass filtered gently at 1 kHz, cut into 64-s segments, one story to each ear.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 60 (one subject 44) | trials | stated | Methods, Experiment 2, Stimuli: "Sixty trials of stimuli were presented, resulting in a total of 64 min of stimuli presented to each subject. One subject completed only 44 trials, a total 48 min of stimuli." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 64 min of stimuli (one subject 48) | min | stated | Methods, Experiment 2, Stimuli: "Sixty trials of stimuli were presented, resulting in a total of 64 min of stimuli presented to each subject. One subject completed only 44 trials, a total 48 min of stimuli." |
| <a href="../tasks/vocabulary.html#setting-spatial-separation">spatial separation</a> | one story in each ear (dichotic) | - | stated | Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "Thus, we performed another experiment in which the audiobooks were presented separately to each ear."<br>Methods, Experiment 2, Stimuli: "Here, the original (nonpeaky) audio was used, and sounds were presented dichotically." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 65 | dB SPL | stated | README.md, Experiment 2 - dichotic stimuli: "Stimuli were set to 65 dB SPL and presented diotically." (source: dataset readme)<br>The paper gives no level for this experiment; the value is from the dataset README, which in the same sentence calls the presentation diotic. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 12 | trials between longer breaks | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break."<br>Carried over from Experiment 1, whose design this experiment is said to share. |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 2 (each story segment once attended, once ignored) | presentations | inferred | Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "The same trial order was used so that subjects could follow the stories."<br>Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>The trial order of Experiment 1 (Table 1) plays every segment twice, once attended and once ignored; the same order was used here. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before each trial the participant is told which story to attend: its name, the narrator's sex and the side it will come from. | stated | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial." |
| 2 | The participant starts the trial with a key press, as in Experiment 1. | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>The design is said to be the same as Experiment 1. |
| 3 | For 64 s one story plays in each ear; the participant follows the cued one. The stories continue from trial to trial in the order of Experiment 1. | stated | Methods, Experiment 2, Stimuli: "Here, the original (nonpeaky) audio was used, and sounds were presented dichotically."<br>Methods, Experiment 2, Stimuli: "The stimuli were again split into 64 s epochs with 1 s cosine fade-in and fade-out, and the last 4 s of each trial was repeated as the first 4 s of the next trial and presented ordered so subjects could more easily follow along."<br>Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "specific audiobook on each trial, now with an added directional cue. The same trial order was used so that subjects could follow the stories." |
| 4 | After the trial the participant answers three questions about the story. | stated | Methods, Experiment 2, Experimental design: "Subjects also responded to three questions instead of two." |
| 5 | After the questions the participant is told whether the answers were right. | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 1, Experimental design: "At the end of each trial, the subject was asked two multiple-choice comprehension questions, and the subject was given feedback whether their answers were correct."<br>The design is said to be the same as Experiment 1, which gave right-or-wrong feedback after the questions. |
| 6 | Every 12 trials the participant sees their progress and score and takes a longer break. | inferred | Methods, Experiment 2, Experimental design: "The experimental design for this experiment was the same as the diotic experiment except different sounds were presented to each ear."<br>Methods, Experiment 1, Experimental design: "Every 12 trials, subjects were given an update on their progress and overall score on the comprehension questions and instructed to take a longer break."<br>The design is said to be the same as Experiment 1, which gave a progress update and a longer break every 12 trials. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Attended story: male narrator, female narrator (cued on each trial, with its side) | stated | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial."<br>Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "specific audiobook on each trial, now with an added directional cue. The same trial order was used so that subjects could follow the stories." |
| Attention to a story: attended, ignored | stated | Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "Thus, we performed another experiment in which the audiobooks were presented separately to each ear." |

| Measurement | Basis | Evidence |
|---|---|---|
| Auditory brainstem response (wave V) to attended and ignored speech: peak size and latency | stated | Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "No eardrum electrode was used in this experiment, so we report only on the ABR." |
| Cortical responses to attended and ignored speech | stated | Results, Subcortical selective attention effects are still absent when stimuli are presented to separate ears: "As above, selective attention showed clear effects in the later cortical responses (S3 Fig)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Title: "The auditory brainstem response to natural speech is not affected by selective attention"<br>The experiment tests selective attention to one of two talkers. |
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | authors | Title: "The auditory brainstem response to natural speech is not affected by selective attention"<br>The material and the responses studied are to natural speech. |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | coder | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial."<br>With one story per ear and a directional cue, attention can go to one side. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Encoding of sound along the auditory pathway is what is measured. |

### Participants and recording

**Participants:** n = 24. 24 subjects (7 male, 17 female), ages 19-45, mean 28; normal hearing; English as first language except two who had spoken it daily for over 20 years.

**Recorded:** EEG (passive FCz to left earlobe, ground Fpz, 10 kHz; cortical responses also reported, S3 Fig)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `continuous_episode` | One continuous story, talk or film is taken in as a whole, and the test asks about its content (what happened, what was said) and not whether a single item was seen before. items describes single words or pictures. | Results, Selective attention impacts cortical but not subcortical encoding of speech: "with each stimulus played twice (once attended, once ignored)"<br>Stretches of continuous audiobook speech are heard as a whole. |
| rule study_instruction | `attend_cued_source` | The player is cued on each trial to take in only one of several sources heard or shown at the same time (one talker of two, one story of two), and the later test is about that source only; study_instruction has no value for taking in one source out of several. | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>On each trial the participant is told which of two stories to follow. |
| rule test_form | `content_question` | The test is a question about the content of the material (what happened, who did what), with open, yes/no or multiple-choice answers, and not a choice of the studied item or a judgment of whether an item was studied. | Methods, Experiment 2, Experimental design: "Because of this, subjects were also given a directional cue (in addition to the speaker sex and story name) to instruct them which story should be attended on each trial. Subjects also responded to three questions instead of two."<br>Multiple-choice questions about the story that follows each trial. |

### Game model limits

Two stories play at once and the participant is cued to follow one; the rules say this only through study_instruction, with the nearest value remember_all and a proposed value. The paper does not say which story the questions are about, and says they only keep the participant engaged and are not analysed; the material is continuous speech and the test a question about content, said through the nearest values items and forced_choice. That the two stories come one to each ear is in the procedure, not in the rules.

### Notes

Not stated in the paper: the stimulus level (taken from the dataset README), the earphones, what the questions were about, and the form of the cue on the screen. That each segment is played twice, once attended and once ignored, is not said directly but is implied by "The same trial order was used" (the Table 1 order of Experiment 1 plays every segment twice). The feedback and the break every 12 trials are carried over from Experiment 1 by the statement that the design was the same. The paper's EEG section for this experiment names only the passive FCz channel and one preamplifier, yet cortical responses are reported (S3 Fig). Dataset differences: README.md:38 says 25 subjects, the paper 24 (participants.tsv lines 2-25 list 24, sub-dichotic02 to 25); README.md:41 says the stimuli were presented diotically, the paper dichotically; README.md:52-54 puts the inverting electrode on the earlobe with the side counterbalanced across subjects and ground on the forehead, the paper on the left earlobe with ground at Fpz; README.md:50 says a 32-channel active montage was recorded, the paper's EEG section mentions only the passive electrodes. participants.tsv gives age 0 and sex U for every dichotic subject (README.md:46-48 says the records no longer exist). Timing: stimulus duration 64 s (1 s fade in and out; the last 4 s repeated at the start of the next trial) per trial.

## Experiment 3: passive listening to the stimuli of Forte and colleagues

Two audiobooks, one by a man and one by a woman, play at once while the participant ignores them and watches silent captioned videos of their own choice or reads a book they brought. Nothing is asked about the stories.

**In the study:** Experiment 3 (passive listening), 14 subjects at the University of Rochester; dataset task exp3Passive.

**In the dataset:** [on006434](https://nemar.org/dataexplorer/detail?dataset_id=on006434) `exp3Passive`

### Relation to the catalog

**New task.** Nearest is hedtsk_mismatch_negativity, which has the same rule answers (instruction none, report_after none) and the same distraction by a silent video or a book, but its inclusion test needs a repeated standard sound occasionally replaced by a deviant; here two continuous stories are played and the response to their speech is measured. No catalog task is passive exposure to continuous speech.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Methods, Experiment 3, Experimental design: "No attentional cues were given, and subjects were instructed to ignore all auditory stimuli in this experiment."<br>Methods, Experiment 3, Experimental design: "To prevent subjects from becoming engaged by the stimuli, subjects were given access to a computer connected to the internet and allowed to distract themselves by watching silent, captioned videos of their choosing or by reading a book they brought with them."<br>Speech is delivered while the participant is told to ignore it, nothing is judged or reported, and the measure is the response to the speech. Stimulation delivered with no task is Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | stated | Methods, Experiment 3, Experimental design: "No attentional cues were given, and subjects were instructed to ignore all auditory stimuli in this experiment."<br>The participant is told to ignore all the sounds, which is the value none. |
| Rule: *Is anything asked afterwards?* | <a href="../tasks/vocabulary.html#rule-experience-passively-report-after-none">none</a> | inferred | Results, Explaining recent contradictory results: "We conducted a passive listening experiment to test this possibility using the same stimuli and analysis methods described in Forte and colleagues, but providing no task instructions, instead allowing subjects to watch captioned silent videos of their choice or read quietly."<br>Discussion, Addressing incongruity with recent studies also using natural speech: "Third, subjects were not given any information about what the stories would be, or even that there were two different stories from each narrator being presented."<br>No task instructions were given and nothing about the stories is said to have been asked. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Nothing is won or lost; the payment is for taking part. |
| Phases | none | inferred | One kind of trial throughout. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, Experiment 3, Experimental design: "On each trial, subjects were presented with two audiobooks simultaneously, one read by a male narrator and the other by a female narrator."<br>The stories are heard. The videos or book are the participant's own distraction, not material of the task. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Experiment 3, Experimental design: "On each trial, subjects were presented with two audiobooks simultaneously, one read by a male narrator and the other by a female narrator."<br>Two spoken stories (text, heard). The videos or the book are chosen by the participant and are not material of the task. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | Methods, Experiment 3, Stimuli: "We additionally added shielding to the earphone transducers and used shielded electrode cables to further reduce stimulus artifact."<br>The sounds came through earphones. The computer used for the videos is the participant's distraction, not a device of the task. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | inferred | Methods, Experiment 3, Stimuli: "Stimuli varied in length and were zero-padded for equal trial length, totaling just over 90 min of audio presented to subjects over 32 trials."<br>Methods, Experiment 3, Response calculation: "data from the first 10 s and after 130 s were discarded, leaving 64 min of data for analysis."<br>Trials were padded to equal length, so each runs for a set time; how a trial started is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Experiment 3, Subjects: "Fourteen subjects (3 male, 10 female, and 1 who did not wish to identify) participated in the passive experiment with a mean age and standard deviation of 23 ± 5.6 years (range 18–39)."<br>Ages 18 to 39, mean 23. |

### Settings and material

**Material:** Four audiobooks from Forte and colleagues in two pairings, each pair a male-narrated and a female-narrated story played at once into both ears, two of them the 'target' and two the 'distractor' stories of that study; segments in random order, each repeated four times.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 32 | trials | stated | Methods, Experiment 3, Stimuli: "Stimuli varied in length and were zero-padded for equal trial length, totaling just over 90 min of audio presented to subjects over 32 trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 4 in a row, polarity inverted on each | presentations of each segment | stated | Methods, Experiment 3, Stimuli: "Stimuli were repeated four times in a row, with the polarity inverted on each trial, to increase SNR and reduce stimulus artifact without affecting the response [7]." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 76 combined | dB SPL | stated | Methods, Experiment 3, Stimuli: "Subjects were presented with the same stimuli used in Forte and colleagues at the same intensity (76 dB SPL combined)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | just over 90 min of audio | min | stated | Methods, Experiment 3, Stimuli: "Stimuli varied in length and were zero-padded for equal trial length, totaling just over 90 min of audio presented to subjects over 32 trials." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to ignore all the sounds and is given no cue about them; they watch silent captioned videos of their choice on an internet-connected computer or read a book they brought. | stated | Methods, Experiment 3, Experimental design: "No attentional cues were given, and subjects were instructed to ignore all auditory stimuli in this experiment."<br>Methods, Experiment 3, Experimental design: "To prevent subjects from becoming engaged by the stimuli, subjects were given access to a computer connected to the internet and allowed to distract themselves by watching silent, captioned videos of their choosing or by reading a book they brought with them."<br>Discussion, Addressing incongruity with recent studies also using natural speech: "Finally, subjects brought in their own book to read or chose videos from the internet to watch" |
| 2 | On each trial two audiobooks play at once, one read by a man and one by a woman; each segment is played four times in a row, and the segments come in random order. | stated | Methods, Experiment 3, Experimental design: "On each trial, subjects were presented with two audiobooks simultaneously, one read by a male narrator and the other by a female narrator."<br>Methods, Experiment 3, Stimuli: "Stimuli were repeated four times in a row, with the polarity inverted on each trial, to increase SNR and reduce stimulus artifact without affecting the response [7]."<br>Methods, Experiment 3, Experimental design: "Additionally, trial order was randomized so subjects could not follow along with the stories." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Story role in Forte and colleagues: 'target' (attended there), 'distractor' (ignored there) | stated | Results, Explaining recent contradictory results: "Here, we term the stimuli used for the attended condition in the Forte and colleagues paper as"<br>Methods, Experiment 3, Response calculation: "The responses to male and female speech were then examined separately by comparing the response size for the" |
| Narrator: male, female | stated | Methods, Experiment 3, Experimental design: "On each trial, subjects were presented with two audiobooks simultaneously, one read by a male narrator and the other by a female narrator."<br>Methods, Experiment 3, Response calculation: "The responses to male and female speech were then examined separately by comparing the response size for the" |

| Measurement | Basis | Evidence |
|---|---|---|
| Peak amplitude of the envelope of the complex cross-correlation between the speech fundamental waveform and the EEG, 0-20 ms, for 'target' and 'distractor' stories | stated | Methods, Experiment 3, Response calculation: "The maximal amplitude of the envelope of these complex crosscorrelation waveforms in the time window 0–20 ms was then taken for comparison across conditions." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | coder | Methods, Experiment 3, Experimental design: "On each trial, subjects were presented with two audiobooks simultaneously, one read by a male narrator and the other by a female narrator."<br>The responses studied are to natural speech heard without attention. |
| [Acoustic processing](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-acoustic-processing) | authors | Results, Explaining recent contradictory results: "Acoustic differences between stimuli explain the reported effect."<br>The authors attribute the response differences to the acoustics of the stories. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | Subcortical encoding of the sound is what is measured. |

### Participants and recording

**Participants:** n = 14. 14 subjects (3 male, 10 female, 1 who did not wish to identify), ages 18-39, mean 23; the same criteria as Experiment 1.

**Recorded:** EEG (passive FCz-to-earlobe bipolar channel, from the dataset README; the paper gives no recording section for this experiment)

### Game model limits

The videos or book the participant chooses to keep from listening are not coded as a second game, as in the catalog's Mismatch Negativity Task; they are said only in the procedure. The contrast the study measures, the 'target' against the 'distractor' stories of an earlier study, is a property of the material that no rule of the game type records.

### Notes

Not stated in the paper directly: the length of each trial (about 170 s can be computed from just over 90 min over 32 equal trials, and the analysis keeps 10-130 s of each), whether trials were self-started, the earphone model, whether the two stories were presented to both ears (the material says so from README.md:64-65, "summed together to be presented diotically"; the paper gives only the combined level), and the EEG recording (no section for this experiment; the README describes a passive FCz-to-earlobe channel). The paper does not say whether any subjects also took part in Experiment 1. Dataset differences: README.md:57-58 gives 32 trials of about 117 s, about 62 min in all, where the paper says just over 90 min of audio over 32 trials and analyses the EEG from 10 s to 130 s of each trial (64 min). participants.tsv (lines 54-67) agrees with the paper: 14 subjects, 3 male, 10 female, 1 U, ages 18-39. Timing: stimulus duration about 170 s (90 min over 32 equal trials; 10-130 s analysed) per trial.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Experiment 1: attend one of two audiobooks mixed in both ears (diotic): 3 answers use the nearest value
- Experiment 2: attend one of two audiobooks, one in each ear (dichotic): 3 answers use the nearest value
