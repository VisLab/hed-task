# Veillette et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Veillette, J. P., Joshi, A., Li, Y., &amp; Nusbaum, H. C. (2026). Listening with your heart: The heartbeat shapes auditory object formation by suppressing the early neural response to sound. bioRxiv.

**Paper:** DOI [10.64898/2026.08.17.745255](https://doi.org/10.64898/2026.08.17.745255); [full text read](https://doi.org/10.64898/2026.08.17.745255)

**Datasets:** NEMAR [on007895](https://nemar.org/dataexplorer/detail?dataset_id=on007895); OpenNeuro [ds007895](https://openneuro.org/datasets/ds007895); NEMAR [on007949](https://nemar.org/dataexplorer/detail?dataset_id=on007949); OpenNeuro [ds007949](https://openneuro.org/datasets/ds007949)

**Model file:** `data/paper_models/veillette_2026_listening_your_heart.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The bioRxiv preprint; full text extracted from the PDF. The extracted text is damaged: line numbers of the preprint stand inside sentences and the letters ti came out as another character. Quotations keep the damage. The paper refers to no supplement.
- **dataset files** (dataset file; full text, 2026-12-24): participants.tsv, dataset_description.json, CHANGES and README.md of datasets on007895 (OpenNeuro ds007895) and on007949 (OpenNeuro ds007949), NEMAR copies. Used only for the note on how the two datasets relate; no answer rests on them.

**Tasks modeled:** Auditory stream segregation task (dataset label streaming), Heartbeat discrimination task (dataset label discrimination)

## Session structure

**recording session.** One session in a soundproof Faraday cage with EEG and ECG recorded throughout: first the auditory stream segregation task, then the heartbeat discrimination task.

**Order of the parts:** fixed. Materials and Methods, Experimental design: Heartbeat discrimination task: "all par\cipants completed a modiﬁed version of the heartbeat 8 discrimina\on task afer they completed the main streaming task to measure their interocep\ve 9 accuracy (Whitehead et al., 1977)" The heartbeat discrimination task came after the main task for every participant. The paper does not say outright that both were done on one day, and it names no practice, rest or questionnaire.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | auditory stream segregation task | modeled below: **Auditory stream segregation task (dataset label streaming)** | 100 trials of 10 seconds. |
| 2 | heartbeat discrimination task | modeled below: **Heartbeat discrimination task (dataset label discrimination)** | 100 trials of 10 seconds. |

## Auditory stream segregation task (dataset label streaming)

Participants listened to 10-second sequences of high and low tones in a repeating high-low-high-rest pattern and said after each one whether they had mostly heard one galloping rhythm or two separate steady rhythms. The low tone was timed to fall in one of two phases of their own heartbeat, which they were not told in advance.

**In the study:** Main task, first in the session

**In the dataset:** [on007895](https://nemar.org/dataexplorer/detail?dataset_id=on007895) `streaming`, [on007949](https://nemar.org/dataexplorer/detail?dataset_id=on007949) `streaming`

### Relation to the catalog

**New task.** The catalog has no auditory stream segregation task and no other task of reporting which of two percepts an ambiguous stimulus gives, such as binocular rivalry, so no task is named and no differences are computed. The tasks that share its game key classify stimuli that belong to a category; of the catalog tasks that use tones, Mismatch Negativity and Oddball, for example, need a rare deviant, and the auditory forms of Sensory Masking need a target made hard to hear; these sequences have neither.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Bistable auditory stream segregation paradigm: "paradigm, in which par\cipants classify sequences of two or more repea\ng tones as coming 3 from one or more streams"<br>The participant works out, from the sequence just played and by an instructed distinction, which of two ways it was heard. The answer is about a presented item and given trial by trial, so it is not Assess your own state, although what is reported is the participant's own percept. The heartbeat that times the tones is not mentioned as something to attend to, so the game is not Monitor yourself. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Materials and Methods, Bistable auditory stream segregation paradigm: "one or two streams in a mutually exclusive manner"<br>The two percepts compete with each other, but neither answer is the correct one, so nothing competes with a correct response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | assumed | The paper describes no cue before a sequence. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "which percept they had experienced more by the 15 end of the trial."<br>The answer is about the sequence just heard. The participant sums up ten seconds of listening, but compares the sequence with nothing kept in memory. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)." |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) (nearest value) | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "which percept they had experienced more by the 15 end of the trial."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "par\cipant were expected to switch between the two percepts 13 spontaneously over the course of the trial"<br>The participant picks one of two given categories. The fit is nearest because the category is not a feature the stimulus has: the same tones can be heard either way, no answer is correct, and the percept can switch during the trial, so the participant says which percept prevailed. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>The two percepts to choose between are named in the question put to the participant. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>The same question follows every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Each par\cipant listened to 100, 10-second trials of repea\ng ABA- tone sequences" |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Every sequence is answered. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>One of two named percepts is picked. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>The question comes straight after each 10-second sequence. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "which percept they had experienced more by the 15 end of the trial."<br>The same question follows every trial and names two percepts that have to be explained; the instructions themselves are not quoted. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Which of the two percepts was heard more during the trial. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper names no reward, loss or score. |
| Phases | none | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "Each par\cipant listened to 100, 10-second trials of repea\ng ABA- tone sequences"<br>One set of trials of one game; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "All tones were played to 20 par\cipants over Etymo\c Research 3C insert earphones"<br>The heartbeat only sets the time of the tones and is not presented or mentioned as information, so somatic is not listed. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "were pure sine waves 24 windowed with a 5 ms Hanning taper at onset and"<br>Materials and Methods, Bistable auditory stream segregation paradigm: "high (A) and low (B) tones are presented in a repea\ng ABA- panern" |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-purpose">purpose</a> | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Par\cipants were not told about the cardiac phase manipula\on in advance; 16 instead, they were told that we were recording ECG because we were interested in whether their 17 percep\on inﬂuences their heart rate (i.e., the opposite causal direc\on from that in which we 18 were actually interested)."<br>The participants were given a reason for the heart recording that is the reverse of the real question. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> (nearest value) | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "All tones were played to 20 par\cipants over Etymo\c Research 3C insert earphones"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "detected occurrences of the ECG R-peaks (see Fig. 36 2a) in real \me (see Electrocardiography (ECG) recording and online R-peak detec$on), around 37 which we \med the presenta\on of the tones."<br>Insert earphones are headphones. The fit is nearest because the online heart recording that triggers the tones has no value. How the participant gave the answer is not said, so no response device is listed. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a> (nearest value) | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "50 trials were randomly assigned to the 36 systole condi\on and 50 to the diastole condi\on"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "the frequency of the A tones was assigned on a trial-by- 30 trial basis by a Bayesian adap\ve QUEST+ rou\ne"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "it picked as the next A tone frequency that at which it was most uncertain about 34 how the par\cipant would response"<br>The two timing conditions are assigned to trials at random. The tone frequency is set after each trial from the answers so far; the fit is nearest because the procedure keeps the sequence ambiguous and does not track difficulty. Whether the next trial waits for the answer is not said. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Materials and Methods, Participant recruitment and ethics: "ages ranged 30 between 18 and 21 years."<br>Materials and Methods, Participant recruitment and ethics: "We recruited University of Chicago students" |

### Settings and material

**Material:** Sequences of pure sine tones in a repeating high-low-high-rest (ABA-) pattern, with the low tone at 500 Hz and the high tone at a frequency chosen to keep the sequence ambiguous.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 100 (50 systole, 50 diastole) | trials | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Each par\cipant listened to 100, 10-second trials of repea\ng ABA- tone sequences"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "50 trials were randomly assigned to the 36 systole condi\on and 50 to the diastole condi\on" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 65-70 | dB SPL | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "they were played at an amplitude of 65-70 dB SPL" |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | B (low) tone 500; A (high) tone set trial by trial within 510-5000 | Hz | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "B tones were always of frequency 500 Hz."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "the next frequency in the range 510-5000 Hz"<br>The frequencies of the pure tones. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | At the start of each trial the time between the last heartbeats is measured, and the length and spacing of the tones are set from it. | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "calculated the median inter-beat interval (IBI, i.e., dura\on between consecu\ve R2 peaks) of the 10 preceding heart beats."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "Tone dura\ons for that trial would be set to 1/8 of the 3 IBI and inters\mulus intervals to 1/4 of the IBI." |
| 2 | A 10-second sequence of high and low tones in a repeating high-low-high-rest pattern plays through insert earphones, each tone triggered by the participant's detected heartbeats. | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Each par\cipant listened to 100, 10-second trials of repea\ng ABA- tone sequences"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "detected occurrences of the ECG R-peaks (see Fig. 36 2a) in real \me (see Electrocardiography (ECG) recording and online R-peak detec$on), around 37 which we \med the presenta\on of the tones."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "All tones were played to 20 par\cipants over Etymo\c Research 3C insert earphones"<br>Fig. 1 caption: "Figure 1: The auditory stream segrega3on paradigm and contemporary theory."<br>Panel a of the figure shows the high-low-high-rest pattern and the two ways of hearing it. |
| 3 | After the sequence the participant says whether they heard, for more of the trial, a single galloping rhythm or two metronome-like rhythms. | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "which percept they had experienced more by the 15 end of the trial." |
| 4 | The frequency of the high tone for the next trial is chosen from the answers so far, to keep the sequence as ambiguous as possible. | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "the frequency of the A tones was assigned on a trial-by- 30 trial basis by a Bayesian adap\ve QUEST+ rou\ne"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "it picked as the next A tone frequency that at which it was most uncertain about 34 how the par\cipant would response" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Phase of the heart cycle at which the low (B) tone sounds: ventricular systole, ventricular diastole; 50 trials each in random order | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "50 trials were randomly assigned to the 36 systole condi\on and 50 to the diastole condi\on"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "In the systole condi\on, B tones were triggered 4 by each subsequently detected R-peak to onset (1 + 1/6)*IBI seconds later, or approximately 1/6 5 of the IBI afer the following R-peak—roughly the middle of ventricular systole."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "On diastole trials, 8 the B tones were instead triggered to onset during diastole at (1/6 + 3/2)*IBI following each 9 detected R-peak—directly an\phase to their posi\on on systole trials"<br>Fig. 2 caption: "Figure 2: Simula3ng the eﬀect of cardiac aﬀerent input on auditory stream segrega3on."<br>Panel b of the figure shows the low tone inside and outside systole, with the high tones at the same phases in both conditions. |
| Frequency of the high (A) tone: chosen trial by trial within 510-5000 Hz to keep the percept ambiguous | stated | Materials and Methods, Experimental design: Auditory stream segregation task: "the frequency of the A tones was assigned on a trial-by- 30 trial basis by a Bayesian adap\ve QUEST+ rou\ne"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "the next frequency in the range 510-5000 Hz"<br>It is a control of ambiguity, not a comparison the study makes. |

| Measurement | Basis | Evidence |
|---|---|---|
| Share of trials on which two streams were reported, in each timing condition | stated | Materials and Methods, Statistical analysis: Auditory stream segregation task: "judgments were coded as 1 for streaming and 0 for integrated" |
| Power of the EEG frequency-following response to the low (B) tone, pooled over the two tasks | stated | Materials and Methods, Electroencephalography (EEG) recording and preprocessing: "to measure the frequency-following response (FFR)"<br>Materials and Methods, Electroencephalography (EEG) recording and preprocessing: "around the onsets of all B tones presented across both tasks." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | authors | Materials and Methods, Bistable auditory stream segregation paradigm: "paradigm, in which par\cipants classify sequences of two or more repea\ng tones as coming 3 from one or more streams"<br>The paper is about how a sequence of tones is parsed into auditory objects; the catalog has no process for auditory scene analysis as such. |
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | authors | Materials and Methods, Bistable auditory stream segregation paradigm: "conscious percep\on of the ABA- sequence is bistable"<br>The paper treats the reported percept as the content of conscious perception. |

### Participants and recording

**Participants:** n = 20. University of Chicago students without diagnosed or suspected hearing loss; 22 recruited, two excluded and replaced because of high electrode impedance, 20 analyzed (12 male, 8 female; 18 right-handed; mean age 19.4 years, range 18 to 21).

**Recorded:** EEG (one channel at Fz, reference on the left mastoid, ground on the right mastoid, 20,000 Hz, for the frequency-following response), ECG (Lead II, on the same amplifier, with R-peaks detected online)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule rule_asks | `report_percept` | Say which of several possible ways of perceiving an ambiguous stimulus was experienced, or prevailed. No answer is correct, because the stimulus supports each percept. Hearing one or two streams, binocular rivalry and ambiguous figures fall in it. Classify asks for a category the stimulus has, estimate for a magnitude and evaluate for an opinion. No candidate in data/vocabulary_candidates.json is the same idea. | Materials and Methods, Experimental design: Auditory stream segregation task: "Afer each trial, par\cipants were asked whether 11 they heard a single, galloping rhythm (coherence) or two, metronome rhythms (streaming)."<br>Materials and Methods, Bistable auditory stream segregation paradigm: "one or two streams in a mutually exclusive manner"<br>Materials and Methods, Bistable auditory stream segregation paradigm: "is usually assessed 22 via self-report, as we do in the present experiment"<br>What is asked for is the participant's own percept, which changes while the stimulus stays the same. |
| facet trial_structure | `adaptive_to_response_balance` | What is presented on a trial is set from the participant's earlier answers so that the two possible answers stay about equally likely. No answer is right or wrong, so no difficulty and no level of performance is tracked. Finding the point at which two answers are equally likely, and keeping an ambiguous stimulus ambiguous, both fall in it. Widening adaptive_trials from difficulty to any stimulus property set from the participant's answers would cover it. | Materials and Methods, Experimental design: Auditory stream segregation task: "the frequency of the A tones was assigned on a trial-by- 30 trial basis by a Bayesian adap\ve QUEST+ rou\ne"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "it picked as the next A tone frequency that at which it was most uncertain about 34 how the par\cipant would response"<br>The method is that of an adaptive threshold procedure, but there is no difficulty to change. |
| facet task_io_device | `physiological_recording` | Equipment that records a bodily signal the task depends on, such as the heartbeat: here the electrocardiogram is read while the task runs and each detected beat sets when the tones sound. It is cand_facet__task_io_device__physiological_recording of data/vocabulary_candidates.json. | Materials and Methods, Experimental design: Auditory stream segregation task: "detected occurrences of the ECG R-peaks (see Fig. 36 2a) in real \me (see Electrocardiography (ECG) recording and online R-peak detec$on), around 37 which we \med the presenta\on of the tones."<br>Without the recording the tones could not be placed in the heart cycle, so the equipment is part of the delivery and not only a measure. |

### Game model limits

The model says that the participant classifies a sequence, but not that the sequence supports either answer and that the report is of a percept (proposed value of rule_asks: report_percept). It does not say that each tone is timed by the participant's own heartbeat, which is the comparison the study makes; that is only under the manipulations and the proposed device value. It also does not say that the frequency is adapted to keep the percept ambiguous rather than to track performance.

### Notes

Not stated: the wording of the instructions, how the answer was given and on what device, any deadline, what starts the next trial, practice, breaks, and what the participant looked at. Timing: sequences last 10 seconds; for each trial tone durations are 1/8 and interstimulus intervals 1/4 of the median inter-beat interval (IBI) of the 10 preceding heart beats; low tones begin about 1/6 of the IBI after an R-peak in the systole condition and at the opposite phase in the diastole condition. The paper also ran 1000 simulated trials of each condition in a computational model; they are not a task. Datasets: the data statement of the paper names OpenNeuro ds007949 (version 1.0.0) only and does not mention ds007895. The two datasets have the same name and authors, and their participants.tsv files list the same 22 participants with the same age, sex, handedness and remarks, so they look like two uploads of one study (inferred; neither the paper nor the dataset files say so) and should not be pooled as different people. The paper does not give the task labels.

## Heartbeat discrimination task (dataset label discrimination)

Participants heard 10-second trains of tones timed by their own heartbeat and said after each one whether the tones were in time with their heartbeats or delayed.

**In the study:** Control task, second in the session

**In the dataset:** [on007895](https://nemar.org/dataexplorer/detail?dataset_id=on007895) `discrimination`, [on007949](https://nemar.org/dataexplorer/detail?dataset_id=on007949) `discrimination`

### Relation to the catalog

**Variant "Heartbeat Discrimination (Whitehead)" of [Interoceptive Detection Task](../tasks/hedtsk_interoceptive_detection.md).** The paper calls it a modified version of this task and cites Whitehead et al. (1977). The job is the same; what is modified is the timing: the two tone onsets are fractions of the participant's own inter-beat interval, matched to the main task, in place of a tone at once or after a delay.

The model differs from that variant on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-monitor-self">Monitor yourself</a> | Monitor yourself | inferred | Materials and Methods, Experimental design: Heartbeat discrimination task: "In a heartbeat discrimina\on task, par\cipants are asked to 10 judge whether a s\mulus is synchronous to or delayed rela\ve to the sensa\on of their heartbeat."<br>Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats."<br>The tones are presented, but the judgment needs the participant's own sensation of the heartbeat: the tones alone cannot answer it. Judging tones by an instructed rule would be Respond under a rule; here one side of the comparison is a signal of the participant's body. |
| Rule: *What is the player told to keep attention on?* | <a href="../tasks/vocabulary.html#rule-monitor-self-attention-on-bodily-signal">bodily signal</a> (default) | bodily signal | inferred | Materials and Methods, Experimental design: Heartbeat discrimination task: "In a heartbeat discrimina\on task, par\cipants are asked to 10 judge whether a s\mulus is synchronous to or delayed rela\ve to the sensa\on of their heartbeat."<br>The participant has to sense the heartbeat to compare the tones with it; an instruction to attend to the heartbeat is not quoted. |
| Rule: *What answer about the signal is the player asked for?* | <a href="../tasks/vocabulary.html#rule-monitor-self-answer-asked-compare-with-outside-signal">compare with outside signal</a> | compare with outside signal | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats."<br>In time or delayed. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats."<br>The same question follows every trial and the task cannot be done without knowing it; the instructions are not quoted. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper names no reward, loss or score. |
| Phases | none | none | inferred | Materials and Methods, Experimental design: Heartbeat discrimination task: "There were again 100 20 trials, with 50 randomly assigned to have a systole onset and 50 randomly assigned to a diastole 21 onset."<br>One set of trials of one game; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-somatic">somatic</a> | somatic, auditory | inferred | Materials and Methods, Experimental design: Heartbeat discrimination task: "In a heartbeat discrimina\on task, par\cipants are asked to 10 judge whether a s\mulus is synchronous to or delayed rela\ve to the sensa\on of their heartbeat."<br>Materials and Methods, Experimental design: Auditory stream segregation task: "All tones were played to 20 par\cipants over Etymo\c Research 3C insert earphones"<br>The tones are heard and the heartbeat is felt from inside the body. The earphones are described for the experiment as a whole. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> (nearest value) | tones | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "on each trial, 500 Hz “B tones” were played with the same two possible cardiac"<br>Materials and Methods, Experimental design: Heartbeat discrimination task: "In a heartbeat discrimina\on task, par\cipants are asked to 10 judge whether a s\mulus is synchronous to or delayed rela\ve to the sensa\on of their heartbeat."<br>The fit is nearest because the heartbeat, the other half of the comparison, has no value. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> (nearest value)** | computer screen, keys or buttons, headphones (differs) | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "All tones were played to 20 par\cipants over Etymo\c Research 3C insert earphones"<br>Materials and Methods, Experimental design: Auditory stream segregation task: "detected occurrences of the ECG R-peaks (see Fig. 36 2a) in real \me (see Electrocardiography (ECG) recording and online R-peak detec$on), around 37 which we \med the presenta\on of the tones."<br>The earphones and the heart recording are described with the main task, whose tone timing this task repeats. The fit is nearest because the online heart recording has no value. The response device is not said. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "There were again 100 20 trials, with 50 randomly assigned to have a systole onset and 50 randomly assigned to a diastole 21 onset."<br>The two timings are assigned to trials at random. Whether the next trial waits for the answer is not said. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Materials and Methods, Participant recruitment and ethics: "ages ranged 30 between 18 and 21 years."<br>Materials and Methods, Participant recruitment and ethics: "We recruited University of Chicago students" |

### Settings and material

**Material:** Trains of 500 Hz tones, one for each heartbeat, at one of two phases of the heart cycle; the participant's own heartbeat.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 100 (50 systole, 50 diastole) | trials | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "There were again 100 20 trials, with 50 randomly assigned to have a systole onset and 50 randomly assigned to a diastole 21 onset." |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 500 | Hz | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "on each trial, 500 Hz “B tones” were played with the same two possible cardiac"<br>The frequency of the pure tone. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 65-70 | dB SPL | inferred | Materials and Methods, Experimental design: Auditory stream segregation task: "they were played at an amplitude of 65-70 dB SPL"<br>The level is given with the main task, for all tones. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Tones of 500 Hz play for 10 seconds, timed by the participant's heartbeats exactly as the low tones of the main task were, with no high tones. | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "on each trial, 500 Hz “B tones” were played with the same two possible cardiac"<br>Materials and Methods, Experimental design: Heartbeat discrimination task: "in the absence of A tones."<br>Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats." |
| 2 | After the tones the participant says whether they played in time with their heartbeats or delayed. | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "afer each 10-second trial, par\cipants were explicitly asked to judge whether 22 they thought the tones played in synchrony with or delayed rela\ve to their heartbeats." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Phase of the heart cycle at which the tones sound: ventricular systole, ventricular diastole; 50 trials each in random order | stated | Materials and Methods, Experimental design: Heartbeat discrimination task: "There were again 100 20 trials, with 50 randomly assigned to have a systole onset and 50 randomly assigned to a diastole 21 onset."<br>Materials and Methods, Experimental design: Heartbeat discrimination task: "on each trial, 500 Hz “B tones” were played with the same two possible cardiac" |

| Measurement | Basis | Evidence |
|---|---|---|
| Sensitivity (d-prime) of the judgments to the timing condition, as interoceptive accuracy | stated | Results, Cardiac afferent effect on auditory stream segregation does not require awareness of the heartbeat: "par\cipants were able to report on when tones were presented rela\ve to 5 their cardiac cycle with slightly above-chance sensi\vity" |
| Power of the EEG frequency-following response to the tone, pooled over the two tasks | stated | Materials and Methods, Electroencephalography (EEG) recording and preprocessing: "to measure the frequency-following response (FFR)"<br>Materials and Methods, Electroencephalography (EEG) recording and preprocessing: "around the onsets of all B tones presented across both tasks." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness) | authors | Materials and Methods, Experimental design: Heartbeat discrimination task: "all par\cipants completed a modiﬁed version of the heartbeat 8 discrimina\on task afer they completed the main streaming task to measure their interocep\ve 9 accuracy (Whitehead et al., 1977)"<br>The task is there to measure how accurately participants perceive their heartbeat. |
| [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring) | catalog |  |
| [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring) | catalog |  |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | catalog |  |

### Participants and recording

**Participants:** n = 20. University of Chicago students without diagnosed or suspected hearing loss; 22 recruited, two excluded and replaced because of high electrode impedance, 20 analyzed (12 male, 8 female; 18 right-handed; mean age 19.4 years, range 18 to 21).

**Recorded:** EEG (one channel at Fz, reference on the left mastoid, ground on the right mastoid, 20,000 Hz, for the frequency-following response), ECG (Lead II, on the same amplifier, with R-peaks detected online)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet stimulus_type | `bodily_signal` | A signal from inside the participant's own body, such as the heartbeat, that the participant is asked to judge. It is cand_facet__stimulus_type__bodily_signal of data/vocabulary_candidates.json. | Materials and Methods, Experimental design: Heartbeat discrimination task: "In a heartbeat discrimina\on task, par\cipants are asked to 10 judge whether a s\mulus is synchronous to or delayed rela\ve to the sensa\on of their heartbeat."<br>The heartbeat is half of what is compared. |
| facet task_io_device | `physiological_recording` | Equipment that records a bodily signal the task depends on, such as the heartbeat: here the electrocardiogram is read while the task runs and each detected beat sets when the tones sound. It is cand_facet__task_io_device__physiological_recording of data/vocabulary_candidates.json. | Materials and Methods, Experimental design: Auditory stream segregation task: "detected occurrences of the ECG R-peaks (see Fig. 36 2a) in real \me (see Electrocardiography (ECG) recording and online R-peak detec$on), around 37 which we \med the presenta\on of the tones."<br>Without the recording the tones could not be placed in the heart cycle, so the equipment is part of the delivery and not only a measure. |

### Game model limits

The model does not say which phases of the heart cycle the two timings are, or that they are set as fractions of each participant's inter-beat interval to match the main task. The heartbeat has no value as a stimulus type and the online heart recording none as a device.

### Notes

Not stated: which of the two timings counts as in time, the wording of the instructions, how participants were kept from feeling for a pulse, how the answer was given, any deadline, feedback, practice, and whether participants had been told by then why the heart was recorded. Timing: tones play for 10 seconds, with the same cardiac onsets and tone durations as the low tones of the main task. Datasets: the data statement of the paper names OpenNeuro ds007949 (version 1.0.0) only and does not mention ds007895. The two datasets have the same name and authors, and their participants.tsv files list the same 22 participants with the same age, sex, handedness and remarks, so they look like two uploads of one study (inferred; neither the paper nor the dataset files say so) and should not be pooled as different people. The paper does not give the task labels.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Auditory stream segregation task (dataset label streaming): 2 answers are still `assumed`
- Auditory stream segregation task (dataset label streaming): 3 answers use the nearest value
- Heartbeat discrimination task (dataset label discrimination): 3 answers are still `assumed`
- Heartbeat discrimination task (dataset label discrimination): 2 answers use the nearest value
- Heartbeat discrimination task (dataset label discrimination): 2 differences from hedvar_interoceptive_detection__heartbeat_discrimination_whitehead
- Heartbeat discrimination task (dataset label discrimination):   facet task_io_device: ['headphones'], catalog ['computer_screen', 'headphones', 'keys_or_buttons']
- Heartbeat discrimination task (dataset label discrimination):   facet trial_structure: ['interleaved_trials'], catalog ['fixed_time_trials']
