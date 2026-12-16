# Yoder and Decety (2022)

:::{warning}
**Draft model.** Coded 2026-12-11 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Yoder, K. J., &amp; Decety, J. (2022). Moral conviction and metacognitive ability shape multiple stages of information processing during social decision-making. Cortex, 151, 162-175.

**Paper:** DOI [10.1016/j.cortex.2022.03.008](https://doi.org/10.1016/j.cortex.2022.03.008); [full text read](https://doi.org/10.1016/j.cortex.2022.03.008)

**Datasets:** NEMAR [on004067](https://nemar.org/dataexplorer/detail?dataset_id=on004067); OpenNeuro [ds004067](https://openneuro.org/datasets/ds004067)

**Model file:** `data/paper_models/yoder_2022_moral_conviction_metacognitive.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-11): The published paper; full text extracted from the PDF, and Figure 1 viewed in the PDF.
- **supplement** (supplement; not read): Supporting Information of the paper (model tables and figures); it holds results, and the methods are in the paper.
- **dataset readme** (dataset file; full text, 2026-12-11): README.md of dataset on004067 (OpenNeuro ds004067), with participants.tsv and dataset_description.json of the same dataset.

## Session structure

**online survey.** At least a week before the lab visit, an online survey of demographics and of support for, and moral conviction about, 33 sociopolitical issues; its answers choose the 30 issues of the EEG task and set the consensus and protester-view mapping.

**Order of the parts:** fixed. Methods 2.2.1, Issue attitudes and demographics: "The initial questionnaire was completed at least 1 week prior to the EEG recording using the online survey platform Qualtrics." Methods 2.2.1, Issue attitudes and demographics: "For each issue, participants indicated the extent to which they supported or opposed the issue using a 7-point scale." One part only.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | online questionnaire of issue support and moral conviction (not in the dataset) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 170 participants; at least 1 week before the EEG session. |

**lab and EEG session.** In the lab: a perceptual confidence task to measure metacognition, then EEG with a 10-minute eyes-closed rest recording and the sociopolitical judgment task (three practice trials, then six runs).

**Order of the parts:** fixed. Methods 2.2.2, Metacognitive sensitivity: "In each trial of the task, random displays of dots appeared within two circles, and participants indicated whether the circle on the right or left contained more dots." Methods 2.6, Spectral power analysis: "Prior to the sociopolitical judgment task, participants also completed a 10-min eyes-closed resting state EEG session." Methods 2.2.3, Sociopolitical judgment task: "Participants completed three practice trials beforehand, during which time they were told that each of the protests eventually became violent, even if the photograph had failed to capture the violence." The paper places the confidence task before the EEG recording and the rest recording before the judgment task.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | perceptual confidence task with dot displays (metacognition; not in the dataset) | not modeled here | Calibration by staircase, 10 practice trials, 50 trials with confidence ratings; done before the EEG recording. |
| 2 | eyes-closed rest | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 10 minutes; whether the dataset's recordings hold it is not known. |
| 3 | sociopolitical judgment task | modeled below: **Sociopolitical judgment task** | Three practice trials, then six runs of 30 trials. |

## Sociopolitical judgment task

On each trial the participant sees the name of a sociopolitical issue they rated in an earlier survey, then a pie chart said to show how many students at their university support the issue, then a photograph of a protest marked as for or against the issue. They then rate on a seven-point scale how much they support those protesters.

**In the study:** The task of the EEG session; recorded in six runs of 30 trials after a 10-minute eyes-closed rest recording. The online survey of views and moral convictions and the perceptual confidence task that measured metacognition were done outside the EEG recording and have no entry.

**In the dataset:** [on004067](https://nemar.org/dataexplorer/detail?dataset_id=on004067) (no task label)

### Relation to the catalog

**New task.** No catalog task presents an issue, the share of peers who support it and a photograph of people taking a side, and asks for a rating of support for those people. The catalog's report_on_self tasks (hedtsk_take_questionnaire, hedtsk_interoceptive_detection, hedtsk_autobiographical_memory, hedtsk_intentional_binding) do not have this trial structure or a manipulation of social consensus. Proposed new task: a social-influence attitude rating task, in which a rating of one's own attitude is given after information about what others think.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-report-on-self">Report on yourself</a> | inferred | Methods 2.2.3, Sociopolitical judgment task: "Lastly, participants indicated how much they supported those protesters"<br>Methods 2.2.3, Sociopolitical judgment task: "using a seven-point scale."<br>Methods 2.4, Behavioral analysis: "was operationalized as a change in support for protesters relative to previous support for the same issue."<br>The response on every trial is a rating of how much the participant supports the protesters: a report of the participant's own attitude, which no answer can be checked against. The paper scores it only against the participant's own earlier survey rating (the change, read as conformity to the shown consensus). Experience passively with a rating afterwards was considered and not taken: the rating of the protesters is the judgment the task is built around and the main behavioural measure, not a report after material that is only taken in. Nothing is paid by the choice, so it is not choose_for_payoff, and the protesters have no stake in the rating, so it is not interact_with_agent. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods 2.1, Participants: "Participants were compensated $10 for completing the online portion and an additional $50 for completing the EEG experiment."<br>The payment is for taking part, which is not a motivator; nothing is won or lost by the ratings. |
| Phases | none | inferred | Methods 2.2.3, Sociopolitical judgment task: "Participants completed a total of six runs, responding to protests about each of their 30 issues once per run, for a total of 180 trials."<br>Six runs of the same trials; three practice trials precede them. No learning, extinction or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods 2.3.1, EEG measurement: "Participants viewed stimuli while seated in a chair approximately 80 cm from the monitor."<br>All material is shown on the monitor; no sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> (nearest value) | stated | Methods 2.2.3, Sociopolitical judgment task: "During EEG data collection, participants completed a sociopolitical judgment task (Fig. 1)."<br>Methods 2.2.3, Sociopolitical judgment task: "Next, a pie chart appeared informing the participants what percentage of University of Chicago students supported the issue."<br>Methods 2.2.3, Sociopolitical judgment task: "On a third screen, participants were shown a photo taken from a protest."<br>Methods 2.2.3, Sociopolitical judgment task: "A colored border and word above the photograph indicated whether the protesters were ostensibly in support of, or opposition to, the"<br>Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial."<br>The issue is a short phrase (text; Figure 1B shows 'Remove Confederate Monuments'); the word above the photograph (Figure 1B shows SUPPORT) says the protesters' stance (words); the protest photographs are pictures. The pie chart that shows the share of students who support the issue has no value in the vocabulary, so the facet fit is nearest; the gap is under not_in_vocabulary. The rating question with its seven boxes is part of the response display and is not listed. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>, <a href="../tasks/vocabulary.html#facet-social-aspect-explicit-social-task">explicit social task</a> | stated | Methods 2.2.3, Sociopolitical judgment task: "On a third screen, participants were shown a photo taken from a protest."<br>Methods 2.2.3, Sociopolitical judgment task: "Lastly, participants indicated how much they supported those protesters"<br>Discussion: "investigate third-party evaluations of others engaged in real-world motivated behaviors about issues one could feasibly moralize."<br>The photographs show protesters, and the participant's job is to say how much they support those people. The social consensus chart is information about other people's views, not a partner, so social_interaction is not listed. |
| Facet: Deception | no value fits | stated | Methods 2.2.3, Sociopolitical judgment task: "Participants completed three practice trials beforehand, during which time they were told that each of the protests eventually became violent, even if the photograph had failed to capture the violence."<br>Methods 2.2.3, Sociopolitical judgment task: "Issues were then assigned ostensible social consensus values that were evenly distributed between high (~80%), medium (~50%), and low (~20%)."<br>Methods 2.2.3, Sociopolitical judgment task: "Photos were scrubbed of identifying details, and signage was digitally altered so that photographs could be randomly paired with issues"<br>The participant is misled about the material: the share of students said to support each issue is assigned by the design (about 80, 50 or 20 percent), the protest photographs are randomly paired with issues and their signs altered so that the protesters appear to be for or against the issue, and the participant is told that every protest became violent. The paper calls the consensus values and the protesters' stance ostensible but does not say that the violence statement was false; that it was is inferred, since the photographs were paired with issues at random and their signs altered. None of these is a result of what the participant does, a partner, or the purpose of the task, so no value of the facet fits; the gap is under not_in_vocabulary. The paper does not say whether participants were debriefed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | assumed | Methods 2.3.1, EEG measurement: "Participants viewed stimuli while seated in a chair approximately 80 cm from the monitor."<br>Methods 2.2.3, Sociopolitical judgment task: "Stimuli were presented using E-Prime 2.0"<br>The monitor is stated. The device used to give the seven-point rating is not stated; keys or buttons are assumed, as usual with E-Prime, and Figure 1B shows a row of seven boxes with one highlighted. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | inferred | Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial."<br>Methods 2.2.3, Sociopolitical judgment task: "Participants completed a total of six runs, responding to protests about each of their 30 issues once per run, for a total of 180 trials."<br>Methods 2.2.3, Sociopolitical judgment task: "Once an issue-support-protester view mapping was established for a participant, it did not change across runs."<br>Figure 1B gives fixed display times (about 2.5 s for the issue and the chart, 2 s for the photograph) and at most 5 s for the rating, so the program sets the pace. Each run holds all 30 issues with their fixed consensus level and protester view, so the conditions are mixed within a run; the order of trials within a run is not stated. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | inferred | Methods 2.1, Participants: "One hundred and seventy adults from the Chicagoland area completed a political attitudes survey"<br>Methods 2.1, Participants: "consisted of 68 adults (41 female, Mage"<br>The final sample had a mean age of 24.4 years (SD 7.5), so it holds young adults and some older adults; the age range is not given. |

### Settings and material

**Material:** The names of 30 sociopolitical issues of US college campuses chosen from the participant's earlier survey, a pie chart of the share of students said to support each issue, and 90 protest photographs (and their mirror images) with identifying details removed and signs altered, each framed by a colored border and the word for or against.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 7 | points of the support rating scale | stated | Methods 2.2.3, Sociopolitical judgment task: "using a seven-point scale." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 180 (6 runs of 30) | trials | stated | Methods 2.2.3, Sociopolitical judgment task: "Participants completed a total of six runs, responding to protests about each of their 30 issues once per run, for a total of 180 trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-repetitions">number of repetitions</a> | 6 | presentations of each issue (once per run) | stated | Methods 2.2.3, Sociopolitical judgment task: "Participants completed a total of six runs, responding to protests about each of their 30 issues once per run, for a total of 180 trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 30 | issues per participant, chosen from 33 with at least six moralized | stated | Methods 2.2.3, Sociopolitical judgment task: "For each participant 30 issues were selected, with at least six being measures as moralized." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 90 | protest photographs, each also shown left-right flipped on the other 90 trials | stated | Methods 2.2.3, Sociopolitical judgment task: "Ninety photographs were randomly assigned to trials" |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 1/3 each | share of issues assigned high (~80%), medium (~50%) or low (~20%) social consensus | stated | Methods 2.2.3, Sociopolitical judgment task: "Issues were then assigned ostensible social consensus values that were evenly distributed between high (~80%), medium (~50%), and low (~20%)."<br>The design sets the share of each consensus level. |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 0.5 | share of trials on which the protesters hold the participant's own view | stated | Methods 2.2.3, Sociopolitical judgment task: "Finally, protester views were assigned so that half of all protesters held views that were the same as participant's views, and half did not." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant does three practice trials and is told that each of the protests later became violent, even if the photograph does not show it. | stated | Methods 2.2.3, Sociopolitical judgment task: "Participants completed three practice trials beforehand, during which time they were told that each of the protests eventually became violent, even if the photograph had failed to capture the violence." |
| 2 | The name of one of the issues the participant rated in the earlier survey is shown for about 2.5 s. | stated | Methods 2.2.3, Sociopolitical judgment task: "During EEG data collection, participants completed a sociopolitical judgment task (Fig. 1)."<br>Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial." |
| 3 | A pie chart, under the issue name and with a Support/Oppose legend, shows what share of the university's students support the issue, for about 2.5 s. | stated | Methods 2.2.3, Sociopolitical judgment task: "Next, a pie chart appeared informing the participants what percentage of University of Chicago students supported the issue."<br>Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial." |
| 4 | A photograph of a protest is shown for 2 s, with a colored border and a word above it that say whether the protesters are for or against the issue. | stated | Methods 2.2.3, Sociopolitical judgment task: "On a third screen, participants were shown a photo taken from a protest."<br>Methods 2.2.3, Sociopolitical judgment task: "A colored border and word above the photograph indicated whether the protesters were ostensibly in support of, or opposition to, the"<br>Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial." |
| 5 | The participant rates how much they support these protesters on a seven-point scale from 'Not at all' to 'Completely', within 5 s. | stated | Methods 2.2.3, Sociopolitical judgment task: "Lastly, participants indicated how much they supported those protesters"<br>Methods 2.2.3, Sociopolitical judgment task: "using a seven-point scale."<br>Figure 1B (the timings are printed in the figure; the extracted text holds only its caption): "Moralization ratings and EEG example trial."<br>The labels of the scale and the 5 s limit are printed in Figure 1B. |
| 6 | Six runs are done; each run presents all 30 issues once, with the same consensus level and protester view each time. | stated | Methods 2.2.3, Sociopolitical judgment task: "Participants completed a total of six runs, responding to protests about each of their 30 issues once per run, for a total of 180 trials."<br>Methods 2.2.3, Sociopolitical judgment task: "Once an issue-support-protester view mapping was established for a participant, it did not change across runs." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Social consensus shown in the pie chart: high (~80%), medium (~50%), low (~20%) | stated | Methods 2.2.3, Sociopolitical judgment task: "Issues were then assigned ostensible social consensus values that were evenly distributed between high (~80%), medium (~50%), and low (~20%)." |
| Protesters' view: the same as the participant's view of the issue, the opposite | stated | Methods 2.2.3, Sociopolitical judgment task: "Finally, protester views were assigned so that half of all protesters held views that were the same as participant's views, and half did not." |
| Issue: moralized (moral conviction rating 4.0 or higher in the survey), not moralized | stated | Methods 2.2.1, Issue attitudes and demographics: "an issue was operationalized as “moralized” if the rating was 4.0 or higher."<br>Set by the participant's own survey ratings, not assigned by the experimenters. |

| Measurement | Basis | Evidence |
|---|---|---|
| Support rating for the protesters (seven points), and conformity: its change from the participant's earlier support rating of the issue, signed by the direction of the shown consensus | stated | Methods 2.4, Behavioral analysis: "was operationalized as a change in support for protesters relative to previous support for the same issue." |
| ERP amplitudes (EPN, MFN, LPP or P3) time-locked to the issue name, the consensus chart and the photograph | stated | Methods 2.5, ERP analysis: "Windows were determined based on previous literature and visual inspection of the overall grand mean time-locked to issue frames" |
| Alpha and high-beta power during the task, relative to the eyes-closed rest recording | stated | Methods 2.6, Spectral power analysis: "Power density values were calculated within the alpha (8e13 Hz) and high beta (25e35 Hz) frequency bands using the fast Fourier transform."<br>Methods 2.6, Spectral power analysis: "Power density during rest was subtracted from values calculated during the task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making) | authors | Title: "Moral conviction and metacognitive ability shape multiple stages of information processing during social decision-making"<br>The title places the task in social decision-making. |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | authors | Introduction: "high beta (25e35 Hz) power appears to capture important aspects of valuation"<br>The authors read high-beta power during the task as a sign of valuation. |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Discussion: "They also support the role of attention capture as a potential mechanism for the spread of moralized content online"<br>The authors read the early posterior negativity to moralized content as attention capture. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | coder | Each rating weighs the protesters against the participant's own view of the issue; this is the coder's inference, not the authors'. |

### Participants and recording

**Participants:** n = 81. 81 adults from the Chicago area, chosen from 170 who did the online survey, took part in the lab and EEG session (the abstract says 81 completed the confidence task and then the EEG); 5 were excluded for too few clean trials and 8 as outliers, leaving 68 (41 female, mean age 24.4, SD 7.5). The dataset holds 80 participants with no age or sex.

**Recorded:** EEG (32 channels as stated in Methods 2.3.1; other passages point to 64)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet stimulus_type | `data_graphics` | A chart or graph that shows a quantity or a proportion: a pie chart, a bar chart, a gauge of a share. Defined by showing a number in graphic form rather than as digits or as a picture of a thing; here a pie chart of the share of students who support an issue. A gamble whose odds are shown as a pie or wheel would also fall in it. No candidate in the register. | Methods 2.2.3, Sociopolitical judgment task: "Next, a pie chart appeared informing the participants what percentage of University of Chicago students supported the issue." |
| facet deception | `information` | The participant is misled about facts the task material presents as true: figures, labels or accounts made up by the experimenters (here, a share of peers said to support an issue that the design assigns, protest photographs relabeled as for or against an issue, and the statement that every protest became violent, probably false though the paper does not say so). Differs from result (what the participant's own action produced), partner and purpose. Fabricated group ratings in a social conformity rating task would also fall in it. No candidate in the register. | Methods 2.2.3, Sociopolitical judgment task: "Issues were then assigned ostensible social consensus values that were evenly distributed between high (~80%), medium (~50%), and low (~20%)."<br>Methods 2.2.3, Sociopolitical judgment task: "Photos were scrubbed of identifying details, and signage was digitally altered so that photographs could be randomly paired with issues"<br>Methods 2.2.3, Sociopolitical judgment task: "Participants completed three practice trials beforehand, during which time they were told that each of the protests eventually became violent, even if the photograph had failed to capture the violence." |

### Game model limits

Report on oneself has no rule questions, so the structure of each trial (issue, consensus chart, photograph, rating) and the social-influence design are said only in the procedure and the manipulations. The pie chart of social consensus has no stimulus type (proposed: data_graphics), and the made-up consensus figures, relabeled photographs and the statement that the protests became violent fit no value of deception (proposed: information).

### Notes

What happens where: the views on 33 issues (support or opposition on a 7-point scale) and two moral conviction items per issue were collected in an online survey at least a week before; a perceptual confidence task with dot displays, used to estimate metacognitive sensitivity (meta-d'), was done in the lab before the EEG recording; a 10-minute eyes-closed rest recording came before this task. Only this task is modeled; the survey and the confidence task are not in the dataset. Whether the dataset's recordings hold the rest recording is not known: the files in the mirror (README, dataset_description.json, participants.tsv) do not say, there is no events sidecar, and the NEMAR metadata gives only 254 files in BrainVision format, about one recording per participant. Not stated in the paper: the response device, the time between trials, the order of trials within a run, whether a fixation mark is shown, the wording of the instructions, the timing of the practice, and whether participants were debriefed about the made-up consensus figures and protest labels. The timings are from Figure 1B only. The paper gives the participant counts as 170 surveyed, 81 invited to the EEG study (the abstract says all 81 completed the confidence task and the EEG) and 68 analysed, and Figure 1A shows moral conviction ratings across 118 participants, a number the text does not explain. The paper describes a 32-channel system but also ICA giving 63 components, which a 32-channel recording cannot give; it also calls its EEG high-density (Introduction) and names electrodes such as F1, F2, C1, C2, P1, P2, PO3, PO4, AF3 and FC4 (Methods 2.5, Results 3.5) that a standard 32-channel layout does not hold, so 64 channels is likely; the dataset files in the mirror do not give the channel count. Dataset files compared with the paper: the dataset README (line 5) says 80 participants, where the paper tested 81 in the EEG study and analysed 68; the dataset holds one participant fewer than were tested, and the paper does not say why; participants.tsv has 80 rows with age and sex n/a, where the paper reports the age and sex of the analysed sample. The README's account of the task (attitudes first, a pie chart of low, medium or high support, a protest photograph, a rating of support for the protesters) agrees with the paper. The link is confirmed: the paper names OpenNeuro ds004067. Timing: stimulus duration 2.5 s +- 0.15, issue name; stimulus duration 2.5 s +- 0.15, social consensus pie chart; stimulus duration 2 s, protest photograph; response deadline 5 s, rating screen.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Sociopolitical judgment task: 1 answers are still `assumed`
- Sociopolitical judgment task: 1 answers use the nearest value
- Sociopolitical judgment task: 1 answers have no value that fits
