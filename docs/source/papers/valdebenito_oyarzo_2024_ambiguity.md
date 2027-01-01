# Valdebenito-Oyarzo et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Valdebenito-Oyarzo, G., Martínez-Molina, M. P., Soto-Icaza, P., Zamorano, F., Figueroa-Vargas, A., Larraín-Valenzuela, J., Stecher, X., Salinas, C., Bastin, J., Valero-Cabré, A., Polania, R., &amp; Billeke, P. (2024). The parietal cortex has a causal role in ambiguity computations in humans. PLoS Biology, 22(1), e3002452.

**Paper:** DOI [10.1371/journal.pbio.3002452](https://doi.org/10.1371/journal.pbio.3002452); [full text read](https://journals.plos.org/plosbiology/article?id=10.1371/journal.pbio.3002452)

**Datasets:** NEMAR [on004917](https://nemar.org/dataexplorer/detail?dataset_id=on004917); OpenNeuro [ds004917](https://openneuro.org/datasets/ds004917)

**Model file:** `data/paper_models/valdebenito_oyarzo_2024_ambiguity.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; fragments, 2026-12-02): README.md of dataset on004917 (ds004917): summary and abstract; no procedure.
- **dataset sidecar** (dataset file; fragments, 2026-12-02): task-pdm_events.json of dataset on004917 (ds004917): descriptions of the event columns.

## Session structure

**fMRI session.** The task in the MRI scanner: 40 trials, 20 without and 20 with ambiguity, in blocks of 5 trials of one condition. The anatomical scans were taken in this session or separately.

**Order of the parts:** not stated. Methods, Task: "In the fMRI experimental session, participants completed 40 trials:" Methods, Task: "20 for the no-ambiguity condition and 20 for the ambiguity condition in 5-trial blocks." The order of the blocks is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | probabilistic decision-making task, 40 trials | modeled below: **Probabilistic decision-making task under risk and ambiguity (dataset label pdm)** | Thirty-nine participants did this session; 9 of them also did the TMS-EEG session. The fMRI study came first: Abstract: 'we conducted consecutive fMRI and TMS-EEG studies.' Methods, Task: 'The TMS target regions were calculated based on group analyses of the fMRI session.' So the 9 participants who did both did the fMRI session first (inferred). The interval between them is not stated. |

**TMS-EEG session.** A resting-state EEG recording, then six runs of 40 trials of the task with a double TMS pulse before each feedback (two runs each over the right PPC, the right IPS and the vertex, in a random order), then a second resting-state recording. About 180 min in all.

**Order of the parts:** mixed. Methods, EEG-TMS protocol: "Two 5-min EEG resting-state recordings were performed before and after the 6 blocks." Methods, Task: "The order of these 6 runs was randomly selected for each participant." The rests are fixed at the ends; the runs are randomized.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | resting-state EEG, 5 min | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Methods, TMS protocol: 'Participants were instructed to maintain central fixation and minimize eye blinks and other movements during the recording blocks.' The paragraph is about TMS during the task, so the instruction certainly covers the task runs; that it covers the rest recordings, and so that the rest is eyes open with central fixation, is inferred. |
| 2 | probabilistic decision-making task, 6 runs of 40 trials with TMS | modeled below: **Probabilistic decision-making task under risk and ambiguity (dataset label pdm)** | Methods: '2 runs of 40 trials with TMS interference on the PPC', '2 runs of 40 trials with TMS interference at the IPS', '2 runs of 40 trials with TMS interference at the vertex, as an active control condition.' Methods, TMS protocol: 'over a block duration of about 11 min. Pauses for a minimum of 5 min duration separated each run.' |
| 3 | resting-state EEG, 5 min | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | After the six runs. |

## Probabilistic decision-making task under risk and ambiguity (dataset label pdm)

Two options, left and right, each shown as a colored bar whose length gives its chance of paying and a number above it that gives the money it pays; the likelier option always pays less. On ambiguity trials a gray mask hides part of both bars. The participant picks one, waits, and a circle appears at the option that was rewarded: green if it was the one chosen, red otherwise; a win is paid in real money.

**In the study:** The only task of the study, run in an fMRI session (40 trials) and in a TMS-EEG session (240 trials, with TMS over the right IPS, the right PPC or the vertex). A behavioral replication sample of 20 people did a changed version that is not in the dataset (see notes).

**In the dataset:** [on004917](https://nemar.org/dataexplorer/detail?dataset_id=on004917) `pdm`

### Relation to the catalog

**New variant of [Risky Choice Task](../tasks/hedtsk_risky_choice.md).** A new variation of the Risky Choice Task, which chooses between described options that differ in amount and probability. Its one form so far, Probabilistic Discounting, offers a smaller sure reward against a larger uncertain one and titrates to an indifference point, while this task offers two gambles with complementary probabilities, resolves the gamble and shows its outcome on every trial, and adds ambiguity by hiding part of the probability (Ellsberg-type). Iowa Gambling (including the explicit-probability variant), the Balloon Analog Risk Task and the bandits are about outcomes learned by experience or a sequence of pumps, not a one-shot described choice.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for payoff</a> | Choose for payoff | inferred | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>Fig 1 caption: "Each option had an associated reward indicated by a number."<br>No option is correct by instruction; the options differ in what they pay. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | No cue separate from the options is described; each trial's own display states its probabilities and rewards. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Task: "random, complementary probabilities and rewards"<br>Discussion: "Since there is no learning in our experimental task"<br>Each trial is a new pair whose payoffs are shown; there is no hidden contingency to drift or reverse. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a> | two described | stated | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>Methods, Task: "represented by the length of a colored bar placed in the center of the screen,"<br>Methods, Task: "a reward, represented by a number placed above each colored bar." |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a> (nearest value) | described | stated | Methods, Task: "In the former condition, participants saw the full extension of the color bar"<br>Methods, Task: "In the latter condition, a gray mask partially hid part of the extension of both bars."<br>The reward is always shown; on ambiguity trials the probability is only partly shown. `described` is honest for the no-ambiguity trials and for the reward; see not_in_vocabulary. |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-risk">amount vs risk</a> (default) | amount vs risk | stated | Methods, Task: "The options had random, complementary probabilities and rewards, with the option having the highest visible bar (highest probability) having the lowest reward and vice versa."<br>The risk is of winning nothing, not of losing money. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Task: "participants completed 240 trials in 10-trial blocks"<br>Fig 1 caption: "After a decision was made with a variable waiting time, feedback was provided."<br>Each choice between two options is one trial that ends with its feedback. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | not stated (not compared) | stated | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>The left or the right option. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | not stated (not compared) | stated | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | not stated (not compared) | stated | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | not stated (not compared) | inferred | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | outcome | stated | Methods, Task: "These numbers represent real monetary incentives (see below)." |
| Motivator: *Can the player gain, lose, or both?* | **<a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a>** | none (differs) | stated | Methods, Task: "If the participant chose the rewarded option, they received the associated reward, otherwise, they received no money." |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-choice">choice</a> | choice | inferred | Methods, Task: "If the participant chose the rewarded option, they received the associated reward, otherwise, they received no money."<br>Which option is rewarded is decided by chance; the choice decides whether the player has it. |
| Motivator: *What type of outcome is it?* | **<a href="../tasks/vocabulary.html#motivator-outcome-type-money">money</a>** | none (differs) | stated | Methods, Task: "These numbers represent real monetary incentives (see below)." |
| Motivator: *Is the outcome real?* | **<a href="../tasks/vocabulary.html#motivator-real-paid">paid</a>** | none (differs) | stated | Methods, Task: "If the participant chose the rewarded option, they received the associated reward, otherwise, they received no money."<br>How the winnings were totalled and paid is not stated anywhere in the paper; the pointer to a later explanation of the incentives is never followed up. |
| Phases | none | none | inferred | Discussion: "Since there is no learning in our experimental task"<br>No phase beyond the run of choice trials is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Fig 1 caption: "A green circle indicates that the participant won, whereas a red circle signals that he/she did not."<br>Bars, numbers and colored circles on the screen. No sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a> | open (not compared) | stated | Methods, Task: "a reward, represented by a number placed above each colored bar."<br>Methods, Task: "Stimulation was applied 200 and 300 ms before the Feedback epoch with a double inhibitory pulse separated by 100 ms."<br>Colored bars, a gray mask and green or red circles are the shapes. In the TMS-EEG session a double magnetic pulse is delivered to the brain before each feedback: neuromodulation. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | open (not compared) | stated | Methods, Task: "Each option was represented by a bar color (on each side of the screen)"<br>Methods, Task: "The task was programmed and presented using Presentation Software (Neurobehavioral Systems TM)."<br>Results: "We focused on the time interval preceding participants’ button presses."<br>Methods, Task: "with a double inhibitory pulse separated by 100 ms."<br>The screen is stated; its kind (a monitor or a projection in the scanner) is not. The response device is not named; the button presses give keys_or_buttons. The coil is a stimulator. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | open (not compared) | stated | Methods, Task: "20 for the no-ambiguity condition and 20 for the ambiguity condition in 5-trial blocks."<br>Methods, Task: "participants completed 240 trials in 10-trial blocks"<br>Methods, Task: "per condition (no-ambiguity and ambiguity)."<br>Methods, EEG-TMS protocol: "2 consecutive single TMS pulses were delivered before the feedback presentation (−300 and −200 ms pre-stimulus onset)"<br>Fig 1 caption: "a double TMS pulse is delivered −300 and −200 ms before feedback presentation"<br>Results: "200 ms before the feedback onset"<br>Whether trials are response-terminated or fixed in time is not stated. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Methods, Task: "Feedback presentation (red or green circle) lasted for 3 s."<br>After each trial the circle reports the outcome of the gamble, won or not, which is what was won or lost on the trial. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "Seventy-four healthy participants between the ages of 18 and 45 participated in the experimental protocol"<br>The quotation is the opening of a longer sentence. The dataset README gives 53 volunteers aged 18 to 31. |

### Settings and material

**Material:** Two colored bars in the center of the screen whose lengths show the two options' probabilities, a number above each bar for its money reward, a gray mask over part of both bars on ambiguity trials, and a green or red circle as the outcome.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | random, complementary between the two options (p and 1 - p) | proportion | stated | Methods, Task: "random, complementary probabilities and rewards"<br>task-pdm_events.json, column p: "Actual probability [0, 1] of the left option, with the right option taking the value of (1 - p)." (source: dataset sidecar) |
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | not stated; random, the larger amount going with the lower probability | money (currency not stated) | stated | Methods, Task: "These numbers represent real monetary incentives (see below)."<br>Methods, Task: "with the option having the highest visible bar (highest probability) having the lowest reward and vice versa."<br>No amounts or currency are given anywhere in the paper; only the rule that the larger amount goes with the lower probability and that the amounts are random. |
| <a href="../tasks/vocabulary.html#setting-information-completeness">information completeness</a> | 0 (no ambiguity) or 40, 50, 60, 70, 80 | percent of the bar hidden by the mask | stated | Results: "ranging from 40% to 80% occlusion Pa = {0,0.4,0.5,0.6,0.7,0.8}."<br>Methods, Task: "The size of this mask could vary from 40% to 80%."<br>task-pdm_events.json, column a: "Ambiguity area as a proportion of the bar [0, 0.8]." (source: dataset sidecar)<br>The paper gives the share of the bars that is hidden (its ambiguity level); the share of the odds the player is shown is the rest. With nothing hidden the choice is one under risk. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | fMRI: 40 (20 per condition, blocks of 5); TMS-EEG: 240 (6 runs of 40, blocks of 10 per condition) | trials | stated | Methods, Task: "20 for the no-ambiguity condition and 20 for the ambiguity condition in 5-trial blocks."<br>Methods, Task: "participants completed 240 trials in 10-trial blocks" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 11 | min (one TMS-EEG run of 40 trials) | stated | Methods, EEG-TMS protocol: "In each run, 40 twopulse TMS bursts were delivered trial by trial, leading to 80 pulses per run over a block duration of about 11 min." |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | right IPS, right PPC, vertex (2 runs each) | - | stated | Methods, Task: "2 runs of 40 trials with TMS interference on the PPC"<br>Methods, Task: "2 runs of 40 trials with TMS interference at the IPS"<br>Methods, Task: "at the vertex, as an active control condition." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Two options appear, one on each side: a colored bar in the center of the screen whose length shows each option's probability, and a number above each bar for its reward. The likelier option always pays less. | stated | Methods, Task: "associated with a probability of being selected, represented by the length of a colored bar placed in the center of the screen, and a reward, represented by a number placed above each colored bar."<br>Methods, Task: "with the option having the highest visible bar (highest probability) having the lowest reward and vice versa." |
| 2 | On ambiguity trials a gray mask hides 40, 50, 60, 70 or 80 percent of both bars, so the probabilities are only partly visible. | stated | Methods, Task: "a gray mask partially hid part of the extension of both bars."<br>Results: "ranging from 40% to 80% occlusion Pa = {0,0.4,0.5,0.6,0.7,0.8}." |
| 3 | The participant chooses the left or the right option (the choice took about 2 to 6 s). | inferred | Fig 1 caption: "Participants were asked to decide between 2 options (left or right option)."<br>Methods, Task: "After the participant had made a selection (approximately 2 to 6 s),"<br>The paper puts 'approximately 2 to 6 s' in parentheses after 'made a selection'; it is read here as the time the choice took, but it could also be a wait after the selection. |
| 4 | A variable wait follows. In the TMS-EEG session a double TMS pulse is given during it, 300 and 200 ms before the feedback. | stated | Fig 1 caption: "After a decision was made with a variable waiting time, feedback was provided."<br>Fig 1 caption: "During the TMS-EEG session, a double TMS pulse is delivered −300 and −200 ms before feedback presentation" |
| 5 | A circle is shown at the rewarded option for 3 s: green if the participant chose it, red otherwise; on ambiguity trials the true division of the masked bar is revealed (inferred from the replication sample, where it was not). A win earns the stated money, otherwise nothing. | inferred | Methods, Task: "the rewarded option was indicated with either a green circle if participants chose the rewarded option or with a red circle otherwise."<br>Methods, Task: "Feedback presentation (red or green circle) lasted for 3 s."<br>Methods, Task: "the actual division of the mask was not revealed"<br>The circle and its 3 s are stated. That the masked division is revealed in the fMRI and TMS-EEG sessions is inferred: the replication sample, in which it was not revealed, is described as a modified version. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Ambiguity: none (full bars), ambiguity (40, 50, 60, 70 or 80 percent of the bars masked); in blocks | stated | Methods, Task: "Participants completed this task under 2 conditions: no-ambiguity and ambiguity."<br>Methods, Task: "The size of this mask could vary from 40% to 80%."<br>Methods, Task: "20 for the no-ambiguity condition and 20 for the ambiguity condition in 5-trial blocks." |
| Probability of the left option: random, the right option having 1 - p | stated | Methods, Task: "random, complementary probabilities and rewards"<br>task-pdm_events.json, column p: "Actual probability [0, 1] of the left option, with the right option taking the value of (1 - p)." (source: dataset sidecar) |
| Reward of each option: random, larger for the less likely option | stated | Methods, Task: "with the option having the highest visible bar (highest probability) having the lowest reward and vice versa." |
| TMS site (TMS-EEG session only): right posterior parietal cortex, right intraparietal sulcus, vertex (control); 2 runs each | stated | Methods, Task: "2 runs of 40 trials with TMS interference on the PPC"<br>Methods, Task: "2 runs of 40 trials with TMS interference at the IPS"<br>Methods, Task: "at the vertex, as an active control condition." |
| Recording session: fMRI, TMS-EEG | stated | Methods, Task: "In the fMRI experimental session, participants completed 40 trials:"<br>Methods, Task: "In the TMS-EEG experimental session, participants completed 240 trials in 10-trial blocks per condition (no-ambiguity and ambiguity)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Choice: the higher-probability or the higher-reward option | stated | Results: "This feature enabled us to calculate the rate at which participants chose the option with the highest probability despite offering a lower reward." |
| Response time | stated | Results: "fMRI-Model 1: Rw, Pall, Pa, reaction time, and ambiguity condition;"<br>Reaction time is named as a regressor of the fMRI model; that it is also reported as a behavioral measure is not quoted. |
| Model parameters of the probability assigned to the hidden part of the bar (Fig 1B: objective and assigned probabilities) | stated | Fig 1 caption: "representation of the objective probabilities (Pobj) and assigned probabilities (Pas), and the relationship among the ambiguity probability (Pa) and the model parameters" |
| BOLD activity (fMRI session) | stated | Results: "We used fMRI to measure brain activity during the decision phase and modeled the BOLD signal with various regressors" |
| EEG activity in the decision period and after feedback (TMS-EEG session) | stated | Results: "Thus, we investigated the modulation of oscillatory features during the decision period induced by TMS stimulation."<br>Results: "after feedback, an oscillatory activity in the delta range" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | coder | The participant chooses between options that differ in reward and probability. |
| [Risk processing](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-risk-processing) | authors | README, abstract: "a comprehensive dataset detailing human decision-making under conditions of risk and ambiguity." (source: dataset readme)<br>The authors' abstract in the dataset README names risk and ambiguity. |
| [Probability judgment](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-probability-judgment) | authors | Fig 1 caption: "representation of the objective probabilities (Pobj) and assigned probabilities (Pas)"<br>The authors model the probability the participant assigns to the hidden part of the bar. |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | coder | Reward and probability must be combined into a value for each option. |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | coder | Results, Feedback-related activity: "the reward prediction error (uPE-Rw, see Methods)"<br>The authors analyse a regressor for the reward prediction error at feedback. |

### Participants and recording

**Participants:** n = 74. Seventy-four healthy participants aged 18 to 45: 39 in the fMRI session, 24 in the TMS-EEG session (9 of whom also did the fMRI session), and 20 in a behavioral replication sample. Inclusion required normal or corrected vision, no color-vision impairment, no neurological disease and no current psychiatric diagnosis or psychotropic medication. The dataset README gives 53 volunteers aged 18 to 31, consistent with 39 + 24 - 9 = 54 in the imaging samples.

**Recorded:** fMRI (EPI, 3 mm voxels; the 3T Siemens Skyra is stated for the anatomical scan, its use for the functional runs is inferred), EEG (64 channels, BrainAmp DC, 5000 Hz) during TMS, TMS (figure-of-eight coil, 120 percent of resting motor threshold, double pulse 100 ms apart, neuronavigated), Structural MRI (T1w MPRAGE, T2w; 3T Siemens Skyra)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule outcome_knowledge | `partly_described` | The payoffs are stated, but part of the probability information is hidden (ambiguity, second-order uncertainty); neither `described` nor `experienced`. | Methods, Task: "In the latter condition, a gray mask partially hid part of the extension of both bars."<br>Methods, Task: "In these cases, participants had incomplete information about the probability distribution"<br>Methods, Task: "about the probability distribution of possible outcomes (i.e., ambiguity or second-order uncertainty)." |

### Game model limits

On the ambiguity trials a gray mask hides part of both bars, so the chance of winning is only partly shown, and the model can only say that the payoffs are described, which is true only of the trials without ambiguity (proposed value of the rule outcome_knowledge: partly_described). The model also does not say that the likelier option always pays less, or that exactly one of the two options is rewarded on each trial.

### Notes

Not stated anywhere in the paper (full text read): the response device (responses were 'button presses'), any response deadline (selections took 'approximately 2 to 6 s'), practice trials, the instructions, the reward amounts and currency, how winnings were totalled and paid, any show-up fee, the length of the wait before feedback, and the interval between the fMRI and TMS-EEG sessions. Each option is 'associated with a probability of being selected' and at feedback 'the rewarded option was indicated' (Methods, Task), so exactly one option is rewarded on each trial, drawn by its probability. Whether the masked part of the bar was revealed at feedback in the fMRI and TMS-EEG sessions is not stated directly; the replication sample is said not to reveal it ('the areas behind the mask were not revealed in order to explore for possible bias'), so the main sessions did (inferred). The fMRI study came before the TMS-EEG study, whose targets came from the fMRI group analysis. The dataset sidecar codes payoff (9) and probability (10) presentations as separate events, which suggests they appear in sequence; the paper's Fig 1 was not seen as an image. The TMS timing is the same in the Fig 1 caption and the Methods (before the feedback; the 'stimulus' of 'pre-stimulus onset' is the feedback); Results gives only '200 ms before the feedback onset'. The TMS protocol says 'For each trial and for both tasks'; no second task is described, and it most likely means the two conditions. The behavioral replication sample (20 people, 150 trials, blocks of 5 per condition) presented the options 'as 2 independent lotteries' and did not reveal the masked area; it is a different version, not in the dataset, and is not modeled. The catalog has no process for ambiguity (second-order uncertainty); hed_risk_processing and hed_probability_judgment are the nearest. Quotations come through a fetch tool that limits each to 125 characters; long sentences are quoted only in part or paraphrased and marked so. The full text, read from the PDF on 2026-12-03, was used to check them and to add the quotations of that date. Timing: stimulus duration 3 s (feedback circle); delay to outcome variable; length not stated s; onset to onset TMS double pulse at -300 and -200 before feedback ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Probabilistic decision-making task under risk and ambiguity (dataset label pdm): 1 answers use the nearest value
- Probabilistic decision-making task under risk and ambiguity (dataset label pdm): 3 differences from the base form of hedtsk_risky_choice
- Probabilistic decision-making task under risk and ambiguity (dataset label pdm):   motivator sign: ['gain'], catalog []
- Probabilistic decision-making task under risk and ambiguity (dataset label pdm):   motivator outcome_type: ['money'], catalog []
- Probabilistic decision-making task under risk and ambiguity (dataset label pdm):   motivator real: ['paid'], catalog []
- Probabilistic decision-making task under risk and ambiguity (dataset label pdm): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
