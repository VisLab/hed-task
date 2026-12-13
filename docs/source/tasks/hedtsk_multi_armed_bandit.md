(hedtsk_multi_armed_bandit)=
# Multi-Armed Bandit Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** MAB, Bandit Task, K-Armed Bandit, Multi-Armed Bandit

Participants choose among multiple options (the "arms" of a slot machine), each yielding rewards with unknown and often changing probabilities. The central challenge is the explore-exploit dilemma: whether to exploit the currently best-known option or explore alternatives that might yield higher returns. Reward probabilities may be stationary or volatile (drifting over time), with the volatile version (restless bandit) requiring continuous updating of value estimates. This paradigm is the dominant tool in computational psychiatry for studying reinforcement learning, and its computational tractability - fitting with Bayesian, Kalman-filter, or upper-confidence-bound models - has made it central to understanding decision-making deficits in addiction, schizophrenia, depression, and anxiety.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants choose repeatedly among multiple options (arms) that deliver stochastic rewards drawn from different distributions. They must balance exploring unknown options with exploiting known good ones.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency cue: Depends on the variation
- Contingency stability: Depends on the variation
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-explore-vs-exploit">explore vs exploit</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-number-of-alternatives">number of alternatives</a>, <a href="vocabulary.html#setting-number-of-trials">number of trials</a>
- Material: Several options, the arms of a slot machine, each paying out rewards with unknown probabilities that are stationary or drifting.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Number of arms
  - Reward distributions (stationary vs. drifting)
  - Horizon length
  - Information asymmetry
  - Cue before each trial (contextual vs. none)
  - Effort cost of sampling an option
- Measures:
  - Total reward earned
  - Exploration-exploitation ratio
  - Fit to reinforcement learning models (learning rate, inverse temperature)
  - Regret

## Cognitive processes

Every variation of the task is designed to engage:

- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)
- [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)
- [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-bandit-with-effort-cost"></span>Bandit with Effort Cost
  - Choosing or sampling an option costs key presses or a hard task, so exploration carries an effort cost on top of the usual tradeoff.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-effort-cost">effort cost</a>
    - Also engages: [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation)
* - <span id="variation-contextual-bandit"></span>Contextual Bandit

    Cognitive Atlas: [contextual bandit](https://www.cognitiveatlas.org/task/id/tsk_3ICXMd8R3ekcb)
  - A cue shown on each trial predicts which option is better, so the participant learns which choice goes with which cue.
  - - Contingency cue: <a href="vocabulary.html#rule-choose-for-payoff-contingency-cue-per-trial-cue">per trial cue</a>
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>
    - Also engages: [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
* - <span id="variation-four-armed-bandit-with-reversal"></span>Four-Armed Bandit with Reversal
  - Four options whose reward probabilities swap at unannounced points.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning)
* - <span id="variation-multi-armed-bandit-task-original-form"></span>Multi-Armed Bandit Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>
* - <span id="variation-restless-volatile-bandit"></span>Restless (Volatile) Bandit
  - Each option's reward probability or amount drifts slowly and randomly over the session, so the best option changes.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-drifting">drifting</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>
* - <span id="variation-social-bandit"></span>Social Bandit
  - The choices or outcomes of another player are shown before or alongside the participant's own.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
    - Also engages: [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making)
```

## Studies compared with this task

- [Campbell et al. (2023)](../papers/campbell_2023_electrophysiological_markers_aberrant.md), Three-armed bandit task with alcohol and non-alcohol beverage stimuli (dataset label ThreeArmedBandit): new variant; 3 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_brain_potentials_associated.md), Door guessing task with reward-probability cues (Experiment 1): new task, compared with the base form; 6 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_brain_potentials_associated.md), Balloon guessing task with block-wise reward frequency (Experiment 2): new task, compared with the base form; 4 differences (draft model)
- [Hajcak et al. (2006)](../papers/hajcak_2006_feedback_related_negativity.md), Four-door gambling task with four outcome values (Experiment 1): new task, compared with the base form; 5 differences (draft model)
- [Hajcak et al. (2006)](../papers/hajcak_2006_feedback_related_negativity.md), Five-door gambling task with a break-even outcome (Experiment 2): new task, compared with the base form; 5 differences (draft model)
- [Hassall et al. (2022)](../papers/hassall_2022_task_level_value.md), Casino slot-machine gambling task (low-, mid- and high-value casinos): new variant of the variant "Contextual Bandit"; 6 differences (draft model)

## Key references

- Daw, N. D., O'Doherty, J. P., Dayan, P., Seymour, B., & Dolan, R. J. (2006). Cortical substrates for exploratory decisions in humans. *Nature*, 441, 876-879. ([DOI](https://doi.org/10.1038/nature04766), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16778890/))

## Further references

- Gershman, S. J. (2018). Deconstructing the human algorithms for exploration. *Cognition*, 173, 34-42. ([DOI](https://doi.org/10.1016/j.cognition.2017.12.014), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29289795/))
- Schulz, E., & Gershman, S. J. (2019). The algorithmic architecture of exploration in the human brain. *Current Opinion in Neurobiology*, 55, 7-14. ([DOI](https://doi.org/10.1016/j.conb.2018.11.003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30529148/))
- Cogliati Dezza, I., Yu, A. J., Cleeremans, A., & Alexander, W. (2017). Learning the value of information and reward over time when solving exploration-exploitation problems. *Scientific Reports*, 7, 16919. ([DOI](https://doi.org/10.1038/s41598-017-17237-w), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29209058/))
- Chakroun, K., Mathar, D., Wiehler, A., Ganzer, F., & Peters, J. (2020). Dopaminergic modulation of the exploration/exploitation trade-off in human decision-making. *eLife*, 9, e51260. ([DOI](https://doi.org/10.7554/elife.51260), [PubMed](https://pubmed.ncbi.nlm.nih.gov/32484779/))

## External links

- Cognitive Atlas: [Volatile Bandit](https://www.cognitiveatlas.org/task/id/trm_5696b180169bd) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Average Task Value: [10.82901/nemar.on004147](https://doi.org/10.82901/nemar.on004147) (variation [Contextual Bandit](#variation-contextual-bandit))
- EEG: RL Task (3-Armed Bandit) with alcohol cues in hazardous drinkers and ctls: [10.82901/nemar.on004595](https://doi.org/10.82901/nemar.on004595)
- EEG: RL Task (3-Armed Bandit) with alcohol cues in hazardous drinkers and ctls: [10.82901/nemar.on005907](https://doi.org/10.82901/nemar.on005907)

Datasets that may run the task, not yet checked:

- EEG: Three armed bandit gambling task: [10.82901/nemar.on003458](https://doi.org/10.82901/nemar.on003458)

