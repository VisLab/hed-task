# Brandmeyer and Delorme (2020)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Brandmeyer, T., &amp; Delorme, A. (2020). Closed-Loop Frontal Midlineθ Neurofeedback: A Novel Approach for Training Focused-Attention Meditation. Frontiers in Human Neuroscience, 14, 246.

**Paper:** DOI [10.3389/fnhum.2020.00246](https://doi.org/10.3389/fnhum.2020.00246); [full text read](https://www.frontiersin.org/articles/10.3389/fnhum.2020.00246/full)

**Datasets:** NEMAR [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350); OpenNeuro [ds004350](https://openneuro.org/datasets/ds004350)

**Model file:** `data/paper_models/brandmeyer_2020_closed_loop_frontal.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Material of the paper, which the paper cites for a video of a feedback block (Supplementary Video 1). Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on004350 (OpenNeuro ds004350): the three executive tasks, the design and the exclusion note.

**Tasks modeled:** Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback), N-back task, 1- to 3-back (dataset label NB), Sustained Attention to Response Task, SART (dataset label SART), Local-global task (dataset label LG)

## Session structure

**Day 1: pre-training battery and first training session.** 64-channel EEG. The executive functioning battery (N-back, SART, local-global; about 40 min) and the first neurofeedback session (1-min start baseline, six 5-min feedback blocks, end baseline), then the strategy question.

**Order of the parts:** not stated. Materials and Methods, Experimental Protocol: "On the first and last days of neurofeedback training participants completed the Executive Functioning Battery" Materials and Methods, Experimental Protocol: "The EF battery was collected pre-neurofeedback on the first session and post-neurofeedback on the last session." Figure 1 caption: "The battery of tasks measuring executive functions were collected pre-neurofeedback on the first session and post-neurofeedback on the last session." Materials and Methods, EEG Recordings: "Days 1 and 8 included the pre and post executive functioning assessments in addition to the first and last session of Neurofeedback." Materials and Methods, Executive Functioning Tasks: "One the first and last day, participants performed and executive functioning battery consisting of a n-back task, SART, and a Local Global task." README.md, Experiment Design: "Two sessions of each task were conducted on the first and last day of the neurofeedback experiment with 24 participants" (source: dataset readme) The paper states, in the Experimental Protocol and in the Figure 1 caption, that the battery was collected before the neurofeedback on the first day, so the battery comes before the first training session. Only the order of the three tasks within the battery is not stated, which is what not_stated refers to.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | N-back task | modeled below: **N-back task, 1- to 3-back (dataset label NB)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. 280 letters at each of three loads. |
| 2 | SART | modeled below: **Sustained Attention to Response Task, SART (dataset label SART)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. 250 digits, about 10 min. |
| 3 | Local-global task | modeled below: **Local-global task (dataset label LG)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. 200 trials in 4 blocks. |
| 4 | Neurofeedback training session 1 | modeled below: **Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback)** | 1-min start baseline with the display off (calibration), then six 5-min feedback blocks with 2-3 min breaks. |
| 5 | End baseline (resting EEG) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Duration not stated. |
| 6 | Question on whether a strategy could be used | not modeled here | Asked after the daily training; its form is not described. |

**Days 2-7: training sessions.** 8-channel EEG. One neurofeedback session a day at the same time of day, Wednesday to Friday of week 1 and Monday to Wednesday of week 2.

**Order of the parts:** fixed. Materials and Methods, Experimental Protocol: "Neurofeedback training sessions were conducted from Tuesday to Friday in the first week, and from Monday to Thursday in the second week (Figure 1)." Materials and Methods, Experimental Protocol: "Each subject came into the lab for the Neurofeedback sessions at the same time of day as their initial recording throughout the experiment." Materials and Methods, EEG Recordings: "For the remaining Neurofeedback sessions (Days 2–7) EEG activity were recorded from 8 electrodes locations Fpz, FZ, F7, F8, Cz, P7, P8, Oz" Materials and Methods, Real-Time Data Processing of Neurofeedback: "For artifact rejection, each day an initial EEG baseline was measured for 1 min (start baseline), followed by six training blocks of 5 min each (block 1–6)." Materials and Methods, Real-Time Data Processing of Neurofeedback: "At the end of the training session a second EEG baseline was measured (end baseline)." Each training session follows the same order: start baseline, six feedback blocks, end baseline.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Neurofeedback training session | modeled below: **Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback)** | 1-min start baseline with the display off (calibration), then six 5-min feedback blocks with 2-3 min breaks; repeated on six days. |
| 2 | End baseline (resting EEG) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Duration not stated. |
| 3 | Question on whether a strategy could be used | not modeled here | Asked after the daily training. |

**Day 8: last training session and post-training battery.** 64-channel EEG. The eighth neurofeedback session and the executive functioning battery again.

**Order of the parts:** not stated. Materials and Methods, Experimental Protocol: "The EF battery was collected pre-neurofeedback on the first session and post-neurofeedback on the last session." Figure 1 caption: "The battery of tasks measuring executive functions were collected pre-neurofeedback on the first session and post-neurofeedback on the last session." Materials and Methods, EEG Recordings: "Days 1 and 8 included the pre and post executive functioning assessments in addition to the first and last session of Neurofeedback." The paper states, in the Experimental Protocol and in the Figure 1 caption, that the battery was collected after the neurofeedback on the last day, so the battery follows the last training session. Only the order of the three tasks within the battery is not stated, which is what not_stated refers to.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Neurofeedback training session 8 | modeled below: **Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback)** | As on the other days. |
| 2 | End baseline (resting EEG) | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Duration not stated. |
| 3 | N-back task | modeled below: **N-back task, 1- to 3-back (dataset label NB)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. |
| 4 | SART | modeled below: **Sustained Attention to Response Task, SART (dataset label SART)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. |
| 5 | Local-global task | modeled below: **Local-global task (dataset label LG)** | Part of the executive functioning battery (about 40 min in all); the order of the three tasks is not stated. |

**MRI before and after the protocol.** Anatomical and functional MRI before and after the neurofeedback protocol, reported elsewhere.

**Order of the parts:** not stated. Materials and Methods, Executive Functioning Tasks: "We additionally collected participants’ anatomical and functional MRI before and after the neurofeedback protocol, however the results will be reported separately." The paper does not say when the scans were made or what was done during the functional scans.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Anatomical and functional MRI | not modeled here | Before and after the protocol; content not described. |

## Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback)

The participant sits in front of a screen showing a square and keeps attention on the breath, using one of three taught strategies (sensations at the nostrils, the rise and fall of the abdomen, or silent counting of breaths to 10), and brings attention back to the breath when the mind wanders. The square turns a deeper blue as frontal theta at Fz rises and darker toward black as it falls; the participant tries to keep it saturated blue for as long as possible.

**In the study:** The training of the study: eight daily sessions over two weeks, each a 1-min start baseline, six 5-min feedback blocks and an end baseline. Half the participants saw feedback of their own frontal theta; the other half saw a replay of their matched partner's feedback (sham).

### Relation to the catalog

**New variant of [Meditation Task](../tasks/hedtsk_meditation.md).** Focused-attention meditation on the breath, the base form of the Meditation Task, done in 5-min blocks in front of a screen that shows frontal theta as the color of a square, by novices, with a sham-feedback group. The catalog has no neurofeedback task and no meditation variant with feedback. The eyes are presumably open, since the participant watches the square; the catalog form usually has them closed.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-monitor-self">Monitor yourself</a> | Monitor yourself | inferred | Materials and Methods, Neurofeedback Training and Its Implementation: "Prior to the initial neurofeedback session, all participants reviewed a set of instructions which included specific strategies for how to engage with and modulate the neurofeedback with the central strategic element centering on breath focus."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "Subjects were also instructed to bring their attention back to their breath (implementing their preferred strategy) in a non-judgmental manner if and when they noticed their mind-wandering, and to use whichever strategy felt most effective in the moment."<br>The participant is told to keep attention on the breath for each 5-minute block and to bring attention back whenever the mind wanders. Attention kept on a signal of the participant's own body, with no answer asked, is Monitor yourself (provisional ruling of 2026-12-17); hold_state with a directed attention instruction is being removed. The square that shows the theta feedback is not a second job: it calls for no discrete response and stays coded under the feedback facet, the closed_loop_use phase and the brain_computer_interface device, as before. If the feedback were coded as a combined game, the entry would have a second game; that is not done here (reported in the recoding note). |
| Rule: *What is the player told to keep attention on?* | <a href="../tasks/vocabulary.html#rule-monitor-self-attention-on-bodily-signal">bodily signal</a> (default) | bodily signal | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "Prior to the initial neurofeedback session, all participants reviewed a set of instructions which included specific strategies for how to engage with and modulate the neurofeedback with the central strategic element centering on breath focus."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "attention on the physical sensations that occur with inhalation and exhalation of air moving in the nostrils, (2) focus their attention on the physical sensations associated with of the rising (inhalation) and falling (exhalation) movement of the abdomen, or (3) they could silently count each breath cycle (inhalation + exhalation = 1) up to 10 and repeat."<br>The central strategy is focus on the breath: the air at the nostrils, the rise and fall of the abdomen, or silent counting of breaths. All three are attention on a signal of the participant's own body. |
| Rule: *What answer about the signal is the player asked for?* | <a href="../tasks/vocabulary.html#rule-monitor-self-answer-asked-none">none</a> (default) | none | inferred | Materials and Methods, Neurofeedback Training and Its Implementation: "Subjects were also instructed to bring their attention back to their breath (implementing their preferred strategy) in a non-judgmental manner if and when they noticed their mind-wandering, and to use whichever strategy felt most effective in the moment."<br>No answer about the breath is asked during or after a block; the silent counting of breaths is one of the strategies for keeping attention and is not reported. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and Methods, Neurofeedback Training and Its Implementation: "further informed to use whichever strategy would favor a highly saturated and prolonged blue-coloration of the square (reflecting an increase of FMθ from baseline)."<br>Materials and Methods, Participants: "Participants received 10 euros per hour"<br>Nothing is won or lost: payment is per hour of taking part, which is not a motivator. The participant is asked to work toward a visible outcome, a saturated and lasting blue square, but nothing is won or lost by it. |
| Phases | **<a href="../tasks/vocabulary.html#phase-calibration">calibration</a>, <a href="../tasks/vocabulary.html#phase-closed-loop-use">closed loop use</a>** | none (differs) | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback: "For artifact rejection, each day an initial EEG baseline was measured for 1 min (start baseline), followed by six training blocks of 5 min each (block 1–6)."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "This initial baseline was used by the ASR artifact rejection algorithm in order to optimize the filtering all feedback sessions for the day using the asr_calibrate function"<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "procedure was also run – although the display was disabled – during the 1 min preparatory baseline period which preceded the first feedback session which allowed the program to calculate an acceptable theta dynamic range for the onset of the first neurofeedback block."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "Analysis windows of 1 s duration with a 75% overlap were considered so the neurofeedback display would be updated 4 times per second."<br>Each day the 1-min start baseline is recorded with the display disabled, and the recording sets up the ASR artifact filter and the starting dynamic range of the feedback for the blocks that follow: calibration. The paper treats this minute as resting EEG, so the participant's job in it is rest rather than the feedback meditation; the calibration definition does not require the same job. The six feedback blocks are closed_loop_use for the real-feedback group. For the sham group the display replays a partner's recording and does not act on their own signals, so for them the blocks are not closed loop; this is the group manipulation. The end baseline is not a phase of this game; it is listed under sessions as rest. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "Visual feedback of their ongoing EEG FMθ activity was given by means of a colored square (Figure 2)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | open (not compared) | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback (display): "The feedback value from 0 to 1 controlled the color of a blue square 400 × 400 centered on a screen."<br>A single square whose color carries the feedback. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a> | open (not compared) | inferred | Materials and Methods, Participants: "Participants assigned to the sham feedback group viewed a replay of the feedback previously recorded from the matched neurofeedback participant who received real feedback."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "8 of the 12 NFB-Sham participants reported a lack of coherence with their perceived successful implementation of the strategies and the feedback of the visual stimulus"<br>The sham half of the participants did the same training while the square replayed a matched partner's feedback. The paper does not give what the sham group was told; that they took the square for their own signal is inferred from the group being an active sham control and from their reports that the feedback did not agree with what they were doing. The value holds for the sham group only. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-brain-computer-interface">brain computer interface</a> | open (not compared) | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback (display): "Neurofeedback stimuli were presented on a 17” DELL M781 mm CRT computer screen set to 75 Hz with a resolution of 800 × 600."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback (display): "The feedback value from 0 to 1 controlled the color of a blue square 400 × 400 centered on a screen."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "Participants assigned to the neurofeedback group received real-time feedback of their own brain activity, while the sham-neurofeedback group received a playback of the feedback of the matched neurofeedback group participant"<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "spectral power over a sliding 1 se window was calculated using the Fast Fourier-transform (FFT; after using a hamming tapering window) on channel Fz."<br>The square is shown on a CRT screen. The recorded EEG at Fz is the only input: it is turned in real time into the color of the square, a display the participant tries to change, which brain_computer_interface covers. It applies to the real-feedback group only: for the sham group the display replays a partner's feedback, and their own recorded signal is the input to nothing. No key or button is used. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a> (nearest value)** | continuous recording (differs) | stated | Materials and Methods, Experimental Protocol: "Each Neurofeedback training session consisted of six 5-min training blocks, separated by short 2–3 min breaks."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "This procedure ensured that the dynamic range for the feedback value would adjust to participants’ theta changes over time."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "Dynamic range at the end of each of the 5 min block, was used as a starting point for the following 5 min blocks."<br>Each block is 5 min with no trials, so continuous_recording is exact. The mapping from theta power to color is rescaled all the time: when the feedback reaches its top the upper edge of the range is raised, so a participant who does better needs more theta for the same blue, and the range carries over from block to block. That is difficulty following performance, which adaptive_trials names, but without trials and without a staircase on a stimulus; adaptive_trials is the nearest value. See not_in_vocabulary. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | open (not compared) | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "Visual feedback of their ongoing EEG FMθ activity was given by means of a colored square (Figure 2)."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "The color of the square was updated 4 times per second" |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Materials and Methods, Participants: "Twenty four right-handed healthy participants (12 women; mean age: 25; SD: 3) participated in the study."<br>The paper gives a mean age of 25 with a standard deviation of 3, which places nearly all participants in the young-adult range; no range is given, so a participant just over 30 cannot be ruled out. Who was tested is under participants; no version adapted for a clinical group is described. |

### Settings and material

**Material:** A 400 x 400 pixel square at the center of an 800 x 600 CRT screen, whose color runs from black (low frontal theta) to saturated blue (high frontal theta), updated four times a second.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 (feedback blocks); 1 (start baseline) | min | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback: "For artifact rejection, each day an initial EEG baseline was measured for 1 min (start baseline), followed by six training blocks of 5 min each (block 1–6)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 8 daily sessions over two weeks, about 30 min of training each | sessions | stated | Materials and Methods, Experimental Protocol: "Participants received either the neurofeedback or shamneurofeedback training over the course of eight training sessions within two consecutive weeks."<br>Introduction: "demonstrate an enhanced capacity for modulating FMθ after only eight 30-min neurofeedback sessions." |
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 250 (4 updates per second) | ms | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback: "Analysis windows of 1 s duration with a 75% overlap were considered so the neurofeedback display would be updated 4 times per second."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "The color of the square was updated 4 times per second" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the first session the participant reads instructions with three breath-focus strategies: attend to the air at the nostrils, attend to the rise and fall of the abdomen, or silently count breaths up to 10 and start again; and, on noticing that the mind has wandered, bring attention back to the breath without judging, using whichever strategy works best at the moment. | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "Prior to the initial neurofeedback session, all participants reviewed a set of instructions which included specific strategies for how to engage with and modulate the neurofeedback with the central strategic element centering on breath focus."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "attention on the physical sensations that occur with inhalation and exhalation of air moving in the nostrils, (2) focus their attention on the physical sensations associated with of the rising (inhalation) and falling (exhalation) movement of the abdomen, or (3) they could silently count each breath cycle (inhalation + exhalation = 1) up to 10 and repeat."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "Subjects were also instructed to bring their attention back to their breath (implementing their preferred strategy) in a non-judgmental manner if and when they noticed their mind-wandering, and to use whichever strategy felt most effective in the moment." |
| 2 | The participant is told to use whichever strategy keeps the square a saturated blue for as long as possible. | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "further informed to use whichever strategy would favor a highly saturated and prolonged blue-coloration of the square (reflecting an increase of FMθ from baseline)." |
| 3 | Each session starts with a 1-min baseline recording with the display off; it sets up the artifact filter and the starting range of the feedback. | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback: "For artifact rejection, each day an initial EEG baseline was measured for 1 min (start baseline), followed by six training blocks of 5 min each (block 1–6)."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "procedure was also run – although the display was disabled – during the 1 min preparatory baseline period which preceded the first feedback session which allowed the program to calculate an acceptable theta dynamic range for the onset of the first neurofeedback block." |
| 4 | Six 5-min feedback blocks follow, with breaks of 2-3 min between them. Throughout each block the square is shown and its color is updated four times a second from theta power (4-6 Hz) at Fz: deeper blue for more theta, darker for less. | stated | Materials and Methods, Experimental Protocol: "Each Neurofeedback training session consisted of six 5-min training blocks, separated by short 2–3 min breaks."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "spectral power over a sliding 1 se window was calculated using the Fast Fourier-transform (FFT; after using a hamming tapering window) on channel Fz."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "Spectral power p was calculated at 4, 5, and 6 Hz by taking the square amplitude of the FFT at these frequencies"<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "The color of the square was updated 4 times per second"<br>Figure 1 gives the breaks as 2-6 min; see notes. |
| 5 | The range that maps theta to color widens or narrows to follow the participant's theta, and the color may change by no more than 5% per update, so the display changes smoothly. | stated | Materials and Methods, Real-Time Data Processing of Neurofeedback: "This procedure ensured that the dynamic range for the feedback value would adjust to participants’ theta changes over time."<br>Materials and Methods, Real-Time Data Processing of Neurofeedback: "In addition any change to the feedback value larger than 5% compared to the previous value was capped at 5% in the direction of the change." |
| 6 | In the sham group the square instead replays the feedback recorded from the matched participant of the real group. | stated | Materials and Methods, Participants: "Participants assigned to the sham feedback group viewed a replay of the feedback previously recorded from the matched neurofeedback participant who received real feedback." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Feedback group (between participants): real feedback of own frontal theta, sham replay of a matched partner's feedback | stated | Materials and Methods, Participants: "Participants were assigned to the experimental neurofeedback group (NF; n = 12, 6 women; mean age 25; SD: 3) or the active sham control group (Sham NF; n = 12, 6 women, mean age 25, SD: 3)."<br>Materials and Methods, Participants: "One participant from each pair was then randomly assigned to either the feedback or sham group."<br>Materials and Methods, Participants: "Participants assigned to the sham feedback group viewed a replay of the feedback previously recorded from the matched neurofeedback participant who received real feedback." |
| Training session: days 1 to 8 | stated | Materials and Methods, Statistical Analyses: Training Effects on Frequency Amplitudes: "the relative change in FMθ amplitude across all six neurofeedback blocks for each of the eight sessions was quantified as change in microvolts and percent relative to the corresponding values of the first training session/day." |
| Block within the session: start baseline, feedback blocks 1 to 6, end baseline | stated | Materials and Methods, Statistical Analyses: Dynamical Changes Within Neurofeedback Sessions: "training amplitude for each experimental block was extracted and averaged across all sessions (start baseline, blocks 1 through 6, end baseline) for FMθ, alpha, and beta frequencies" |

| Measurement | Basis | Evidence |
|---|---|---|
| Frontal midline theta amplitude at Fz in the feedback blocks, as change from the first session | stated | Materials and Methods, Statistical Analyses: Training Effects on Frequency Amplitudes: "the relative change in FMθ amplitude across all six neurofeedback blocks for each of the eight sessions was quantified as change in microvolts and percent relative to the corresponding values of the first training session/day." |
| Alpha and beta amplitude, computed the same way, for the specificity of training | stated | Materials and Methods, Statistical Analyses: Training Effects on Frequency Amplitudes: "to investigate the specificity of training success this calculation was also performed for alpha and beta activity." |
| Resting theta amplitude, the mean of the start and end baselines of each day | stated | Materials and Methods, Statistical Analyses: Training Effects on Frequency Amplitudes: "Resting EEG for each session/day (1–8) was calculated as the mean of the start and end baseline measurements" |
| EEG spectral power at Fz, first against last session | stated | Results, Statistical Results: Neurofeedback Effects on Amplitudes: "Permutation statistics conducted on the EEG spectral power at Fz revealed significant differences for FMθ (3.5–6.5 Hz, p &lt; 0.05), low alpha (9–10 Hz, p &lt; 0.05) and beta frequencies (12–18 Hz, p &lt; 0.05, Figure 6)." |
| Self-report after each session of whether a strategy could be used | stated | Materials and Methods, Neurofeedback Training and Its Implementation: "participants were asked whether they were able to successfully implement one of the specified strategies after completing their daily NFB." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Introduction: "(1) sustained attention (most often focus is on the breath) during focused-attention meditation, (2) the need to detect when the mind has wandered, and (3) the need to redirect attention back to the object of focus."<br>The authors name sustained attention on the breath as the first of the three demands of the practice. |
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | authors | Introduction: "(1) sustained attention (most often focus is on the breath) during focused-attention meditation, (2) the need to detect when the mind has wandered, and (3) the need to redirect attention back to the object of focus."<br>Materials and Methods, Neurofeedback Training and Its Implementation: "Subjects were also instructed to bring their attention back to their breath (implementing their preferred strategy) in a non-judgmental manner if and when they noticed their mind-wandering, and to use whichever strategy felt most effective in the moment."<br>Noticing that the mind has wandered is the second demand the authors name, and the instructions say what to do when it happens. |
| [Attention shifting](../processes/selective_and_sustained_attention.md#hed-attention-shifting) | coder | Introduction: "(1) sustained attention (most often focus is on the breath) during focused-attention meditation, (2) the need to detect when the mind has wandered, and (3) the need to redirect attention back to the object of focus."<br>The third demand the authors name, bringing attention back to the object of focus, is taken as attention shifting. |
| [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring) | authors | Introduction: "strengthens the top-down processes involved not only in the focusing of attention, but in the active monitoring of mental sates"<br>The authors say the cycle trains the active monitoring of mental states. |
| [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness) | catalog | Attention is on the sensations of breathing. |
| [Metacognitive control](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-control) | catalog |  |

### Participants and recording

**Participants:** n = 24. Twenty-four right-handed healthy volunteers (12 women), mean age 25 (SD 3), with no previous meditation practice, recruited through a university email list and paid 10 euros per hour. Age- and gender-matched pairs; one of each pair was assigned at random to real neurofeedback (n = 12) and the other to sham feedback (n = 12).

**Recorded:** EEG, 8 channels (Fpz, Fz, F7, F8, Cz, P7, P8, Oz) on days 2-7 and 64 channels on days 1 and 8, Biosemi, 2048 Hz; feedback computed from Fz

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet trial_structure | `adaptive_feedback_range` | The mapping from the recorded signal to the feedback display is rescaled continually to the participant's recent range, so doing better makes full feedback harder to reach. adaptive_trials says difficulty follows performance but speaks of trials and staircases. | Materials and Methods, Real-Time Data Processing of Neurofeedback: "This procedure ensured that the dynamic range for the feedback value would adjust to participants’ theta changes over time." |

### Game model limits

The square's color follows the participant's own theta, and the range that maps theta to color is rescaled all the time, so doing better makes full blue harder to reach, and the range carries over from block to block. The model gives only the nearest value, adaptive trials, which speaks of trials and staircases and not of a continuous recording (a proposed trial structure value, adaptive_feedback_range). Hold a state has no rule answers, so the three breath strategies are only in the procedure.

### Notes

Not stated: whether the eyes were open (inferred, since the square is watched); what the participant was told to do during the start and end baselines (the paper calls them resting EEG) and how long the end baseline lasted; whether the sham group was told anything different. The paper is inconsistent on three points: the breaks between blocks are 2-3 min in the Methods and the Discussion but 2-6 min in the Figure 1 caption; the Methods give three breath strategies, while the Discussion adds a relaxed visual focus of attention on the square; and the Methods text says the square ran from light blue to black while the display paragraph gives black to saturated blue (RGB #0000FF). The feedback band is also given two ways: the Methods compute theta power at 4, 5 and 6 Hz, while the Discussion says the feedback was based on a 4-7 Hz average; the procedure keeps the Methods value. The Experimental Protocol says the breaks between blocks were there to assess the comparability of the groups in motivation, commitment and perceived training difficulty, but no such assessment is described, and the Discussion says motivation was not evaluated quantitatively; no session part is added for it. The paper reports a bug that broke the continuity of the ASR filter between data chunks during real-time feedback. A supplementary video of a feedback block exists and was not seen. The dataset (on004350) holds only the executive tasks, not the training sessions. No dataset file contradicts the paper on this task.

## N-back task, 1- to 3-back (dataset label NB)

Letters (A, B, C or D) appear one at a time in the middle of the screen. The participant presses the space bar whenever the letter is the same as the one 1, 2 or 3 letters back, depending on the condition, and otherwise does nothing.

**In the study:** Executive functioning battery, run on day 1 before training and on day 8 after it.

**In the dataset:** [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350) `NB1`, [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350) `NB2`, [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350) `NB3`

### Relation to the catalog

**Base form of [N-Back Task](../tasks/hedtsk_n_back.md).** A letter n-back with loads 1 to 3, a press on targets only, and a pool of four letters. The only computed difference is blocked_trials, which the catalog record does not list although running each load as its own block is the usual form; it is not treated as a new variant.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back."<br>Each letter is judged under the instructed n-back rule as it appears; the judgment uses earlier letters held in mind, which respond_to_rule codes with reference held_in_mind, as in the catalog N-Back Task. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | assumed | The paper does not mention lures (letters that match at n-1 or n+1). With only four letters, such matches must often occur by chance, but they are not described as a design feature. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Stimuli were presented on the screen for a duration of 1 s, after which a fixation cross was presented for 500 ms."<br>Each letter follows a fixation cross; no cue is described. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a> | held in mind | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "In the 2-back condition, the target was any letter that had been presented two trials back, and in the 3-back condition, the target was any letter presented three trials back." |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a> | withhold on some | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants responded to each stimulus by pressing the spacebar with their right hand upon target presentation."<br>Figure 4A caption: "The red arrow indicates when the subject has been instructed to press the space key."<br>Results, Behavioral Results on Executive Functioning Tasks: "Condition by response is significant indicating an effect of the condition (1, 2, or 3 back) on the number of hit and true negative."<br>The participant presses on targets only; the Results count true negatives (no press on a non-target) as correct responses, so on non-target letters the response is withheld. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a> | compare | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "In the 1-back condition, the target was any letter identical to the trial immediately preceding one (i.e., one- back)." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "In the 2-back condition, the target was any letter that had been presented two trials back, and in the 3-back condition, the target was any letter presented three trials back."<br>The target rule of each condition is defined for the participant. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool (Figure 4A)."<br>Each n-back condition is a run of 280 letters under one rule. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Stimuli were presented on the screen for a duration of 1 s, after which a fixation cross was presented for 500 ms."<br>One letter per trial, each followed by a fixation cross. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool (Figure 4A)."<br>The proportion of targets is not stated, but letters are drawn at random from four, so about one letter in four matches the letter n back: a minority of trials. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward depends on performance; payment is per hour of taking part. |
| Phases | none | none | inferred | One run per condition; nothing is learned and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | letters | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "The visual stimuli consisted of a sequence of 4 letters (A, B, C, D) presented black on a gray background." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "The participants observed stimuli on a visual display and responded using the spacebar on a keyboard."<br>Materials and Methods, Executive Functioning Tasks: "For all stimulus presentations, we used a desktop computer running the Matlab Psychophysics toolbox (v3.0.8) under Windows 7 operating systems." |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Materials and Methods, Executive Functioning Tasks, N-back Task: "Stimuli were presented on the screen for a duration of 1 s, after which a fixation cross was presented for 500 ms."<br>Materials and Methods, Executive Functioning Tasks, N-back Task: "If no spacebar was pressed within 1500 ms of the stimulus presentation, a new stimulus was presented."<br>Materials and Methods, Executive Functioning Tasks, N-back Task: "Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool (Figure 4A)."<br>Each letter is shown for 1 s and followed by 500 ms of fixation, and a new letter comes after 1500 ms if no key is pressed; whether a press brings the next letter sooner is not said, so a fixed pace is inferred. Each load level is a run of its own of 280 letters, which is blocked_trials. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Materials and Methods, Participants: "Twenty four right-handed healthy participants (12 women; mean age: 25; SD: 3) participated in the study."<br>The paper gives a mean age of 25 with a standard deviation of 3, which places nearly all participants in the young-adult range; no range is given, so a participant just over 30 cannot be ruled out. Who was tested is under participants; no version adapted for a clinical group is described. |

### Settings and material

**Material:** The letters A, B, C and D, black on a gray background, drawn at random one at a time.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-lag">lag</a> | 1, 2, 3 | items back | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 4 (A, B, C, D) | letters | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "The visual stimuli consisted of a sequence of 4 letters (A, B, C, D) presented black on a gray background." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 280 per load level | letters | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool (Figure 4A)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A letter appears for 1 s, then a fixation cross for 500 ms. | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Stimuli were presented on the screen for a duration of 1 s, after which a fixation cross was presented for 500 ms." |
| 2 | If the letter is the same as the one n letters back (n = 1, 2 or 3 for the run), the participant presses the space bar with the right hand; otherwise no key is pressed. | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "In the 2-back condition, the target was any letter that had been presented two trials back, and in the 3-back condition, the target was any letter presented three trials back."<br>Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants responded to each stimulus by pressing the spacebar with their right hand upon target presentation." |
| 3 | After 1500 ms without a press the next letter appears. | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "If no spacebar was pressed within 1500 ms of the stimulus presentation, a new stimulus was presented." |
| 4 | Each load level is a run of 280 letters. | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Each n-back condition (1, 2, and 3-back) consisted of the presentation of 280 stimuli selected randomly in the 4-letter pool (Figure 4A)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Load: 1-back, 2-back, 3-back | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back." |
| Letter: target (matches n back), non-target | inferred | Results, Behavioral Results on Executive Functioning Tasks: "Condition by response is significant indicating an effect of the condition (1, 2, or 3 back) on the number of hit and true negative."<br>The Results analyse hits and true negatives; the target rate is not given. |
| Time: before training (day 1), after training (day 8) | stated | Materials and Methods, Executive Functioning Tasks: "One the first and last day, participants performed and executive functioning battery consisting of a n-back task, SART, and a Local Global task." |
| Feedback group of the training: real, sham | stated | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses on the n-back task reaction times revealed a significant interaction effect for the session (pre vs. post), showing faster reaction times for correct n-back trials in the neurofeedback group as compared to the sham feedback group after neurofeedback training (Figure 7)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Reaction time on correct target trials | stated | Materials and Methods, Executive Functioning Tasks, N-back Task: "Reaction times to each response were recorded."<br>Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses on the n-back task reaction times revealed a significant interaction effect for the session (pre vs. post), showing faster reaction times for correct n-back trials in the neurofeedback group as compared to the sham feedback group after neurofeedback training (Figure 7)." |
| Number of correct responses: hits and true negatives | stated | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses were performed on the number of correct responses and reaction times."<br>Results, Behavioral Results on Executive Functioning Tasks: "Condition by response is significant indicating an effect of the condition (1, 2, or 3 back) on the number of hit and true negative." |
| EEG gamma power during the 2-back condition, before against after training | stated | Results, EEG Activity for the Executive Functioning Tasks: "A significant increase in gamma power in the frontal midline as well as areas spanning the left temporal parietal areas were observed during the N-2 back task for the participants who received NFB" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Materials and Methods, Executive Functioning Tasks, N-back Task: "Participants performed a visual sequential letter n-back working memory task, with memory load ranging from 1-back to 3-back."<br>The authors call it a working memory task. |
| [Goal maintenance](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-goal-maintenance) | authors | Discussion: "the meditation-FMθ combined feedback protocol targeted and reinforced neural mechanisms specific to the n-back task such as goal directed behavioral and working memory"<br>Discussion: "as they both require the active maintenance of the goal state"<br>The authors attribute the training effect on the n-back to goal-directed behavior and the active maintenance of the goal state. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |

### Participants and recording

**Participants:** n = 24. Twenty-four right-handed healthy volunteers (12 women), mean age 25 (SD 3), with no previous meditation practice, recruited through a university email list and paid 10 euros per hour. Age- and gender-matched pairs; one of each pair was assigned at random to real neurofeedback (n = 12) and the other to sham feedback (n = 12).

**Recorded:** EEG (64 channels, Biosemi, 2048 Hz)

### Notes

Not stated: the proportion of targets, whether lures were controlled, the order of the three load levels, practice, instructions on speed or accuracy, and whether a key press shortened the trial. The Results speak of faster reaction times on correct n-back trials, while the Discussion speaks of correct 2-back trials. The dataset README (line 27) says the second run of NB in session 1 of sub-11 was excluded, so each session held more than one NB run; the paper does not say how the 840 letters were divided into runs. This is extra information, not a contradiction. The README text of the task (line 17) otherwise repeats the paper. Timing: stimulus duration 1 s; between trials 500 ms (fixation cross); response deadline 1500 ms from letter onset.

## Sustained Attention to Response Task, SART (dataset label SART)

Digits from 0 to 9 appear one at a time, every 2 s. The participant presses the space bar for every digit except 3, for which no key is pressed.

**In the study:** Executive functioning battery, run on day 1 before training and on day 8 after it.

**In the dataset:** [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350) `SART`

### Relation to the catalog

**Variant "Digit SART" of [Go/No-Go Task](../tasks/hedtsk_go_no_go.md).** The Digit SART form of the Go/No-Go Task (the standard SART with 3 as the no-go digit. Digits run from 0 to 9 rather than 1 to 9, and the pace is slower (2 s between digits) than the usual 1150 ms; both are settings, not a different form).

The model does not differ from that variant on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Each digit calls for a press or a withheld press under an instructed rule that depends only on the digit shown. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>One digit is shown at a time; nothing else competes with the response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "The inter-stimulus interval was 2 s irrespective of the button press and a fixation cross was present at all times except when the digits were presented."<br>Only a fixation cross comes between digits. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>The response depends on the present digit alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3." |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Each digit is classed as 3 or not 3. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>One rule for the whole run. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "The inter-stimulus interval was 2 s irrespective of the button press and a fixation cross was present at all times except when the digits were presented." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Materials and Methods, Executive Functioning Tasks, SART Task: "The Sustained Attention to response task (SART) is designed to measure a person’s ability to withhold responses to infrequent and unpredictable stimuli during a period of rapid and rhythmic responding to frequent stimuli."<br>The main response is the press, and it is called for on every digit but 3, that is on about nine digits in ten; a withheld press is not a response. The vocabulary note on target_stimulus_rate codes Go/No-Go as frequent with response_demand withhold_on_some, which is this design. The rareness of the no-go digit is recorded under the setting target_probability. The catalog record of the SART has rare. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward depends on performance; payment is per hour of taking part. |
| Phases | none | none | inferred | A single run. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Each number was presented for 400 ms in white on a gray background and took about 1/5 of the screen height." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a> | numbers | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Materials and Methods, Executive Functioning Tasks: "For all stimulus presentations, we used a desktop computer running the Matlab Psychophysics toolbox (v3.0.8) under Windows 7 operating systems."<br>The space bar is pressed; the digits take about a fifth of the screen height. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "The inter-stimulus interval was 2 s irrespective of the button press and a fixation cross was present at all times except when the digits were presented." |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Materials and Methods, Participants: "Twenty four right-handed healthy participants (12 women; mean age: 25; SD: 3) participated in the study."<br>The paper gives a mean age of 25 with a standard deviation of 3, which places nearly all participants in the young-adult range; no range is given, so a participant just over 30 cannot be ruled out. Who was tested is under participants; no version adapted for a clinical group is described. |

### Settings and material

**Material:** White digits 0 to 9 on a gray background, about a fifth of the screen high, in random order with no digit twice in a row.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | not stated (about 1 in 10 if the digits are uniform; the digit 3 is the only no-go digit) | no-go digits per digit | inferred | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Materials and Methods, Executive Functioning Tasks, SART Task: "The Sustained Attention to response task (SART) is designed to measure a person’s ability to withhold responses to infrequent and unpredictable stimuli during a period of rapid and rhythmic responding to frequent stimuli."<br>The paper gives no count of 3s in the 250 digits. Digits are drawn at random from ten, so if each digit is equally likely the no-go digit is about one in ten, which the paper's word infrequent agrees with. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 250 | digits | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "10 min corresponding to 250 digit presentations (Figure 4B)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 10 | min | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants performed the SART for"<br>Materials and Methods, Executive Functioning Tasks, SART Task: "10 min corresponding to 250 digit presentations (Figure 4B)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation cross is on the screen between digits. | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "The inter-stimulus interval was 2 s irrespective of the button press and a fixation cross was present at all times except when the digits were presented." |
| 2 | A digit from 0 to 9 appears for 400 ms; the same digit never comes twice in a row. | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3."<br>Materials and Methods, Executive Functioning Tasks, SART Task: "Each number was presented for 400 ms in white on a gray background and took about 1/5 of the screen height." |
| 3 | The participant presses the space bar for every digit except 3, for which no key is pressed. | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3." |
| 4 | The next digit comes after 2 s whatever the participant did; 250 digits in about 10 min. | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "The inter-stimulus interval was 2 s irrespective of the button press and a fixation cross was present at all times except when the digits were presented."<br>Materials and Methods, Executive Functioning Tasks, SART Task: "10 min corresponding to 250 digit presentations (Figure 4B)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Digit: go (any digit but 3), no-go (3) | stated | Materials and Methods, Executive Functioning Tasks, SART Task: "Participants were presented with a series of single numerical digits (randomly selected from 0 to 9 – the same digit could not be presented twice in a row), and instructed to press the spacebar for each digit, except for when presented with the digit 3." |
| Time: before training (day 1), after training (day 8) | stated | Materials and Methods, Executive Functioning Tasks: "One the first and last day, participants performed and executive functioning battery consisting of a n-back task, SART, and a Local Global task." |
| Feedback group of the training: real, sham | inferred | Results, Behavioral Results on Executive Functioning Tasks: "Analysis of the SART and the local-global tasks pre and post neurofeedback yielded no statistically significant results."<br>The SART was analysed before and after training for both groups. |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of correct responses | inferred | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses were performed on the number of correct responses and reaction times."<br>The paper names the measures of the GLM analyses generally and reports no SART result; the measures for the SART are taken to be the same. |
| Reaction time | inferred | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses were performed on the number of correct responses and reaction times."<br>As above. |
| EEG during the task, before against after training | stated | Results, EEG Activity for the Executive Functioning Tasks: "Differences in EEG activity and behavioral measures for the SART and local-global tasks were absent." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Materials and Methods, Executive Functioning Tasks, SART Task: "Performance on the task is measured in participants’ ability to self-sustain mindful and conscious processing of stimuli whose repetitive, non-arousing qualities would otherwise lead to habituation and distraction to other stimuli, and is proved to be a sensitive measure of vigilance."<br>The authors call it a measure of vigilance and of self-sustained processing of stimuli. |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Materials and Methods, Executive Functioning Tasks, SART Task: "The Sustained Attention to response task (SART) is designed to measure a person’s ability to withhold responses to infrequent and unpredictable stimuli during a period of rapid and rhythmic responding to frequent stimuli."<br>The authors say it measures the ability to withhold responses. |
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring) | catalog |  |
| [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring) | catalog |  |

### Participants and recording

**Participants:** n = 24. Twenty-four right-handed healthy volunteers (12 women), mean age 25 (SD 3), with no previous meditation practice, recruited through a university email list and paid 10 euros per hour. Age- and gender-matched pairs; one of each pair was assigned at random to real neurofeedback (n = 12) and the other to sham feedback (n = 12).

**Recorded:** EEG (64 channels, Biosemi, 2048 Hz)

### Notes

Not stated: the proportion of 3s, practice, instructions on speed or accuracy, the measures used (only the general GLM measures, number correct and reaction time), and the place of the SART in the battery. The paper reports no significant SART effect. The dataset README (line 27) says the SART run in session 1 of sub-18 was excluded; its description of the task (line 19) repeats the paper. Timing: stimulus duration 400 ms; between trials 2 s.

## Local-global task (dataset label LG)

A large H or T made of small Hs or Ts appears on the screen. In some blocks the participant presses the H or T key for the large letter, in others for the small letters; the figure stays until the key is pressed.

**In the study:** Executive functioning battery, run on day 1 before training and on day 8 after it.

**In the dataset:** [on004350](https://nemar.org/dataexplorer/detail?dataset_id=on004350) `LG`

### Relation to the catalog

**Base form of [Navon Task](../tasks/hedtsk_navon.md).** The Navon Task with H and T at two levels and the level fixed per block. It differs from the base form in pacing: each figure stays until the response (no exposure limit) and the next follows 1 s after it, where the catalog form has fixed-time trials with a set exposure duration. No catalog variant is about response-terminated display.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice."<br>Each figure is classified under the instructed rule for the block, from the figure in front of the participant alone. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "The large letters were made up of an aggregate of small letters that could be congruent (large H made of small Hs or large T made of small Ts) or incongruent (large H made of small T’s or large T made of small Hs) with respect to the large letter."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "The local-global task measures the ability to focus attention on a specific feature of a stimulus, either global or local, while resisting distraction from other features and is thought to be a relatively broad measure of conflict detection."<br>On incongruent figures the letter at the level to be ignored calls for the other key. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Before each sequence of letters, instructions were shown on a computer screen indicating to participants whether they should respond to the presence of small (local condition) or large (global condition) letters."<br>The level to report is given by instructions before each block of 50, not by a cue before each figure. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice."<br>The answer depends on the present figure alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Letters were shown on the computer screen until the subject responded."<br>Every figure stays until a key is pressed. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | classify | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Before each sequence of letters, instructions were shown on a computer screen indicating to participants whether they should respond to the presence of small (local condition) or large (global condition) letters." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-changes-by-block">changes by block</a> | changes by block | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "In sessions 1 and 3, participants were instructed to focus on large letters and in sessions 2 and 4 they were instructed to focus on small letters (Figure 4C)."<br>The rule is the same within each block of 50 trials and changes between blocks (large letters in blocks 1 and 3, small letters in blocks 2 and 4), announced by instructions at the start of each block. Which level is judged is a change of the rule, not of the target. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "After each subject’s response, there was a delay of 1 s before the next stimulus was presented." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice."<br>Every figure calls for a classification. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward depends on performance; payment is per hour of taking part. |
| Phases | none | none | inferred | Four blocks of the same game; nothing is learned and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "In the local-global task, participants were shown large letters (H and T) on a computer screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-letters">letters</a> | letters | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "In the local-global task, participants were shown large letters (H and T) on a computer screen."<br>Compound letters: a large H or T made of small Hs or Ts. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "In the local-global task, participants were shown large letters (H and T) on a computer screen." |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials, blocked trials (differs) | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Letters were shown on the computer screen until the subject responded."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "After each subject’s response, there was a delay of 1 s before the next stimulus was presented."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "In sessions 1 and 3, participants were instructed to focus on large letters and in sessions 2 and 4 they were instructed to focus on small letters (Figure 4C)."<br>Each level is run in its own blocks (blocked_trials). Each figure stays until the participant responds, with no time limit, and the next follows 1 s later, so the run waits for the participant (self_paced_trials). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Materials and Methods, Participants: "Twenty four right-handed healthy participants (12 women; mean age: 25; SD: 3) participated in the study."<br>The paper gives a mean age of 25 with a standard deviation of 3, which places nearly all participants in the young-adult range; no range is given, so a participant just over 30 cannot be ruled out. Who was tested is under participants; no version adapted for a clinical group is described. |

### Settings and material

**Material:** Compound letters on a computer screen: a large H or T, 8 cm high, made of small Hs or Ts, 0.8 cm high; congruent (same letter at both levels) or incongruent.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200 in 4 blocks of 50 | trials | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Participants performed a total of 200 trials in 4 sessions of 50 trials each." |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 (H, T) | keys | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before each block of 50 figures, instructions say whether to report the large letter (global) or the small letters (local). | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Before each sequence of letters, instructions were shown on a computer screen indicating to participants whether they should respond to the presence of small (local condition) or large (global condition) letters."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "Participants performed a total of 200 trials in 4 sessions of 50 trials each." |
| 2 | A fixation cross is shown between figures. | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "A fixation cross was present at all times except when the stimulus letters were presented." |
| 3 | A large H or T made of small Hs or Ts appears and stays until the participant presses the H or T key for the letter at the instructed level. | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "In the local-global task, participants were shown large letters (H and T) on a computer screen."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "Letters were shown on the computer screen until the subject responded."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "We instructed participants to categorize specifically large letters or small letters and to press the letter H or T on the computer keyboard to indicate their choice." |
| 4 | The next figure comes 1 s after the response. | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "After each subject’s response, there was a delay of 1 s before the next stimulus was presented." |
| 5 | Blocks 1 and 3 ask for the large letter, blocks 2 and 4 for the small letters. | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "In sessions 1 and 3, participants were instructed to focus on large letters and in sessions 2 and 4 they were instructed to focus on small letters (Figure 4C)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Level to report: global (large letter), local (small letters), by block | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "Before each sequence of letters, instructions were shown on a computer screen indicating to participants whether they should respond to the presence of small (local condition) or large (global condition) letters."<br>Materials and Methods, Executive Functioning Tasks, Local Global Task: "In sessions 1 and 3, participants were instructed to focus on large letters and in sessions 2 and 4 they were instructed to focus on small letters (Figure 4C)." |
| Congruency: same letter at both levels, different letters | stated | Materials and Methods, Executive Functioning Tasks, Local Global Task: "The large letters were made up of an aggregate of small letters that could be congruent (large H made of small Hs or large T made of small Ts) or incongruent (large H made of small T’s or large T made of small Hs) with respect to the large letter." |
| Time: before training (day 1), after training (day 8) | stated | Materials and Methods, Executive Functioning Tasks: "One the first and last day, participants performed and executive functioning battery consisting of a n-back task, SART, and a Local Global task." |
| Feedback group of the training: real, sham | inferred | Results, Behavioral Results on Executive Functioning Tasks: "Analysis of the SART and the local-global tasks pre and post neurofeedback yielded no statistically significant results."<br>The task was analysed before and after training for both groups. |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of correct responses | inferred | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses were performed on the number of correct responses and reaction times."<br>The paper names the measures of the GLM analyses generally and reports no local-global result; the measures are taken to be the same. |
| Reaction time | inferred | Results, Behavioral Results on Executive Functioning Tasks: "GLM analyses were performed on the number of correct responses and reaction times."<br>As above. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Materials and Methods, Executive Functioning Tasks, Local Global Task: "The local-global task measures the ability to focus attention on a specific feature of a stimulus, either global or local, while resisting distraction from other features and is thought to be a relatively broad measure of conflict detection."<br>The authors say it measures focusing on one feature while resisting distraction from others. |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | authors | Materials and Methods, Executive Functioning Tasks, Local Global Task: "The local-global task measures the ability to focus attention on a specific feature of a stimulus, either global or local, while resisting distraction from other features and is thought to be a relatively broad measure of conflict detection."<br>The authors call it a broad measure of conflict detection. |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |

### Participants and recording

**Participants:** n = 24. Twenty-four right-handed healthy volunteers (12 women), mean age 25 (SD 3), with no previous meditation practice, recruited through a university email list and paid 10 euros per hour. Age- and gender-matched pairs; one of each pair was assigned at random to real neurofeedback (n = 12) and the other to sham feedback (n = 12).

**Recorded:** EEG (64 channels, Biosemi, 2048 Hz)

### Notes

Not stated: the proportion of congruent figures, the stimulus size in visual angle, practice, instructions on speed or accuracy, and the measures used beyond the general number correct and reaction time. The paper reports no significant local-global effect. The paper calls the four blocks 'sessions'. The dataset README (line 21) repeats the paper's description and does not give the number of trials; nothing contradicts the paper. Timing: stimulus duration until response; between trials 1 s (from the response to the next figure).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback): 1 answers use the nearest value
- Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback): 2 differences from the base form of hedtsk_meditation
- Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback):   phases: ['calibration', 'closed_loop_use'], catalog []
- Frontal midline theta neurofeedback with focused-attention meditation (real or sham feedback):   facet trial_structure: ['adaptive_trials', 'continuous_recording'], catalog ['continuous_recording']
- N-back task, 1- to 3-back (dataset label NB): 3 answers are still `assumed`
- N-back task, 1- to 3-back (dataset label NB): 1 differences from the base form of hedtsk_n_back
- N-back task, 1- to 3-back (dataset label NB):   facet trial_structure: ['blocked_trials', 'deadline_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Sustained Attention to Response Task, SART (dataset label SART): 2 answers are still `assumed`
- Sustained Attention to Response Task, SART (dataset label SART): 0 differences from hedvar_go_no_go__digit_sart
- Local-global task (dataset label LG): 2 answers are still `assumed`
- Local-global task (dataset label LG): 1 differences from the base form of hedtsk_navon
- Local-global task (dataset label LG):   facet trial_structure: ['blocked_trials', 'self_paced_trials'], catalog ['blocked_trials', 'fixed_time_trials']
