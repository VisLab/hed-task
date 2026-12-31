# Zyma et al. (2019)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Zyma, I., Tukaev, S., Seleznov, I., Kiyono, K., Popov, A., Chernykh, M., &amp; Shpenkov, O. (2019). Electroencephalograms during Mental Arithmetic Task Performance. Data, 4(1), 14.

**Paper:** DOI [10.3390/data4010014](https://doi.org/10.3390/data4010014); [full text read](https://doi.org/10.3390/data4010014)

**Datasets:** NEMAR [nm000109](https://nemar.org/dataset/nm000109); PhysioNet [eegmat](https://physionet.org/content/eegmat/1.0.0/)

**Model file:** `data/paper_models/zyma_2019_electroencephalograms_mental_arithmetic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published data descriptor; full text extracted from the PDF. Section 3.1 (Experiment Design) is unreadable on page 4 of the extraction (two text layers mixed letter by letter); it was read from a second extraction of that page in raw reading order, added at the end of the text file. Figure 1 itself was not seen.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of NEMAR dataset nm000109 (BIDS conversion of PhysioNet eegmat), sections Overview of the experiment and Description of the event values.

**Tasks modeled:** Mental serial subtraction (dataset label mentalArithmetic), Rest with eyes closed (dataset label rest)

## Session structure

**recording session.** One EEG session in a dark soundproof chamber, the participant reclining in an armchair: instructions, 3 min of adaptation, 3 min of rest with eyes closed, 4 min of serial subtraction ending with a report of the result, then an interview about strategy and experience. The dataset keeps the last 3 min of rest and the first 1 min of subtraction as two recordings.

**Order of the parts:** fixed. Section 3.1, Experiment Design: "After 3 min of adaptation to experimental conditions, EEG registration of the rest state with closed eyes was made (over the next 3 min). Then the participants performed a mental arithmetic task" Section 3.1, Experiment Design: "Participants were interviewed about their strategies and experience after the experiment." Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction." The paper gives one order for everyone: adaptation, then rest, then the arithmetic task, then the interview. No participant is said to have done it differently.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | instructions for the rest state and the arithmetic task | not modeled here | Before the experiment. |
| 2 | adaptation to the experimental conditions | not modeled here | 3 min. The paper does not say what the participant did; it may have been part of the rest period, since only 'the last three minutes of the rest period' were stored. |
| 3 | rest with eyes closed | modeled below: **Rest with eyes closed (dataset label rest)** | 3 min; all 180 s are in the dataset. |
| 4 | mental serial subtraction | modeled below: **Mental serial subtraction (dataset label mentalArithmetic)** | 4 min, then the result is reported; only the first 60 s are in the dataset. |
| 5 | interview about strategies and experience | not modeled here | After the experiment; content not described. |

## Mental serial subtraction (dataset label mentalArithmetic)

The participant is told a 4-digit number and a 2-digit number and, for 4 minutes, keeps subtracting the second from the running result in their head, at their own pace, without speaking or moving their fingers. At the end they report the number they reached.

**In the study:** The task condition of the study, done once by each participant after a 3-min eyes-closed rest recording.

**In the dataset:** [nm000109](https://nemar.org/dataexplorer/detail?dataset_id=nm000109) (no task label)

### Relation to the catalog

**Variant "Serial Subtraction" of [Mental Arithmetic Task](../tasks/hedtsk_mental_arithmetic.md).** Serial subtraction is a version of the Mental Arithmetic Task, which was added to the catalog on 2026-12-04 after this paper was modeled: a starting number and a step are given once and the participant keeps subtracting for a block of time, holding the running result in mind (problem_in_view: held_in_mind), as in the catalog version "Serial Subtraction". Here the counting is silent and only the final number is reported, where the catalog version counts aloud; that is a difference of response, not of the game.

The model differs from that variant on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-problem">Solve a puzzle</a> | Solve a puzzle | inferred | Section 3.1, Experiment Design: "Arithmetic tasks in this study involved the serial subtraction of two numbers."<br>Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>Section 3.3, Good/Bad Counters Selection: "The task performance was considered accurate if the score was an exact multiple of a corresponding 2-digit subtrahend."<br>Each result has to be worked out by calculation, and the final result is reported and scored against the correct value, so the job is to solve a problem. The counting is silent while it runs, but because the answer is reported and scored this is not Imagine performing an action, whose boundary sends reported and scored answers to Solve a puzzle. |
| Rule: *What does the player produce?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-produced-one-answer">one answer</a> (default) | one answer | stated | Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>At the end the participant reports the one number reached. |
| Rule: *Does the player get feedback on tries before the final answer?* | <a href="../tasks/vocabulary.html#rule-solve-problem-attempts-single-attempt">single attempt</a> (default) | single attempt | inferred | Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>No feedback is given during the 4 minutes; the result is reported once at the end. |
| Rule: *Does the problem stay in front of the player?* | <a href="../tasks/vocabulary.html#rule-solve-problem-problem-in-view-held-in-mind">held in mind</a> | held in mind | stated | Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers (e.g., 4753 and 17, 3141 and 42, etc.)."<br>The two numbers are said once, and the running result is kept in mind while subtracting; nothing is shown. |
| Rule: *What must the player find?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-worked-out-result-of-operations">result of operations</a> | result of operations | stated | Section 3.1, Experiment Design: "Arithmetic tasks in this study involved the serial subtraction of two numbers."<br>Repeated subtraction: the result of operations the participant already knows. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Section 3.1, Experiment Design: "in the rhythm they had determined."<br>Section 2.3, Characteristics of Participating Subjects: "is the difference between the initial 4-digit number and the subtraction result, divided by the subtrahend."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each participant does one problem: the score is computed from one initial number and one final result. The subtractions run on at the participant's own pace for 4 min with no trial boundaries. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>The number reached is the game's own answer; no other answer is described. The participant reports the number reached. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | **<a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a>** | answer each item (differs) | stated | Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>The result is reported once, after the 4 min of silent subtraction. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | **<a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a>** | told in advance (differs) | inferred | The instructions the paper describes are about how to count; whether they said that the result would be asked for is not stated. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | stated | Section 3.1, Experiment Design: "participants were asked to count mentally without speaking or using finger movements, accurately and quickly, in the rhythm they had determined."<br>Section 3.2, Participants: "All volunteers participated in the study for course credits."<br>The instruction asks for both accuracy and speed, which is the ordinary instruction, not an emphasis on one. Course credit is payment for taking part, not a motivator, and nothing is won or lost by performance. |
| Phases | none | none | inferred | The task is a single 4-min run with nothing learned and tested in separate phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers (e.g., 4753 and 17, 3141 and 42, etc.)."<br>The two numbers are given orally; nothing else is presented. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a> | numbers | stated | Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers (e.g., 4753 and 17, 3141 and 42, etc.)."<br>The stimulus is two spoken numbers, a 4-digit number to start from and a 2-digit number to subtract, given once at the start of the trial. Nothing more is presented while the participant subtracts. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a> | open (not compared) | inferred | Section 3.1, Experiment Design: "Mental arithmetic performance is considered as a standardized stress-inducing experimental protocol [19,20]."<br>Section 3.1, Experiment Design: "Intensive mental load is accompanied by a change in the emotional background when the subject makes additional effort to resolve tasks, so one can talk about evoked emotions in this case."<br>The authors present serial subtraction as a stress-inducing procedure and say it evokes emotions, and emotion_induction names a stress procedure during the task. The stress here comes from the task itself; no audience, time pressure or negative feedback is added, and no emotional state was measured, so this rests on the authors' framing. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-examiner">examiner</a> | examiner | assumed | Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers"<br>Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction."<br>The numbers are given orally and the result is reported, with no keys, screen or microphone mentioned. That a person spoke the numbers and took the answer is assumed; the paper does not say who did, or whether the result was spoken. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Table 1: "Subjects and population data."<br>Section 3.2, Participants: "aged 18 to 26 years (Mage = 18.6 years, standard deviation (SD) = 0.87 years)"<br>University students. Table 1 gives the age of each of the 36 kept: 19 are 16 or 17, the rest 18 to 26. The text says 18 to 26, mean 18.6, which the table contradicts; the table is the per-subject record of those kept. |

### Settings and material

**Material:** A spoken subtraction problem: a 4-digit starting number and a 2-digit number to subtract repeatedly (for example 4753 and 17, or 3141 and 42).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 (first 1 min stored) | min | stated | Section 3.1, Experiment Design: "Then the participants performed a mental arithmetic task ... for 4 min."<br>Section 2.2, EEG Selection: "Every recording includes separate artifact-free EEG segments of 180 s for resting state and 60 s for mental counting." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 1 | problem per participant | inferred | Section 3.3, Good/Bad Counters Selection: "For each participant, a mental arithmetic score was obtained by subtracting the last number reached from the initial 4-digit number."<br>A single initial number and a single last number per participant means one problem worked on for the whole 4 min. The paper's 'Each trial' in Section 3.1 is read as this one run. |
| <a href="../tasks/vocabulary.html#setting-problem-size">problem size</a> | 4-digit minuend, 2-digit subtrahend | digits | stated | Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers (e.g., 4753 and 17, 3141 and 42, etc.)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the experiment the participant is told to count mentally, without speaking or moving the fingers, accurately and quickly, at a pace of their own choosing. | stated | Section 3.1, Experiment Design: "participants were asked to count mentally without speaking or using finger movements, accurately and quickly, in the rhythm they had determined." |
| 2 | Sitting in a dark soundproof chamber, reclining in an armchair, the participant is told a 4-digit number and a 2-digit number. | stated | Section 3.1, Experiment Design: "During EEG recording, the participants sat in a dark soundproof chamber, comfortably reclined in an armchair."<br>Section 3.1, Experiment Design: "Each trial started with the oral communication of the 4-digit (minuend) and 2-digit (subtrahend) numbers" |
| 3 | For 4 min the participant silently subtracts the 2-digit number from the running result again and again. | stated | Section 3.1, Experiment Design: "Arithmetic tasks in this study involved the serial subtraction of two numbers."<br>Section 3.1, Experiment Design: "Then the participants performed a mental arithmetic task ... for 4 min." |
| 4 | At the end the participant reports the number reached. | stated | Section 3.3, Good/Bad Counters Selection: "After the completion of the arithmetic task execution, the subject reported the result of the subtraction." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Problem: the starting number and the number subtracted differ between participants (examples 4753 and 17, 3141 and 42) | inferred | Section 3.1, Experiment Design: "(e.g., 4753 and 17, 3141 and 42, etc.)"<br>The examples show that more than one problem was used. How problems were assigned, and whether this was meant as a manipulation, is not stated. |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of subtractions: the starting number minus the reported result, divided by the subtrahend (a non-integer marks an error) | stated | Section 2.3, Characteristics of Participating Subjects: "is the difference between the initial 4-digit number and the subtraction result, divided by the subtrahend. Note that if the calculation was inaccurate for a particular subject, the corresponding value is not an integer." |
| Accuracy of the reported result (exact multiple of the subtrahend; engaged if within 20% of the correct value) | stated | Section 3.3, Good/Bad Counters Selection: "The task performance was considered accurate if the score was an exact multiple of a corresponding 2-digit subtrahend."<br>Section 3.3, Good/Bad Counters Selection: "concluded that the participant had successfully engaged in the task if their reported result did not differ by more than 20% from the correct value." |
| Group: good counters (G) or bad counters (B), split by the number of operations per minute | stated | Section 3.3, Good/Bad Counters Selection: "Based on the number of arithmetic operations per minute, we divided the sample (36 subjects) into two groups" |
| EEG during the task compared with the rest EEG: power spectra, coherence and detrended fluctuation analysis | stated | Section 1, Summary: "of the EEG during cognitive activity and to compare the result to the data provided by conventional methods, such as Fourier power spectral density mapping and coherence."<br>This is the stated aim of collecting the data; the data descriptor reports no EEG results. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Mathematical reasoning](../processes/reasoning_and_problem_solving.md#hed-mathematical-reasoning) | coder | Repeated subtraction of multi-digit numbers is numerical manipulation. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | coder | The running result has to be held and replaced after each subtraction, with no external record. |
| [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation) | authors | Section 3.1, Experiment Design: "Intensive mental load is accompanied by a change in the emotional background when the subject makes additional effort to resolve tasks"<br>The authors frame the task as cognitive workload and speak of the effort it calls for, and group participants by how difficult they found it. |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | authors | Section 3.1, Experiment Design: "These periods were selected since the task performance strategy is being formed simultaneously as the task is executed"<br>The authors chose the first minute because the strategy forms then, and asked about strategies afterwards. |

### Participants and recording

**Participants:** n = 36. 36 of 66 healthy right-handed students (47 women and 19 men at the start) kept after 30 were excluded for EEG artifacts. Text: aged 18 to 26, mean 18.6; Table 1 lists ages 16 to 26 for the 36. Table 1: 9 male, 27 female.

**Recorded:** EEG (Neurocom 23-channel system, 19 scalp electrodes of the 10/20 system, linked-ears reference, 500 Hz)

### Game model limits

The rules of Solve a puzzle say that the result of an operation is worked out in the head, but not that a 4-digit number and a 2-digit number are told once, or that the second is subtracted from the running result for 4 minutes at the participant's own pace; that is only in the procedure and the settings. The list of answers says that one number is given afterwards.

### Notes

Section 3.1 of the provided text extraction is unreadable (two overlapping text layers), so its content is quoted from a raw-order re-extraction of the same PDF page, added at the end of the paper's text file. Not stated: who spoke the numbers and whether the result was reported aloud; whether eyes were open or closed during the task; how problems were assigned to participants; whether the participant could keep track of anything besides the running result; whether any time cue or end signal was given. Section 3.1 says 'Each trial', but the scoring implies one problem per participant. The text gives ages 18 to 26 while Table 1 lists 16 to 26. The rest-to-task contrast is a study-level comparison, not a manipulation within this task.

## Rest with eyes closed (dataset label rest)

The participant reclines in an armchair in a dark soundproof chamber with eyes closed and tries to relax for 3 minutes.

**In the study:** The reference recording of the study, made before the arithmetic task.

**In the dataset:** [nm000109](https://nemar.org/dataexplorer/detail?dataset_id=nm000109) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes closed, 3 min, before the task block, as a baseline. Eye state and position relative to the task are among the catalog manipulations of the Rest Task, and it has no variants.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Section 3.1, Experiment Design: "participants were instructed to try to relax during the rest state"<br>Section 3.1, Experiment Design: "After 3 min of adaptation to experimental conditions, EEG registration of the rest state with closed eyes was made (over the next 3 min)."<br>Nothing is presented and nothing is reported; keeping still and relaxed with eyes closed is the whole job. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Section 2.2, EEG Selection: "Every recording includes separate artifact-free EEG segments of 180 s for resting state and 60 s for mental counting."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Rest with eyes closed is one unbroken 180-s segment with nothing presented, so there are no trials. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Section 3.2, Participants: "All volunteers participated in the study for course credits."<br>Nothing can be won or lost during rest; course credit is payment for taking part. |
| Phases | none | none | inferred | A single rest block with no phases. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Table 1: "Subjects and population data."<br>Section 3.2, Participants: "aged 18 to 26 years (Mage = 18.6 years, standard deviation (SD) = 0.87 years)"<br>The same 36 participants as the arithmetic task. Table 1 gives the age of each: 19 are 16 or 17, the rest 18 to 26. The text says 18 to 26, mean 18.6, which the table contradicts. |

### Settings and material

**Material:** None; eyes closed in a dark soundproof chamber.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 (after 3 min of adaptation); all 180 s stored | min | stated | Section 3.1, Experiment Design: "After 3 min of adaptation to experimental conditions, EEG registration of the rest state with closed eyes was made (over the next 3 min)."<br>Section 2.2, EEG Selection: "Every recording includes separate artifact-free EEG segments of 180 s for resting state and 60 s for mental counting." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the experiment the participant is told to try to relax during the rest state. | stated | Section 3.1, Experiment Design: "Prior to the experiment, participants were instructed to try to relax during the rest state" |
| 2 | The participant reclines in an armchair in a dark soundproof chamber and adapts for 3 min. | stated | Section 3.1, Experiment Design: "During EEG recording, the participants sat in a dark soundproof chamber, comfortably reclined in an armchair."<br>Section 3.1, Experiment Design: "After 3 min of adaptation to experimental conditions" |
| 3 | The participant rests with eyes closed for 3 min. | stated | Section 3.1, Experiment Design: "EEG registration of the rest state with closed eyes was made (over the next 3 min)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Background EEG as the reference for the arithmetic task: power spectra, coherence and detrended fluctuation analysis | stated | Section 1, Summary: "For comparison, the background EEG was recorded from each subject." |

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

**Participants:** n = 36. The same 36 participants as the arithmetic task.

**Recorded:** EEG (Neurocom 23-channel system, 19 scalp electrodes of the 10/20 system, linked-ears reference, 500 Hz)

### Notes

Not stated: what the participant did during the 3-min adaptation (the paper also speaks of 'the last three minutes of the rest period', which suggests adaptation and rest formed one longer period); whether the lights or the chamber changed between rest and task. The authors assign no cognitive processes to rest; the processes are those of the catalog task.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Mental serial subtraction (dataset label mentalArithmetic): 1 answers are still `assumed`
- Mental serial subtraction (dataset label mentalArithmetic): 2 differences from hedvar_mental_arithmetic__serial_subtraction
- Mental serial subtraction (dataset label mentalArithmetic):   game_answer when: 'answer_later', catalog 'answer_each_item'
- Mental serial subtraction (dataset label mentalArithmetic):   game_answer told: 'not_stated', catalog 'told_in_advance'
- Rest with eyes closed (dataset label rest): 0 differences from the base form of hedtsk_rest
