# Pirrung et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Pirrung, C. J. H., Singh, G., Hogeveen, J., Quinn, D., &amp; Cavanagh, J. F. (2025). Hypoactivation of ventromedial frontal cortex in major depressive disorder: An MEG study of the Reward Positivity. Biological Psychiatry: Cognitive Neuroscience and Neuroimaging, 10(7), 750-758.

**Paper:** DOI [10.1016/j.bpsc.2024.11.002](https://doi.org/10.1016/j.bpsc.2024.11.002); [full text read](https://doi.org/10.1016/j.bpsc.2024.11.002)

**Datasets:** NEMAR [on005356](https://nemar.org/dataexplorer/detail?dataset_id=on005356); OpenNeuro [ds005356](https://openneuro.org/datasets/ds005356)

**Model file:** `data/paper_models/pirrung_2024_hypoactivation_ventromedial_frontal.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The author manuscript of the paper (PubMed Central); full text extracted from the PDF, and Figure 1 looked at in the PDF.
- **supplement** (supplement; not read): Supplemental Methods, Results, Figures S1-S3 and Tables S1-S9, which describe the two screening tasks and give the behavioral results of the selection task (Table S3); not available and not read.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of dataset on005356 (OpenNeuro ds005356), by the last author.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of dataset on005356: age, sex, handedness, weight and height.

## Session structure

**assessment session.** After a phone screen, the participant has a clinical interview, fills in questionnaires on mood and anhedonia, and does two behavioral tasks; those who meet criteria for major depression or for no disorder are invited to the imaging sessions.

**Order of the parts:** not stated. 2.1 Participants: "Participants were first screened by phone to determine potential eligibility." 2.1 Participants: "Then they completed a Structured Clinical Interview for DSM-5 (SCID), a battery of questionnaires on mood and anhedonia, and two tasks designed to measure anhedonic phenotypes: the Effort Expenditure for Reward Task (6) and the Probabilistic Reward Task (PRT; (7))." 3.1 Questionnaires: "This multi-session experiment first assessed questionnaires (Table 1) and behavioral tasks (EEfRT &amp; PRT: Table S4, S5) to characterize an anhedonic phenotype in SCID-verified MDD (n=52) and control (n=38) participants." The paper names these parts and says they came first in a multi-session experiment, but not their order within the visit or whether they were one visit. None of them is in the dataset.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Structured Clinical Interview for DSM-5 (SCID) | not modeled here | Decides the group (MDD or control). |
| 2 | questionnaires on mood and anhedonia (BDI, BIS/BAS, SHAPS, DARS, MASQ, TEPS, AMI) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Listed in Table 1. |
| 3 | Effort Expenditure for Rewards Task (EEfRT) | not modeled here; catalog task [Effort-Based Decision-Making Task](../tasks/hedtsk_effort_based_decision_making.md) | Described only in the supplement, which was not read. |
| 4 | Probabilistic Reward Task (PRT) | not modeled here | Described only in the supplement, which was not read; the catalog has no matching task. |

**imaging.** A structural MRI scan and an MEG session in which the participant does the probabilistic selection task: training with feedback, then a test without.

**Order of the parts:** not stated. 3.1 Questionnaires: "Participants then completed a structural MRI and functional MEG session while they completed the PST; all MEG data are time-locked to the PST training stage feedback (Fig 1A)." 2.1 Participants: "Participants who met SCID criteria for a major depressive disorder (MDD group: n=52, 35 female) or who did not meet criteria for any Axis I disorder (CTL group: n=38, 21 female) were invited to the MRI and MEG sessions described below." README.md, line 7: "Task was an MEG-compatible probabilistic selection task." (source: dataset readme) README.md, line 7: "We'll upload their T1s and resting state soon." (source: dataset readme) The paper speaks of MRI and MEG sessions and of a structural MRI and functional MEG session; whether they were one visit and which came first is not stated. Within the task, training precedes the test. The dataset README names the task and says resting-state data are still to be uploaded; no rest recording is in the paper or the dataset.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | structural MRI (T1-weighted) | not modeled here | Used for source estimation; not a task. |
| 2 | probabilistic selection task in the MEG: training phase, then test phase | modeled below: **Probabilistic selection task (PST)** | Dataset on005356, label pst. |

## Probabilistic selection task (PST)

Two Japanese characters appear side by side and the participant presses a button to pick one; the word Correct or Incorrect then follows, but each character is correct only some of the time (80, 70 or 60 percent for the better one of a pair). After training, the participant picks between all pairings of the six characters with no feedback.

**In the study:** The only task of the MEG session: a training phase with feedback, then a test phase without it.

**In the dataset:** [on005356](https://nemar.org/dataexplorer/detail?dataset_id=on005356) `pst`

### Relation to the catalog

**Base form of [Probabilistic Reward Learning Task](../tasks/hedtsk_probabilistic_reward_learning.md).** The paper cites Frank, Seeberger and O'Reilly (2004), the catalog task's source, for the training and test phases. The computed differences (Hiragana characters as asian_characters and feedback words against the catalog's symbols) describe the material, not a change to the procedure.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for a payoff</a> | Choose for a payoff | inferred | 2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)."<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>The participant picks one of two characters and sees whether it paid (Correct or Incorrect). No character is correct by instruction: each is followed by correct feedback with a fixed probability, so the options differ in what they pay, which is the boundary of choose_for_payoff. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | 2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>Nothing on a trial says which payoffs are in force; each character carries its own fixed chance of correct feedback, and the pair itself is what is learned about. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | fixed | inferred | 2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)."<br>Each character has one probability of correct feedback for the whole training phase; no change or reversal is described. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus pairs</a> | stimulus pairs | stated | 2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)." |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> (default) | experienced | inferred | 2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>The participant learns what each character pays only from the feedback after choosing it; nothing in the paper says the probabilities were told in advance. |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability learning</a> | probability learning | inferred | 2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)."<br>The options differ only in how often they are followed by correct feedback; the feedback has no amounts and nothing else is traded. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>2.2 Procedure: "EEG and MEG signals were locked to these feedback presentations, which we refer to using operant learning terms of"<br>The feedback is the word Correct or Incorrect, with nothing behind it; the paper mentions no money or points. Being told whether a response was right is feedback, not an outcome to play for (instructions_only); that the player chooses for that feedback is said by the game type, Choose for a payoff. |
| Phases | <a href="../tasks/vocabulary.html#phase-acquisition">acquisition</a>, <a href="../tasks/vocabulary.html#phase-transfer">transfer</a> | acquisition, transfer | stated | 2.2 Procedure: "This task included a forced choice training phase followed by a subsequent testing phase (44)."<br>2.2 Procedure: "In the test phase, all possible stimulus pairs were presented eight times (120 trials total) with no feedback provided after selection."<br>Figure 1 (the extracted text holds only its caption): "Probabilistic Selection Task design and ERPs."<br>Training with feedback on three pairs, then a test without feedback on all pairings of the six characters, the new pairings included. Figure 1A shows the training block with feedback and Figure 1B the test block without feedback. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | 2.2 Procedure: "The stimuli then appeared for a maximum of 4000 ms, and disappeared immediately after the choice was made."<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>Characters and feedback words are shown; nothing else is presented. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | symbols (differs) | inferred | 2.2 Procedure: "In the MEG, participants performed a probabilistic selection task (PST) using different pseudo-randomly assigned character sets (Fig 1A)."<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>Figure 1 (the extracted text holds only its caption): "Probabilistic Selection Task design and ERPs."<br>The text says only that different pseudo-randomly assigned character sets were used; Figure 1A shows one set, as Japanese Hiragana characters, so that all sets were Asian characters is read from that one example. The feedback is the words Correct and Incorrect, in the text and in Figure 1A. The No Response message is an error message and is left out. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | 2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>2.2 Procedure: "The stimuli then appeared for a maximum of 4000 ms, and disappeared immediately after the choice was made."<br>The response is a button press. The stimuli appear and disappear on a display, which is taken to be a screen in the MEG room; the paper names neither the display (a projection screen is usual in an MEG) nor the response device or hand. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | 2.2 Procedure: "The stimuli then appeared for a maximum of 4000 ms, and disappeared immediately after the choice was made."<br>2.2 Procedure: "If the participant failed to make a choice within the 4000 ms, “No Response” was presented."<br>A training trial ends at the choice or at the 4000 ms deadline, after which the program moves on, so the pace is set by a deadline. The paper does not say whether the pairs were mixed trial by trial or run in blocks, nor the timing of the test trials. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | trial feedback | stated | 2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>2.2 Procedure: "In the test phase, all possible stimulus pairs were presented eight times (120 trials total) with no feedback provided after selection."<br>Feedback follows every training trial; the test has none. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | young adults (not compared) | stated | 2.1 Participants: "All participants were aged 18–55 years, were fluent in English, had no premorbid major medical or psychiatric conditions, no history of substance abuse, and were not currently taking medications."<br>2.1 Participants: "Participants who met SCID criteria for a major depressive disorder (MDD group: n=52, 35 female) or who did not meet criteria for any Axis I disorder (CTL group: n=38, 21 female) were invited to the MRI and MEG sessions described below."<br>Adults aged 18 to 55, covering the young-adult and adult ranges; the MDD group is defined by a diagnosis from a clinical interview, so patients is listed. The ages of the sample beyond the range are in a supplementary table that was not read. |

### Settings and material

**Material:** Six characters per participant from pseudo-randomly assigned character sets (Japanese Hiragana in Figure 1A), shown in pairs side by side; the words Correct and Incorrect as feedback.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | A 80 / B 20; C 70 / D 30; E 60 / F 40 | percent correct feedback | stated | 2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)." |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 | characters per trial | inferred | 2.2 Procedure: "This task included a forced choice training phase followed by a subsequent testing phase (44)."<br>2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>A forced choice between the two characters of a pair. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 6 characters in 3 training pairs (AB, CD, EF) | characters | stated | 2.2 Procedure: "During the training phase the participants were presented with three stimulus pairs, where each stimulus was associated with a different probabilistic chance of receiving"<br>2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | training: not stated; test: 120 (all 15 pairings, 8 times each) | trials | stated | 2.2 Procedure: "In the test phase, all possible stimulus pairs were presented eight times (120 trials total) with no feedback provided after selection."<br>Fifteen pairings follows from six characters and agrees with 120 trials at eight each. The number of training trials, or whether training ran to a criterion, is not in the paper. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation cross is shown for 1000 ms. | stated | 2.2 Procedure: "All training trials began with a fixation cross displayed for 1000 ms." |
| 2 | Two characters of one of the three training pairs appear for up to 4000 ms, and the participant presses a button to choose one; the characters disappear at the choice. | stated | 2.2 Procedure: "In the MEG, participants performed a probabilistic selection task (PST) using different pseudo-randomly assigned character sets (Fig 1A)."<br>2.2 Procedure: "The stimuli then appeared for a maximum of 4000 ms, and disappeared immediately after the choice was made."<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms." |
| 3 | If no choice is made within 4000 ms, the words No Response are shown. | stated | 2.2 Procedure: "If the participant failed to make a choice within the 4000 ms, “No Response” was presented." |
| 4 | After a blank of 300 to 500 ms, the word Correct or Incorrect is shown for 1000 ms; A, C and E are followed by Correct on 80, 70 and 60 percent of their choices, B, D and F on 20, 30 and 40 percent. | stated | 2.2 Procedure: "A jittered inter-stimulus-interval between 300 and 500 ms followed."<br>2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)." |
| 5 | In the test, every pairing of the six characters is shown eight times (120 trials) and the participant chooses one character of each, with no feedback. | stated | 2.2 Procedure: "In the test phase, all possible stimulus pairs were presented eight times (120 trials total) with no feedback provided after selection."<br>Figure 1 (the extracted text holds only its caption): "Probabilistic Selection Task design and ERPs."<br>Figure 1B shows the test block design without feedback. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Training pair: AB (80/20), CD (70/30), EF (60/40) | stated | 2.2 Procedure: "These stimulus pairs (and their probabilities of reward) were termed A / B (80% / 20%), C / D (70% / 30%) and E / F (60% / 40%)." |
| Feedback in training: reward (Correct), punishment (Incorrect) | stated | 2.2 Procedure: "Following a button press, either ‘Correct’ or ‘Incorrect’ feedback was presented for 1000 ms."<br>2.2 Procedure: "EEG and MEG signals were locked to these feedback presentations, which we refer to using operant learning terms of" |
| Test pair: choose A (A against C, D, E, F; Go), avoid B (C, D, E, F against B; NoGo), other pairings | stated | 2.2 Procedure, p. 4: "was defined as the accuracy of choosing A over C, D, E and F (i.e., seeking A), whereas punishment avoidance or"<br>2.2 Procedure, p. 4: "was defined as the accuracy of choosing C, D, E and F over B (i.e., avoiding B)." |
| Group (between participants, by clinical interview): MDD, control | stated | 2.1 Participants: "Participants who met SCID criteria for a major depressive disorder (MDD group: n=52, 35 female) or who did not meet criteria for any Axis I disorder (CTL group: n=38, 21 female) were invited to the MRI and MEG sessions described below." |
| Anhedonia (first principal component of the questionnaires), within the MDD group, as a continuous score | stated | 2.6 Source Statistics: "An additional spatiotemporal permutation clustering test (permutations=5000, cluster threshold=0.05) was done for the correlation of the primary principal component for anhedonia in the MDD group" |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy in training and in the test | stated | 3.2 Behavioral Performance: "Healthy controls performed better during the training phase and test phase (Table S3)." |
| Learning rates of a Q-learning model fitted to the training choices | stated | 2.2 Procedure, p. 4: "A Q-learning model was applied to these training phase data to examine differences in learning rates between groups (see (18) for details)." |
| Go accuracy (choosing A) and NoGo accuracy (avoiding B) in the test | stated | 2.2 Procedure, p. 4: "was defined as the accuracy of choosing A over C, D, E and F (i.e., seeking A), whereas punishment avoidance or"<br>2.2 Procedure, p. 4: "was defined as the accuracy of choosing C, D, E and F over B (i.e., avoiding B)."<br>3.2 Behavioral Performance: "This learning difference was primarily due to a deficiency in learning from punishments in the MDD group, as assessed by worse NoGo accuracy during the testing phase (t = 2.74, p = 0.008)." |
| Feedback-locked event-related fields at magnetometers MEG0511 and MEG0921, reward against punishment, 350-450 ms (the RewP analogue) | stated | 2.3 MEG and EEG Acquisition: "Epochs were then lowpass filtered at 20 Hz and averaged to create sensor-level ERFs."<br>2.3 MEG and EEG Acquisition: "The primary magnetometers for ERF presentation, MEG0511 and MEG0921, were chosen due to two factors"<br>3.3 MEG Sensor Analysis: "ERFs revealed a RewP analogue from 350–450 ms (Fig 2A; Fig S2B)." |
| Feedback-locked source estimates (dSPM), reward against punishment, and their difference between groups and correlation with anhedonia | stated | 2.6 Source Statistics: "First, the dSPM contrast of reward &gt; punishment was examined in all participants using a within-subject spatiotemporal permutation clustering test"<br>2.6 Source Statistics: "These clusters of significant vertices were then used as a mask, restricting the search space for an independent-sample permutation clustering test of the orthogonal CTL &gt; MDD contrast."<br>2.6 Source Statistics: "An additional spatiotemporal permutation clustering test (permutations=5000, cluster threshold=0.05) was done for the correlation of the primary principal component for anhedonia in the MDD group" |
| Feedback-locked ERP at FCz in the subset with concurrent EEG (the Reward Positivity) | stated | 2.3 MEG and EEG Acquisition: "In a subset of participants, EEG data were collected concurrently across a frequency range of .01 to 100 Hz using an EGI 128-electrode system with a sample rate of 250 Hz."<br>2.3 MEG and EEG Acquisition: "Epochs were then lowpass filtered at 20 Hz then averaged at FCz to create the ERP." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning) | authors | Abstract: "Specifically, we predicted a diminished ventromedial contribution in depression in the context of maintained reward learning."<br>2.2 Procedure, p. 4: "A Q-learning model was applied to these training phase data to examine differences in learning rates between groups (see (18) for details)."<br>The paper models the training choices with Q-learning and speaks of reward learning. |
| [Reward consumption](../processes/reward_anticipation_and_motivation.md#hed-reward-consumption) | authors | Abstract: "The Reward Positivity (RewP) is a sensitive and specific electrophysiological marker of reward receipt."<br>The feedback-locked RewP is studied as the response to receiving reward. |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | authors | 1. Introduction: "The RewP is enhanced by better-than-expected outcomes"<br>The paper places the RewP in reward surprise, better-than-expected outcomes. |
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | authors | 2.2 Procedure, p. 4: "was defined as the accuracy of choosing A over C, D, E and F (i.e., seeking A), whereas punishment avoidance or"<br>Choosing A in the test is the paper's measure of reward seeking. |
| [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation) | authors | 2.2 Procedure, p. 4: "was defined as the accuracy of choosing C, D, E and F over B (i.e., avoiding B)."<br>3.2 Behavioral Performance: "In sum, groups were largely similar on task performance, with the exception of a punishment avoidance deficit in the MDD group."<br>Avoiding B in the test is the paper's measure of punishment avoidance. |
| [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning) | catalog |  |

### Participants and recording

**Participants:** n = 81. Adults aged 18-55, unmedicated, interviewed with the SCID: 52 with major depressive disorder (35 female) and 38 controls (21 female) were invited to the imaging sessions; MEG data of the task were usable for 81 (43 MDD, 38 controls by the abstract), and 3 of these were left out of the sensor-level analyses. Concurrent EEG was recorded in a subset (24 in Figure 1).

**Recorded:** MEG (306-sensor Elekta Neuromag, 1000 Hz, 0.1-330 Hz), EEG in a subset, concurrent (EGI 128 electrodes, 250 Hz, 0.01-100 Hz), Structural MRI (T1-weighted, Siemens 3T Trio, later Prisma), for source estimation

### Notes

Not stated in the paper: the number of training trials and whether training ran to a performance criterion, the order of the pairs, practice, instructions, the timing of the test trials (fixation, deadline), the response device and hand, the display, breaks, and payment; the screening tasks and Table S3 are in the supplement, which was not available. Figure 1 shows the characters as Japanese Hiragana and the feedback as the words Correct and Incorrect, and prints no durations. The order of the No Response message relative to the 300-500 ms blank is unclear in the text. The abstract counts 43 MDD participants with MEG, the methods 52 invited (with partial datasets, Fig S1), and 81 usable MEG datasets for the task. Dataset on005356: the dataset folder of the NEMAR mirror holds no events files, but the mirror's summary file repo_contents.json lists 168 events files (.json and .tsv), all task-pst, ses-01, run-1, for 84 of the 85 subjects (none for sub-M87144409), and dataset_summary.tsv gives the task pst; CHANGES says the task folder was removed in version 1.1.0 for problems. Differences between dataset files and the paper: participants.tsv (85 rows, lines 2-86) gives ages 19-22 for all but one participant with age 0 (line 78), sex M for all but one F (line 60), and handedness R for all, where the paper gives ages 18-55 and 35 + 21 = 56 female of 90; the file looks like placeholder values, not the sample; the participant counts of this model come from the paper. The dataset's 85 subjects (84 with events files) differ from the paper's 90 invited and 81 usable. The README (README.md line 7) says T1s and resting state are to be uploaded; the paper mentions no rest recording, and the dataset has no rest label. The README's group counts (n=38 controls, n=52 MDD) agree with the paper's methods, not with its abstract's 43 MDD. Timing: between trials 1000 ms (fixation cross that opens each training trial); test not stated; stimulus duration character pair up to 4000, removed at the choice; feedback 1000 ms; between stimuli 300-500 ms, jittered, from the choice to the feedback; response deadline 4000 ms in training; test not stated.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Probabilistic selection task (PST): 1 answers are still `assumed`
- Probabilistic selection task (PST): 2 differences from the base form of hedtsk_probabilistic_reward_learning
- Probabilistic selection task (PST):   facet stimulus_type: ['asian_characters', 'words'], catalog ['symbols']
- Probabilistic selection task (PST):   facet trial_structure: ['deadline_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
