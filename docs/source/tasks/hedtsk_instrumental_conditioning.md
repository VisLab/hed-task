(hedtsk_instrumental_conditioning)=
# Instrumental Conditioning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** Operant Conditioning, Instrumental Learning, PIT, Pavlovian-Instrumental Transfer

The participant makes voluntary responses, such as button presses, that earn a reward or avoid an unpleasant outcome, with the outcome delivered according to a schedule that counts responses or time. What is measured is how responding follows the schedule, the value of the outcome and whether the response still produces it. It shows how actions are learned and controlled by their consequences.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants make responses (button presses, lever responses) that produce outcomes (rewards or unpleasant events) according to a schedule. Optional: the value of the outcome or the link between response and outcome is changed, and responding is tested, often without outcomes being given.
- Compares: Responding for an outcome under one schedule, outcome value or response-outcome link against another.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-effort">amount vs effort</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Reinforcement schedule (fixed ratio, variable ratio, fixed interval, variable interval, progressive ratio)
  - Outcome valence
  - Contingency degradation
  - Pavlovian-instrumental transfer
  - Number of concurrent options (concurrent schedules)
- Measures:
  - Response rate
  - Choice probability
  - Sensitivity to contingency and outcome devaluation
  - Transfer effects between Pavlovian cues and instrumental actions

## Cognitive processes

Every variation of the task is designed to engage:

- [Instrumental conditioning](../processes/associative_learning_and_reinforcement.md#hed-instrumental-conditioning)
- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Goal-directed behavior](../processes/associative_learning_and_reinforcement.md#hed-goal-directed-behavior)
- [Habit](../processes/associative_learning_and_reinforcement.md#hed-habit)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one of a set of categories, on each item; the player is told beforehand. The response is made freely over a stretch of time, not once on each trial.
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-avoidance-learning"></span>Avoidance Learning
  - The response prevents or ends an unpleasant outcome, such as a shock, a loud noise or the loss of money, instead of earning a reward.
  - - Compares: Responding that prevents the unpleasant outcome against responding that does not.
    - Sign: <a href="vocabulary.html#motivator-sign-loss">loss</a>
    - What: <a href="vocabulary.html#motivator-what-aversive">aversive</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-noise">noise</a>, <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Also engages: [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception)
* - <span id="variation-concurrent-choice"></span>Concurrent Choice
  - Two or more response options are available at once, each paying on its own schedule, so the participant divides their responses among options whose payoff rates they are not told.
  - - Compares: Shares of responses to one option against another as their payoff rates differ.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)
* - <span id="variation-contingency-degradation"></span>Contingency Degradation
  - After training, the reward is also delivered when the participant does not respond, so the response no longer controls the outcome.
  - - Compares: Responding when it controls the reward against responding after the reward comes whether or not they respond.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>
* - <span id="variation-devaluation-paradigm"></span>Devaluation Paradigm
  - After the response has been trained, the earned outcome is made less desirable, and responding is then tested without any reward being given.
  - - Compares: Responding for the outcome after it is devalued against before.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-devaluation">devaluation</a>, <a href="vocabulary.html#phase-test">test</a>
* - <span id="variation-outcome-specific-pavlovian-instrumental-transfer-pit"></span>Outcome-Specific Pavlovian-Instrumental Transfer (PIT)
  - In a separate phase the participant sees cues paired with outcomes, without responding. In a final test the cues appear while the participant responds freely, and each cue can raise responding for the outcome it was paired with.
  - - Compares: Responding during a cue paired with the outcome that the response earns against during a cue paired with another outcome.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
    - Also engages: [Pavlovian conditioning](../processes/associative_learning_and_reinforcement.md#hed-pavlovian-conditioning)
* - <span id="variation-reinforcement-schedule-learning"></span>Reinforcement Schedule Learning
  - The participant makes a response, such as pressing a button, and rewards such as food, money or points follow according to a schedule that counts responses or time (fixed or variable ratio or interval).
  - - Compares: Response rates and choices under one reinforcement schedule against another.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-food">food</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-points">points</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-food">food</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
```

## Key references

- Schultz, W., Dayan, P., & Montague, P. R. (1997). A neural substrate of prediction and reward. *Science*, 275(5306), 1593-1599. ([DOI](https://doi.org/10.1126/science.275.5306.1593), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9054347/))
- Haber, S. N., & Knutson, B. (2010). The reward circuit: Linking primate anatomy and human imaging. *Neuropsychopharmacology*, 35(1), 4-26. ([DOI](https://doi.org/10.1038/npp.2010.129), [PubMed](https://pubmed.ncbi.nlm.nih.gov/20736993/))

## Further references

- Balleine, B. W., & O'Doherty, J. P. (2010). Human and rodent homologies in action control: Corticostriatal determinants of goal-directed and habitual action. *Neuropsychopharmacology*, 35(1), 48-69. ([DOI](https://doi.org/10.1038/npp.2009.131), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19776734/))
- Dolan, R. J., & Dayan, P. (2013). Goals and habits in the brain. *Neuron*, 80(2), 312-325. ([DOI](https://doi.org/10.1016/j.neuron.2013.09.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24139036/))
- Lee, S. W., Shimojo, S., & O'Doherty, J. P. (2014). Neural computations underlying arbitration between model-based and model-free learning. *Neuron*, 81(3), 687-699. ([DOI](https://doi.org/10.1016/j.neuron.2013.11.028), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24507199/))
- Gillan, C. M., Kosinski, M., Whelan, R., Phelps, E. A., & Daw, N. D. (2016). Characterizing a psychiatric symptom dimension related to deficits in goal-directed control. *eLife*, 5, e11305. ([DOI](https://doi.org/10.7554/elife.11305), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26928075/))

## External links

- Cognitive Atlas: [instrumental learning task](https://www.cognitiveatlas.org/task/id/trm_4f2414059baa8)

