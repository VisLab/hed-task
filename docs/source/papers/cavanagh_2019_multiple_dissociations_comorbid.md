# Cavanagh et al. (2019)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Cavanagh, J. F., Bismark, A. W., Frank, M. J., &amp; Allen, J. J. B. (2019). Multiple dissociations between comorbid depression and anxiety on reward and punishment processing: Evidence from computationally informed EEG. Computational Psychiatry, 3, 1-17.

**Paper:** DOI [10.1162/cpsy_a_00024](https://doi.org/10.1162/cpsy_a_00024); PMID [31149639](https://pubmed.ncbi.nlm.nih.gov/31149639/); [full text read](https://doi.org/10.1162/cpsy_a_00024)

**Datasets:** NEMAR [on003474](https://nemar.org/dataexplorer/detail?dataset_id=on003474); OpenNeuro [ds003474](https://openneuro.org/datasets/ds003474); NEMAR [on003478](https://nemar.org/dataexplorer/detail?dataset_id=on003478); OpenNeuro [ds003478](https://openneuro.org/datasets/ds003478)

**Model file:** `data/paper_models/cavanagh_2019_multiple_dissociations_comorbid.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supporting information named on the first page (predictsite.com, accession no. d006); not available and not read. The methods are in the paper.
- **dataset readme on003474** (dataset file; full text, 2026-12-09): README.md of dataset on003474 (OpenNeuro ds003474), the probabilistic selection task, by the first author.
- **dataset readme on003478** (dataset file; full text, 2026-12-09): README.md of dataset on003478 (OpenNeuro ds003478), the rest recordings of the same participants, by the first author.
- **dataset description** (dataset file; full text, 2026-12-09): dataset_description.json of datasets on003474 and on003478, which give the PMID of the paper.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of datasets on003474 and on003478: original id, sex, age, BDI and trait anxiety, and in on003478 also the clinical interview outcome.

**Tasks modeled:** Probabilistic learning task, Rest with eyes open and closed in one-minute spans (dataset label Rest)

## Session structure

**experimental visit.** Questionnaires, then EEG: a 6-minute rest recording right after hook-up, the probabilistic learning task, and a second 6-minute rest recording about an hour later.

**Order of the parts:** fixed. Material and methods, Participants: "In the experimental visit, all participants ﬁrst completed the BDI as well as the Spielberger Trait Anxiety Inventory (TAI)." README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478) README.md, line 3: "The first 6 mins happened immedately after EEG hook-up." (source: dataset readme on003478) README.md, line 3: "The second 6 minutes came after task performance (about 1 hour later)" (source: dataset readme on003478) The paper says the questionnaires came first in the visit; it does not mention rest. The two rest recordings and their place before and after the task come from the README of dataset on003478.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Beck Depression Inventory and Spielberger Trait Anxiety Inventory | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | First in the visit. |
| 2 | rest 1: eyes open and closed in instructed one-minute spans | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 6 minutes, right after EEG hook-up (dataset on003478, label Rest); not in the paper. |
| 3 | probabilistic learning task: training, then test | modeled below: **Probabilistic learning task** | - |
| 4 | rest 2: eyes open and closed in instructed one-minute spans | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 6 minutes, after the task, about an hour after the first (dataset on003478, label Rest); participant 516 has no second rest run (README); not in the paper. |

## Probabilistic learning task

Two Japanese Hiragana characters appear and the participant presses a button to pick one; the word correct or incorrect follows, but each character is correct only some of the time (80, 70 or 60 percent for the better one of its pair). In a later test the participant picks between all pairings of the six characters with no feedback.

**In the study:** The only task of the study, run once in the experimental visit: a training phase with feedback followed by a test phase without it. The EEG analyzed is from the training phase.

**In the dataset:** [on003474](https://nemar.org/dataexplorer/detail?dataset_id=on003474) `ProbabilisticSelection`

### Relation to the catalog

**Base form of [Probabilistic Reward Learning Task](../tasks/hedtsk_probabilistic_reward_learning.md).** The paper names Frank, Seeberger and O'Reilly (2004), the catalog task's source, for the training and test phases. The computed differences (Hiragana characters as asian_characters and feedback words against the catalog's symbols) describe the material, not a change to the procedure.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for a payoff</a> | Choose for a payoff | inferred | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The participant picks one of two characters and is told whether the pick was correct. No character is correct by instruction: each is followed by correct feedback with its own fixed probability, so the options differ in what they pay, which is the boundary of choose_for_payoff. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | Figure 1 caption: "Note that the letter and percentage are not presented to the participant, nor are the green boxes surrounding the choice."<br>Nothing on a trial says which payoffs are in force; the letters and percentages of the figure are not shown to the participant, and the pair itself is what is learned about. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | fixed | inferred | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Material and methods, Task: "A/B (80%/20%), C/D (70%/30%), and E/F (60%/40%)."<br>Each character has one probability of correct feedback for the whole training phase; no change or reversal is described. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus pairs</a> | stimulus pairs | stated | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Figure 1 caption: "During training, each pair is presented separately." |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> (default) | experienced | stated | Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The participant learns what each character pays only from the feedback after choosing it; nothing tells the probabilities in advance. |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability learning</a> | probability learning | inferred | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The participant learns which character of each pair is followed by correct feedback more often; amounts do not differ and nothing else is traded. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Material and methods, Task: "All training trials began with a jittered intertrial interval (ITI) between 300 and 700 ms."<br>Material and methods, Task: "Trials in the test phase began with an ITI of 500 ms."<br>Each pair of characters is one trial that ends with the choice and its feedback; the test phase runs in trials as well, without the feedback. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The participant picks one of the two characters of a pair. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>Material and methods, Task: "The stimuli then appeared for a maximum of 4,000 ms and disappeared immediately after the choice was made."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | The same choice is asked in training, with feedback, and in the test, without feedback. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>Figure 1 caption: "Participants have to select one of the two stimuli, slowly integrating “correct” and “incorrect” feedback (each stimulus has a unique probabilistic chance of being correct) to maximize their accuracy."<br>The feedback is the word correct or incorrect, with nothing behind it; the paper mentions no money or points. Being told whether a response was right is feedback, not an outcome to play for (instructions_only); that the player chooses for that feedback is said by the game type, Choose for a payoff. |
| Phases | <a href="../tasks/vocabulary.html#phase-acquisition">acquisition</a>, <a href="../tasks/vocabulary.html#phase-transfer">transfer</a> | acquisition, transfer | stated | Material and methods, Task: "This task included a forced choice training phase followed by a subsequent testing phase (Frank, Seeberger, &amp; O’Reilly, 2004), as shown in Figure 1."<br>Figure 1 caption: "During the testing phase, each stimulus is paired with all other stimuli, and participants must choose the best one, without the aid of feedback."<br>Material and methods, Task: "No feedback was provided in the testing phase."<br>Training with feedback on three pairs, then a test without feedback in which each character is paired with every other one. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Material and methods, Task: "The stimuli then appeared for a maximum of 4,000 ms and disappeared immediately after the choice was made."<br>Characters and feedback words are shown; nothing else is presented. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | symbols (differs) | stated | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>The options are Japanese Hiragana characters. The feedback presented is the word correct or incorrect, given in quotation marks as the text that was presented. The no-response message is an error message, not task material, and is left out. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>Material and methods, Task: "The stimuli then appeared for a maximum of 4,000 ms and disappeared immediately after the choice was made."<br>The response is a button press. The stimuli appear and disappear on a display, which is taken to be a computer screen; the paper does not name the display, the response device or the hand used. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Material and methods, Task: "The stimuli then appeared for a maximum of 4,000 ms and disappeared immediately after the choice was made."<br>Material and methods, Task: "If the participant failed to make a choice within the 4,000 ms, “no response detected” was presented."<br>Material and methods, Task: "Stimuli were presented for a maximum of 4,000 ms and disappeared as soon as a choice was made."<br>A trial ends at the choice or at the 4,000 ms deadline, after which the program moves on, so the pace is set by a deadline. The paper does not say whether the pairs were mixed trial by trial or blocked, so neither value is given. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | trial feedback | stated | Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>Material and methods, Task: "No feedback was provided in the testing phase."<br>Feedback follows every training trial; the test has none. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Material and methods, Participants: "Recruitment criteria included (a) age 18–25 years, (b) no history of head trauma or seizures, and (c) no current psychoactive medication use."<br>Material and methods, Participants: "Participants in the high depressive symptomatology group (DEP) needed to have a stable high BDI (≥13) between mass testing and experimental assessment."<br>College students aged 18 to 25. The high-BDI group is defined by a questionnaire score, not by a diagnosis; only some of its members were interviewed and 23 met criteria for current or past MDD, so patients is not coded. |

### Settings and material

**Material:** Japanese Hiragana characters shown in pairs, the assignment of character sets pseudo-random; the words correct or incorrect as feedback.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-feedback-reliability">feedback reliability</a> | A 80 / B 20; C 70 / D 30; E 60 / F 40 | percent correct feedback | stated | Material and methods, Task: "A/B (80%/20%), C/D (70%/30%), and E/F (60%/40%)." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 6 characters in 3 training pairs (AB, CD, EF) | characters | stated | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Material and methods, Task: "A/B (80%/20%), C/D (70%/30%), and E/F (60%/40%)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | training: mean 221 (SD 115) in the control group and 256 (SD 110) in the high-BDI group; test: 120 (each of the 15 pairings 8 times) | trials | inferred | Material and methods, Task: "During the testing phase, all possible stimulus pairs were presented eight times (120 trials total)."<br>Table 1, row No. trials<br>The test count is stated. Table 1 gives a number of trials that varies between participants without saying which phase it counts; since the test is fixed at 120, it is taken to be the number of training trials, which suggests training ran to a criterion that the paper does not give. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A training trial begins with an interval of 300 to 700 ms. | stated | Material and methods, Task: "All training trials began with a jittered intertrial interval (ITI) between 300 and 700 ms." |
| 2 | Two Hiragana characters of one of three pairs (AB, CD, EF) appear for up to 4,000 ms and the participant presses a button to pick one; the pair disappears at the choice. | stated | Material and methods, Task: "During the training phase, the participants were presented with three stimulus pairs, where each stimulus was a Japanese Hiragana character associated with a different probabilistic chance of receiving “correct” or “incorrect” feedback."<br>Material and methods, Task: "The stimuli then appeared for a maximum of 4,000 ms and disappeared immediately after the choice was made."<br>Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)." |
| 3 | If no choice is made within 4,000 ms, the message no response detected is shown. | stated | Material and methods, Task: "If the participant failed to make a choice within the 4,000 ms, “no response detected” was presented." |
| 4 | 50 to 100 ms after the press the word correct or incorrect is shown for 500 ms; A, C and E are followed by correct on 80, 70 and 60 percent of their choices, B, D and F on 20, 30 and 40 percent. | stated | Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>Material and methods, Task: "A/B (80%/20%), C/D (70%/30%), and E/F (60%/40%)." |
| 5 | In the test, each of the 15 pairings of the six characters is shown 8 times (120 trials); a trial begins with a 500 ms interval, the pair is shown for up to 4,000 ms and disappears at the choice, and no feedback is given. | stated | Material and methods, Task: "During the testing phase, all possible stimulus pairs were presented eight times (120 trials total)."<br>Material and methods, Task: "Trials in the test phase began with an ITI of 500 ms."<br>Material and methods, Task: "Stimuli were presented for a maximum of 4,000 ms and disappeared as soon as a choice was made."<br>Material and methods, Task: "No feedback was provided in the testing phase." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Training pair: AB (80/20), CD (70/30), EF (60/40) | stated | Material and methods, Task: "A/B (80%/20%), C/D (70%/30%), and E/F (60%/40%)." |
| Feedback in training: correct (reward), incorrect (punishment) | stated | Material and methods, Task: "Following a button press, either “correct” or “incorrect” feedback was presented for 500 ms (jittered between 50 and 100 ms postresponse)."<br>Material and methods, Task: "were taken from the training phase (responses to feedback during learning), and behavioral indices of learning were taken from the testing phase." |
| Test pair: choose-A pairs (A with C, D, E, F), avoid-B pairs (B with C, D, E, F), other pairings | stated | Material and methods, Task: "Reward seeking (“Go learning”) was deﬁned as the accuracy of choosing A over C, D, E, and F (i.e., seeking A), whereas punishment avoidance, or “NoGo learning,” was deﬁned as the accuracy of choosing C, D, E, and F over B (i.e., avoiding B)." |
| Group (between participants, by BDI score): control (low BDI, n = 75), high depressive symptomatology (high BDI, n = 46) | stated | Material and methods, Participants: "Control participants (CTL: N = 75, 40 female) had stable low BDI (&lt;7) between mass survey and experimental assessment (2–14 weeks)"<br>Material and methods, Participants: "Participants in the high depressive symptomatology group (DEP) needed to have a stable high BDI (≥13) between mass testing and experimental assessment."<br>Material and methods, Participants: "A total of 46 (34 female) participants met these criteria." |

| Measurement | Basis | Evidence |
|---|---|---|
| Training accuracy, test accuracy and A-over-B accuracy | stated | Table 1 |
| Go accuracy (choosing A in novel pairs), NoGo accuracy (avoiding B in novel pairs) and Go minus NoGo bias in the test | stated | Material and methods, Task: "Reward seeking (“Go learning”) was deﬁned as the accuracy of choosing A over C, D, E, and F (i.e., seeking A), whereas punishment avoidance, or “NoGo learning,” was deﬁned as the accuracy of choosing C, D, E, and F over B (i.e., avoiding B)."<br>Material and methods, Task: "As in previous reports, we contrast Go minus NoGo measures for a single measure of biased learning." |
| Response times of Go and NoGo choices in the test | stated | Results, Behavior: "Response time showed similar trends, with anxiety predicting nonsigniﬁcantly faster reaction times (RTs) for Go minus NoGo" |
| Reinforcement learning model fit to choices: learning rates for gain and loss, softmax gain, single-trial prediction errors | stated | Material and methods, Computational Modeling: "Two competing models were formally compared (common learning rate vs. gain and loss learning rates), and PEs from the best-ﬁtting model were used as regressors for EEG analyses."<br>Material and methods, Computational Modeling: "The probability of action selection was predicted using a softmax logistic function with a free parameter for gain adjustment to select the highest-value option"<br>Material and methods, Computational Modeling: "The computationally derived prediction error (PE; Equation 2) was used as a single-trial regressor in EEG analyses." |
| Feedback-locked FRN after incorrect feedback (P3 minus N2 at FCz) and Rew-P after correct feedback (250-350 ms at FCz) in training | stated | Material and methods, Electrophysiological Recording and Processing: "The time window for punishment-locked FRN ERP activity is identical to our prior report from this data set and was computed as the difference between the P3 (376 ms) and the N2 (276 ms) at the FCz electrode."<br>Material and methods, Electrophysiological Recording and Processing: "The reward-locked Rew-P ERP activity was quantiﬁed as the average activity from 250 to 350 ms at FCz, as in our prior report on that same component (Cavanagh, 2015)." |
| Feedback-locked theta power (4-8 Hz) after punishment and delta power (2-3 Hz) after reward at FCz, 200-400 ms | stated | Material and methods, Electrophysiological Recording and Processing: "The punishment tf-ROI was 4–8 Hz from 200 to 400 ms, and the reward tf-ROI was 2–3 Hz from 200 to 400 ms." |
| Single-trial coupling of feedback-locked EEG with model prediction errors | stated | Material and methods, Computational Modeling: "The computationally derived prediction error (PE; Equation 2) was used as a single-trial regressor in EEG analyses."<br>Results, EEG-PE Correlations: "Anxiety strongly correlated with the degree to which an individual’s \|−PE\| was reﬂected in the punishment-locked EEG" |
| sLORETA source estimates of the ERP time windows | stated | Material and methods, Source Estimation: "The sLORETA toolbox was used for source estimation of these ERP time windows" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning) | authors | Introduction: "we described how individuals with current or past major depressive disorder (MDD) had increased neural signals to punishment, leading to a punishment learning bias in a reinforcement learning task." |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | authors | Material and methods, Computational Modeling: "The computationally derived prediction error (PE; Equation 2) was used as a single-trial regressor in EEG analyses."<br>Introduction: "The reward positivity (Rew-P) is a delta-band dominant EEG feature that is sensitively and speciﬁcally elicited by rewards and is enhanced by better-than-expected outcomes" |
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | authors | Material and methods, Task: "Reward seeking (“Go learning”) was deﬁned as the accuracy of choosing A over C, D, E, and F (i.e., seeking A), whereas punishment avoidance, or “NoGo learning,” was deﬁned as the accuracy of choosing C, D, E, and F over B (i.e., avoiding B)."<br>The paper names choosing A reward seeking. |
| [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation) | authors | Material and methods, Task: "Reward seeking (“Go learning”) was deﬁned as the accuracy of choosing A over C, D, E, and F (i.e., seeking A), whereas punishment avoidance, or “NoGo learning,” was deﬁned as the accuracy of choosing C, D, E, and F over B (i.e., avoiding B)."<br>The paper names avoiding B punishment avoidance. |
| [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning) | catalog |  |

### Participants and recording

**Participants:** n = 121. College students aged 18-25 selected by Beck Depression Inventory scores from a mass survey: 75 controls with stable low BDI (&lt;7; 40 female) and 46 with stable high BDI (&gt;=13; 34 female). Of the high-BDI group, 14 declined a structured clinical interview, 9 did not meet criteria for MDD, 12 met criteria for past MDD and 11 for current MDD. All completed the BDI and the Spielberger Trait Anxiety Inventory at the visit.

**Recorded:** EEG (64 Ag/AgCl electrodes, Synamps2, 500 Hz, band-pass 0.5-100 Hz, online reference between Cz and CPz)

### Notes

Not stated in the paper: how training ended (Table 1 gives a number of trials that varies between participants, which suggests a performance criterion, but no criterion, block length or maximum is given), whether the training pairs were mixed or blocked and whether the better character's side was randomized, what was shown during the intertrial interval, the response device and hand, the display, practice, the instructions and what participants were told about the feedback, payment for the visit, and the length of the session. The phrase different pseudo-randomly assigned character sets is not explained; it is read as the characters differing between participants. The paper reanalyzes the data of Cavanagh, Bismark et al. (2011) and does not mention the two 6-minute rest recordings; they are known only from the README of dataset on003478, which says one was recorded right after EEG hook-up and one after the task, about an hour later, in instructed one-minute spans of eyes open or closed. They are placed in the session from that file and are not modeled. When the structured clinical interview of the high-BDI group took place, relative to the EEG visit, is not stated. The PMID is taken from the dataset_description.json of the datasets. Where the dataset files differ from the paper: (1) on003478 README.md line 3 says the excluded participant 544 had unstable BDI between mass assessment and lab assessment over 1-4 months, while the paper gives 2-14 weeks between mass survey and experimental assessment; (2) participants.tsv line 4 of both datasets (sub-003, Original_ID 509) has BDI 7 in a participant who by BDI and sex belongs to the control group, while the paper says controls had BDI below 7; (3) on003474 README.md line 3 says 122 participants against the paper's 121, but the same line says participant 544 was not used, which accounts for the difference. The README also warns that HEOG and VEOG may be swapped and that some channels were already interpolated; the paper does not mention EOG channels. Timing: between trials training 300-700, jittered; test 500 ms; stimulus duration character pair up to 4000, removed at the choice; feedback 500 ms; response deadline 4000 ms in training and test; delay to outcome 50-100 ms, jittered, from the button press to the feedback.

## Rest with eyes open and closed in one-minute spans (dataset label Rest)

The participant sits at rest for 6 minutes, keeping the eyes open or closed as an on-screen instruction says for each one-minute span, while EEG is recorded; this is done once before and once after the learning task.

**In the study:** Two resting recordings of the experimental visit, one right after EEG hook-up and one after the probabilistic learning task; known only from the README of dataset on003478.

**In the dataset:** [on003478](https://nemar.org/dataexplorer/detail?dataset_id=on003478) `Rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes open and closed alternating in one-minute spans, 6 minutes, before and after the task.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478)<br>The participant is told to keep the eyes open or closed for each one-minute span and is given nothing else to do or answer; keeping the instructed state is the whole job, which is Hold a state. There is an instruction, so it is not Be observed. The source is the dataset README only. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478)<br>The rest runs on through the recording, and a change between eyes open and eyes closed does not mark a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost during the recording; the README mentions no reward. |
| Phases | none | none | assumed | No phases are described; each recording is a run of one-minute spans of one eye state or the other. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Material and methods, Participants: "Recruitment criteria included (a) age 18–25 years, (b) no history of head trauma or seizures, and (c) no current psychoactive medication use."<br>Material and methods, Participants: "Participants in the high depressive symptomatology group (DEP) needed to have a stable high BDI (≥13) between mass testing and experimental assessment."<br>College students aged 18 to 25. The high-BDI group is defined by a questionnaire score, not by a diagnosis; only some of its members were interviewed and 23 met criteria for current or past MDD, so patients is not coded. |

### Settings and material

**Material:** None; on-screen instructions (DMDX) say when to open or close the eyes.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6 per recording | min | stated | README.md, line 3: "The first 6 mins happened immedately after EEG hook-up." (source: dataset readme on003478)<br>README.md, line 3: "The second 6 minutes came after task performance (about 1 hour later)" (source: dataset readme on003478) |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1 per eye-state span | min | stated | README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Right after the EEG cap is fitted, the participant sits at rest for 6 minutes, opening or closing the eyes for each one-minute span as instructed, in an order such as open-closed-closed-open-closed-open or closed-open-open-closed-open-closed. | stated | README.md, line 3: "The first 6 mins happened immedately after EEG hook-up." (source: dataset readme on003478)<br>README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478) |
| 2 | After the probabilistic learning task, about an hour later, the 6-minute recording is repeated. | stated | README.md, line 3: "The second 6 minutes came after task performance (about 1 hour later)" (source: dataset readme on003478) |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, closed (alternated in one-minute spans, in orders such as OCCOCO or COOCOC) | stated | README.md, line 3: "Task included in DMDX programming language, with instructions for eyes open &amp; eyes closed  Triggers included for instrucgted one minute spans for open or closed, e.g. : OCCOCO or COOCOC" (source: dataset readme on003478) |
| Position relative to the task: before, after | stated | README.md, line 3: "The first 6 mins happened immedately after EEG hook-up." (source: dataset readme on003478)<br>README.md, line 3: "The second 6 minutes came after task performance (about 1 hour later)" (source: dataset readme on003478) |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (not analysed in the paper) | inferred | README.md, line 3: "Resting EEG data with 122 college-age participants. These are the same participants as the Openneuro prob selection task." (source: dataset readme on003478)<br>The paper analyses only the probabilistic learning task and does not mention a rest recording. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 122. 122 college-age participants per the dataset README, the same as those of the probabilistic selection task; the paper reports 121 (75 controls, 46 with stable high BDI). Participant 516 has no second rest recording.

**Recorded:** EEG (64 Ag/AgCl electrodes, Synamps2, 500 Hz, band-pass 0.5-100 Hz, online reference between Cz and CPz)

### Notes

The paper does not mention this recording; the entry rests on the dataset files alone. Everything comes from README.md line 3 of dataset on003478. Not stated: what the instructions said beyond opening or closing the eyes, whether a fixation mark was shown in the eyes-open spans, and how the order of spans was chosen for each participant. The README (line 3) counts 122 participants where the paper counts 121. The population answer is copied from the probabilistic learning task entry, because the README says the participants are the same.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Probabilistic learning task: 1 answers are still `assumed`
- Probabilistic learning task: 2 differences from the base form of hedtsk_probabilistic_reward_learning
- Probabilistic learning task:   facet stimulus_type: ['asian_characters', 'words'], catalog ['symbols']
- Probabilistic learning task:   facet trial_structure: ['deadline_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Rest with eyes open and closed in one-minute spans (dataset label Rest): 2 answers are still `assumed`
- Rest with eyes open and closed in one-minute spans (dataset label Rest): 0 differences from the base form of hedtsk_rest
- Rest with eyes open and closed in one-minute spans (dataset label Rest): no session places this task
