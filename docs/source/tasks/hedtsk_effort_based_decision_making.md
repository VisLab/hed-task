(hedtsk_effort_based_decision_making)=
# Effort-Based Decision-Making Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** EEfRT, Effort Expenditure for Rewards Task, Effort Discounting Task, Effort-Cost Paradigm, Effort Choice Task

Effort-based decision-making tasks measure how much effort a person is willing to spend for a reward. On each trial the participant chooses between an easy option for a small reward and a hard option (more button presses, a harder grip squeeze, a harder memory task) for a larger one, and then carries out the chosen effort; in other forms they decide how long to keep working as the requirement rises, or when to leave a source whose rewards shrink. Reward size and probability are varied to map the trade-off between effort and reward, and the proportion of hard choices, or the point at which the participant gives up, is the main measure. The paradigm is central to research on motivational anhedonia (the reduced willingness to work for reward in depression, schizophrenia and Parkinson's disease) and connects to dopamine function in the ventral striatum and anterior cingulate. Computational models separate effort sensitivity, reward sensitivity and probability weighting.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: The participant chooses between an easier option with a smaller reward and a harder option with a larger one, or decides how long to keep working as the effort needed rises. The chosen effort is then carried out; trials vary the reward magnitude and probability.
- Compares: Choices of the more effortful option against the easier one, or longer against shorter persistence, as the reward offered for the effort changes.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: Depends on the variation
- Outcome knowledge: Depends on the variation
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-effort">amount vs effort</a>
- Incentive: Depends on the variation
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation
- Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>, <a href="vocabulary.html#setting-reward-probability">reward probability</a>
- Combined with: <a href="vocabulary.html#how-chained">chained</a>, <a href="vocabulary.html#game-produce-movement">produce movement</a> (The effort task chosen is carried out after each choice)

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Reward magnitude (small vs. large)
  - Reward probability (high vs. low)
  - Effort demand level (physical vs. cognitive; graded difficulty)
  - Effort type (button pressing, grip force, N-back)
  - Block structure (fixed vs. adaptive staircase)
  - Effort schedule (progressive ratio vs. two-offer choice)
  - Reward (none vs. paid)
  - Choice structure (patch leaving with diminishing returns)
- Measures:
  - Proportion of high-effort choices
  - Effort indifference point (reward at which hard and easy options are equally chosen)
  - RT for choice
  - Completion rate on hard trials
  - Computational model parameters (effort sensitivity, reward sensitivity, probability weighting)

## Cognitive processes

Every variation of the task is designed to engage:

- [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation)
- [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation)
- [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)
- [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-apple-gathering"></span>Apple-Gathering
  - The participant presses to pick apples from a tree; each press yields fewer apples than the last, and at any time they may leave for a new tree at the cost of travel time. The choice is whether to stay and keep pressing or to leave.
  - - Compares: Staying on a tree as it yields less against leaving for a new one.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-one-option-with-stop">one option with stop</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-cognitive-effort-discounting"></span>Cognitive Effort Discounting
  - The effort is a level of the n-back memory task, which the participant has first experienced, instead of button pressing. The amount offered for the easy level is adjusted until the participant is indifferent between the two levels.
  - - Compares: Choices of a harder n-back level against an easier one as the reward for the easier one changes.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory)
* - <span id="variation-demand-selection"></span>Demand Selection
  - Two unlabeled options each lead to the same kind of task and differ only in how often the task switches. Nothing is paid, and the participant learns by experience which option is harder, so the choice weighs effort alone.
  - - Compares: Choices of the option with more task switches against the option with fewer.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
    - Sign: <a href="vocabulary.html#motivator-sign-loss">loss</a>
    - What: <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-effort-discounting-titration"></span>Effort Discounting Titration
  - For each effort level the reward offered for the easy option is adjusted after each choice until the participant is equally willing to take either option, which gives an indifference point for each level.
  - - Compares: The reward at which the hard and the easy option are chosen equally often, at each effort level.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-grip-force-effort"></span>Grip-Force Effort
  - The effort is a squeeze of a hand grip at a stated share of the participant's maximum. Offers are accepted or rejected one at a time, or the participant chooses between two offers.
  - - Compares: Willingness to squeeze harder for a larger reward against squeezing less for a smaller one.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand. Accept or reject one offer, or choose between two offers.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-grip-force-device">grip force device</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-progressive-ratio"></span>Progressive Ratio
  - The participant makes one response again and again for a reward, and the number of responses required for the next reward rises after each reward; they may stop at any time. The last requirement they complete, the breakpoint, is the measure.
  - - Compares: Continued responding at higher response requirements against giving up at lower ones.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-one-option-with-stop">one option with stop</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>, <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-two-offer-effort-choice"></span>Two-Offer Effort Choice
  - On each trial the participant chooses between an easy option, such as 30 button presses for a small reward, and a hard option, such as 100 presses for a larger reward of stated probability, and then carries out the chosen effort. Reward size and probability change from trial to trial.
  - - Compares: Choices of the hard, larger-reward option against the easy, small-reward option as the reward and its probability change.
    - Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a>
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
```

## Studies compared with this task

- [Hoy et al. (2024)](../papers/hoy_2024_beta_theta_oscillations.md), Effort-based decision making task (apple trees, grip-force effort): base form; 5 differences (draft model)

## Key references

- Treadway, M. T., Buckholtz, J. W., Schwartzman, A. N., Lambert, W. E., & Zald, D. H. (2009). Worth the 'EEfRT'? The Effort Expenditure for Rewards Task as an objective measure of motivation and anhedonia. *PLoS ONE*, 4(8), e6598. ([DOI](https://doi.org/10.1371/journal.pone.0006598), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19672310/))
- Botvinick, M. M., Huffstetler, S., & McGuire, J. T. (2009). Effort discounting in human nucleus accumbens. *Cognitive, Affective, & Behavioral Neuroscience*, 9(1), 16-27. ([DOI](https://doi.org/10.3758/cabn.9.1.16), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19246324/))
- Westbrook, A., & Braver, T. S. (2015). Cognitive effort: A neuroeconomic approach. *Cognitive, Affective, & Behavioral Neuroscience*, 15(2), 395-415. ([DOI](https://doi.org/10.3758/s13415-015-0334-y), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25673005/))

## Further references

- Chong, T. T.-J., Bonnelle, V., Manohar, S., et al. (2015). Dopamine enhances willingness to exert effort for reward in Parkinson's disease. *Cortex*, 69, 40-46. ([DOI](https://doi.org/10.1016/j.cortex.2015.04.003))
- Reddy, L. F., Horan, W. P., Barch, D. M., Buchanan, R. W., et al. (2015). Effort-Based Decision-Making Paradigms for Clinical Trials in Schizophrenia: Part 1 - Psychometric Characteristics of 5 Paradigms. *Schizophrenia Bulletin*, 41(5), 1045-1054. ([DOI](https://doi.org/10.1093/schbul/sbv089), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26142081/))
- Husain, M., & Roiser, J. P. (2018). Neuroscience of apathy and anhedonia: a transdiagnostic approach. *Nature Reviews Neuroscience*, 19(3), 164-178. ([DOI](https://doi.org/10.1038/s41583-018-0029-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29946157/))
- Lopez-Gamundi, P., Yao, Y.-W., Chong, T. T.-J., Heekeren, H. R., Mas-Herrero, E., & Marco-Pallares, J. (2021). The neural basis of effort valuation: A meta-analysis of functional magnetic resonance imaging studies. *Neuroscience & Biobehavioral Reviews*, 131, 1275-1287. ([DOI](https://doi.org/10.1016/j.neubiorev.2021.10.024), [PubMed](https://pubmed.ncbi.nlm.nih.gov/34710515/))

## External links

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Hoy2024 effort decision LFP: subthalamic/pallidal and prefrontal recordings during an effort-based decision task (DBS surgery): [10.82901/nemar.nm000476](https://doi.org/10.82901/nemar.nm000476)

