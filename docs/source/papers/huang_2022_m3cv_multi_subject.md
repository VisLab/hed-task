# Huang et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Huang, G., Hu, Z., Chen, W., Zhang, S., Liang, Z., Li, L., Zhang, L., &amp; Zhang, Z. (2022). M3CV: A multi-subject, multi-session, and multi-task database for EEG-based biometrics challenge. NeuroImage, 264, 119666.

**Paper:** DOI [10.1016/j.neuroimage.2022.119666](https://doi.org/10.1016/j.neuroimage.2022.119666); [full text read](https://doi.org/10.1016/j.neuroimage.2022.119666)

**Datasets:** NEMAR [nm000166](https://nemar.org/dataset/nm000166)

**Model file:** `data/paper_models/huang_2022_m3cv_multi_subject.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset nm000166: run list with task labels, motor execution details, notes on the distributed data.

**Tasks modeled:** Resting state, eyes closed (dataset label restEC), Resting state, eyes open (dataset label restEO), Transient-state sensory stimulation (dataset labels vep, aep, sep), Steady-state visual stimulation (dataset label ssvep), Steady-state auditory stimulation (dataset label ssaep), Steady-state somatosensory stimulation (dataset label sssep), Visual oddball, counting red squares (dataset label p300), Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand), SSVEP with selective attention (dataset label ssvepSA)

## Session structure

**recording session (two, on different days).** Each participant did the same battery in two sessions on different days (6 to 139 days apart, mean 20); 95 of 106 did both. A session has 15 runs, about 50 min of recording within 2 h, with rests between runs.

**Order of the parts:** fixed. 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." 2.1 Subjects: "the between-session time is in the range of 6 days to 139 days, with a mean of 20 days." Table 2 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min." 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively." 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen." 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording." 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." The paper assigns each paradigm to numbered runs (Table 2 and the methods) and does not say that the order varied between participants or sessions, so the run order is taken as fixed. The rests between runs are breaks, not recorded.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | run 01, resting state with eyes closed | modeled below: **Resting state, eyes closed (dataset label restEC)** | 1 min |
| 2 | run 02, resting state with eyes open | modeled below: **Resting state, eyes open (dataset label restEO)** | 1 min |
| 3 | run 03, motor execution | modeled below: **Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand)** | 20 trials of each movement |
| 4 | run 04, transient sensory stimulation | modeled below: **Transient-state sensory stimulation (dataset labels vep, aep, sep)** | 30 stimuli of each modality, about 4.5 min |
| 5 | run 05, steady-state visual stimulation | modeled below: **Steady-state visual stimulation (dataset label ssvep)** | 1 min |
| 6 | run 06, motor execution | modeled below: **Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand)** | 20 trials of each movement |
| 7 | run 07, visual oddball | modeled below: **Visual oddball, counting red squares (dataset label p300)** | 2 min |
| 8 | run 08, SSVEP with selective attention | modeled below: **SSVEP with selective attention (dataset label ssvepSA)** | 12 trials of 10 s |
| 9 | run 09, steady-state auditory stimulation | modeled below: **Steady-state auditory stimulation (dataset label ssaep)** | 2 min |
| 10 | run 10, motor execution | modeled below: **Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand)** | 20 trials of each movement |
| 11 | run 11, transient sensory stimulation | modeled below: **Transient-state sensory stimulation (dataset labels vep, aep, sep)** | 30 stimuli of each modality, about 4.5 min |
| 12 | run 12, steady-state somatosensory stimulation | modeled below: **Steady-state somatosensory stimulation (dataset label sssep)** | 2 min |
| 13 | run 13, motor execution | modeled below: **Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand)** | 20 trials of each movement |
| 14 | run 14, resting state with eyes closed | modeled below: **Resting state, eyes closed (dataset label restEC)** | 1 min |
| 15 | run 15, resting state with eyes open | modeled below: **Resting state, eyes open (dataset label restEO)** | 1 min |

## Resting state, eyes closed (dataset label restEC)

The participant sits with the eyes closed for one minute while EEG is recorded; nothing is presented and nothing is asked.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Runs 01 and 14 of each session, one minute each.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `restEC`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-closed rest, the standard eye-state condition of the Rest Task, in two one-minute runs, shorter than the usual three to ten minutes.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | inferred | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>1. Introduction, list of paradigms: "Paradigm 1: Resting-state with eye closed and eye open (EC and EO, each lasting for 2 min)."<br>The participant keeps an instructed state, eyes closed, with nothing presented and nothing to report, which is Hold state. The paper names the run but does not quote the instruction; recording with the eyes closed in a resting-state run implies an instruction to close them. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | none | inferred | The run is one block with no phases. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** None: nothing is presented.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 (2 in all, runs 01 and 14) | min | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>1. Introduction, list of paradigms: "Paradigm 1: Resting-state with eye closed and eye open (EC and EO, each lasting for 2 min)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about one meter from the screen with the eyes closed and rests for one minute while EEG is recorded. | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>2.1 Subjects: "During the experiment, the subjects were seated in comfortable chairs and kept about one meter from the screen." |
| 2 | The run is done at the start (run 01) and at the end (run 14) of each session. | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: closed (this run), open (the eyes-open runs) | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG power spectrum (Welch's method), compared between eyes closed and eyes open | stated | 2.5.2 Frequency domain analysis: "For frequency domain analysis of the resting-state EEG with EC and EO (Fig. 3A), the difference was concentrated on the occipital area." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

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

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

The paper does not quote the instruction for this run beyond eyes closed, and says nothing about relaxing, staying awake or keeping still. The introduction gives 2 min for each rest condition and the methods 1 min per run; the two agree if the 2 min is the sum of runs 01 and 14. Dataset README.md line 67 says that in the eyes-closed run the participant fixates the LED (off); the paper says the LED fixation is for the eyes-open run. For the whole dataset: README.md lines 62-63 say that after one subject was removed for 10 Hz artifacts the remaining 95 are included, while the paper says the one was removed from among the 95 who did both sessions; and README.md line 53 gives a 4th-order Butterworth band-pass, as the paper's Table 3 does, while the paper's text says 2-order.

## Resting state, eyes open (dataset label restEO)

The participant keeps the eyes open and fixed on an unlit LED in front of them for one minute, blinking as little as possible, while EEG is recorded.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Runs 02 and 15 of each session, one minute each.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `restEO`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-open rest, the other standard eye-state condition of the Rest Task, in one-minute runs. The eyes are kept on an unlit LED and blinking is kept low; the paper calls the run resting state and gaze is not monitored, so by the catalog's own line between the two tasks (a point given to rest the eyes on is still Rest; Fixate is when holding gaze is the required activity) it is Rest.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | 2.2 Experimental paradigm, (1) Resting-state: "the subject was asked to keep their eyes fixed on the LED (staying off) during the resting state with their eyes open. In the eyes-open run, the subjects were required to keep their eyes fixed in front and blink as little as possible."<br>The participant is told to keep the eyes on a point and blink as little as possible, with nothing presented and nothing to report: Hold state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | none | inferred | The run is one block with no phases. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** An unlit LED in the centre of the visual field, used only as a point to look at.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 (2 in all, runs 02 and 15) | min | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min."<br>1. Introduction, list of paradigms: "Paradigm 1: Resting-state with eye closed and eye open (EC and EO, each lasting for 2 min)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits with the eyes open and keeps them fixed on the LED in front of them, which stays off, blinking as little as possible, for one minute while EEG is recorded. | stated | 2.2 Experimental paradigm, (1) Resting-state: "the subject was asked to keep their eyes fixed on the LED (staying off) during the resting state with their eyes open. In the eyes-open run, the subjects were required to keep their eyes fixed in front and blink as little as possible."<br>2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." |
| 2 | The run follows the eyes-closed run at the start (run 02) and at the end (run 15) of each session. | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open (this run), closed (the eyes-closed runs) | stated | 2.2 Experimental paradigm, (1) Resting-state: "Runs 01 and 14 were resting-state EEG signals with eyes-closed (EC), while Runs 02 and 15 were resting-state EEG signals with eyes-open (EO). Each lasting for 1 min." |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG power spectrum (Welch's method), compared between eyes closed and eyes open | stated | 2.5.2 Frequency domain analysis: "For frequency domain analysis of the resting-state EEG with EC and EO (Fig. 3A), the difference was concentrated on the occipital area." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | 2.2 Experimental paradigm, (1) Resting-state: "In the eyes-open run, the subjects were required to keep their eyes fixed in front and blink as little as possible."<br>Keeping the eyes on one point for the whole minute asks for attention to be held over the run, beyond what the Rest Task itself asks. |
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | coder | 2.2 Experimental paradigm, (1) Resting-state: "In the eyes-open run, the subjects were required to keep their eyes fixed in front and blink as little as possible."<br>The instruction to blink as little as possible and keep the gaze fixed asks the participant to hold back blinks and eye movements. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

The LED is the one used for the visual stimuli of the transient and steady-state runs; the paper says it is 45 cm from the eyes in the centre of the visual field, but does not say that this placement was the same during the rest runs. Dataset README.md line 67 puts the LED fixation in the eyes-closed run and line 68 gives 'fixate ahead, minimal blink' for the eyes-open run; the paper gives both instructions for the eyes-open run.

## Transient-state sensory stimulation (dataset labels vep, aep, sep)

A 50-ms flash of an LED in front of the eyes, a 50-ms tone in headphones, or a 50-ms vibration on the left hand comes every 2 to 4 s, in random order; the participant makes no response.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Runs 04 and 11 of each session, about 4.5 min each.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `vep`, [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `aep`, [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `sep`

### Relation to the catalog

**New task.** The catalog has no task for evoked potentials to simple sensory stimuli delivered with no task. The nearest records, the Mismatch Negativity Task and the passive oddball, depend on rare deviants in a stream of standards, which this run does not have. The paper itself treats VEP, AEP and SEP as one condition, EP, because they share runs.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>2.5.1 Time domain analysis: "The grand-averaged waveforms of VEP, AEP, SEP, and target- and nontarget-P300 are shown in Fig. 2"<br>Brief stimuli are delivered and the evoked potentials are the measure; no judgment, response or report is asked. The paper does not say what the participant was told. Stimuli presented with nothing to judge, answer or report are Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what the participant was told during these runs. Attend is the default; it would be none if the participant was told nothing about the stimuli. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>Each flash, tone or vibration is one trial, with 2 to 4 s before the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-tactile">tactile</a> | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>Light, tone and vibration on the skin. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-lights">lights</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-vibration">vibration</a> | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects"<br>2.3 Experimental platform: "Auditory stimuli for AEP and SSAEP were presented via a Nokia WH-102 headphone. 1000 Hz pure tone was applied for the stimuli."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>A 50-ms flash of an LED with no pattern is lights; a 1000-Hz pure tone is tones; the disk motor on the hand gives vibration. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-light-source">light source</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects"<br>2.3 Experimental platform: "Auditory stimuli for AEP and SSAEP were presented via a Nokia WH-102 headphone. 1000 Hz pure tone was applied for the stimuli."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>2.3 Experimental platform: "An Arduino Uno platform was programmed to release the visual, auditory, and somatosensory stimuli in tasks 2 and 3"<br>The flashes come from an LED in front of the eyes (light_source), the tones through headphones, and the somatosensory stimuli from a stimulator on the body. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>The stimuli come at program-set intervals of 2 to 4 s, and the three modalities are mixed in random order within each run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** Flashes of a 3-W LED behind a 2-cm circular shield, 1000-Hz pure tones in headphones, and pulses of a disk vibration motor on the left hand, each lasting 50 ms.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 30 per modality per run; 60 per modality in each session (runs 04 and 11) | stimuli | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>Table 2 |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 4.5 | min per run | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | LED 1074 (mean); tone 75 (average) | lux; dB SPL | stated | 2.3 Experimental platform: "The mean LED intensity was 1074 Lux as measured by a light meter"<br>2.3 Experimental platform: "The intensity was set at a comfortable level (75 dB SPL on average) for all subjects"<br>The vibration intensity was not measured; the paper gives only the motor's rated power of 3 W. |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | left hand (vibration) | - | stated | 2.5.1 Time domain analysis: "As the vibrator was placed on the subject's left hand, the N2 response of SEP showed a response from the contralateral primary sensory area." |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 0 (LED in the centre of the visual field, 45 cm from the eyes) | deg | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits facing the LED, with headphones on and the vibration motor on the left hand. | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects"<br>2.3 Experimental platform: "Auditory stimuli for AEP and SSAEP were presented via a Nokia WH-102 headphone. 1000 Hz pure tone was applied for the stimuli."<br>2.5.1 Time domain analysis: "As the vibrator was placed on the subject's left hand, the N2 response of SEP showed a response from the contralateral primary sensory area." |
| 2 | Every 2 to 4 s one 50-ms stimulus comes: a flash of the LED, a tone, or a vibration on the hand, in random order, 30 of each per run. | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min." |
| 3 | The participant makes no response. | inferred | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min."<br>No response or report is described for this paradigm. |
| 4 | The run lasts about 4.5 min and is done twice per session (runs 04 and 11). | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus modality: visual (LED flash), auditory (tone), somatosensory (vibration on the left hand) | stated | 2.2 Experimental paradigm, (2) Transient-state sensory: "EEG elicited by visual, auditory, and somatosensory stimuli were recorded in Runs 04 and 11. For each run, 30 trials of VEP, AEP, and SEP were arranged in random order. Each stimulus lasted 50 milliseconds, and the interstimulus interval (ISI) was set at 2-4 s. On average, each run lasted 4.5 min." |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Evoked potentials (VEP, AEP, SEP): grand-averaged waveforms and topographies at the peaks | stated | 2.5.1 Time domain analysis: "The grand-averaged waveforms of VEP, AEP, SEP, and target- and nontarget-P300 are shown in Fig. 2" |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The runs record the brain's response to flashes, tones and vibrations; the paper names no processes. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder |  |
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder |  |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Game model limits

Experience passively says that stimuli are delivered with nothing to do, but not that three modalities are mixed in one random stream; that is said only by the facets and the manipulations.

### Notes

Not stated: what the participant was told to do or where to look during these runs, the exact distribution of the 2-4 s intervals, and the vibration's frequency and amplitude (the paper reports only the motor's rated power). The dataset README splits the run into the task labels vep, aep and sep; the paper treats them as one condition, EP, in the cross-task tests. Timing: stimulus duration 50 ms; between stimuli 2-4 s.

## Steady-state visual stimulation (dataset label ssvep)

An LED in front of the eyes flickers at 10 Hz for one minute; the participant makes no response.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Run 05 of each session.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `ssvep`

### Relation to the catalog

**New task.** The catalog has no task for a steady-state response to stimulation delivered with no task. The SSVEP paradigms of other paper models are selection tasks with several flickering targets, which this run is not.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>A train of stimuli at a set rate is delivered and the steady-state response is the measure; no judgment, response or report is asked. The paper does not say what the participant was told. Stimuli presented with nothing to judge, answer or report are Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what the participant was told during this run. Attend is the default; it would be none if the participant was told nothing about the stimulation. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>The flicker runs without a break for the whole run, and nothing marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects"<br>A light that flickers at a set rate is flickering_pattern. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-light-source">light source</a> | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects"<br>2.3 Experimental platform: "An Arduino Uno platform was programmed to release the visual, auditory, and somatosensory stimuli in tasks 2 and 3"<br>The flicker comes from an LED in front of the eyes, a light source that is itself the stimulus. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** A 3-W LED behind a 2-cm circular shield, flickering at 10 Hz.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 10 | Hz | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 | min | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>1. Introduction, list of paradigms: "Paradigm 3: Steady-state sensory with steady-state visual, auditory, and somatosensory stimulation (SSVEP 1 min, SSAEP 2 min, and SSSEP 2 min)" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 1074 (mean) | lux | stated | 2.3 Experimental platform: "The mean LED intensity was 1074 Lux as measured by a light meter" |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 0 (LED in the centre of the visual field, 45 cm from the eyes) | deg | stated | 2.3 Experimental platform: "Visual stimuli for VEP and SSVEP were delivered by a 3 W lightemitting diode (LED) with a 2 cm diameter circular light shield, which was placed in the center of the visual field of view 45 cm away from the subjects" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The LED in front of the participant flickers at 10 Hz for one minute while EEG is recorded (run 05). | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12." |
| 2 | The participant makes no response. | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>No response or report is described for this paradigm. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Amplitude spectrum (FFT) of the steady-state response at the stimulation frequency | stated | 2.5.2 Frequency domain analysis: "FFT was applied instead of Welch's method to obtain a sharp frequency response for SSVEP, SSAEP, SSSEP, and six classes of SSVEP-SA signals."<br>2.5.2 Frequency domain analysis: "around 10 Hz at the occipital area for SSVEP, around 45 Hz at the frontal-central area for SSAEP, and around 22 Hz at the primary sensory area for SSSEP." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | The run records the brain's response to periodic stimulation; the paper names no processes. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

Not stated: what the participant was told to do or where to look, and the on-off duty cycle of the flicker.

## Steady-state auditory stimulation (dataset label ssaep)

A train of 1000-Hz tone bursts at 45.38 per second plays in headphones for two minutes; the participant makes no response.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Run 09 of each session.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `ssaep`

### Relation to the catalog

**New task.** The catalog has no task for a steady-state response to stimulation delivered with no task. The SSVEP paradigms of other paper models are selection tasks with several flickering targets, which this run is not.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>A train of stimuli at a set rate is delivered and the steady-state response is the measure; no judgment, response or report is asked. The paper does not say what the participant was told. Stimuli presented with nothing to judge, answer or report are Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what the participant was told during this run. Attend is the default; it would be none if the participant was told nothing about the stimulation. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>The train of tone bursts runs without a break for the whole run, and nothing marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.3 Experimental platform: "Auditory stimuli for AEP and SSAEP were presented via a Nokia WH-102 headphone. 1000 Hz pure tone was applied for the stimuli."<br>The stimulus is a 1000-Hz pure tone. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | 2.3 Experimental platform: "Auditory stimuli for AEP and SSAEP were presented via a Nokia WH-102 headphone. 1000 Hz pure tone was applied for the stimuli."<br>2.3 Experimental platform: "An Arduino Uno platform was programmed to release the visual, auditory, and somatosensory stimuli in tasks 2 and 3"<br>Headphones deliver the tones. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** A train of 1000-Hz pure tones at 45.38 Hz in headphones.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 45.38 | Hz | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>1. Introduction, list of paradigms: "Paradigm 3: Steady-state sensory with steady-state visual, auditory, and somatosensory stimulation (SSVEP 1 min, SSAEP 2 min, and SSSEP 2 min)" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 75 (average) | dB SPL | stated | 2.3 Experimental platform: "The intensity was set at a comfortable level (75 dB SPL on average) for all subjects" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A train of 1000-Hz tones at 45.38 Hz plays in the headphones for two minutes while EEG is recorded (run 09). | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12." |
| 2 | The participant makes no response. | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>No response or report is described for this paradigm. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Amplitude spectrum (FFT) of the steady-state response at the stimulation frequency | stated | 2.5.2 Frequency domain analysis: "FFT was applied instead of Welch's method to obtain a sharp frequency response for SSVEP, SSAEP, SSSEP, and six classes of SSVEP-SA signals."<br>2.5.2 Frequency domain analysis: "around 10 Hz at the occipital area for SSVEP, around 45 Hz at the frontal-central area for SSAEP, and around 22 Hz at the primary sensory area for SSSEP." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | The run records the brain's response to periodic stimulation; the paper names no processes. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

Not stated: what the participant was told to do or where to look, and whether the 45.38-Hz train is of separate tone bursts or a tone modulated at that rate; the paper says only that a train of stimuli was released and that a 1000-Hz pure tone was used.

## Steady-state somatosensory stimulation (dataset label sssep)

A vibration motor on the left hand delivers a train of vibration at 22.04 Hz for two minutes; the participant makes no response.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Run 12 of each session.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `sssep`

### Relation to the catalog

**New task.** The catalog has no task for a steady-state response to stimulation delivered with no task. The SSVEP paradigms of other paper models are selection tasks with several flickering targets, which this run is not.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>A train of stimuli at a set rate is delivered and the steady-state response is the measure; no judgment, response or report is asked. The paper does not say what the participant was told. Stimuli presented with nothing to judge, answer or report are Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what the participant was told during this run. Attend is the default; it would be none if the participant was told nothing about the stimulation. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>The vibration runs without a break for the whole run, and nothing marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-tactile">tactile</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-vibration">vibration</a> | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>Vibration applied to the skin. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | 2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>2.3 Experimental platform: "An Arduino Uno platform was programmed to release the visual, auditory, and somatosensory stimuli in tasks 2 and 3"<br>The disk vibration motor on the hand applies stimulation to the body: stimulator. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** A 1027 disk vibration motor (rated power 3 W) on the left hand, driven at 22.04 Hz.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 22.04 | Hz | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | 2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>1. Introduction, list of paradigms: "Paradigm 3: Steady-state sensory with steady-state visual, auditory, and somatosensory stimulation (SSVEP 1 min, SSAEP 2 min, and SSSEP 2 min)" |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | left hand | - | inferred | 2.5.1 Time domain analysis: "As the vibrator was placed on the subject's left hand, the N2 response of SEP showed a response from the contralateral primary sensory area."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>The same motor serves both runs, and the paper places it on the left hand for the SEP; it names no site for the SSSEP run itself. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The vibration motor on the left hand vibrates at 22.04 Hz for two minutes while EEG is recorded (run 12). | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>2.2 Experimental paradigm, (3) Steady-state sensory: "They were 10 Hz (Herrmann, 2001) and 1 min for SSVEP in Run 05, 45.38 Hz (Galambos et al., 1981) and 2 min for SSAEP in Run 09, and 22.04 Hz (Snyder, 1992) and 2 min for SSAEP in Run 12."<br>2.3 Experimental platform: "Somatosensory stimuli for SEP and SSSEP were generated by a 1027 disk vibration motor."<br>2.5.1 Time domain analysis: "As the vibrator was placed on the subject's left hand, the N2 response of SEP showed a response from the contralateral primary sensory area."<br>The rate and duration are stated. The site is inferred: the same motor serves both runs, and the paper places it on the left hand for the SEP; it names no site for the SSSEP run itself. |
| 2 | The participant makes no response. | inferred | 2.2 Experimental paradigm, (3) Steady-state sensory: "A train of visual, auditory, and somatosensory stimuli were released in Runs 05, 09, and 12 respectively."<br>No response or report is described for this paradigm. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Amplitude spectrum (FFT) of the steady-state response at the stimulation frequency | stated | 2.5.2 Frequency domain analysis: "FFT was applied instead of Welch's method to obtain a sharp frequency response for SSVEP, SSAEP, SSSEP, and six classes of SSVEP-SA signals."<br>2.5.2 Frequency domain analysis: "around 10 Hz at the occipital area for SSVEP, around 45 Hz at the frontal-central area for SSAEP, and around 22 Hz at the primary sensory area for SSSEP." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder | The run records the brain's response to periodic stimulation; the paper names no processes. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

Not stated: what the participant was told to do or where to look, and the vibration amplitude. The paper's sentence on the steady-state runs says '22.04 Hz ... and 2 min for SSAEP in Run 12', a slip for SSSEP: the paradigm list, Table 2 and the dataset README all put the SSSEP in run 12.

## Visual oddball, counting red squares (dataset label p300)

Squares flash one after another at the centre of the screen, mostly white and now and then red; the participant silently counts the red ones and reports the count after the run.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Run 07 of each session, 2 min.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `p300`

### Relation to the catalog

**New variant of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual oddball with a silent count reported at the end: it has the visual material of the Visual Oddball variant and the response of the Active Counting variant (hedvar_oddball__active_counting_vs_button_press_response), with a fast stream of 80-ms squares and a 5% target rate.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The participant applies a rule to each square (red counts, white does not) and reports the result; the count is checkable against the 30 red squares. The paper gives the count as a way to keep attention on the screen, but counting the targets is the job given, so this is Respond based on rules and not a passive stream with an attention check. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>The white squares are not a response the red ones compete with; nothing is set to pull toward a wrong response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)."<br>No cue precedes the squares. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>Each square is judged by its own colour. The running count is kept, but no stimulus is compared with an earlier one. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-covert-response">covert response</a>** | withhold on some (differs) | inferred | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The red squares are counted silently and the white ones are let pass; no single square is answered. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-count">count</a>** | detect (differs) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>One rule for the whole run. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-rapid-stream">rapid stream</a>** | discrete trials (differs) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)."<br>Six hundred squares in about two minutes, each 80 ms, a rate of several per second with no response to each: a rapid stream at one place. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)."<br>5% of the squares are red. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-number">number</a>** | categories (differs) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The number of red squares, with no set to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | **<a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a>** | answer each item (differs) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The count is reported after the run. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The participants were asked to count and report. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | A silent count of the targets. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment or reward is mentioned; the count is reported, and the paper does not say it was scored for the participant. |
| Phases | none | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | open (not compared) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>2.3 Experimental platform: "The red and white squares were delivered in a sequence at the center of the screen with a black background for visual oddball."<br>Red and white squares. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | 2.3 Experimental platform: "For the other tasks, A 24.5-inch screen (1920*1080) with a 240Hz refreshing rate (Alienware AW2518H, Miami, USA) was used to present the visual stimuli or cues"<br>2.3 Experimental platform: "The red and white squares were delivered in a sequence at the center of the screen with a black background for visual oddball."<br>The paper does not say how the count was reported. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)."<br>The program sets the timing of every square. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** Red (target) and white (nontarget) squares of 300 x 300 pixels at the centre of a black 240-Hz screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 5 (30 red of 600) | % | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 600 (30 target, 570 nontarget) | squares | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Squares of 300 x 300 pixels appear one at a time at the centre of the black screen, each for 80 ms with 200 ms between them, 600 in about two minutes. | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)."<br>2.3 Experimental platform: "The red and white squares were delivered in a sequence at the center of the screen with a black background for visual oddball."<br>2.3 Experimental platform: "The size of the square was set to be 300*300 pixels in these paradigms." |
| 2 | 5% of the squares (30) are red and the rest white. | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)." |
| 3 | The participant counts the red squares and reports the number after the run. | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Square: red (target, 5%), white (nontarget, 95%) | stated | 2.2 Experimental paradigm, (4) Visual Oddball: "A visual oddball experiment was arranged in Run 07 with the red square as the target stimuli and a white square as the nontarget stimuli on the screen."<br>2.2 Experimental paradigm, (4) Visual Oddball: "Each square lasted 80 ms with the ISI 200 ms. Six hundred trials of stimuli were arranged in 2 min, in which target stimuli had a possibility of 5% (30 trials of target stimulation and 570 trials of nontarget stimulation)." |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERP to target and nontarget squares (P300 at POz around 300 ms) | stated | 2.5.1 Time domain analysis: "The grand-averaged waveforms of VEP, AEP, SEP, and target- and nontarget-P300 are shown in Fig. 2"<br>2.5.1 Time domain analysis: "In the oddball experiment, the target P300 response was mainly concentrated on the channel POz at around 300 ms." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | 2.2 Experimental paradigm, (4) Visual Oddball: "The subjects were asked to count the number of red squares and report after the run so that their attention would remain on the screen."<br>The count is there so that attention would stay on the screen. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog | Keeping a running count of targets also updates working memory. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog | Linked to the Visual Oddball variant. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Notes

Not stated: how the count was reported, whether it was checked or fed back, and any practice. The paper's timing does not add up: 600 squares of 80 ms with a 200-ms ISI take 2.8 min, not 2 min, so the 200 ms may be the onset-to-onset interval. The dataset keeps only the 30 target epochs per subject (README.md lines 14-15 and 93); the nontarget epochs are not distributed. Timing: stimulus duration 80 ms; between stimuli 200 ms.

## Motor execution, right ankle, right hand and left hand (dataset labels motorFoot, motorRHand, motorLHand)

A visual cue on the screen says which movement to make; for the 3 s the cue lasts, the participant repeatedly grips the left or right hand, or lifts the right ankle, at twice a second or faster with about 80% of maximum force, keeping the upper body still.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Runs 03, 06, 10 and 13 of each session, 20 trials of each movement per run.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `motorFoot`, [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `motorRHand`, [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `motorLHand`

### Relation to the catalog

**New task.** The catalog has no task of cued, executed movements of several body parts. The Motor Imagery Task has the same cued structure but its movements are imagined, and the Finger Tapping Task repeats one finger's tap on a key in blocks; here whole-hand grips and ankle lifts are made at a set minimum rate and force in mixed 3-s trials.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-make-movement">Make movement</a> | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>2.2 Experimental paradigm, (5) Motor Execution: "Hence, the executed movement was used instead of motor imagery in classical BCI experiments, and no feedback or training was given to the subjects."<br>The movement is really made and the brain activity that goes with it is what is measured; the paper chose executed movement over motor imagery on purpose. The movement does not express a choice, so this is Make movement. |
| Rule: *What movement is made?* | <a href="../tasks/vocabulary.html#rule-make-movement-movement-repeated-movement">repeated movement</a> (default) | stated | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset."<br>2.2 Experimental paradigm, (5) Motor Execution: "the subjects were required to perform the real executed movements of FT, RH, and LH at a rate of twice per second or faster"<br>A grip of one hand or a lift of the ankle is made over and over for the 3 s of the cue. |
| Rule: *What sets the timing of the movement?* | <a href="../tasks/vocabulary.html#rule-make-movement-pacing-cued-start">cued start</a> | inferred | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset."<br>2.2 Experimental paradigm, (5) Motor Execution: "There was no external tool, like a metronome or hint on the screen, to remind the subject, because it may have produced unnecessary evoked potential as an external stimulus."<br>The cue starts each 3-s run; within it the participant sets the rate, at twice a second or faster, with no beat to follow. |
| Rule: *What decides which movement or target?* | <a href="../tasks/vocabulary.html#rule-make-movement-selection-cued">cued</a> | stated | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset."<br>The cue on each trial says which hand or the ankle. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>Each cued movement is one trial, which lasts as long as its 3-s cue. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were required to perform the real executed movements of FT, RH, and LH at a rate of twice per second or faster, at approximately 80% of their maximum"<br>2.2 Experimental paradigm, (5) Motor Execution: "Hence, the executed movement was used instead of motor imagery in classical BCI experiments, and no feedback or training was given to the subjects."<br>Nothing is won or lost. The required rate of twice a second or faster is a criterion on the movement, recorded as a setting, not an instruction that puts speed before accuracy. |
| Phases | none | inferred | No training phase was given; the practice trials after a corrected run are a repair, not a phase of the task. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | 2.3 Experimental platform: "Three white squares were also used in the motor execution paradigm to indicate the movement."<br>The cues are white squares; the paper does not say how a square says which movement to make. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | 2.3 Experimental platform: "For the other tasks, A 24.5-inch screen (1920*1080) with a 240Hz refreshing rate (Alienware AW2518H, Miami, USA) was used to present the visual stimuli or cues"<br>2.3 Experimental platform: "Three white squares were also used in the motor execution paradigm to indicate the movement."<br>No device records the movement; the experimenter watches it. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>2.5.3 Time-frequency domain analysis, ROI #1: "In this experiment, subjects did not know which movement and when they were going to execute."<br>Each movement lasts as long as the 3-s cue, and the participant did not know which movement would come next or when, so the three movements are mixed within the run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** Three white squares of 300 x 300 pixels on the screen, used as cues for the three movements.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-movement-rate">movement rate</a> | twice per second or faster | movements per s | stated | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were required to perform the real executed movements of FT, RH, and LH at a rate of twice per second or faster, at approximately 80% of their maximum" |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | about 80 | % of maximum voluntary contraction | stated | 2.2 Experimental paradigm, (5) Motor Execution: "the subjects were required to perform the real executed movements of FT, RH, and LH at a rate of twice per second or faster, at approximately 80% of their maximum"<br>The sentence continues across a page break ('maximum vol-' ... 'untary contraction'). |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 per movement per session (20 per movement in each of four runs) | trials | stated | 1. Introduction, list of paradigms: "Paradigm 5: Motor execution with the movement of right foot, right hand, and left hand (FT, RH, and LH, each having 80 trials)"<br>Paradigms (14 signal types, 13 in distributed data, 15 runs/session): "20 trials each" (source: dataset readme)<br>The 80 per movement is stated by the paper; the 20 per run is the dataset README's and follows from 80 over four runs. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A visual cue on the screen, made with three white squares, shows which movement to make: grip the left hand, grip the right hand, or lift the right ankle; which one and when are not predictable. | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>2.3 Experimental platform: "Three white squares were also used in the motor execution paradigm to indicate the movement."<br>2.5.3 Time-frequency domain analysis, ROI #1: "In this experiment, subjects did not know which movement and when they were going to execute." |
| 2 | While the cue is on, 3 s, the participant repeats the movement at twice a second or faster with about 80% of maximum voluntary contraction, keeping the upper body still, with no metronome or other pacing signal. | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>2.2 Experimental paradigm, (5) Motor Execution: "the subjects were required to perform the real executed movements of FT, RH, and LH at a rate of twice per second or faster, at approximately 80% of their maximum"<br>2.2 Experimental paradigm, (5) Motor Execution: "while keeping their upper body still. There was no external tool, like a metronome or hint on the screen, to remind the subject, because it may have produced unnecessary evoked potential as an external stimulus." |
| 3 | The participant stops when the cue goes off. No feedback is given. | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording." |
| 4 | The experimenter watches; if the movement is too slow or the body moves along, the run is abandoned, the movement corrected and a few practice trials done. | stated | 2.2 Experimental paradigm, (5) Motor Execution: "If the subjects did not move fast enough or were found that their body moved simultaneously, the experimenter would abandon the recording of the current run, correct the subject's movement and let them practice several more trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Movement: right ankle lift (FT), right hand grip (RH), left hand grip (LH) | stated | 2.2 Experimental paradigm, (5) Motor Execution: "Executed movement was performed in Runs 03, 06, 10, and 13. During these runs, the subjects were instructed to respond to a visual cue by gripping their left hand (LH) or right hand (RH), or by lifting their right ankle (FT) for a duration of 3 s, i.e., until the cue offset. No feedback was provided during the online recording."<br>1. Introduction, list of paradigms: "Paradigm 5: Motor execution with the movement of right foot, right hand, and left hand (FT, RH, and LH, each having 80 trials)" |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Time-frequency EEG (complex Morlet wavelet) at C3, Cz and C4: movement-related cortical potential, mu and beta desynchronization during the movement, and synchronization after it | stated | 2.5.3 Time-frequency domain analysis: "Time-frequency analysis was performed for the motor task because foot and hand movements led to rich neural oscillation changes in different time-frequency-spatial regions."<br>2.5.3 Time-frequency domain analysis, ROI #2: "By carefully comparing the responses of RH and LH, we found that the ERD phenomenon happened in motor areas of both left and right hemispheres." |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | coder | The movement is executed on each cue. |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | coder | The paper reports a movement-related cortical potential after cue onset. |
| [Grasping](../processes/motor_preparation_timing_and_execution.md#hed-grasping) | coder | The hand movement is a forceful grip. |
| [Motor timing](../processes/motor_preparation_timing_and_execution.md#hed-motor-timing) | coder | The movement is repeated at twice a second or faster without a pacing signal. |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Game model limits

The rule answers say that a simple movement is repeated, that a cue starts it and that a cue picks it. They do not say what the cue picks (the left hand, the right hand or the right ankle), nor the minimum rate and the force asked for, which are in the settings.

### Notes

Not stated: how the three white squares show which movement to make, the time between trials, the order of the movements within a run (only that the participant could not predict it), and the posture of the hands and foot. The paper's figure caption calls FT 'right angle movement' and RH 'angle hand'; the methods say right ankle lift and right hand grip. The dataset README splits the runs into the task labels motorFoot, motorRHand and motorLHand. Timing: stimulus duration 3 s (cue, and the movement period).

## SSVEP with selective attention (dataset label ssvepSA)

Six white squares on the screen flicker at six different rates for 10 s; one of them, shown red just before, is the target, and the participant keeps attention on it without moving the eyes from the centre of the screen. No response is made.

**In the study:** One of the 15 runs of each of the two sessions of the M3CV battery, recorded to build an EEG-based biometric (person identification) database. Run 08 of each session, 12 trials of 10 s.

**In the dataset:** [nm000166](https://nemar.org/dataexplorer/detail?dataset_id=nm000166) `ssvepSA`

### Relation to the catalog

**New task.** The catalog has no task of covert attention to one of several flickering items with no response. The Posner Spatial Cueing Task also cues a location to attend while fixating, but asks for a response to a target; the SSVEP paradigms of other paper models are selection tasks run through a brain-computer interface.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s."<br>2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08."<br>The participant attends to one flickering square while the recording measures the steady-state response; nothing is judged, chosen, answered or reported. Experience passively, with the attention instruction as its instruction. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend-one-source">attend one source</a> | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08."<br>The participant is told to attend, covertly, to one cued square among six that flicker at once, and to let the others pass: one source attended among several. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s."<br>2.2 Experimental paradigm, (6) SSVEP with selective attention: "In total, there were 12 trials arranged in Run 08."<br>Each 10-s period of flicker is one trial, which starts with the marking of its target square. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment or reward tied to the run is mentioned. |
| Phases | none | inferred | The run is one block with no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-flickering-pattern">flickering pattern</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s."<br>2.3 Experimental platform: "Six white squares flashed simultaneously at different frequencies to deliver the stimulus in SSVEP with selective attention paradigm."<br>The six squares flicker at set rates (flickering_pattern); the red square that marks the target is a shape used as a cue. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | 2.3 Experimental platform: "For the other tasks, A 24.5-inch screen (1920*1080) with a 240Hz refreshing rate (Alienware AW2518H, Miami, USA) was used to present the visual stimuli or cues"<br>2.3 Experimental platform: "Six white squares flashed simultaneously at different frequencies to deliver the stimulus in SSVEP with selective attention paradigm." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s."<br>2.2 Experimental paradigm, (6) SSVEP with selective attention: "In total, there were 12 trials arranged in Run 08."<br>1. Introduction, list of paradigms: "Paradigm 6: SSVEP with selective attention (SSVEP-SA, six classes, each class having 12 trials, each trial lasting for 10 s)"<br>Each trial runs a fixed 10 s set by the program (stated). The attended square, one of six frequencies, is the condition that varies, and all six fall within the single run 08, so they are mixed trial by trial; the paper does not say the order of the targets (inferred). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | 2.1 Subjects: "A total of 106 healthy subjects from Shenzhen University participated in this experiment. Of these, 95 subjects (Age: 21.3 ± 2.2 years; Gender: 73 males) participated in two sessions of the experiment"<br>The 95 subjects of both sessions are 21.3 +/- 2.2 years old; the paper calls all 106 healthy young adults. |

### Settings and material

**Material:** Six white squares of 300 x 300 pixels flickering at 7, 8, 9, 11, 13 and 15 Hz; one turns red for 200 ms to mark the target.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 7, 8, 9, 11, 13 and 15 (one per square) | Hz | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 6 | squares | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 12 | trials | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08."<br>The introduction says 12 trials for each of six classes; the methods say 12 trials in all, and Table 2 says 12 segments. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | One of six white squares on the screen turns red for 200 ms: it is the target for the trial. | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| 2 | 500 ms later all six squares flicker, each at its own rate between 7 and 15 Hz, for 10 s. | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| 3 | The participant keeps the eyes on the middle of the screen and attends covertly to the target square for the 10 s. | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08." |
| 4 | No response is made. The run has 12 trials. | stated | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08."<br>No response is described; the trial count is stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Attended square (frequency): 7, 8, 9, 11, 13, 15 Hz | stated | 1. Introduction, list of paradigms: "Paradigm 6: SSVEP with selective attention (SSVEP-SA, six classes, each class having 12 trials, each trial lasting for 10 s)"<br>2.2 Experimental paradigm, (6) SSVEP with selective attention: "Six white squares flashed simultaneously at different frequencies in Run 08. First, the target square turned red for 200 ms. After 500 ms, all squares with the frequency of 7 Hz, 8 Hz, 9 Hz, 11 Hz, 13 Hz, and 15 Hz began to flash and lasted 10 s." |
| Session: first, second (different days) | stated | 2.2 Experimental paradigm: "Fig. 1 shows that the whole experiment was arranged in two sessions on separate days. The entire experiment with 6 paradigms, 15 runs, and 14 tasks was completed within 2 h (around 50 min of recording time and 70 min for experiment preparation and rest between the consecutive runs)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Amplitude spectrum (FFT) at the six flicker frequencies and their harmonics, target against nontarget frequencies | stated | 2.5.2 Frequency domain analysis: "FFT was applied instead of Welch's method to obtain a sharp frequency response for SSVEP, SSAEP, SSSEP, and six classes of SSVEP-SA signals."<br>2.5.2 Frequency domain analysis: "With selective attention, the target frequency (downward-pointing triangles) responses were larger than those at other nontarget frequencies" |
| Accuracy of identifying and verifying the participant from single EEG epochs of this task, within and across sessions and tasks (the biometric competition) | stated | Abstract: "Two learning tasks (identification and verification), performance metrics, and baseline methods were introduced in the competition."<br>3.6.1 Offline evaluation, (1) Testing on increasing population sizes: "For each task, the data from the first session was used to train, and the data from the second session was used to test." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | 1. Introduction, list of paradigms: "Paradigm 6: SSVEP with selective attention (SSVEP-SA, six classes, each class having 12 trials, each trial lasting for 10 s)"<br>The paradigm is named SSVEP with selective attention. |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | coder | 2.2 Experimental paradigm, (6) SSVEP with selective attention: "The subject was asked to focus on the target square during the 10 s by covert visual attention with a fixation on the middle of the screen. In total, there were 12 trials arranged in Run 08."<br>Attention is held covertly on one location while the eyes stay at the centre. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Attention is held on the target for 10 s. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder |  |

### Participants and recording

**Participants:** n = 106. 106 healthy subjects from Shenzhen University; 95 of them (age 21.3 +/- 2.2 years, 73 male) took part in both sessions, 6 to 139 days apart (mean 20 days). Normal hearing, normal or corrected-to-normal vision, no history of neurological injury or disease (self-report). The paper says one of the 95 was removed for strong 10 Hz artifacts; the dataset README says 95 remain.

**Recorded:** EEG (64 channels, BrainAmp amplifier, Easycap, 1000 Hz)

### Game model limits

The rule answers say that the player attends to one of several sources, but not that the attention is covert, with the eyes kept at the center. The game type has no rule for the cue that marks the target before each trial; it is said only by the procedure.

### Notes

Not stated: the positions of the six squares, whether each frequency was the target twice, the time between trials, and how fixation was checked. The paper is inconsistent on the trial count: the introduction gives six classes of 12 trials each, the methods 12 trials in run 08, Table 2 12 segments. The dataset README (line 94) says the six frequency classes cannot be told apart from the markers. Timing: stimulus duration 10 s (flicker); stimulus duration 200 ms (red target cue); between stimuli 500 ms (cue to flicker onset).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting state, eyes closed (dataset label restEC): 1 answers are still `assumed`
- Resting state, eyes closed (dataset label restEC): 0 differences from the base form of hedtsk_rest
- Resting state, eyes open (dataset label restEO): 1 answers are still `assumed`
- Resting state, eyes open (dataset label restEO): 0 differences from the base form of hedtsk_rest
- Transient-state sensory stimulation (dataset labels vep, aep, sep): 2 answers are still `assumed`
- Steady-state visual stimulation (dataset label ssvep): 2 answers are still `assumed`
- Steady-state auditory stimulation (dataset label ssaep): 2 answers are still `assumed`
- Steady-state somatosensory stimulation (dataset label sssep): 2 answers are still `assumed`
- Visual oddball, counting red squares (dataset label p300): 1 answers are still `assumed`
- Visual oddball, counting red squares (dataset label p300): 5 differences from the base form of hedtsk_oddball
- Visual oddball, counting red squares (dataset label p300):   rule response_demand: 'covert_response', catalog 'withhold_on_some'
- Visual oddball, counting red squares (dataset label p300):   rule rule_asks: 'count', catalog 'detect'
- Visual oddball, counting red squares (dataset label p300):   rule temporal_structure: 'rapid_stream', catalog 'discrete_trials'
- Visual oddball, counting red squares (dataset label p300):   game_answer form: 'number', catalog 'categories'
- Visual oddball, counting red squares (dataset label p300):   game_answer when: 'answer_later', catalog 'answer_each_item'
- SSVEP with selective attention (dataset label ssvepSA): 1 answers are still `assumed`
