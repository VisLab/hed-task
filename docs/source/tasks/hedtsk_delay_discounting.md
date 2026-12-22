(hedtsk_delay_discounting)=
# Delay Discounting Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** Temporal Discounting, Delay of Gratification, 5-Trial Adjusting Delay, Five-Trial Adjusting Delay Discounting Task

Participants choose between a smaller reward available sooner and a larger reward available later (for example, "$10 now or $25 in 1 week"). Amounts and delays vary, and often one option is adjusted until the participant is indifferent between the two, which gives a discount rate showing how steeply the value of a reward falls with delay. Steeper discounting reflects greater impulsivity. fMRI shows differential activation of ventromedial prefrontal cortex and nucleus accumbens (preference for the immediate reward) against dorsolateral prefrontal cortex and posterior parietal cortex (preference for the delayed reward), supporting dual-system models of valuation.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants choose between a smaller reward available sooner and a larger reward available later, across many trials with varying amounts and delays.
- Compares: Choices of the larger later reward against the smaller sooner one as the delay and the amounts change.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a>
- Outcome knowledge: Depends on the variation
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-delay">amount vs delay</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation
- Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Reward magnitude
  - Delay duration
  - Ascending vs. descending adjustment procedures
  - Choice procedure (adjusting amount, adjusting delay, fixed list)
  - Real vs. hypothetical rewards
  - Delay type (experienced, waited out vs. described)
  - Outcome domain (gain vs. loss framing)
  - Reward uncertainty (probability vs. delay)
  - Reward type (money vs. other commodities)
- Measures:
  - Indifference point at each delay
  - Discount rate k (hyperbolic model)
  - Area under the discount curve (AUC)

## Cognitive processes

Every variation of the task is designed to engage:

- [Delay discounting](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-delay-discounting)
- [Intertemporal choice](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-intertemporal-choice)
- [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation)
- [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)
- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of 2 categories, on each item; the player is told beforehand.
- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-adjusting-amount-discounting"></span>Adjusting-Amount Discounting
  - On each trial the participant chooses between a smaller reward now and a larger reward after a delay (such as $10 now or $25 in 1 week). The immediate amount is adjusted up or down after each choice until the participant is equally happy with either, and this is repeated for several delays.
  - - Compares: Choices of the larger later reward against the smaller sooner one, giving an indifference point at each delay.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-cross-commodity-discounting"></span>Cross-Commodity Discounting
  - The rewards are something other than money, or the two options are different kinds of reward, and are described in words.
  - - Compares: Discounting of non-monetary rewards, or of one kind of reward against another, against discounting of money.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-experiential-discounting"></span>Experiential Discounting
  - Delays last seconds to a minute and are actually waited out: after each choice the participant waits and then receives the reward, so they experience the outcomes instead of only reading about them.
  - - Compares: Choices of the larger later reward against the smaller sooner one when the delays are waited out.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-fixed-choice-discrete-trials"></span>Fixed-Choice Discrete Trials
  - The participant answers a fixed list of now-or-later questions, such as the 27-item Monetary Choice Questionnaire, and the questions do not change with earlier answers. The pattern of answers gives the discount rate.
  - - Compares: Choices of the larger later reward against the smaller sooner one across a fixed set of amounts and delays.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-gain-vs-loss-framing"></span>Gain vs. Loss Framing
  - Besides the usual choices between receiving a smaller amount now or a larger amount later, the participant also chooses between paying a smaller amount now or a larger amount later.
  - - Compares: Discounting of delayed gains against discounting of delayed losses.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
* - <span id="variation-magnitude-manipulation"></span>Magnitude Manipulation
  - The whole procedure is run in separate blocks for small, medium and large reward amounts, to see whether the discount rate depends on how large the reward is.
  - - Compares: Discounting of small rewards against medium and large ones.
    - Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
```

## Key references

- McClure, S. M., Laibson, D. I., Loewenstein, G., & Cohen, J. D. (2004). Separate neural systems value immediate and delayed monetary rewards. *Science*, 306(5695), 503-507. ([DOI](https://doi.org/10.1126/science.1100907), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15486304/))
- Kable, J. W., & Glimcher, P. W. (2007). The neural correlates of subjective value during intertemporal choice. *Nature Neuroscience*, 10(12), 1625-1633. ([DOI](https://doi.org/10.1038/nn2007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17982449/))

## Further references

- Bickel, W. K., Koffarnus, M. N., Moody, L., & Wilson, A. G. (2014). The behavioral- and neuro-economic process of temporal discounting: A candidate behavioral marker of addiction. *Neuropharmacology*, 76, 518-527. ([DOI](https://doi.org/10.1016/j.neuropharm.2013.06.013), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23806805/))
- Kable, J. W. (2014). Valuation, intertemporal choice, and self-control. In *Neuroeconomics* (2nd ed., pp. 173-192). Academic Press. ([DOI](https://doi.org/10.1016/b978-0-12-416008-8.00010-3))
- Peters, J., & Büchel, C. (2011). The neural mechanisms of inter-temporal decision-making: Understanding variability. *Trends in Cognitive Sciences*, 15(5), 227-239. ([DOI](https://doi.org/10.1016/j.tics.2011.03.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21497544/))

## External links

- Cognitive Atlas: [temporal discounting task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949e98)

- BrainMap: [Delay Discounting](https://www.brainmap.org/taxonomy/paradigms/Delay_Discounting.html) (provisional); CogPO: [Delay Discounting Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Delay_Discounting_Task_Paradigm)

### Datasets

Datasets that may run the task, not yet checked:

- Cueing the future to reduce temporal discounting: [10.82901/nemar.on006446](https://doi.org/10.82901/nemar.on006446)

