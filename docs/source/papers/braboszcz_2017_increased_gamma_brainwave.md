# Braboszcz et al. (2017)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Braboszcz, C., Cahn, B. R., Levy, J., Fernandez, M., &amp; Delorme, A. (2017). Increased gamma brainwave amplitude compared to control in three different meditation traditions. PLoS ONE, 12(1), e0170647.

**Paper:** DOI [10.1371/journal.pone.0170647](https://doi.org/10.1371/journal.pone.0170647); [full text read](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0170647)

**Datasets:** NEMAR [on003969](https://nemar.org/dataexplorer/detail?dataset_id=on003969); OpenNeuro [ds003969](https://openneuro.org/datasets/ds003969)

**Model file:** `data/paper_models/braboszcz_2017_increased_gamma_brainwave.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF. The paper has no methods supplement.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on003969 (OpenNeuro ds003969): setting and block structure. The mirror holds no task events sidecar.

**Tasks modeled:** Meditation block (MED), Instructed mind wandering block (IMW)

## Session structure

**practice visit.** The day before the recording, participants visited the experimental room and practised the two tasks for 10 minutes. Controls also asked questions about the breath practice and did it for 5 minutes before starting the experiment; the paper does not say whether this is the same practice.

**Order of the parts:** not stated. Materials and Methods, Procedure: "The day preceding the study, participants were invited to visit the experimental room to practice the tasks for 10 minutes (5 minutes instructed mind-wandering and 5 minutes meditation)." Materials and Methods, Meditation practice, Control subjects: "They were allowed to ask questions about the practice and performed the task for 5 minutes to ensure understanding of the instructions prior to starting the experiment." The order of the two practice parts is not given.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice of instructed mind wandering | modeled below: **Instructed mind wandering block (IMW)** | 5 minutes. |
| 2 | practice of meditation (breath focus for controls) | modeled below: **Meditation block (MED)** | 5 minutes. |

**recording session.** One EEG session with eyes closed in a dark, soundproof room. A questionnaire on habitual meditative state is given before the experiment (the paper does not say whether on this day or at the practice visit); then the meditation and instructed mind wandering blocks, 20 minutes each, in counterbalanced order, each followed by a questionnaire on the block just finished and a break to stand and walk; then auditory and visual tasks that the paper does not report. Meditators were asked not to meditate before coming in that day.

**Order of the parts:** counterbalanced. Materials and Methods, Psychometric data collection: "Subjective psychometric data were collected both prior to the experiment and at the end of each block." Materials and Methods, Psychometric data collection: "The same questionnaire was given prior to the experiment to assess the habitual quality of participants meditative state." Materials and Methods, Procedure: "Immediately after each session, participants completed a questionnaire to assess the subjective characteristics of their mental state during the session" Materials and Methods, Procedure: "and were allowed to stand up, stretch and walk around." Materials and Methods, Procedure: "The order of the sessions was counterbalanced between participants to prevent any order effects." Materials and Methods, Participants: "In each groups, 8 of the subjects performed the mind-wandering task first and 8 subjects performed the meditation task first." Materials and Methods, Procedure: "after the instructed mind-wandering and meditation blocks, participants were presented with a diverse set of auditory and visual tasks" Materials and Methods, Procedure: "Participants entering the study as meditators were asked to avoid meditating before coming to the laboratory on the day of the experiment." README: "Half of the participants start with a meditation block, and half of them start with a thinking block." (source: dataset readme) Only the order of the two blocks is counterbalanced, with 8 of the 16 in each group taking each order; the questionnaires and the later tasks are fixed in place around them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | questionnaire on habitual meditation depth, thought density, relaxation and hindrance | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Before the blocks; the paper does not say whether on the recording day or at the practice visit. Controls could not rate habitual meditation depth (NA in Table 2). |
| 2 | meditation block | modeled below: **Meditation block (MED)** | 20 minutes; first for half the participants. |
| 3 | questionnaire on the block just finished, then a break to stand and walk | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After each block, at a table. |
| 4 | instructed mind wandering block | modeled below: **Instructed mind wandering block (IMW)** | 20 minutes; first for the other half. |
| 5 | questionnaire on the block just finished, then a break to stand and walk | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After each block, at a table. |
| 6 | auditory and visual tasks, not reported in this paper | not modeled here | After both blocks; not described. |

## Meditation block (MED)

With eyes closed in a dark room, the participant first pays attention to the breath for 10 minutes. Through the intercom they are then told to switch to their own meditation practice for 10 more minutes: Vipassana meditators do their usual practice (presumably scanning sensations through the body), Himalayan Yoga meditators silently repeat their mantra, Isha meditators practice Shoonya, a conscious non-doing. Controls keep attending to the breath for all 20 minutes.

**In the study:** One of the two 20-minute eyes-closed blocks of the recording session; the other is the instructed mind wandering block, and their order was counterbalanced. Four groups of 16: Vipassana, Himalayan Yoga and Isha Shoonya meditators, and controls with no meditation practice.

**In the dataset:** [on003969](https://nemar.org/dataexplorer/detail?dataset_id=on003969) (no task label)

### Relation to the catalog

**Variant "Practitioner's Own Practice" of [Meditation Task](../tasks/hedtsk_meditation.md).** The Meditation Task was added to the catalog on 2026-12-04 after this paper was modeled. The first 10 minutes (attention on the breath) are its base form; in the second 10 minutes the practitioners do the practice of their own tradition, which is this variant, while the controls keep to the breath. The authors chose a non-rest comparison because meditators slip into meditation at rest.

The model does not differ from that variant on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-monitor-self">Monitor yourself</a> | Monitor yourself | inferred | Materials and Methods, Procedure: "In the MED block, participants were first instructed to pay attention to their breathing as to prepare for their meditation practice (breath focus): they were told to focus on noticing the air flowing in and out their noses, or if this was too difficult for them, they were given the alternative of attending to the sensations of their abdomen associated with inhalation and exhalation."<br>Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Materials and Methods, Meditation practice, Control subjects: "During the meditation condition, control subjects were instructed to remain aware of their breath for the duration of the recording period."<br>The participant is told where to keep attention: on the breath for the first 10 minutes, then on the practice of their own tradition for the next 10; the control group keeps attention on the breath throughout. Nothing is presented and nothing is answered during the block. Attention kept on a signal of the participant's own body or mind, with no answer asked, is Monitor yourself (provisional ruling of 2026-12-17); hold_state with a directed attention instruction is being removed. The ratings come afterwards, in a separate questionnaire, and are extra answers. |
| Rule: *What is the player told to keep attention on?* | <a href="../tasks/vocabulary.html#rule-monitor-self-attention-on-own-practice">own practice</a> | own practice | inferred | Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Materials and Methods, Procedure: "In the MED block, participants were first instructed to pay attention to their breathing as to prepare for their meditation practice (breath focus): they were told to focus on noticing the air flowing in and out their noses, or if this was too difficult for them, they were given the alternative of attending to the sensations of their abdomen associated with inhalation and exhalation."<br>Materials and Methods, Meditation practice, Control subjects: "During the meditation condition, control subjects were instructed to remain aware of their breath for the duration of the recording period."<br>The block the paper compares is the practitioner's own practice, the 10 minutes after the breath focus; the catalog variant matched to this entry is the Practitioner's Own Practice. The first 10 minutes are attention on the breath (a bodily signal) for every participant, and the control group keeps to the breath for all 20 minutes, so the value describes the practitioner groups in the second half of the block and not the whole entry. |
| Rule: *What answer about the signal is the player asked for?* | <a href="../tasks/vocabulary.html#rule-monitor-self-answer-asked-none">none</a> (default) | none | stated | Materials and Methods, Procedure: "In the MED block, participants were first instructed to pay attention to their breathing as to prepare for their meditation practice (breath focus): they were told to focus on noticing the air flowing in and out their noses, or if this was too difficult for them, they were given the alternative of attending to the sensations of their abdomen associated with inhalation and exhalation."<br>Nothing is asked of the participant during the block; ratings of the block come in a questionnaire afterwards. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and Methods, Participants: "Subjects which lived close to the Institute received about 10 US dollars (500 Rupees) as compensation"<br>Nothing is won or lost during the block. The payment is for taking part in the study, which is not a motivator. |
| Phases | none | none | inferred | Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>The breath-focus and meditation sub-blocks are two instructed states, not phases of learning, extinction, transfer, devaluation, test, calibration or closed-loop use. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | inferred | Materials and Methods, Procedure: "Participants performed two sessions of 20 minutes, one of “Meditation” (MED) and the other one of “Instructed Mind Wandering” (IMW)."<br>Materials and Methods, Data processing and artifact rejection: "For each subject and each of the 2 conditions meditation practice (MED) and instructed mind wandering (IMW), we applied a spectral decomposition to the continuous data of each channel."<br>Each block is one unbroken 20-minute recording with no trials, analysed as continuous data. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> (nearest value) | not a catalog facet | inferred | Table 1<br>Materials and Methods, Participants: "Following this matching procedure we obtained 4 groups of 16 subjects each."<br>Materials and Methods, Participants: "We collected data on 20 meditators from the Vipassana tradition, 27 meditators from Himalayan Yoga Tradition, 20 meditators from Isha Shoonya Yoga tradition and 32 controls."<br>Table 1 gives group mean ages of 40 to 49 years with standard deviations of 10 to 15, so most participants are adults of 31 to 59; the range is not given, and some were probably younger or older. Three of the four groups are long-term meditation practitioners selected for their years of practice, and the control group was selected for having no practice. The vocabulary has no value for a group defined by expertise, so adults is the nearest value; see not_in_vocabulary. |

### Settings and material

**Material:** None presented: eyes closed in a dark, soundproof room; spoken instructions over an intercom at the start and after 10 minutes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (10 of breath focus, then 10 of tradition-specific meditation; controls 20 of breath focus) | minutes | stated | Materials and Methods, Procedure: "Participants performed two sessions of 20 minutes, one of “Meditation” (MED) and the other one of “Instructed Mind Wandering” (IMW)."<br>Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Fig 2 caption: "Control subjects practiced breath watching throughout the whole MED block." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits on a blanket on the floor or on a chair, as preferred, with eyes closed; the room lights are off. | stated | Materials and Methods, Procedure: "Participants sat either on a blanket on the floor or on a chair for both experimental periods depending on their personal preference."<br>Materials and Methods, Procedure: "They were asked to keep their eyes closed and all lighting in the room was turned off during data collection." |
| 2 | For the first 10 minutes the participant pays attention to the breath: the air flowing in and out of the nose, or, if that is too hard, the sensations of the abdomen during inhalation and exhalation. | stated | Materials and Methods, Procedure: "In the MED block, participants were first instructed to pay attention to their breathing as to prepare for their meditation practice (breath focus): they were told to focus on noticing the air flowing in and out their noses, or if this was too difficult for them, they were given the alternative of attending to the sensations of their abdomen associated with inhalation and exhalation." |
| 3 | After 10 minutes the experimenter tells the participant over the intercom to do their regular meditation practice for the remaining 10 minutes: Himalayan Yoga meditators silently repeat their mantra with or without breath awareness, and Isha meditators practice Shoonya meditation. | stated | Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Materials and Methods, Meditation practice, Himalayan Yoga tradition: "For this specific experiment, Himalayan Yoga meditators mentally repeated their Mantra with or without awareness of the breath."<br>Materials and Methods, Meditation practice, Isha Yoga tradition: "For the purpose of the experiment, Isha meditators were asked to practice Shoonya meditation." |
| 4 | Vipassana meditators do their regular practice in the same 10 minutes, which is taken to be scanning sensations through the body. | inferred | Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Materials and Methods, Meditation practice, Vipassana meditation: "The main practice of Vipassana consists in mentally scanning one by one each body part and feeling the sensations in each of these body parts."<br>The paper says what the Himalayan Yoga and Isha meditators did for this experiment, but for Vipassana it gives only the general instruction to do their regular practice and a description of the tradition's main practice. The body scan is inferred from the two together. |
| 5 | Control participants keep attending to the breath for the whole 20 minutes, bringing the mind back to the breath when it wanders. | stated | Materials and Methods, Meditation practice, Control subjects: "During the meditation condition, control subjects were instructed to remain aware of their breath for the duration of the recording period."<br>Materials and Methods, Meditation practice, Control subjects: "keep paying attention to the sensations of the breath, both of the inhalation and the exhalation. If your mind starts to wander, please bring it back to your breath."<br>Fig 2 caption: "Control subjects practiced breath watching throughout the whole MED block." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Group (between participants): Vipassana, Himalayan Yoga, Isha Shoonya meditators, controls with no meditation practice | stated | Materials and Methods, Participants: "Following this matching procedure we obtained 4 groups of 16 subjects each."<br>Materials and Methods, Participants: "Control subjects were chosen for inclusion in this study based on age and gender and their absence of a meditation practice." |
| Sub-block within the block: breath focus (first 10 minutes), tradition-specific meditation (last 10 minutes; breath focus again for controls) | stated | Materials and Methods, Procedure: "After 10 minutes participants were told ... to practice their regular meditation practices for the remaining 10 minutes"<br>Results, Gamma frequency band activity: "Specific effects of the different meditation practices were investigated by comparing the first 10 minutes of the meditation block in which participants practiced focusing on the breath with the last 10 minutes of the meditation block" |
| Condition: this block versus the instructed mind wandering block (within participants, order counterbalanced) | stated | Fig 2 caption: "When analyzing the data we compared the last 10 minutes of the MED block to the last 10 minutes of the IMW block."<br>Materials and Methods, Procedure: "The order of the sessions was counterbalanced between participants to prevent any order effects." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG spectral power, chiefly 60-110 Hz gamma over parieto-occipital electrodes and 7-11 Hz alpha, in the last 10 minutes (and in the breath-focus first 10 minutes for the meditators) | stated | Abstract: "All meditators showed higher parieto-occipital 60–110 Hz gamma amplitude than control subjects as a trait effect observed during meditation and when considering meditation and IMW periods together."<br>Abstract: "In addition, we observed higher 7–11 Hz alpha activity in the Vipassana group compared to all the other groups during both meditation and instructed mind wandering"<br>Results, Gamma frequency band activity: "Specific effects of the different meditation practices were investigated by comparing the first 10 minutes of the meditation block in which participants practiced focusing on the breath with the last 10 minutes of the meditation block" |
| Ratings after the block: depth of meditation and thought density on 10-point scales, and MEDEQ relaxation and hindrance items on 1 to 4 scales (collected in the questionnaire that follows the block; depth of meditation by the meditators only, controls could not answer it) | stated | Materials and Methods, Psychometric data collection: "We used 10-points scale to assess depth of the meditation (1: not deep at all, 10: deepest) and thought density (1: lot of space between occurrence of thoughts, 10: thoughts were frequent and overlapping)."<br>Materials and Methods, Psychometric data collection: "subjects had to rate on a 1 to 4 scale (1: not all, 4: very much) relaxation and hindrance items extracted from the Meditation Depth Questionnaire"<br>Results, Demographic and psychometric data: "Note that the control group could not answer these questions since they did not have meditation practice to refer to." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Introduction: "Granted the growing understanding that meditative practices involve the active engagement of attentional processes"<br>The authors say meditation engages attentional processes; keeping attention on the breath, a mantra or body sensations for 10 to 20 minutes is sustained attention. |
| [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness) | coder | Materials and Methods, Procedure: "In the MED block, participants were first instructed to pay attention to their breathing as to prepare for their meditation practice (breath focus): they were told to focus on noticing the air flowing in and out their noses, or if this was too difficult for them, they were given the alternative of attending to the sensations of their abdomen associated with inhalation and exhalation."<br>Materials and Methods, Meditation practice, Vipassana meditation: "The main practice of Vipassana consists in mentally scanning one by one each body part and feeling the sensations in each of these body parts."<br>Breath focus and Vipassana body scanning direct attention to bodily sensations. |
| [Attentional awareness](../processes/awareness_agency_and_metacognition.md#hed-attentional-awareness) | coder | Materials and Methods, Meditation practice, Control subjects: "keep paying attention to the sensations of the breath, both of the inhalation and the exhalation. If your mind starts to wander, please bring it back to your breath."<br>The instruction to notice when the mind wanders and bring it back to the breath requires awareness of where attention is. |

### Participants and recording

**Participants:** n = 64. Four groups of 16 matched on age and gender, drawn from 20 Vipassana, 27 Himalayan Yoga and 20 Isha Shoonya meditators and 32 controls; group mean ages 40 to 49 (Table 1). Recorded at the Meditation Research Institute, Rishikesh, India.

**Recorded:** EEG (64 scalp channels, Biosemi Active-Two, 1024 Hz), EOG and mastoids (external electrodes)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet population | `expert_practitioners` | A version run with people selected for long practice of a skill, here thousands of hours of meditation in a named tradition, compared with novices of the same age. The population facet has only age, clinical and language groups. | Materials and Methods, Participants: "We collected data on 20 meditators from the Vipassana tradition, 27 meditators from Himalayan Yoga Tradition, 20 meditators from Isha Shoonya Yoga tradition and 32 controls."<br>Table 1 |

### Game model limits

The model does not say that the participants are long-term practitioners of a named tradition, with thousands of hours of practice, compared with controls who have none; adults is only the nearest age value (a proposed population value, expert_practitioners). Hold a state has no rule answers, so the switch after 10 minutes from the breath to the practice of the participant's own tradition is only in the procedure and the phases.

### Notes

The paper does not give the exact instructions for the tradition-specific meditation, the age range, or what was said over the intercom beyond its content. Whether participants were told to keep still or to stay awake is not stated. The dataset README describes the session as four blocks with a breath counting meditation first, where the paper describes two 20-minute blocks with breath focus (noticing the breath, not counting) in the first 10 minutes; the paper is followed. The dataset lists 98 participants, including 4 in a group labeled tm that the paper does not mention; the paper analyzes 64.

## Instructed mind wandering block (IMW)

With eyes closed in a dark room, the participant spends 20 minutes deliberately remembering everyday events of their own life, from childhood to the recent past, avoiding emotionally charged ones. After 10 minutes they are told over the intercom to carry on. Nothing is said or reported during the block.

**In the study:** The control block of the recording session: 20 minutes, eyes closed, order counterbalanced with the meditation block. The dataset calls it the thinking block.

**In the dataset:** [on003969](https://nemar.org/dataexplorer/detail?dataset_id=on003969) (no task label)

### Relation to the catalog

**New variant of [Autobiographical Memory Task](../tasks/hedtsk_autobiographical_memory.md).** Recoded 2026-12-17 (provisional). The participant is told to remember events from their own life and nothing is described or scored, so the game is Recall from life, the game of hedtsk_autobiographical_memory, with the memory held in mind while the recording runs. The relation was before: new_variant of hedtsk_rest, for rest with the eyes closed in which the content of thought is instructed (the catalog Rest Task lists an instruction to let the mind wander as a manipulation, but here the recall is directed, and the authors chose it because plain rest instructions let meditators slip into meditation). It no longer holds, because Rest is hold_state and this entry is recall_from_life. Not the cued, described form of hedtsk_autobiographical_memory: here no cue is given and nothing is reported. The relation stays new_variant for a change of job that the rules of Recall from life cannot code: the catalog task gives a cue and has the participant describe the memory, which is scored, while here no cue is given, the memories are only held in mind for 20 minutes, and nothing is described or scored.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-recall-from-life">Recall from life</a> | Recall from life | inferred | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>Materials and Methods, Procedure: "They were explicitly told to avoid remembering emotionally charged events."<br>Materials and Methods, Procedure: "They were given a list of potential events to remember before the recording session as examples (the list involved daily childhood life, travels, etc.)."<br>The participant is told to remember events from their own life, from childhood to the recent past, for the whole block; nothing is said or reported while the recording runs. Remembering an event of the participant's own life is Recall from life (provisional ruling of 2026-12-17), and the game type allows the memory to be held in mind while the recording runs. The paper reads the block as a control state of mind wandering, but what the participant is told to do decides the game; the hint that this is Monitor yourself was set aside because the participant is not told to attend to a signal and bring attention back, but to remember events. The earlier choice, hold_state with a directed attention instruction, is being removed. |
| Rule: *What is the player asked to remember?* | <a href="../tasks/vocabulary.html#rule-recall-from-life-what-is-recalled-event">event</a> (default) | event | stated | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>The participants were told to remember autobiographical events; facts about their life are not mentioned. |
| Rule: *Must the memory be of one particular event?* | <a href="../tasks/vocabulary.html#rule-recall-from-life-specific-event-not-required">not required</a> (default) | not required | inferred | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>Materials and Methods, Procedure: "They were given a list of potential events to remember before the recording session as examples (the list involved daily childhood life, travels, etc.)."<br>The participant is told to remember events over a period of life, with examples such as daily childhood life and travels, and not one event at a particular time and place; any memory of the right kind is accepted. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and Methods, Participants: "Subjects which lived close to the Institute received about 10 US dollars (500 Rupees) as compensation"<br>Nothing is won or lost during the block. The payment is for taking part in the study, which is not a motivator. |
| Phases | none | none | inferred | Materials and Methods, Procedure: "after the first 10 minutes participants were told ... to continue doing the instructed mind wandering task for the next 10 minutes."<br>The two 10-minute halves have the same instruction; there are no phases. |
| Facet: Stimulus modality | **none** | visual (differs) | inferred | Materials and Methods, Procedure: "They were asked to keep their eyes closed and all lighting in the room was turned off during data collection."<br>Materials and Methods, Procedure: "An intercom allowed communication between the experimental and the recording room."<br>Nothing is presented for the participant to process: eyes are closed in a dark room. The only thing heard is the spoken instruction over the intercom at the start and after 10 minutes, which is an instruction, not a stimulus. |
| Facet: Stimulus type | **none** | words (differs) | inferred | Materials and Methods, Procedure: "They were asked to keep their eyes closed and all lighting in the room was turned off during data collection."<br>Nothing is presented for the participant to process: eyes are closed in a dark room. The only thing heard is the spoken instruction over the intercom at the start and after 10 minutes, which is an instruction, not a stimulus. |
| Facet: Task I/O device | **none** | computer screen, microphone (differs) | inferred | Materials and Methods, Procedure: "An intercom allowed communication between the experimental and the recording room."<br>No response is made, so no response device is used. The intercom carries spoken instructions from the experimenter; it is not a task device in the vocabulary's sense, and how the sound was played in the recording room is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>** | self paced trials, deadline trials (differs) | inferred | Materials and Methods, Procedure: "Participants performed two sessions of 20 minutes, one of “Meditation” (MED) and the other one of “Instructed Mind Wandering” (IMW)."<br>Materials and Methods, Data processing and artifact rejection: "For each subject and each of the 2 conditions meditation practice (MED) and instructed mind wandering (IMW), we applied a spectral decomposition to the continuous data of each channel."<br>Each block is one unbroken 20-minute recording with no trials, analysed as continuous data. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> (nearest value) | not a catalog facet | inferred | Table 1<br>Materials and Methods, Participants: "Following this matching procedure we obtained 4 groups of 16 subjects each."<br>Materials and Methods, Participants: "We collected data on 20 meditators from the Vipassana tradition, 27 meditators from Himalayan Yoga Tradition, 20 meditators from Isha Shoonya Yoga tradition and 32 controls."<br>Table 1 gives group mean ages of 40 to 49 years with standard deviations of 10 to 15, so most participants are adults of 31 to 59; the range is not given, and some were probably younger or older. Three of the four groups are long-term meditation practitioners selected for their years of practice, and the control group was selected for having no practice. The vocabulary has no value for a group defined by expertise, so adults is the nearest value; see not_in_vocabulary. |

### Settings and material

**Material:** None presented during the block; beforehand the participant is given a list of example events to remember, such as daily childhood life and travels.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 20 (two halves of 10, with the same instruction) | minutes | stated | Materials and Methods, Procedure: "Participants performed two sessions of 20 minutes, one of “Meditation” (MED) and the other one of “Instructed Mind Wandering” (IMW)."<br>Materials and Methods, Procedure: "after the first 10 minutes participants were told ... to continue doing the instructed mind wandering task for the next 10 minutes."<br>Materials and Methods, Statistics: "During both the instructed mind wandering and the meditation block, our subjects had to sit for 20 minutes, which were decomposed into 2 sub-blocks of 10 minutes each." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the recording the participant is given a list of example events to remember, such as daily childhood life and travels. | stated | Materials and Methods, Procedure: "They were given a list of potential events to remember before the recording session as examples (the list involved daily childhood life, travels, etc.)." |
| 2 | The participant sits on a blanket on the floor or on a chair, as preferred, with eyes closed; the room lights are off. | stated | Materials and Methods, Procedure: "Participants sat either on a blanket on the floor or on a chair for both experimental periods depending on their personal preference."<br>Materials and Methods, Procedure: "They were asked to keep their eyes closed and all lighting in the room was turned off during data collection." |
| 3 | For 10 minutes the participant remembers autobiographical events, from childhood to the recent past, avoiding emotionally charged events. | stated | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>Materials and Methods, Procedure: "They were explicitly told to avoid remembering emotionally charged events." |
| 4 | After 10 minutes the experimenter tells the participant over the intercom to continue for another 10 minutes. | stated | Materials and Methods, Procedure: "after the first 10 minutes participants were told ... to continue doing the instructed mind wandering task for the next 10 minutes." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Group (between participants): Vipassana, Himalayan Yoga, Isha Shoonya meditators, controls with no meditation practice | stated | Materials and Methods, Participants: "Following this matching procedure we obtained 4 groups of 16 subjects each."<br>Materials and Methods, Participants: "Control subjects were chosen for inclusion in this study based on age and gender and their absence of a meditation practice." |
| Condition: this block versus the meditation block (within participants, order counterbalanced) | stated | Fig 2 caption: "When analyzing the data we compared the last 10 minutes of the MED block to the last 10 minutes of the IMW block."<br>Materials and Methods, Procedure: "The order of the sessions was counterbalanced between participants to prevent any order effects." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG spectral power, chiefly 60-110 Hz gamma over parieto-occipital electrodes and 7-11 Hz alpha, in the last 10 minutes | stated | Abstract: "All meditators showed higher parieto-occipital 60–110 Hz gamma amplitude than control subjects as a trait effect observed during meditation and when considering meditation and IMW periods together."<br>Abstract: "In addition, we observed higher 7–11 Hz alpha activity in the Vipassana group compared to all the other groups during both meditation and instructed mind wandering"<br>Fig 2 caption: "When analyzing the data we compared the last 10 minutes of the MED block to the last 10 minutes of the IMW block." |
| Ratings after the block: thought density on a 10-point scale and MEDEQ relaxation and hindrance items on 1 to 4 scales (collected in the questionnaire that follows the block) | stated | Materials and Methods, Psychometric data collection: "We used 10-points scale to assess depth of the meditation (1: not deep at all, 10: deepest) and thought density (1: lot of space between occurrence of thoughts, 10: thoughts were frequent and overlapping)."<br>Materials and Methods, Psychometric data collection: "subjects had to rate on a 1 to 4 scale (1: not all, 4: very much) relaxation and hindrance items extracted from the Meditation Depth Questionnaire"<br>Results, Demographic and psychometric data: "Ratings of thought density were significantly lower for all three groups after the meditation period than after the instructed mind-wandering period" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | authors | Introduction: "we incorporated an instructed mindwandering (IMW) task as a control mental state during which participants were instructed to consistently remember non-emotional autobiographical memories." |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | coder | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>Remembering events for 20 minutes is continued strategic retrieval of personal memories. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | coder | Materials and Methods, Procedure: "In the instructed mind-wandering blocks, participants were instructed to remember autobiographical events from childhood to the most recent past."<br>Discussion, Meditation state and trait effects: "During the instructed mind-wandering they are explicitly told to let their mind freely wander through their memories and autobiographical thoughts of the past."<br>The memories are of the participant's own life. The paper describes the block both ways: the Methods and Introduction describe instructed, consistent recall of autobiographical events, and the Discussion describes letting the mind wander freely through those memories. hed_mind_wandering is not listed because in either description the content of thought is set by the instruction (one's own past), so the wandering is deliberate rather than spontaneous; a coder who weighs the Discussion more heavily could add it. |

### Participants and recording

**Participants:** n = 64. The same 64 participants as the meditation block: four groups of 16 (Vipassana, Himalayan Yoga, Isha Shoonya meditators, controls); 8 in each group did this block first.

**Recorded:** EEG (64 scalp channels, Biosemi Active-Two, 1024 Hz), EOG and mastoids (external electrodes)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet population | `expert_practitioners` | A version run with people selected for long practice of a skill, here thousands of hours of meditation in a named tradition, compared with novices of the same age. The population facet has only age, clinical and language groups. | Materials and Methods, Participants: "We collected data on 20 meditators from the Vipassana tradition, 27 meditators from Himalayan Yoga Tradition, 20 meditators from Isha Shoonya Yoga tradition and 32 controls."<br>Table 1 |

### Game model limits

The model does not say that the participants are long-term practitioners of a meditation tradition, with thousands of hours of practice, compared with controls who have none; adults is only the nearest age value (a proposed population value, expert_practitioners). Hold a state has no rule answers, so the instruction to recall non-emotional events of one's own life for the whole block is only in the procedure.

### Notes

The paper does not give the full list of example events, whether participants were told to keep still or stay awake, or whether compliance was checked other than by the thought-density rating afterwards. The dataset README calls this a thinking block in which participants are instructed to think actively, and describes it as two blocks interleaved with two meditation blocks; the paper describes one 20-minute block with a reminder after 10 minutes, and is followed.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Meditation block (MED): 1 answers use the nearest value
- Meditation block (MED): 0 differences from hedvar_meditation__own_practice
- Instructed mind wandering block (IMW): 1 answers use the nearest value
- Instructed mind wandering block (IMW): 4 differences from the base form of hedtsk_autobiographical_memory
- Instructed mind wandering block (IMW):   facet stimulus_modality: [], catalog ['visual']
- Instructed mind wandering block (IMW):   facet stimulus_type: [], catalog ['words']
- Instructed mind wandering block (IMW):   facet task_io_device: [], catalog ['computer_screen', 'microphone']
- Instructed mind wandering block (IMW):   facet trial_structure: ['continuous_recording'], catalog ['deadline_trials', 'self_paced_trials']
- Instructed mind wandering block (IMW): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
