# Wang et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Wang, Y., Duan, W., Dong, D., Ding, L., &amp; Lei, X. (2022). A test-retest resting, and cognitive state EEG dataset during multiple subject-driven states. Scientific Data, 9, 566.

**Paper:** DOI [10.1038/s41597-022-01607-9](https://doi.org/10.1038/s41597-022-01607-9); [full text read](https://doi.org/10.1038/s41597-022-01607-9)

**Datasets:** NEMAR [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148); OpenNeuro [ds004148](https://openneuro.org/datasets/ds004148)

**Model file:** `data/paper_models/wang_2022_test_retest_resting.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published paper; full text extracted from the PDF, and Fig. 1 seen in the PDF. It refers to no supplement and has no figure of a single task.

**Tasks modeled:** Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed), Memory task: recalling the events of the day (dataset label memory), Music task: silent singing of favourite songs (dataset label music), Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic)

## Session structure

**First visit, time 1.** Consent and questionnaires in the testing room, then in the EEG room two rest recordings and three cognitive tasks, each followed by questionnaires.

**Order of the parts:** mixed. Methods, Testing procedure: "Participants first had a five minute of eyes-open rest EEG recording and filled in the Mini New York Cognition Questionnaire (mini NYC-Q). Then they continued to have a five minute of eyes-closed rest EEG and filled in the mini NYC-Q." Methods, Testing procedure: "Immediately after the resting-state EEG recording sessions, they filled in the Amsterdam Resting-State questionnaire 2.0 (ARSQ), Stanford Sleepiness Scale (SSS), Karolinska Sleepiness Scale (KSS), Positive and Negative Affect Schedule (PANAS)." Methods, Released EEG recordings, EEG cognitive state: "The order of the three cognitive tasks was counterbalanced during the recording." Methods, Testing procedure: "To make sure the participants were taking part in the experiment carefully, they also received relative questionnaires after each cognitive state." Methods, Testing procedure: "Similar to the resting state EEG recording sessions, participants also filled in the mini NYC-Q right after each cognitive state EEG recording session." The rest recordings and the questionnaires come in a fixed order, eyes open first, and the three cognitive tasks are counterbalanced after them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Briefing and consent | not modeled here | - |
| 2 | Demographic questions, Self-rating Anxiety Scale, Self-rating Depression Scale and Epworth Sleeping Scale | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 3 | Rest with the eyes open | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 4 | Mini New York Cognition Questionnaire on the rest with eyes open | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 12 items, each rated from 0 to 10. |
| 5 | Rest with the eyes closed | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 6 | Mini New York Cognition Questionnaire on the rest with eyes closed | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 7 | Amsterdam Resting-State Questionnaire 2.0, Stanford Sleepiness Scale, Karolinska Sleepiness Scale, and Positive and Negative Affect Schedule | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 8 | Memory task | modeled below: **Memory task: recalling the events of the day (dataset label memory)** | Five minutes; its place among the three tasks is counterbalanced. |
| 9 | Music task | modeled below: **Music task: silent singing of favourite songs (dataset label music)** | Five minutes; its place among the three tasks is counterbalanced. |
| 10 | Subtraction task | modeled below: **Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic)** | Five minutes; its place among the three tasks is counterbalanced. |
| 11 | Questionnaire that checks whether the participant stayed on the task | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. The paper does not name it or give its items. The paper does not say whether it came before or after the mini NYC-Q. |
| 12 | Mini New York Cognition Questionnaire on the task just done | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. |

**First visit, time 2.** The same EEG recordings, tasks and questionnaires again, 90 min later.

**Order of the parts:** mixed. Methods, Testing procedure: "After 90 minutes as indicated in Fig. 1, participants had the same testing procedure as time 1 in the EEG recording room." Methods, Released EEG recordings, EEG cognitive state: "The order of the three cognitive tasks was counterbalanced during the recording." The rest recordings and the questionnaires come in a fixed order, eyes open first, and the three cognitive tasks are counterbalanced after them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Rest with the eyes open | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 2 | Mini New York Cognition Questionnaire on the rest with eyes open | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 12 items, each rated from 0 to 10. |
| 3 | Rest with the eyes closed | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 4 | Mini New York Cognition Questionnaire on the rest with eyes closed | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 5 | Amsterdam Resting-State Questionnaire 2.0, Stanford Sleepiness Scale, Karolinska Sleepiness Scale, and Positive and Negative Affect Schedule | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 6 | Memory task | modeled below: **Memory task: recalling the events of the day (dataset label memory)** | Five minutes; its place among the three tasks is counterbalanced. |
| 7 | Music task | modeled below: **Music task: silent singing of favourite songs (dataset label music)** | Five minutes; its place among the three tasks is counterbalanced. |
| 8 | Subtraction task | modeled below: **Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic)** | Five minutes; its place among the three tasks is counterbalanced. |
| 9 | Questionnaire that checks whether the participant stayed on the task | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. The paper does not name it or give its items. The paper does not say whether it came before or after the mini NYC-Q. |
| 10 | Mini New York Cognition Questionnaire on the task just done | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. |

**Second visit, time 3.** One month later: a longer set of questionnaires in the testing room, then the same EEG recordings, tasks and questionnaires.

**Order of the parts:** mixed. Methods, Testing procedure: "They again filled in the Self-rating Anxiety Scale, Self-rating Depression Scale and Epworth Sleeping Scale. Different from their first lab visit, they also filled in Pittsburgh Sleep Quality Index (PSQI), Munich Chrono Type Questionnaire 2.0 (MCTQ), Reduced version of Morningness-Eveningness Questionnaire (rMEQ), Eysenck Personality Questionnaire (EPQ) and Sleep Hygiene of College Students." Methods, Released EEG recordings, EEG cognitive state: "The order of the three cognitive tasks was counterbalanced during the recording." The rest recordings and the questionnaires come in a fixed order, eyes open first, and the three cognitive tasks are counterbalanced after them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Questionnaires on anxiety, depression, daytime sleepiness, sleep quality, chronotype, personality and sleep hygiene | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | Rest with the eyes open | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 3 | Mini New York Cognition Questionnaire on the rest with eyes open | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 12 items, each rated from 0 to 10. |
| 4 | Rest with the eyes closed | modeled below: **Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)** | Five minutes. |
| 5 | Mini New York Cognition Questionnaire on the rest with eyes closed | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 6 | Amsterdam Resting-State Questionnaire 2.0, Stanford Sleepiness Scale, Karolinska Sleepiness Scale, and Positive and Negative Affect Schedule | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 7 | Memory task | modeled below: **Memory task: recalling the events of the day (dataset label memory)** | Five minutes; its place among the three tasks is counterbalanced. |
| 8 | Music task | modeled below: **Music task: silent singing of favourite songs (dataset label music)** | Five minutes; its place among the three tasks is counterbalanced. |
| 9 | Subtraction task | modeled below: **Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic)** | Five minutes; its place among the three tasks is counterbalanced. |
| 10 | Questionnaire that checks whether the participant stayed on the task | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. The paper does not name it or give its items. The paper does not say whether it came before or after the mini NYC-Q. |
| 11 | Mini New York Cognition Questionnaire on the task just done | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After every one of the three tasks. |

## Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed)

The participant sits still and relaxed for five minutes looking at a fixation point, and then for another five minutes with the eyes closed, staying awake. Nothing else is asked while the recording runs.

**In the study:** EEG recording room: the same procedure in each of the three recording sessions.

**In the dataset:** [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148) `eyesopen`, [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148) `eyesclosed`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** The Resting-State Recording of the catalog: still, relaxed and awake, eyes open on a fixation point or closed, for several minutes. It is not the Fixation Cross Block, because the recording stands in its own right and half of it has the eyes closed.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>Methods, Released EEG recordings, EEG resting state: "They needed to keep still, quiet, and relaxed as much as they can, and try to avoid blinking3 for Eyes Open (EO) session and stay awake for Eyes Closed (EC) session."<br>The participant keeps still, relaxed and awake while looking at a point or with the eyes closed. Nothing is said about where to keep attention and nothing is answered during the recording. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each eye state is one unbroken recording of five minutes. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "Every participant was compensated for participation (around 30 dollars)."<br>The only payment is for taking part in the study; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>The two eye states are conditions, not phases of learning. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>Only the fixation point is seen, and only in the eyes-open part; the eyes-closed part has nothing presented. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | inferred | Methods, Testing procedure: "Participants were instructed to sit quietly in front of the computer in a comfortable position."<br>Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>The participants sat in front of the computer, so the fixation point is taken to have been on its screen; the paper does not say so. It holds for the eyes-open part only. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Overall design: "The average age of all the participants is 20.01 years old (range 18–28) and the median is 20 years old."<br>Undergraduate students aged 18 to 28. |

### Settings and material

**Material:** A fixation point in the eyes-open part; nothing in the eyes-closed part.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min for each eye state | stated | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 3 | sessions | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in front of the computer and looks at a fixation point for five minutes, keeping still, quiet and relaxed and trying not to blink. | stated | Methods, Testing procedure: "Participants were instructed to sit quietly in front of the computer in a comfortable position."<br>Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>Methods, Released EEG recordings, EEG resting state: "They needed to keep still, quiet, and relaxed as much as they can, and try to avoid blinking3 for Eyes Open (EO) session and stay awake for Eyes Closed (EC) session." |
| 2 | The participant fills in a short questionnaire on the thoughts they had (mini NYC-Q). | stated | Methods, Testing procedure: "Participants first had a five minute of eyes-open rest EEG recording and filled in the Mini New York Cognition Questionnaire (mini NYC-Q). Then they continued to have a five minute of eyes-closed rest EEG and filled in the mini NYC-Q." |
| 3 | The participant closes the eyes for another five minutes, keeping still, quiet and relaxed and staying awake, and fills in the same questionnaire again. | stated | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)."<br>Methods, Released EEG recordings, EEG resting state: "They needed to keep still, quiet, and relaxed as much as they can, and try to avoid blinking3 for Eyes Open (EO) session and stay awake for Eyes Closed (EC) session."<br>Methods, Testing procedure: "Participants first had a five minute of eyes-open rest EEG recording and filled in the Mini New York Cognition Questionnaire (mini NYC-Q). Then they continued to have a five minute of eyes-closed rest EEG and filled in the mini NYC-Q." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open on a fixation point, closed | stated | Methods, Released EEG recordings, EEG resting state: "During resting-state EEG recording, participants were instructed to view a fixation point for five minutes (Eyes Open) and then close eyes for another five minutes (Eyes Closed)." |
| Recording session: first, 90 min later, one month later | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Power spectrum of the EEG, and alpha power at Fz, Cz and Pz, compared between the five states and the three sessions | stated | Technical Validation, Power spectrum of five states at three sessions: "we then calculated the power spectrum of each electrode using Welch’s method"<br>Technical Validation, Power spectrum of five states at three sessions: "A 3 × 5 (Experimental session [session 1, session2, session3] × state [eyes-open, eyes-closed, music, memory, subtraction]) ANOVA was conducted for the alpha power of Fz, Cz and Pz separately." |
| Ratings of the content of thought during the eyes-closed state (mini NYC-Q), compared with the subtraction state | stated | Technical Validation, mini NYC-Q: "we have plotted the evolution of the answers for the eyes-closed and subtraction states over the period of the two visits (see Fig. 5)." |
| Ratings of thought during rest on the ten dimensions of the Amsterdam Resting-State Questionnaire 2.0, compared between the three sessions | stated | Methods, Amsterdam Resting-State questionnaire (ARSQ) 2.0: "ARSQ 2.0 was presented to participants every time after they had the resting state EEG recordings."<br>Technical Validation: "we have plotted the evolution of the answers for ARSQ 2.0 over the three time points (see Fig. 4)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | authors | Technical Validation, mini NYC-Q: "There is a high variance between as well as within participants, consistent with the nature of mind wandering."<br>Also linked to the matched catalog task. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog | Linked to the Resting-State Recording of the catalog; the questionnaire after the recording has an item on thoughts about oneself. |

### Participants and recording

**Participants:** n = 60. 60 undergraduate students (32 females, 28 males; mean age 20.01, range 18-28), right-handed, with no current psychiatric or neurological disorder, no use of psychiatric drugs in the three months before the recording and no history of head trauma.

**Recorded:** EEG (63 or 64 Ag/AgCl active electrodes, extended 10-20 system, Brain Products; 500 Hz; two channels for electrooculograms; online reference FCz)

### Notes

The two eye states are one entry because the game is the same in both; they are always run in the same order, eyes open first, so eye state and order cannot be told apart. The questionnaires on the content of thought after each recording are parts of the session and not lines of the list of answers. Not stated: whether the participants knew in the first session that the questionnaire was coming, what the fixation point looked like, and whether gaze was checked.

## Memory task: recalling the events of the day (dataset label memory)

With the eyes closed, the participant silently goes back over what happened that day, from waking up until arriving at the lab, for five minutes, and starts again if they reach the end early.

**In the study:** EEG recording room: the same procedure in each of the three recording sessions.

**In the dataset:** [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148) `memory`

### Relation to the catalog

**New variant of the variant "Cue-Word Autobiographical Memory" of [Autobiographical Memory Task](../tasks/hedtsk_autobiographical_memory.md).** No catalog variation is this form. All of them give a cue for each memory and have the memory described and scored; here one instruction names a stretch of the participant's own day, the events are gone through silently for five minutes, and the paper describes no report of them. The rules of Recall from life cannot code that difference, so the relation is given for a change of job that the computed differences do not show.

The model differs from that variant on 7 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-recall-from-life">Recall from life</a> | Recall from life | stated | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics"<br>The participant is asked to remember events of their own day, which life and not the experimenter supplied. The game type allows the memory to be held in mind while the recording runs. |
| Rule: *What is the player asked to remember?* | <a href="../tasks/vocabulary.html#rule-recall-from-life-what-is-recalled-event">event</a> (default) | event | stated | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>Events of the participant's own day are asked for, not facts. |
| Rule: *Must the memory be of one particular event?* | <a href="../tasks/vocabulary.html#rule-recall-from-life-specific-event-not-required">not required</a> (default) (nearest value) | not required | stated | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>No one event at one time and place is asked for, but neither is any memory accepted: the events must come from one set stretch of the day. The value is only the nearest; the missing one is proposed in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a>** | discrete trials (differs) | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>Methods, Segmentation of EEG data: "The recorded EEG data of each experimental session was further segmented into five parts according to the markers of the onset time of the state, which is corresponding to the five states (eyes-closed, eyes-open, memory, music, and subtraction)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). One stretch of recording for the state, with no trials described. |
| Answers | no answer is asked |  | - |  |
| Answer: game answer, free response, answer each item, told in advance | **not asked** | asked (differs) | - |  |
| Answer: game answer, free response, answer each item, told in advance | **not asked** | asked (differs) | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "Every participant was compensated for participation (around 30 dollars)."<br>The only payment is for taking part in the study; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>One recording with no phases. |
| Facet: Stimulus modality | **none** | visual (differs) | inferred | Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>The eyes are closed and the paper describes nothing presented during the recording. |
| Facet: Stimulus type | **none** | words (differs) | inferred | Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>Nothing is presented during the recording; the task runs from the instruction alone. |
| Facet: Task I/O device | **none** | computer screen, microphone (differs) | - |  |
| Facet: Trial structure | **none** | self paced trials, deadline trials (differs) | - |  |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Overall design: "The average age of all the participants is 20.01 years old (range 18–28) and the median is 20 years old."<br>Undergraduate students aged 18 to 28. |

### Settings and material

**Material:** Nothing is presented; what is recalled is the participant's own day from waking to arriving at the lab.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>The length is given only through the words on what to do when a participant finishes before five minutes are over. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 3 | sessions | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is asked to recall the events of the day from waking until arriving at the lab. | stated | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab." |
| 2 | The participant closes the eyes and recalls the events for five minutes, starting again if they finish early. | inferred | Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>The five minutes are implied by the words on finishing early. |
| 3 | After the recording the participant fills in a questionnaire that checks whether they stayed on the task, and the questionnaire on the content of their thoughts (mini NYC-Q). | stated | Methods, Released EEG recordings, EEG cognitive state: "In addition, participants received corresponding questionnaires after each cognitive task state to check whether they stayed in the task state as instructed."<br>Methods, Testing procedure: "Similar to the resting state EEG recording sessions, participants also filled in the mini NYC-Q right after each cognitive state EEG recording session." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Recording session: first, 90 min later, one month later | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Power spectrum of the EEG, and alpha power at Fz, Cz and Pz, compared between the five states and the three sessions | stated | Technical Validation, Power spectrum of five states at three sessions: "we then calculated the power spectrum of each electrode using Welch’s method"<br>Technical Validation, Power spectrum of five states at three sessions: "A 3 × 5 (Experimental session [session 1, session2, session3] × state [eyes-open, eyes-closed, music, memory, subtraction]) ANOVA was conducted for the alpha power of Fz, Cz and Pz separately." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | authors | Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics"<br>Also linked to the matched catalog task. |
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | authors | Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics" |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>The events are of the participant's own life, though only hours old. |
| [Recollection](../processes/long_term_memory.md#hed-recollection) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |

### Participants and recording

**Participants:** n = 60. 60 undergraduate students (32 females, 28 males; mean age 20.01, range 18-28), right-handed, with no current psychiatric or neurological disorder, no use of psychiatric drugs in the three months before the recording and no history of head trauma.

**Recorded:** EEG (63 or 64 Ag/AgCl active electrodes, extended 10-20 system, Brain Products; 500 Hz; two channels for electrooculograms; online reference FCz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule specific_event | `set_period` | The player is told to remember what happened in a set stretch of their life, such as today, last weekend or childhood, and not any memory and not one single event. | Methods, Released EEG recordings, EEG cognitive state: "For the memory task, participants were asked to recall the events of the day from when they awoke until they arrived at the lab."<br>The two values say that one event is required or that any memory will do. The candidate cand_census__report_on_yourself__time_period_constraint (childhood, recent, specific decade) is the same idea. |

### Game model limits

The model does not say that the memories come from one set stretch of the same day, gone through in order; the value for a specific event is only the nearest one. It does not say that recalling fills five unbroken minutes from one instruction, with no cue for each memory, or that the events are only hours old.

### Notes

The list of answers is empty because the paper describes no answer about the memories. It says that participants were probed during the specific cognitive state task and gives only the subtraction task as an example, so it is unclear whether there were probes in the memory task. The questionnaire on staying on the task and the one on the content of thought come after the recording and are parts of the session. Not stated: the content of that first questionnaire, and whether the events were to be recalled in order.

## Music task: silent singing of favourite songs (dataset label music)

With the eyes closed, the participant sings favourite songs in their head, without a sound, for five minutes, repeating the song if they finish early.

**In the study:** EEG recording room: the same procedure in each of the three recording sessions.

**In the dataset:** [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148) `music`

### Relation to the catalog

**New task.** The catalog has no task of imagined singing, speech or music. Its tasks of the game type Imagine performing an action are the Motor Imagery Task and the Episodic Future Thinking Task, which imagine a movement and a future event. The nearest modeled task is the imagined speech of he_2025_vocalmind_stereotactic_eeg.json, where a shown word or sentence is imagined as said on each trial.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-imagine-action">Imagine performing an action</a> | stated | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head."<br>Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics"<br>The participant imagines an act of the voice, singing, and makes no sound; nothing is worked out and the paper describes no answer. One instruction starts five minutes of singing, with no cue for each act; the boundary of the type covers imagining kept up through a whole recording. Hold a state was set aside because it holds only rest and fixation, and a song is a run of different acts and not one state. |
| Rule: *What kind of action does the player imagine?* | <a href="../tasks/vocabulary.html#rule-imagine-action-imagined-action-speaking">speaking</a> (nearest value) | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head."<br>Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics"<br>The authors speak of singing the lyrics, so words are imagined as said. The value does not cover the melody, which is what makes it singing; the missing value is proposed in not_in_vocabulary. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>Methods, Segmentation of EEG data: "The recorded EEG data of each experimental session was further segmented into five parts according to the markers of the onset time of the state, which is corresponding to the five states (eyes-closed, eyes-open, memory, music, and subtraction)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). One stretch of recording for the state, with no trials described. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participants: "Every participant was compensated for participation (around 30 dollars)."<br>The only payment is for taking part in the study; nothing is won or lost in the task. |
| Phases | none | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head."<br>One recording with no phases. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Overall design: "The average age of all the participants is 20.01 years old (range 18–28) and the median is 20 years old."<br>Undergraduate students aged 18 to 28. |

### Settings and material

**Material:** Nothing is presented; the songs are the participant's own favourites, sung from memory.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>The length is given only through the words on what to do when a participant finishes before five minutes are over. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 3 | sessions | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is asked to sing their favourite songs in their head. | stated | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head." |
| 2 | The participant closes the eyes and sings silently for five minutes, repeating the same song if they finish early. | inferred | Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>The five minutes are implied by the words on finishing early. |
| 3 | After the recording the participant fills in a questionnaire that checks whether they stayed on the task, and the questionnaire on the content of their thoughts (mini NYC-Q). | stated | Methods, Released EEG recordings, EEG cognitive state: "In addition, participants received corresponding questionnaires after each cognitive task state to check whether they stayed in the task state as instructed."<br>Methods, Testing procedure: "Similar to the resting state EEG recording sessions, participants also filled in the mini NYC-Q right after each cognitive state EEG recording session." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Recording session: first, 90 min later, one month later | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Power spectrum of the EEG, and alpha power at Fz, Cz and Pz, compared between the five states and the three sessions | stated | Technical Validation, Power spectrum of five states at three sessions: "we then calculated the power spectrum of each electrode using Welch’s method"<br>Technical Validation, Power spectrum of five states at three sessions: "A 3 × 5 (Experimental session [session 1, session2, session3] × state [eyes-open, eyes-closed, music, memory, subtraction]) ANOVA was conducted for the alpha power of Fz, Cz and Pz separately." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | coder | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head."<br>The song and its lyrics are brought back from memory, since nothing is presented. |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | coder | Methods, Released EEG recordings, EEG cognitive state: "The present experiment consisted of three subject-driven cognitive states: retrieval of recent episodic memories, serial subtractions, and (silent) singing of music lyrics"<br>Lyrics are sung without sound; the planning of speech is engaged and its articulation is not. |

### Participants and recording

**Participants:** n = 60. 60 undergraduate students (32 females, 28 males; mean age 20.01, range 18-28), right-handed, with no current psychiatric or neurological disorder, no use of psychiatric drugs in the three months before the recording and no history of head trauma.

**Recorded:** EEG (63 or 64 Ag/AgCl active electrodes, extended 10-20 system, Brain Products; 500 Hz; two channels for electrooculograms; online reference FCz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule imagined_action | `making_or_hearing_music` | The player imagines singing, playing or hearing a tune, with or without words. | Methods, Released EEG recordings, EEG cognitive state: "For the music task, participants were asked to sing their favourite songs in their head."<br>The value speaking covers words and sounds said, and thinking covers what is neither movement nor speech; neither says that a melody is imagined. No candidate in the candidates file has the idea. |

### Game model limits

The model says that speech is imagined and not that it is sung, so the melody is lost. It does not say that the participant picks the song, that the song is a favourite, or that the singing runs for five minutes from one instruction with no cue for each act.

### Notes

The paper says both singing favourite songs in the head and silent singing of music lyrics; the second is why speaking is given and not thinking. An instruction to hear the music in the head would settle it the other way. That a favourite song is pleasant is not used in the design, so no emotional aspect is given. The paper says that participants were probed during the specific cognitive state task and gives only the subtraction task as an example, so it is unclear whether there were probes in the music task. The process list has no process for musical imagery. Not stated: how many songs were sung, and whether the same song was used in the three sessions.

## Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic)

With the eyes closed, the participant counts backwards from 5000 in steps of 7 in their head for five minutes. The participant may be stopped during the count and asked to say the number they have reached.

**In the study:** EEG recording room: the same procedure in each of the three recording sessions.

**In the dataset:** [on004148](https://nemar.org/dataexplorer/detail?dataset_id=on004148) `mathematic`

### Relation to the catalog

**Variant "Serial Subtraction" of [Mental Arithmetic Task](../tasks/hedtsk_mental_arithmetic.md).** The Serial Subtraction variation: a start number and a step are given once and the participant counts down for a block of time. There the count is said aloud and every number is heard; here the count is silent and a number is said only at a probe. That is a difference in the game's own answer, not in the rules.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-problem">Solve a puzzle</a> | Solve a puzzle | stated | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>Each number has to be worked out by subtracting from the last one; the definition sends a count worked out in the head to this game and not to Imagine performing an action. |
| Rule: *What does the player produce?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-produced-one-answer">one answer</a> (default) | one answer | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>Each subtraction has one result, and the number reached is what is asked for. |
| Rule: *Does the player get feedback on tries before the final answer?* | <a href="../tasks/vocabulary.html#rule-solve-problem-attempts-single-attempt">single attempt</a> (default) | single attempt | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>The participant is not described as being told whether a number is right, so there are no tries with feedback. |
| Rule: *Does the problem stay in front of the player?* | <a href="../tasks/vocabulary.html#rule-solve-problem-problem-in-view-held-in-mind">held in mind</a> | held in mind | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>The start and the step are given once, the eyes are closed, and the running number has to be kept in mind. |
| Rule: *What must the player find?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-worked-out-result-of-operations">result of operations</a> | result of operations | stated | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>Repeated subtraction, an operation the participant already knows. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>Methods, Segmentation of EEG data: "The recorded EEG data of each experimental session was further segmented into five parts according to the markers of the onset time of the state, which is corresponding to the five states (eyes-closed, eyes-open, memory, music, and subtraction)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). One run of counting with no trials; a probe can pause it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>The participant says the number reached. That is the result of the game itself and not an answer beyond it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | **<a href="../tasks/vocabulary.html#answer-when-answer-when-probed">answer when probed</a>** | answer each item (differs) | stated | Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>The count is paused during the run and the current number is asked for. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | **<a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a>** | told in advance (differs) | inferred | Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>The paper does not say whether the participants knew beforehand that they could be stopped. From the second session on they would have known. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The number reached so far, said aloud when the count is paused; the numbers in between are not reported. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "Every participant was compensated for participation (around 30 dollars)."<br>The only payment is for taking part in the study; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>One recording with no phases. |
| Facet: Stimulus modality | **none** | auditory (differs) | assumed | The paper does not say whether the start number and the step were spoken or shown; during the count the eyes are closed and nothing is presented. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a> | numbers | inferred | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>The start number and the step are the material of the task, given once before the count. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-examiner">examiner</a> | examiner | assumed | Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>Someone stops the count and hears the number; the paper does not say who asks or whether a microphone or an intercom is between them. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Overall design: "The average age of all the participants is 20.01 years old (range 18–28) and the median is 20 years old."<br>Undergraduate students aged 18 to 28. |

### Settings and material

**Material:** The start number 5000 and the step 7, given once; no problems are presented after that.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 5 | min | inferred | Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>The length is given only through the words on what to do when a participant finishes before five minutes are over. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 3 | sessions | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |
| <a href="../tasks/vocabulary.html#setting-problem-size">problem size</a> | start 5000, step 7 | - | stated | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is asked to count backwards from 5000 by 7s. | stated | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s." |
| 2 | The participant closes the eyes and counts in their head for five minutes, starting again if they finish early. | inferred | Methods, Released EEG recordings, EEG cognitive state: "Participants were instructed to keep their eyes closed during each of the self-driven cognitive states."<br>Methods, Released EEG recordings, EEG cognitive state: "They could repeat the task (e.g., they should sing the same song repeatedly in their head) for multiple times if they finished with less than five minutes."<br>Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)."<br>That the count is silent follows from the need to stop the participant to hear the current number; the five minutes are implied by the words on finishing early. |
| 3 | During the count the participant is stopped and says the current number. | stated | Methods, Testing procedure: "Moreover, they would have got probed during the specific cognitive state task (e.g., pause and let them say the current number in the Subtraction task)." |
| 4 | After the recording the participant fills in a questionnaire that checks whether they stayed on the task, and the questionnaire on the content of their thoughts (mini NYC-Q). | stated | Methods, Released EEG recordings, EEG cognitive state: "In addition, participants received corresponding questionnaires after each cognitive task state to check whether they stayed in the task state as instructed."<br>Methods, Testing procedure: "Similar to the resting state EEG recording sessions, participants also filled in the mini NYC-Q right after each cognitive state EEG recording session." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Recording session: first, 90 min later, one month later | stated | Methods, Overall design: "The dataset includes electroencephalogram (EEG) data from 60 participants with all three recording sessions, including the present (session 1), 90 min later (session 2), and one month later (session 3)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Power spectrum of the EEG, and alpha power at Fz, Cz and Pz, compared between the five states and the three sessions | stated | Technical Validation, Power spectrum of five states at three sessions: "we then calculated the power spectrum of each electrode using Welch’s method"<br>Technical Validation, Power spectrum of five states at three sessions: "A 3 × 5 (Experimental session [session 1, session2, session3] × state [eyes-open, eyes-closed, music, memory, subtraction]) ANOVA was conducted for the alpha power of Fz, Cz and Pz separately." |
| Ratings of the content of thought during the subtraction state (mini NYC-Q), compared with the eyes-closed state | stated | Technical Validation, mini NYC-Q: "we have plotted the evolution of the answers for the eyes-closed and subtraction states over the period of the two visits (see Fig. 5)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Mathematical reasoning](../processes/reasoning_and_problem_solving.md#hed-mathematical-reasoning) | coder | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>Repeated subtraction of numbers. |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | catalog |  |
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog | Methods, Released EEG recordings, EEG cognitive state: "For the subtraction task, participants were asked to count backwards from 5000 by 7s."<br>The running number is replaced after each step. |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | catalog |  |

### Participants and recording

**Participants:** n = 60. 60 undergraduate students (32 females, 28 males; mean age 20.01, range 18-28), right-handed, with no current psychiatric or neurological disorder, no use of psychiatric drugs in the three months before the recording and no history of head trauma.

**Recorded:** EEG (63 or 64 Ag/AgCl active electrodes, extended 10-20 system, Brain Products; 500 Hz; two channels for electrooculograms; online reference FCz)

### Game model limits

The rules of Solve a puzzle do not say that each result is the start of the next problem, or that the count goes on for five minutes; that is only in the procedure and the settings. The list of answers says that a number is given at a probe, but nowhere that the steps in between are silent.

### Notes

Not stated: how often and when the count was paused, whether the numbers given were checked or scored, whether the time of a probe was marked or cut out of the EEG, and whether speed or accuracy was asked for. The paper reports no behavioural result of the count.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed): 1 answers are still `assumed`
- Resting state with eyes open and eyes closed (dataset labels eyesopen, eyesclosed): 0 differences from the base form of hedtsk_rest
- Memory task: recalling the events of the day (dataset label memory): 2 answers are still `assumed`
- Memory task: recalling the events of the day (dataset label memory): 1 answers use the nearest value
- Memory task: recalling the events of the day (dataset label memory): 7 differences from hedvar_autobiographical_memory__original_form
- Memory task: recalling the events of the day (dataset label memory):   rule temporal_structure: 'continuous', catalog 'discrete_trials'
- Memory task: recalling the events of the day (dataset label memory):   game_answer free_response(answer_each_item, told_in_advance): not asked, catalog 'asked'
- Memory task: recalling the events of the day (dataset label memory):   game_answer free_response(answer_each_item, told_in_advance): not asked, catalog 'asked'
- Memory task: recalling the events of the day (dataset label memory):   facet stimulus_modality: [], catalog ['visual']
- Memory task: recalling the events of the day (dataset label memory):   facet stimulus_type: [], catalog ['words']
- Memory task: recalling the events of the day (dataset label memory):   facet task_io_device: [], catalog ['computer_screen', 'microphone']
- Memory task: recalling the events of the day (dataset label memory):   facet trial_structure: [], catalog ['deadline_trials', 'self_paced_trials']
- Music task: silent singing of favourite songs (dataset label music): 2 answers are still `assumed`
- Music task: silent singing of favourite songs (dataset label music): 1 answers use the nearest value
- Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic): 4 answers are still `assumed`
- Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic): 3 differences from hedvar_mental_arithmetic__serial_subtraction
- Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic):   game_answer when: 'answer_when_probed', catalog 'answer_each_item'
- Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic):   game_answer told: 'not_stated', catalog 'told_in_advance'
- Subtraction task: counting backwards from 5000 by 7s (dataset label mathematic):   facet stimulus_modality: [], catalog ['auditory']
