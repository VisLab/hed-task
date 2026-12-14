# Chenot et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Chenot, Q., Hamery, C., Truninger, M., Langer, N., De boissezon, X., &amp; Scannella, S. (2024). Investigating the relationship between resting-state EEG microstates and executive functions: A null finding. Cortex, 178, 1-17.

**Paper:** DOI [10.1016/j.cortex.2024.05.019](https://doi.org/10.1016/j.cortex.2024.05.019); [full text read](https://doi.org/10.1016/j.cortex.2024.05.019)

**Datasets:** NEMAR [on005305](https://nemar.org/dataexplorer/detail?dataset_id=on005305); OpenNeuro [ds005305](https://openneuro.org/datasets/ds005305)

**Model file:** `data/paper_models/chenot_2024_investigating_relationship_resting.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published Registered Report (Stage 2); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary material, not available here; the paper refers to it for excluded trials, score and EEG-length distributions, correlations and the nested-factor model.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset on005305 (OpenNeuro ds005305): overview, subjects, material, sessions and the session dates of each participant.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset on005305: 165 rows with gender, age, native language, education, handedness, inclusion and a comment.
- **dataset sidecar** (dataset file; full text, 2026-12-09): task-restingstate_events.json of NEMAR dataset on005305: generic column descriptions only, no levels and no HED.

## Session structure

**session 1 (EEG).** About 1 h 30 in a windowless laboratory room: EEG preparation with a demographic questionnaire, a 5-min rest recording, 30 minutes of the video game Space Fortress, and a second 5-min rest recording.

**Order of the parts:** fixed. 2.2.1 Overview: "The experimental protocol included two laboratory sessions." 2.2.2 First laboratory session: "During the preparation of the EEG acquisition, participants answered a demographic questionnaire" 2.2.2 First laboratory session: "which included a 5-min RS (see below for a more detailed description), thirty minutes of video game playing, and a second 5-min RS." The paper lists the parts of session 1 in this order and gives no variation.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic questionnaire, answered while the EEG is prepared | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Age, gender, education, handedness, native language. |
| 2 | first rest recording, eyes open and closed alternating, EEG | modeled below: **Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate)** | 5 min; the recording analyzed in the paper. |
| 3 | video game Space Fortress, 30 min | not modeled here | Part of the larger study; not described in the paper, not in this dataset, not modeled. |
| 4 | second rest recording, same procedure, EEG | modeled below: **Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate)** | 5 min; not analyzed in the paper; whether the dataset holds it is not stated. |

**session 2 (behavioral).** About 1 h 30 within the week after session 1, in the same room: nine executive function tasks from the Inquisit library in three runs of three tasks, with a 5-min break after the first and second runs.

**Order of the parts:** fixed. 2.2.3 Second laboratory session: "The participants came back to the laboratory (same experimental room) for a second session in the week following the" 2.2.3 Second laboratory session: "During this second session, participants performed the cognitive tasks, which consisted of approximately three 30-min runs made of three cognitive tasks each." 2.2.3 Second laboratory session: "ﬁxed as follow: antisaccade, letter-memory, coloreshape, 5-min break, numbereletter, Stroop, keep track, 5-min break, dual 2-back, category switch, stop-signal." README.md line 39, Material: "session 2: behavioral measures, with the nine cognitive tasks in the following order" (source: dataset readme) The paper gives a fixed task order following Friedman et al. (2008); stimuli within tasks were randomized. Whether EEG was recorded is not stated; the README calls the session behavioral measures.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | antisaccade (respond to the direction of an arrow on the side opposite a flash) | not modeled here; catalog task [Anti-Saccade Task](../tasks/hedtsk_anti_saccade.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. Eye movements were not measured; keyboard response. |
| 2 | letter memory (recall the last four letters of a series) | not modeled here | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 3 | color-shape switching | not modeled here; catalog task [Task Switching Task](../tasks/hedtsk_task_switching.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 4 | 5-min break | not modeled here | - |
| 5 | number-letter switching | not modeled here; catalog task [Task Switching Task](../tasks/hedtsk_task_switching.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 6 | Stroop with keyboard responses | not modeled here; catalog task [Stroop Task](../tasks/hedtsk_stroop.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 7 | keep track (update the last word of each of several categories) | not modeled here | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 8 | 5-min break | not modeled here | - |
| 9 | dual 2-back (square positions and spoken letters) | not modeled here; catalog task [N-Back Task](../tasks/hedtsk_n_back.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 10 | category switch (living or size judgment by cue) | not modeled here; catalog task [Task Switching Task](../tasks/hedtsk_task_switching.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |
| 11 | stop signal (arrow keys, auditory stop signal) | not modeled here; catalog task [Stop-Signal Task](../tasks/hedtsk_stop_signal.md) | Not modeled. The dataset README (line 17) lists it as an available task, but the dataset's metadata holds no task label for it. |

## Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate)

The participant sits facing the screen, relaxed and still, and lets the mind wander while staying awake for 5 minutes, opening and closing the eyes every 30 seconds when a sound signals the switch.

**In the study:** First laboratory session: a 5-min rest recording before 30 minutes of video game playing (Space Fortress) and a second 5-min rest recording; the executive function battery followed in a second session within a week.

**In the dataset:** [on005305](https://nemar.org/dataexplorer/detail?dataset_id=on005305) `restingstate`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest with eye state alternated on an auditory cue in short 30-s blocks (five eyes open, five eyes closed, 5 min in all) instead of one block of minutes; the same design as the rest recording of Langer et al. that the authors cite, modeled in langer_2017_hbn_eeg as a new variant of the Rest task.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | 2.3.1 Resting-state: "relax, refrain from moving, and let your mind wander while staying awake"<br>2.3.1 Resting-state: "Spontaneous brain activity was recorded during a RS."<br>2.3.1 Resting-state: "An auditory cue was used to announce the switching between eyes open and eyes closed."<br>The participant is told to relax, keep still and stay awake while spontaneous activity is recorded; nothing is presented to be judged and no response is scored. Keeping that state is the whole job, which is Hold a state. The sound that announces each switch of eye state tells the participant what state to hold next, not something to answer. No fixation mark is mentioned, so it is not Fixate. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.2.1 Overview: "Participants received a ﬁnancial compensation of 30 euros once they completed both sessions."<br>Nothing is won or lost during rest; the 30-euro compensation is payment for taking part, not a motivator, and the paper names no other reward. |
| Phases | none | none | inferred | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed, ﬁve times each."<br>The recording is one run of alternating eye-state blocks with nothing else inside it; the eye-state blocks are a manipulation, not phases of a trial. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | 2.3.1 Resting-state: "An auditory cue was used to announce the switching between eyes open and eyes closed."<br>The only thing presented is the auditory cue that announces each switch between eyes open and eyes closed. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | open (not compared) | assumed | 2.3.1 Resting-state: "An auditory cue was used to announce the switching between eyes open and eyes closed."<br>The cue says when to switch eye state, so it is listed. The paper calls it only an auditory cue; whether it was a tone or a spoken word is not said. A tone is assumed; if it was a recorded voice the value would be words. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | continuous recording (differs) | stated | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed, ﬁve times each."<br>2.4 Neurophysiological measures: "The sampling rate was 512 Hz and the total duration of the RS acquisition lasted 5 min."<br>One continuous 5-min recording made of alternating 30-s blocks of eyes open and eyes closed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | young adults (not compared) | stated | 2.1.2 Inclusion criteria and exclusion criteria: "Inclusion criteria were: age (18e35 years)"<br>2.1.4 Final sample: "Therefore, the ﬁnal sample is constituted of 140 participants (66 women), including"<br>2.1.2 Inclusion criteria and exclusion criteria: "Exclusion criteria were: addiction (alcohol, drugs); major hearing loss; major visual deﬁcit; including hemianopsia and color blindness; neurological or psychiatric pathology"<br>Healthy adults aged 18 to 35 (mean 24.72); neurological or psychiatric pathology was an exclusion criterion, so no group is defined by a diagnosis. |

### Settings and material

**Material:** None to process: an auditory cue announces each switch between eyes open and eyes closed.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 30 per eye-state block | s | stated | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 (whole recording) | min | stated | 2.4 Neurophysiological measures: "The sampling rate was 512 Hz and the total duration of the RS acquisition lasted 5 min."<br>2.2.2 First laboratory session: "which included a 5-min RS (see below for a more detailed description), thirty minutes of video game playing, and a second 5-min RS." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 5 per eye state | blocks | stated | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed, ﬁve times each." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the EEG cap is fitted (during which a demographic questionnaire is answered), the participant sits facing the screen and is told to relax, refrain from moving and let the mind wander while staying awake. | stated | 2.2.2 First laboratory session: "During the preparation of the EEG acquisition, participants answered a demographic questionnaire"<br>2.3.1 Resting-state: "relax, refrain from moving, and let your mind wander while staying awake"<br>README.md line 37, Material: "Participants performed the experiment in a windowless room at a stable temperature, seated and facing a 24' inches screen." (source: dataset readme) |
| 2 | For 5 minutes the participant alternates 30 s with eyes open and 30 s with eyes closed, five blocks of each, switching each time an auditory cue sounds. | stated | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed, ﬁve times each."<br>2.3.1 Resting-state: "An auditory cue was used to announce the switching between eyes open and eyes closed."<br>2.4 Neurophysiological measures: "The sampling rate was 512 Hz and the total duration of the RS acquisition lasted 5 min." |
| 3 | In the same session the participant then plays a video game (Space Fortress) for 30 minutes and does a second 5-min rest recording in the same way. | stated | 2.2.2 First laboratory session: "which included a 5-min RS (see below for a more detailed description), thirty minutes of video game playing, and a second 5-min RS."<br>2.2.2 First laboratory session: "Note that this Registered Report is a part of a larger study, which will investigate the links between executive functions, a video game (Space Fortress, Mane &amp; Donchin, 1989) and microstates."<br>Only the first rest recording is analyzed in the paper; the second is part of the larger study. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, closed (30-s blocks alternating, five of each) | stated | 2.3.1 Resting-state: "The task alternated between 30 sec of eyes open and 30 sec of eyes closed, ﬁve times each."<br>2.3.1 Resting-state: "The alternating order of eyes closed and eyes open blocks is intended to avoid fatigue and maintain vigilance (Langer et al., 2012)." |
| Position relative to the video game: before (analyzed), after (second recording, not analyzed here) | stated | 2.2.2 First laboratory session: "which included a 5-min RS (see below for a more detailed description), thirty minutes of video game playing, and a second 5-min RS."<br>2.5.2 EEG data pre-processing: "EEG Data from the entire ﬁrst RS was selected and pre-processed with the Automagic toolbox" |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 64 channels, Biosemi Active-two, 512 Hz | stated | 2.4 Neurophysiological measures: "EEG raw data were recorded during the laboratory session with a Biosemi Active-two"<br>2.4 Neurophysiological measures: "The sampling rate was 512 Hz and the total duration of the RS acquisition lasted 5 min." |
| Microstate metrics (mean duration, occurrence, coverage, global explained variance of four microstate classes) from the concatenated eyes-closed blocks of the first rest recording, correlated with a composite score of nine executive function tasks done in a second session | stated | 2.5.2 EEG data pre-processing: "EEG Data from the entire ﬁrst RS was selected and pre-processed with the Automagic toolbox"<br>2.5.3 EEG microstates data analysis: "microstate analyses (Fig. 1) was performed on the preprocessed eyes closed RS data that was concatenated"<br>2.5.3.6 Microstate metrics: "four metrics were computed (for details, see Poulsen et al., 2018): microstate mean duration, microstate occurrence, microstate coverage, global explained variance (GEV)."<br>4.1 Summary of findings: "measured prior to the tasks" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | catalog |  |

### Participants and recording

**Participants:** n = 140. 140 healthy native French speakers aged 18-35 (66 women, 13 left-handed; mean age 24.72, SD 4.37; mean education 15.9 years), of 165 recruited at the Toulouse University campus between February 2022 and October 2023.

**Recorded:** EEG (64 gel electrodes, 10-20 system, Biosemi Active-two, 512 Hz, recorded with lab streaming layer)

### Game model limits

The game type Hold a state has no rule answers, so the model does not say that eyes open and eyes closed alternate every 30 s on an auditory cue, five times each; that is only in the procedure and the settings.

### Notes

Only the rest recording has a task label in the dataset and is modeled. The dataset README (line 17) lists the nine session-2 tasks as available tasks: they are in the dataset as behavioural data only, in .iqdat files, with no EEG and no task label (the NEMAR copy of on005305, seen 2026-12-10), so the dataset is recorded as resting state. The nine executive function tasks of session 2 (antisaccade, stop signal, Stroop, keep track, letter memory, dual 2-back, number-letter, color-shape, category switch) are listed as session parts and not modeled. The Space Fortress video game and the second rest recording of session 1 are part of a larger study and are not described here. Not stated in the paper: whether the recording began with eyes open or eyes closed (the paper lists open first, the README closed first, neither says which came first), what the auditory cue was (tone or voice) and how it was played, whether anything was on the screen during eyes-open blocks, and whether the participant was seated (the README says seated). Dataset files compared with the paper: (1) README.md line 38 describes session 1 as only a 5-min rest recording; the paper (2.2.2) says session 1 held a 5-min rest, 30 minutes of video game playing and a second 5-min rest. (2) README.md line 42 gives the acquisition period as February 2022 to July 2023 (the last session-1 date in README.md line 236 is 17/07/2023); the paper (2.1.4) says participants were recruited between February 2022 and October 2023. (3) participants.tsv has 165 rows with 141 marked Inclusion 1 (66 women, 75 men, 13 left-handed); the paper's final sample is 140 (66 women, 13 left-handed). participants.tsv line 164 (sub-163) is marked Inclusion 1 although README.md line 234 says sub-163 had no session 2. (4) README.md lines 177 and 234 list two participants with no session 2 (sub-106, sub-163); the paper (2.1.4) says one participant was not included for not being able to attend the second session. (5) participants.tsv line 162 (sub-161) is excluded with the comment Panic attack during rest, a reason the paper does not list. (6) README.md line 38 lists the eye states as eyes closed and eyes open, the paper (2.3.1) as eyes open and eyes closed; neither says which came first. README.md line 34 adds refusal to sign the consent form to the exclusion criteria; this does not contradict the paper. The entry rests on the paper for every answer; the dataset README is cited only for the seated position.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate): 2 answers are still `assumed`
- Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate): 1 differences from the base form of hedtsk_rest
- Resting-state EEG alternating eyes open and eyes closed (dataset label restingstate):   facet trial_structure: ['blocked_trials', 'continuous_recording'], catalog ['continuous_recording']
