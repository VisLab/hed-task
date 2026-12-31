# Campbell et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Campbell, E. M., Singh, G., Claus, E. D., Witkiewitz, K., Costa, V. D., Hogeveen, J., &amp; Cavanagh, J. F. (2023). Electrophysiological Markers of Aberrant Cue-Specific Exploration in Hazardous Drinkers. Computational Psychiatry, 7(1), 47-59.

**Paper:** DOI [10.5334/cpsy.96](https://doi.org/10.5334/cpsy.96); [full text read](https://doi.org/10.5334/cpsy.96)

**Datasets:** NEMAR [on004595](https://nemar.org/dataexplorer/detail?dataset_id=on004595); OpenNeuro [ds004595](https://openneuro.org/datasets/ds004595); NEMAR [on005907](https://nemar.org/dataexplorer/detail?dataset_id=on005907); OpenNeuro [ds005907](https://openneuro.org/datasets/ds005907)

**Model file:** `data/paper_models/campbell_2023_electrophysiological_markers_aberrant.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplemental File (Supplemental Table 1 and Figure 1): demographic and questionnaire statistics. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on004595 (OpenNeuro ds004595); the README of the derivative dataset on005907 is the same text.

**Tasks modeled:** Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit), Image rating task

## Session structure

**test session.** Paper questionnaires (including the AUDIT and the BDI), then a series of computerized tasks that includes the three-armed bandit task with EEG. The image rating task was also given, but the paper does not say when. Hazardous drinkers had been screened in an earlier study 18-32 months before and were re-assessed with the AUDIT.

**Order of the parts:** not stated. Methods, Procedure: "Participants completed paper questionnaires including the AUDIT and BDI followed by a series of computerized tasks including the three-armed bandit task with alcohol and non-alcohol beverage stimuli (Figure 1a)." Methods, Beverage image set and participant ratings: "An image rating task was administered to obtain ratings of liking of various image categories." The questionnaires come first, but the order of the computerized tasks, the other tasks in the series, and the place of the image rating task are not stated, so the order as a whole is not_stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | paper questionnaires, including the AUDIT and the Beck Depression Inventory | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | First part of the session. |
| 2 | three-armed bandit task with novel alcohol and non-alcohol beverage images | modeled below: **Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit)** | One of a series of computerized tasks; 350 trials; EEG recorded. |
| 3 | image rating task | modeled below: **Image rating task** | When it was given, and whether EEG was recorded during it, is not stated. |
| 4 | other computerized tasks of the series, not named in the paper | not modeled here | The paper says only that the bandit task was one of a series of computerized tasks. |

## Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit)

On each trial three pictures of drinks appear and the participant presses the button for one of them; a +1 or a no-win symbol follows. Each picture pays a point with a hidden probability (0.2, 0.5 or 0.8). Every 5 to 9 trials one of the three pictures is replaced by a new alcohol or non-alcohol beverage picture with its own probability, so the participant must choose between trying the new picture and staying with a familiar one.

**In the study:** The main task of the study, recorded with EEG in hazardous drinkers and controls.

**In the dataset:** [on004595](https://nemar.org/dataexplorer/detail?dataset_id=on004595) `ThreeArmedBandit`, [on005907](https://nemar.org/dataexplorer/detail?dataset_id=on005907) `ThreeArmedBandit`

### Relation to the catalog

**New variant of [Multi-Armed Bandit Task](../tasks/hedtsk_multi_armed_bandit.md).** A three-armed bandit with fixed reward probabilities in which one option is replaced every 5 to 9 trials by a never-seen option (a novelty bandit, after Costa, Djamshidian and Wittmann), with the novel options split between alcohol and non-alcohol drink pictures. No catalog variant has option insertion.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for a payoff</a> | Choose for a payoff | stated | Methods, Procedure: "The task consisted of 350 trials in which participants chose between three images that were probabilistically associated with a reward."<br>Methods, Procedure: "Participants were instructed to win as many points as possible by choosing the image that rewarded them most often."<br>The participant picks one of three options, sees whether it paid, and picks again; no option is correct by instruction. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | Methods, Procedure: "Each trial comprised i) a jittered duration fixation cross (600–800 ms)"<br>A trial has only a fixation cross, the choice display, a blank and the feedback; nothing shown says which payoffs are in force. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) (nearest value) | fixed | inferred | Methods, Procedure: "During the experiment, 50 images (split evenly between alcohol and non-alcohol stimuli) were introduced which randomly replaced one of the existing options with a minimum of 5 trials and a maximum of 9 trials between novel insertions"<br>Methods, Procedure: "Novel choice options were also randomly assigned one of these reward probabilities when introduced."<br>Each picture keeps the reward probability it was given for as long as it is in the set, and probabilities do not drift or reverse. But the set itself changes: every 5 to 9 trials one option is removed and a never-seen option with a newly drawn probability takes its place. No value says that, so fixed is only the nearest; see not_in_vocabulary. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a> (default) | k hidden outcome | stated | Methods, Procedure: "The task consisted of 350 trials in which participants chose between three images that were probabilistically associated with a reward."<br>Three options whose payoffs are learned by choosing them. |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> (default) | experienced | inferred | Methods, Procedure: "They were also told about the probabilistic nature of the rewards and that the images’ positions did not affect the probability of receiving a reward."<br>Participants were told that rewards were probabilistic but not what each picture paid; the probabilities were assigned at random, so they could only be learned from the feedback. |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-explore-vs-exploit">explore vs exploit</a> | explore vs exploit | stated | Results, Increased exploration of novel alcohol cues in hazardous drinkers: "Periodic novel stimulus insertions explicitly forced participants to make explore-exploit choices." |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | assumed | The default, written when the rule became a rule of every game (2026-12-31); not yet checked against the paper. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Procedure: "participants chose between three images that were probabilistically associated with a reward"<br>Methods, Procedure: "participants had 1500 ms to select one of the images by pressing buttons corresponding to their locations"<br>The option picked is the game's own answer in Choose for a payoff; the paper describes no other answer. The answer is one of the three pictures on the screen, given by the button for its place. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 3 | open | stated | Methods, Procedure: "participants chose between three images" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Procedure: "ii) a choice event (3 targets presented in the upper, left, or right area pseudo-randomly assigned; participants had 1500 ms to select one of the images by pressing buttons corresponding to their locations)"<br>A choice is part of every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Procedure: "Participants were instructed to win as many points as possible by choosing the image that rewarded them most often."<br>The instructions the paper describes ask for the choice. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | outcome | stated | Methods, Procedure: "Participants were instructed to win as many points as possible by choosing the image that rewarded them most often." |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a> | gain | inferred | Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)"<br>The outcome is a point or nothing; no loss of points is described. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-choice">choice</a> | choice | stated | Methods, Procedure: "participants chose between three images that were probabilistically associated with a reward." |
| Motivator: *What is the outcome?* | **<a href="../tasks/vocabulary.html#motivator-what-points">points</a>** | points, money (differs) | stated | Methods, Procedure: "Participants were instructed to win as many points as possible"<br>The paper does not say the points were worth money. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | paid | inferred | Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)"<br>The points were actually given on each rewarded trial, not hypothetical; nothing says they were converted to money. |
| Phases | none | none | inferred | One run of 350 trials is described, with no separate learning or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Procedure: "participants chose between three images"<br>No sounds are described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>** | value amounts, game objects (differs) | stated | Methods, Procedure: "the three-armed bandit task with alcohol and non-alcohol beverage stimuli"<br>Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)"<br>The options are pictures of alcoholic and non-alcoholic drinks; the feedback shows a point amount (+1). |
| Facet: Emotional aspect | no value fits | open (not compared) | inferred | Introduction: "Additionally, we hypothesized that P3b amplitudes would be higher to novel alcohol cues in hazardous drinkers, given their intrinsic motivational significance relative to nonalcohol cues."<br>Methods, Beverage image set and participant ratings: "Both controls and hazardous drinkers rated all classes of affective imagery similarly except for the alcohol images, which were rated more pleasant in hazardous drinkers (p &lt; .001)."<br>The alcohol pictures are chosen because they are cues of the substance the hazardous drinkers use, for their motivational significance; emotional_stimuli is not quite that, so no value is given. See not_in_vocabulary. The authors do, however, count the alcohol pictures among the affective imagery of the image rating task, and that entry codes them as emotional stimuli, so emotional_stimuli with fit nearest would also be defensible here. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | Methods, Procedure: "participants had 1500 ms to select one of the images by pressing buttons corresponding to their locations"<br>The screen is inferred from the computerized task. The paper says the choice was made by pressing buttons, which keys_or_buttons covers whatever the device. One answer carries one basis, so the answer as a whole is inferred. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Methods, Procedure: "During the experiment, 50 images (split evenly between alcohol and non-alcohol stimuli) were introduced which randomly replaced one of the existing options"<br>Methods, Procedure: "participants had 1500 ms to select one of the images by pressing buttons corresponding to their locations"<br>Methods, Procedure: "If the participant failed to respond in time, a null signal (“No Response Detected”) was displayed"<br>Methods, Procedure: "participants had 1500 ms to select one of the images"<br>Each event has a set or jittered duration and a response deadline; the participant does not start the trials. Blocks are not mentioned: the alcohol and non-alcohol insertions come in one run of 350 trials, so the two kinds of novel picture are mixed trial by trial. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | trial feedback | stated | Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)"<br>Win or no win is shown after every choice. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | inferred | Methods, Inclusion and exclusion criteria: "All participants were between the ages of 18 and 55"<br>Discussion, limitations: "24 of the 26 hazardous drinking participants had been diagnosed with AUD either at the time of enrollment in ABQDrinQ and/or within their lifetime"<br>Ages 18 to 55. The hazardous drinkers are coded as patients because 24 of the 26 had a diagnosis of alcohol use disorder at enrollment in the earlier study or in their lifetime; a diagnosed group counts as patients whether or not it is in treatment. The paper does not call them patients: they were not seeking or receiving treatment, and the authors say they could not be categorized as having AUD at the time of the study. The study also has a control group. |

### Settings and material

**Material:** Photographs of alcoholic and non-alcoholic drinks shown three at a time at the top, left and right of the screen; 50 new pictures, half of them alcohol, are brought in during the run.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 350 | trials | stated | Methods, Procedure: "The task consisted of 350 trials" |
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | 0.2, 0.5 or 0.8, assigned at random to each option; no more than two options with the same probability at once | probability | stated | Methods, Procedure: "At the start of the experiment, the three initial choices were randomly assigned a reward probability of 0.2, 0.5, or 0.8."<br>Methods, Procedure: "No more than two of the three options could be assigned the same reward probability at a time." |
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | 1 | point | stated | Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)" |
| <a href="../tasks/vocabulary.html#setting-number-of-changes">number of changes</a> | 50 (25 alcohol, 25 non-alcohol) | images inserted | stated | Methods, Procedure: "During the experiment, 50 images (split evenly between alcohol and non-alcohol stimuli) were introduced" |
| <a href="../tasks/vocabulary.html#setting-lag">lag</a> | 5-9 (mean 6.86) | trials | stated | Methods, Procedure: "with a minimum of 5 trials and a maximum of 9 trials between novel insertions (# trials between novel insertions: M = 6.86, SD = 1.63)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to win as many points as possible by choosing the picture that pays most often, that rewards are probabilistic, and that a picture's position does not matter. | stated | Methods, Procedure: "Participants were instructed to win as many points as possible by choosing the image that rewarded them most often."<br>Methods, Procedure: "They were also told about the probabilistic nature of the rewards and that the images’ positions did not affect the probability of receiving a reward." |
| 2 | A fixation cross is shown for 600 to 800 ms. | stated | Methods, Procedure: "Each trial comprised i) a jittered duration fixation cross (600–800 ms)" |
| 3 | Three drink pictures appear at the top, left and right, their places shuffled from trial to trial; the participant has 1500 ms to press the button for the place of one of them. | stated | Methods, Procedure: "ii) a choice event (3 targets presented in the upper, left, or right area pseudo-randomly assigned; participants had 1500 ms to select one of the images by pressing buttons corresponding to their locations)" |
| 4 | A blank screen is shown for 100 to 300 ms. | stated | Methods, Procedure: "iii) a jittered duration blank screen (100–300 ms)" |
| 5 | Feedback is shown for 1000 ms: +1 if the chosen picture paid, a no-win symbol if not, and 'No Response Detected' if no button was pressed in time. | stated | Methods, Procedure: "iv) a feedback event (+1 or ~ ; 1000 ms; Figure 1a)"<br>Methods, Procedure: "If the participant failed to respond in time, a null signal (“No Response Detected”) was displayed (≈2.97% of trials per participant)." |
| 6 | Every 5 to 9 trials one of the three pictures is replaced by a new alcohol or non-alcohol drink picture, which is given a reward probability of 0.2, 0.5 or 0.8 at random. | stated | Methods, Procedure: "During the experiment, 50 images (split evenly between alcohol and non-alcohol stimuli) were introduced which randomly replaced one of the existing options with a minimum of 5 trials and a maximum of 9 trials between novel insertions"<br>Methods, Procedure: "Novel choice options were also randomly assigned one of these reward probabilities when introduced." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Type of the novel picture: alcohol, non-alcohol beverage | stated | Methods, Procedure: "50 images (split evenly between alcohol and non-alcohol stimuli) were introduced" |
| Reward probability of an option: 0.2, 0.5, 0.8 | stated | Methods, Procedure: "At the start of the experiment, the three initial choices were randomly assigned a reward probability of 0.2, 0.5, or 0.8." |
| Novelty of an option: just inserted (novel), familiar | stated | Introduction: "which included periodic insertions of novel alcohol and non-alcohol beverage stimuli." |
| Participant group (between participants): hazardous drinkers (AUDIT above 7 for men, above 6 for women), controls (AUDIT below 4) | stated | Methods, Inclusion and exclusion criteria: "Hazardous drinking participants had an Alcohol Use Disorders Identification Test (AUDIT) (Bush et al., 1998; Saunders et al., 1993) score &gt;7 for men and &gt;6 for women."<br>Methods, Inclusion and exclusion criteria: "Control participants had to have an AUDIT score &lt;4 prior to participation during a phone screening and at the time of the experiment." |

| Measurement | Basis | Evidence |
|---|---|---|
| Choice on the first trial after an insertion: the novel picture (explore), the best familiar picture (exploit), or the worst familiar picture | stated | Methods, Evaluating assumptions of the general linear model: "Discrete explore-exploit behaviors were measured via participant’s selection of the novel option (i.e., exploration), the best alternative (i.e., exploiting the familiar option with highest reward probability), or the worst alternative (i.e., familiar option with lowest reward probability) on the first trial after a novel insertion" |
| Explore minus exploit choice probability on the first trial after an insertion, by type of novel picture | stated | Results, Increased exploration of novel alcohol cues in hazardous drinkers: "To evaluate how participants responded to the presentation of each novel cue type, we subtracted exploit choice probability from explore choice probability." |
| Participant coefficients of a POMDP model for the immediate expected value (IEV) and the exploration bonus (BONUS), separately for alcohol and non-alcohol pictures | stated | Methods, Evaluating assumptions of the general linear model: "subjectspecific POMDP coefficients enabled us to model continuous variation in the value of exploration (i.e., BONUS) and exploitation (i.e., IEV) for alcohol or non-alcohol stimuli across all trials." |
| P3a at FCz (350-530 ms) and P3b at POz (230-430 ms) to the choice display, on the trial after an insertion minus the trial before it | stated | Methods, EEG data preprocessing and analysis: "P3a was quantified at electrode FCz and P3b was quantified at electrode POz."<br>Methods, EEG data preprocessing and analysis: "These distinct ERP components were calculated by taking the average across time windows of peak activation between 350–530 ms for P3a and 230–430 ms for P3b"<br>Results, Increased P3a with exploration of alcohol cues in hazardous drinkers: "P3a and P3b amplitudes were calculated as the difference in the amplitude between the ERP elicited by the presentation of the three choice stimuli on the trial after a novel option was introduced (i.e. post-insertion trial) minus the ERP elicited by the immediately preceding trial (i.e. pre-insertion trial)" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning) | authors | Introduction: "We recorded EEG during a probabilistic reinforcement learning task commonly used to assay explore-exploit decision-making" |
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | authors | Introduction: "One promising yet understudied area of decision-making in addiction is the explore-exploit tradeoff" |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | authors | Abstract: "The motivation to explore novel alcohol stimuli in hazardous drinkers was driven by an elevated relative future valuation of uncertain alcohol cues." |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | authors | Introduction: "The P3a, which has a mid-frontal topographical distribution, responds to novel stimuli and is thought to reflect a top-down novelty orienting response (Polich, 2007)." |
| [Incentive salience](../processes/reward_anticipation_and_motivation.md#hed-incentive-salience) | coder | Discussion: "This suggests the P3a novelty orienting potential may preferentially bias action selection depending on the motivational salience of the novel cue."<br>The authors speak of motivational salience of alcohol cues, the sense of incentive salience; the term incentive salience itself appears only in the title of a cited reference, so the link is the coder's. |
| [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning) | catalog |  |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | catalog |  |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | catalog |  |

### Participants and recording

**Participants:** n = 53. 27 hazardous drinkers (15 female) and 26 controls (15 female) in the final sample, aged 18 to 55; 30 hazardous drinkers and 28 controls were recruited and five were excluded.

**Recorded:** EEG (64 channels, Brain Vision, 500 Hz), EKG, VEOG

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule contingency_stability | `novel_option_insertion` | Every few trials one option is taken out and a never-seen option with a newly drawn payoff takes its place; each option keeps its payoff while it is in the set. The new option has the most uncertain value, which forces a choice between exploring it and exploiting a familiar option. | Methods, Procedure: "During the experiment, 50 images (split evenly between alcohol and non-alcohol stimuli) were introduced which randomly replaced one of the existing options with a minimum of 5 trials and a maximum of 9 trials between novel insertions" |
| facet emotional_aspect | `substance_cues` | Stimuli chosen because they are cues of a substance or behaviour that some participants are addicted to or use heavily (here alcoholic drinks, against non-alcoholic drinks), for their motivational significance rather than for an emotion. A neighbouring facet value would also serve addiction cue-reactivity tasks. | Introduction: "Additionally, we hypothesized that P3b amplitudes would be higher to novel alcohol cues in hazardous drinkers, given their intrinsic motivational significance relative to nonalcohol cues." |

### Game model limits

Every 5 to 9 trials one of the three pictures is replaced by a never-seen one with a newly drawn reward probability, while each picture keeps its probability as long as it stays. The model says only that the probabilities are fixed, which is the nearest value (a proposed value, novel_option_insertion). The alcohol pictures are chosen as cues of the substance that the hazardous drinkers use, for their motivational significance; the model has no value for that (a proposed value of the facet emotional_aspect, substance_cues).

### Notes

Not stated: how long the choice display stays after the button press; whether the run was broken into blocks or had rest breaks; the response device (only 'buttons'); practice trials; whether the points were worth money or a bonus; whether the type of each novel picture (alcohol or not) was ordered at random; and whether the picture replaced was chosen at random among all three (the paper says 'randomly replaced one of the existing options'). The no-win feedback symbol is extracted from the PDF as '~' and may be a different glyph in the figure. The dataset README defers to the paper and to a BEH_EXPLAIN.m file in the dataset's code folder, which was not read; the events sidecar of the derivative dataset on005907 (task-ThreeArmedBandit_events.json) is empty. Participant demographics are in Supplemental Table 1, not read. Timing: response deadline 1500 ms; between trials 600-800 ms (fixation cross before the choice display); delay to outcome 100-300 ms (blank screen between choice and feedback); stimulus duration 1000 ms (feedback).

## Image rating task

Pictures of puppies, nature scenes, babies, alcoholic drinks, neutral objects and unpleasant things (such as garbage) are shown one at a time, and the participant rates how pleasant each one is from 1 (very unpleasant) to 9 (very pleasant).

**In the study:** A separate task given to the same participants to check that the alcohol pictures were more pleasant to hazardous drinkers; adapted from Brown et al. (2022), with alcohol pictures in place of cow pictures.

### Relation to the catalog

**Variant "Pleasantness of the Picture" of [Affective Stimulus Rating Task](../tasks/hedtsk_affective_stimulus_rating.md).** Matched 2026-12-21 (provisional) to the Pleasantness of the Picture form of the Affective Stimulus Rating Task, made that day for rated emotional material: the game is respond_to_rule with rule_asks evaluate, an opinion of each picture. From 2026-12-18 to 2026-12-21 the relation was new_task to hedtsk_affective_picture_viewing; from 2026-12-17 to 2026-12-18 the entry was assess_own_state; before that the relation was base_form of hedtsk_affective_picture_viewing. Pictures in content categories (including alcohol) are rated for pleasantness only; arousal is not rated.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Beverage image set and participant ratings: "An image rating task was administered to obtain ratings of liking of various image categories."<br>Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Methods, Beverage image set and participant ratings: "Participants were presented with an image from one of five categories: puppies, scenes of nature, babies, alcohol, neutral (e.g., a chair), and negative images (e.g., garbage)."<br>Each picture is shown as a trial and the participant rates how pleasant the picture is, from 1 (very unpleasant) to 9 (very pleasant). The picture is the stimulus and the instructed rating is applied to the picture, so the game is Respond under a rule, and the rating is an opinion of the item with no correct answer, so the rule asks the participant to evaluate. Provisional ruling of 2026-12-18: when the question names the item as the thing rated, the answer is an evaluation of the item whatever verb the paper uses; Assess your own state is for a question about the participant with no item as its object. The paper says the task was given to obtain ratings of liking, and the ends of the scale describe the image. From 2026-12-17 to 2026-12-18 the entry was coded Assess your own state on the word felt; before that, Experience passively with a rating afterwards, which no longer holds because a rating asked on each item is a judgment made throughout. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Nothing competes with the rating. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Nothing is said to come before the picture. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The rating depends on the picture shown; nothing is held for comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Methods, Beverage image set and participant ratings: "Six images from each category were presented (a total of 36 images)."<br>Every one of the 36 pictures is rated. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-evaluate">evaluate</a> | evaluate | stated | Methods, Beverage image set and participant ratings: "An image rating task was administered to obtain ratings of liking of various image categories."<br>Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The participant gives an opinion of each picture, how pleasant the picture is, on a nine-point scale; the paper calls the answers ratings of liking. No rating is correct. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The participants were told what to rate. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>One question, how pleasant, is asked of every picture. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Beverage image set and participant ratings: "Six images from each category were presented (a total of 36 images)."<br>The pictures are shown and rated one at a time; how long each was shown is not stated. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Every picture is rated, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | ordered scale | stated | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The rating is the only answer the task asks for and is what the rule asks (evaluate). The scale runs in numbered steps from 1 to 9. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 9 | open | stated | Methods, Beverage image set and participant ratings: "on a scale from 1 (very unpleasant) to 9 (very pleasant)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>Methods, Beverage image set and participant ratings: "Six images from each category were presented (a total of 36 images)."<br>The rating is of the image, so one rating goes with each image. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The paper does not quote the instructions. A nine-point scale used on each picture has to be explained before the first picture. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is said to be won or lost in the rating task. |
| Phases | none | none | inferred | A single run of 36 ratings is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Beverage image set and participant ratings: "Participants were presented with an image from one of five categories" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>** | pictures (differs) | stated | Methods, Beverage image set and participant ratings: "Participants were presented with an image from one of five categories: puppies, scenes of nature, babies, alcohol, neutral (e.g., a chair), and negative images (e.g., garbage)."<br>Methods, Beverage image set and participant ratings: "Pictures were selected from web image searches"<br>One category is scenes of nature; the rest are pictures of things. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>, <a href="../tasks/vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit emotion task</a> | explicit emotion task, emotional stimuli | stated | Methods, Beverage image set and participant ratings: "Both controls and hazardous drinkers rated all classes of affective imagery similarly except for the alcohol images"<br>Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)."<br>The categories are chosen as affective imagery, and the participant's job is to rate the pleasantness each picture evokes. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | assumed | The paper does not say how the pictures were shown or the ratings collected; a computer screen is assumed. The response device is unknown. |
| Facet: Trial structure | **none** | fixed time trials (differs) | - |  |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | inferred | Methods, Inclusion and exclusion criteria: "All participants were between the ages of 18 and 55"<br>Discussion, limitations: "24 of the 26 hazardous drinking participants had been diagnosed with AUD either at the time of enrollment in ABQDrinQ and/or within their lifetime"<br>Ages 18 to 55. The hazardous drinkers are coded as patients because 24 of the 26 had a diagnosis of alcohol use disorder at enrollment in the earlier study or in their lifetime; a diagnosed group counts as patients whether or not it is in treatment. The paper does not call them patients: they were not seeking or receiving treatment, and the authors say they could not be categorized as having AUD at the time of the study. The study also has a control group. |

### Settings and material

**Material:** Photographs found by web image search in six categories: puppies, nature scenes, babies, alcoholic drinks, neutral objects (such as a chair) and unpleasant things (such as garbage).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 36 (6 per category) | images | stated | Methods, Beverage image set and participant ratings: "Six images from each category were presented (a total of 36 images)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A picture from one of the six categories is shown. | stated | Methods, Beverage image set and participant ratings: "Participants were presented with an image from one of five categories: puppies, scenes of nature, babies, alcohol, neutral (e.g., a chair), and negative images (e.g., garbage)." |
| 2 | The participant rates how pleasant the picture is, from 1 (very unpleasant) to 9 (very pleasant). | stated | Methods, Beverage image set and participant ratings: "Participants rated how pleasant they felt the image was on a scale from 1 (very unpleasant) to 9 (very pleasant)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Picture category: puppies, nature scenes, babies, alcohol, neutral, negative | stated | Methods, Beverage image set and participant ratings: "Participants were presented with an image from one of five categories: puppies, scenes of nature, babies, alcohol, neutral (e.g., a chair), and negative images (e.g., garbage)." |
| Participant group (between participants): hazardous drinkers, controls | stated | Methods, Beverage image set and participant ratings: "Both controls and hazardous drinkers rated all classes of affective imagery similarly except for the alcohol images, which were rated more pleasant in hazardous drinkers (p &lt; .001)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Pleasantness rating (1-9) per category | stated | Methods, Beverage image set and participant ratings: "Both controls and hazardous drinkers rated all classes of affective imagery similarly except for the alcohol images, which were rated more pleasant in hazardous drinkers (p &lt; .001)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Incentive salience](../processes/reward_anticipation_and_motivation.md#hed-incentive-salience) | coder | Methods, Beverage image set and participant ratings: "Therefore, the chosen image set demonstrates face validity for the salience of alcohol images to hazardous drinkers."<br>The task is used to show that alcohol pictures carry more appeal for hazardous drinkers; the authors say salience, not incentive salience. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | catalog |  |
| [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation) | catalog |  |

### Participants and recording

**Participants:** n = 53. The same 27 hazardous drinkers and 26 controls, as far as the paper says.

### Notes

Not stated: when in the session the task was given; whether EEG was recorded during it; how long each picture was shown; how the rating was entered; the order of the pictures; and the wording of the instruction. The paper says 'five categories' but lists six and 36 images (six per category), so six categories are coded. The procedure is said to follow Brown et al. (2022), which was not read.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): 1 answers are still `assumed`
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): 1 answers use the nearest value
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): 1 answers have no value that fits
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): 3 differences from the base form of hedtsk_multi_armed_bandit
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit):   motivator what: ['points'], catalog ['money', 'points']
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit):   facet stimulus_type: ['pictures', 'value_amounts'], catalog ['game_objects', 'value_amounts']
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit):   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
- Image rating task: 2 answers are still `assumed`
- Image rating task: 3 differences from hedvar_affective_stimulus_rating__picture_pleasantness
- Image rating task:   facet stimulus_type: ['pictures', 'scenes'], catalog ['pictures']
- Image rating task:   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'keys_or_buttons']
- Image rating task:   facet trial_structure: [], catalog ['fixed_time_trials']
