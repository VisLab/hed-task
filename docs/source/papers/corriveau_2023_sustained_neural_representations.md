# Corriveau et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Corriveau, A., Kidder, A., Teichmann, L., Wardle, S. G., &amp; Baker, C. I. (2023). Sustained neural representations of personally familiar people and places during cued recall. Cortex, 158, 71-82.

**Paper:** DOI [10.1016/j.cortex.2022.08.014](https://doi.org/10.1016/j.cortex.2022.08.014); [full text read](https://doi.org/10.1016/j.cortex.2022.08.014)

**Datasets:** NEMAR [on004278](https://nemar.org/dataexplorer/detail?dataset_id=on004278); OpenNeuro [ds004278](https://openneuro.org/datasets/ds004278)

**Model file:** `data/paper_models/corriveau_2023_sustained_neural_representations.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published article (Cortex 158, pages 71-82); full text extracted from the PDF, with Fig. 1 on page 73 looked at in the PDF.
- **supplement** (supplement; not read): Supplementary Materials A, which the paper says describe the eye tracking control analyses. No copy was at hand.

## Session structure

**MEG session.** A survey in which the participant names familiar people and places, a questionnaire on the vividness of visual imagery, eight runs of the recall task in the MEG scanner, and a questionnaire on how vivid each recalled item was.

**Order of the parts:** fixed. 2.2. Stimuli: "The speciﬁc people and places included were provided by each participant through completion of a survey prior to the start of the MEG scan." 2.3. VVIQ: "Before the scan, participants completed the Vividness of Visual Imagery Questionnaire (VVIQ) (Marks, 1973)." 2.5. Memory recall task: "There were 8 runs (192 trials) total, and each cue stimulus was seen a total of 32 times and recalled/visualized a total of 16 times." 2.6. Post-scan questionnaire: "Immediately following the scan, participants completed a questionnaire in which they rated how vividly they were able to visualize each cued item from memory during the MEG scan." The survey and the imagery questionnaire come before the scan and the vividness questionnaire right after it. Which of the first two came first, and whether they were done on the day of the scan, is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | survey of familiar people and places | not modeled here | Before the scan. It supplies the 12 names used as cues, and how long the participant had known each. It is not a set questionnaire, so no catalog task is named. |
| 2 | Vividness of Visual Imagery Questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Before the scan. 16 items on a 5-point scale, once with eyes open and once with eyes closed. |
| 3 | cued recall task | modeled below: **Cued recall of personally familiar people and places** | 8 runs of 24 trials, each just under 4 minutes. |
| 4 | post-scan vividness questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Right after the scan. Each of the 12 names is rated from 1 to 4 for how vividly it was visualized during the scan, in a randomized order. |

## Cued recall of personally familiar people and places

The participant reads two names in a row, one of a person and one of a place that they know well from their own life. A number, 1 or 2, then says which of the two to bring to mind. For four seconds the participant recalls that person or place and pictures it as vividly as possible while looking at a cross; nothing is said or pressed.

**In the study:** The paper's only experiment.

**In the dataset:** [on004278](https://nemar.org/dataexplorer/detail?dataset_id=on004278) `CuedRecall`

### Relation to the catalog

**New task; compared with the variant "Cue-Word Autobiographical Memory" of [Autobiographical Memory Task](../tasks/hedtsk_autobiographical_memory.md).** No catalog task has this job. The nearest is the Autobiographical Memory Task, whose Cue-Word form also shows words and asks for something from the participant's life. There a personal event or a fact is recalled and described, and the descriptions are scored and compared between kinds of cue or periods of life. Here a known person or place is pictured for a set time, a later digit says which of two names to use, nothing is reported, and people are compared with places. The same 12 items are recalled 16 times each. The Episodic Future Thinking Task was considered because the participant pictures something, but its event is a future one that has not happened.

The model differs from that variant on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-recall-from-life">Recall from life</a> | Recall from life | inferred | 2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented."<br>2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>2.2. Stimuli: "The speciﬁc people and places included were provided by each participant through completion of a survey prior to the start of the MEG scan."<br>4. Discussion: "our free recall paradigm required participants to actively generate representations of personally familiar people and places in the absence of any immediate visual stimuli reﬂecting those items."<br>The participant calls to mind a person or a place known from before the experiment, so life and not the experimenter supplied what is remembered; even the names used as cues came from the participant. The game type allows the memory to be held in mind while the recording runs. The other candidate is imagine_performing_action with imagined_action thinking, because the instruction is also to visualize and nothing is asked about what was remembered. It was set aside because the boundary between the two games gives that one the future and the fictitious, while the thing pictured here is real, known and recalled. Instructions that asked only for a picture, with no word of recalling, would settle it the other way. That what is recalled is neither an event nor a fact is recorded under the rule what_is_recalled. |
| Rule: *What is the player asked to remember?* | no value fits | event | stated | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)."<br>2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented."<br>2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>What is recalled is a known person or a known place, pictured as it is. That is not an event of the participant's life, since no occasion is asked for, and not a fact such as a name or an address, since the name is given and the person or place is to be brought to mind and pictured. Whether only the look counts was not specified. The missing value is proposed in not_in_vocabulary. |
| Rule: *Must the memory be of one particular event?* | <a href="../tasks/vocabulary.html#rule-recall-from-life-specific-event-not-required">not required</a> (default) | not required | inferred | 2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>4. Discussion: "it is possible that participants recalled different details about the same person or place across trials in our experimental paradigm"<br>4. Discussion: "it may be valuable to give more detailed instructions as to how participants should recall particular stimuli."<br>No particular occasion is asked for. The authors allow that different details came to mind on different trials and say that the instructions could have been more detailed, so any memory of the named person or place was accepted. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | 2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>Each pair of names with the recall that follows is one trial, and the words Get Ready announce the next one. |
| Answers | no answer is asked |  | - |  |
| Answer: game answer, free response, answer each item, told in advance | **not asked** | asked (differs) | - |  |
| Answer: game answer, free response, answer each item, told in advance | **not asked** | asked (differs) | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.1. Participants: "were compensated monetarily for their time."<br>2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>The payment is for time and does not depend on anything done in the task; the participant only follows the instruction. |
| Phases | none | none | - |  |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | 2.5. Memory recall task: "All stimuli were presented in the center of the screen in white Arial type against a dark grey background" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>** | words (differs) | inferred | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)."<br>2.2. Stimuli: "this list often included ﬁrst names and titles such as “mom” and business names frequented by the participant."<br>3. Results: "(e.g., “Ellie” and “Metro Station”)"<br>2.5. Memory recall task: "participants were presented with the number 1 or 2"<br>The cues are written names. Some are one word and some are a phrase of two or more words, so words and text are both listed. The digit is the cue that says which name to recall. The words that announce the next trial are a general instruction and are left out. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | computer screen, microphone (differs) | stated | 2.7. MEG acquisition and preprocessing: "projected stimuli through a series of mirrors onto a back-projection screen in front of the participant."<br>2.4. Eye tracking: "Eye position information was collected using the EyeLink 1000 Plus eye tracking system."<br>A projected flat image. No response device is described, because no response is asked for. The eye tracker is not listed: gaze is recorded as a control on the decoding and is not a response of the task; it is under recording. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | self paced trials, deadline trials (differs) | inferred | 2.5. Memory recall task: "The recall period was the 4000 msec following the offset of the retro-cue, during which a ﬁxation cross was displayed on the screen."<br>2.5. Memory recall task: "the “Get Ready” screen was presented for a variable time period, for either 2000, 3000 or 4000 msec, all of which were equally likely."<br>2.5. Memory recall task: "During each run, each cue was presented four times (twice in the ﬁrst cue period, and twice in the second cue period), and recalled/visualized two times"<br>The program sets every time in the trial and moves on by itself. People and places are both recalled within each run, so the conditions are mixed; the paper does not say how the order of trials was made. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | 2.1. Participants: "Data from the remaining 30 participants (21 female, mean age 25.07"<br>Healthy volunteers with a mean age of 25; the age range is not given. |

### Settings and material

**Material:** Written names of 6 people (2 family members, 2 friends, 2 coworkers) and 6 places (2 home, 2 public, 2 work) that the participant supplied and knows well, and the digits 1 and 2.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 24 per run, 8 runs, 192 in total | trials | stated | 2.5. Memory recall task: "Participants completed 24 of these trials in each run, resulting in runs that were just under 4 min long (232.8 sec)."<br>2.5. Memory recall task: "There were 8 runs (192 trials) total, and each cue stimulus was seen a total of 32 times and recalled/visualized a total of 16 times." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 232.8 | sec | stated | 2.5. Memory recall task: "Participants completed 24 of these trials in each run, resulting in runs that were just under 4 min long (232.8 sec)." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | approximately 40, including set up | min | stated | 2.5. Memory recall task: "Including set up, scan sessions lasted approximately 40 min."<br>The analysis panel of Fig. 1 gives about 45 minutes of recording for 30 subjects; the text stands. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 12 (6 people, 6 places) | names | stated | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 2 | names per trial | inferred | 2.5. Memory recall task: "During the memory recall task, each participant saw two cues taken from the list of people and places they provided"<br>2.5. Memory recall task: "If the ﬁrst cue was the name of a person, the second cue was the name of a place, and vice versa."<br>The two names are what must be kept until the digit says which one to recall. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the scan, the participant fills in a survey naming people and places they know well; six of each become the cues. | stated | 2.2. Stimuli: "The speciﬁc people and places included were provided by each participant through completion of a survey prior to the start of the MEG scan."<br>2.2. Stimuli: "Participants were instructed to provide only people and places that were highly familiar."<br>2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)." |
| 2 | On each trial the participant sees two names one after the other in the centre of the screen, one of a person and one of a place, with a cross between them. | stated | 2.5. Memory recall task: "During the memory recall task, each participant saw two cues taken from the list of people and places they provided"<br>2.5. Memory recall task: "If the ﬁrst cue was the name of a person, the second cue was the name of a place, and vice versa."<br>2.5. Memory recall task: "Each of the cues was presented on the screen for 800 msec, separated by a ﬁxation cross presented for 200 msec."<br>Fig. 1 caption: "(a) Trial sequence for one example trial in the cued recall task." |
| 3 | After another cross, the digit 1 or 2 appears and says whether to recall the first or the second name's person or place. | stated | 2.5. Memory recall task: "Following the presentation of both cues and a second ﬁxation cross presented for 400 msec, participants were presented with the number 1 or 2"<br>2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented." |
| 4 | When the digit goes off, a cross is shown for four seconds, and the participant recalls that person or place and pictures it as vividly as possible, without any response. | inferred | 2.5. Memory recall task: "The recall period was the 4000 msec following the offset of the retro-cue, during which a ﬁxation cross was displayed on the screen."<br>2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>The recall is stated. That no response is given is read from the paper describing none and no response device. |
| 5 | The words Get Ready then end the recall and announce the next trial. | stated | 2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>2.5. Memory recall task: "the “Get Ready” screen was presented for a variable time period, for either 2000, 3000 or 4000 msec, all of which were equally likely." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Category of what is recalled: a familiar person or a familiar place. | stated | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)."<br>2.8.1. Classification analysis: "the category of stimulus recalled and visualized in the recall period (either “person” or “place”)" |
| Which cue is to be recalled: the first name (digit 1) or the second (digit 2). | stated | 2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented." |
| Order of the two names: person first or place first. | stated | 2.5. Memory recall task: "If the ﬁrst cue was the name of a person, the second cue was the name of a place, and vice versa." |

| Measurement | Basis | Evidence |
|---|---|---|
| How well the category of what is being recalled (person or place) can be decoded from the MEG at each time point. | stated | 2.8.1. Classification analysis: "the category of stimulus recalled and visualized in the recall period (either “person” or “place”)" |
| How well single recalled items can be told apart, within and between the two categories. | stated | 2.10. Pairwise classification: "A classiﬁer was then trained to decode between all pairs of stimuli (chance level 50%)." |
| How far the patterns generalize from one time in the recall period to another. | stated | 2.11. Temporal generalization analysis: "To determine if the representations remained stable across the trial period or if they changed, we performed a temporal generalization analysis" |
| Rated vividness of each recalled item, from 1 to 4, given once after the scan. | stated | 2.6. Post-scan questionnaire: "Immediately following the scan, participants completed a questionnaire in which they rated how vividly they were able to visualize each cued item from memory during the MEG scan."<br>2.6. Post-scan questionnaire: "The cues were listed in a randomized order and were rated on a 4-point Likert type scale" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | authors | 4. Discussion: "our free recall paradigm required participants to actively generate representations of personally familiar people and places in the absence of any immediate visual stimuli reﬂecting those items."<br>The authors describe the task as active, cued recall from memory. |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | coder | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)."<br>It is memory for people and places of the participant's own life, with no event asked for. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | coder | 1. Introduction: "representations of people and places that are personally relevant"<br>The people and places were chosen because they matter in the participant's own life. |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | coder | 2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented."<br>4. Discussion: "participants recalled the same items multiple times and may have held such representations in memory during the cue period as the experiment progressed"<br>Two names must be kept until the digit names one, and the recalled item is then held for four seconds. |

### Participants and recording

**Participants:** n = 30. Healthy volunteers with normal or corrected-to-normal vision (21 female, mean age 25.07, SD 3.50). 35 took part; five were excluded because of technical difficulties, MEG scanner malfunction or incomplete recordings.

**Recorded:** MEG (275-channel CTF whole-head system, 1200 Hz; recordings available from 272 channels), Eye position (EyeLink 1000 Plus, recorded through two channels of the MEG system)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule what_is_recalled | `known_person_place_or_thing` | The player calls to mind a person, a place or a thing known from their own life, how it looks and what it is like, with no event asked for and no fact to state. | 2.2. Stimuli: "Cue stimuli consisted of the written names of 6 personally familiar people (2 family members, 2 friends, 2 coworkers) and 6 personally familiar places (2 home, 2 public, 2 work)."<br>2.5. Memory recall task: "Participants were instructed to visualize the speciﬁc person or place cued as vividly as possible for 4000 msec, until the words “Get Ready” were presented on the screen, which indicated that the next trial was about to begin."<br>event and fact are the only things the rule names. No candidate in the candidates file says this; the two nearest, cand_uncaptured__face_processing_task__familiar_vs_unfamiliar_faces and cand_uncaptured__social_incentive_delay_task__sid_with_personalized_social_stimuli, are about whether a shown stimulus is of someone known. |
| rule how_the_item_is_named | `selected_by_later_cue` | Several possible things to act on are given first, and a later cue says which one, so that all must be kept until the cue comes. The class covers any task in which a cue after the material picks what to recall, imagine or judge. | 2.5. Memory recall task: "The number “1” indicated that the participant should recall and visualize the item corresponding to the ﬁrst cue presented in that trial, and a “2” indicated that the participant should recall and visualize the item corresponding to the second cue presented."<br>2.5. Memory recall task: "This retro-cue paradigm was used to dissociate responses associated with the perception of the word cues from the representation of the person or place stimulus during the recall period."<br>Recall from life has no rule on how the thing to recall is named. The cue is what makes the first part of the trial a short memory load, and it is the design feature the authors rely on. |

### Game model limits

No value of the rule what_is_recalled covers a known person or place, so the model does not say what is recalled. The model does not say that two names are kept until a later digit picks one. It also does not say that the person or place is to be pictured, so the visual imagery is only in the procedure, and it does not say that the same twelve items are recalled sixteen times each.

### Notes

Timing: each cue 800 msec, a fixation cross of 200 msec between the cues, a second fixation cross of 400 msec, the retro-cue 500 msec, the recall period 4000 msec, and the Get Ready screen 2000, 3000 or 4000 msec. The task figure (Fig. 1a) agrees with the text. Not stated in the paper: the full instructions, whether the participant was told to keep the eyes on the cross, whether there was practice, how the order of trials was made, whether the participant knew that vividness would be rated after the scan, and how the names were chosen if the survey gave more than twelve. The vividness rating after the scan is a questionnaire of its own and so a session part, not a line of the list of answers (provisional). The process vocabulary has no process for visual imagery, which the authors discuss as closely related.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Cued recall of personally familiar people and places: not_in_vocabulary name 'how_the_item_is_named' is not a rule of recall_from_life
- Cued recall of personally familiar people and places: 1 answers have no value that fits
- Cued recall of personally familiar people and places: 5 differences from hedvar_autobiographical_memory__original_form
- Cued recall of personally familiar people and places:   game_answer free_response(answer_each_item, told_in_advance): not asked, catalog 'asked'
- Cued recall of personally familiar people and places:   game_answer free_response(answer_each_item, told_in_advance): not asked, catalog 'asked'
- Cued recall of personally familiar people and places:   facet stimulus_type: ['numbers', 'text', 'words'], catalog ['words']
- Cued recall of personally familiar people and places:   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'microphone']
- Cued recall of personally familiar people and places:   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['deadline_trials', 'self_paced_trials']
