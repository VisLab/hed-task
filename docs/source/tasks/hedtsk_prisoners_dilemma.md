(hedtsk_prisoners_dilemma)=
# Prisoner's Dilemma Task

**Family:** [Social cognition and social choice tasks](families/social_cognition_and_games.md)

**Also known as:** Prisoner's Dilemma, PD, Iterated Prisoner's Dilemma, Iterated PD

The Prisoner's Dilemma is a canonical game theory paradigm for studying cooperation and defection under strategic interdependence. Two players simultaneously choose to cooperate or defect. Mutual cooperation yields moderate rewards for both; mutual defection yields low rewards for both; but if one defects while the other cooperates, the defector receives the highest reward and the cooperator receives nothing (or a penalty). The dominant strategy in single-shot play is to defect, yet human participants frequently cooperate, particularly in iterated versions. The task is central to research on trust, reciprocity, altruism, and the neural substrates of social decision-making.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Two players simultaneously choose to cooperate or defect. Payoffs depend on both choices according to a matrix where mutual cooperation beats mutual defection but defection is individually tempting.
- Game type: <a href="vocabulary.html#game-interact-with-agent">Play against another player</a>
- Exit option: Depends on the variation
- Move order: Depends on the variation
- Partner: Depends on the variation
- Players acting: Depends on the variation
- Repetition: Depends on the variation
- Transfer transformation: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-joint-moves">joint moves</a>
- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
- Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
- Material: A payoff matrix of money amounts for each combination of the two players' choices to cooperate or defect.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Payoff matrix values
  - One-shot vs. iterated
  - Partner identity (human, computer, in-group)
  - Communication allowed or not
  - Move order (sequential vs. simultaneous)
  - Number of players and move granularity (public goods contribution)
  - Punishment option after choices are revealed
  - Exit option (opt out for a guaranteed small payoff vs. none)
- Measures:
  - Cooperation rate
  - Payoff earned
  - Tit-for-tat and other strategy classification
  - First-move cooperation

## Cognitive processes

Every variation of the task is designed to engage:

- [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making)
- [Cooperation](../processes/social_cognition_and_strategic_social_choice.md#hed-cooperation)
- [Competition](../processes/social_cognition_and_strategic_social_choice.md#hed-competition)
- [Reciprocity](../processes/social_cognition_and_strategic_social_choice.md#hed-reciprocity)
- [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use)
- [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-continuous-pd"></span>Continuous PD
  - Each player chooses how much to cooperate on a scale, for example how much of an endowment to transfer to the partner, rather than making a yes-or-no choice.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-iterated-pd-repeated-games"></span>Iterated PD (Repeated Games)
  - The same two players choose repeatedly and see each other's past choices after every round, so conditional strategies become possible.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-iterated">iterated</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-multiplayer-public-goods-version"></span>Multiplayer/Public Goods Version
  - Several players each contribute an amount to a shared pool that is multiplied and divided equally among all, so there are many players and each chooses an amount rather than simply cooperating or defecting.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-group">group</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-several">several</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Transfer transformation: <a href="vocabulary.html#rule-interact-with-agent-transfer-transformation-multiplied">multiplied</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-optional-prisoner-s-dilemma"></span>Optional Prisoner's Dilemma
  - Each player may opt out for a guaranteed small payoff, and those who play face the usual choice.
  - - Exit option: <a href="vocabulary.html#rule-interact-with-agent-exit-option-available">available</a>
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-pd-against-computer-opponents"></span>PD against Computer Opponents
  - The other player is a program following a fixed strategy such as always cooperate, always defect or tit-for-tat, and the participant may or may not be told.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-computer">computer</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-pd-with-punishment-option"></span>PD with Punishment Option
  - After the choices are revealed, a player or an observing third party can pay from their own money to reduce a defector's earnings.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
* - <span id="variation-pd-with-reputation-information"></span>PD with Reputation Information
  - Before choosing, the participant is shown how often the current partner cooperated in earlier games with other people.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-prisoner-s-dilemma-task-original-form"></span>Prisoner's Dilemma Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-sequential-pd"></span>Sequential PD
  - One player chooses first and the second sees that choice before choosing.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
```

## Key references

- Rilling, J. K., Gutman, D. A., Zeh, T. R., Pagnoni, G., Berns, G. S., & Kilts, C. D. (2002). A neural basis for social cooperation. *Neuron*, 35(2), 395-405. ([DOI](https://doi.org/10.1016/s0896-6273(02)00755-9), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12160756/))
- Fehr, E., & Fischbacher, U. (2003). The nature of human altruism. *Nature*, 425(6960), 785-791. ([DOI](https://doi.org/10.1038/nature02043), [PubMed](https://pubmed.ncbi.nlm.nih.gov/14574401/))

## Further references

- Rand, D. G., & Nowak, M. A. (2013). Human cooperation. *Trends in Cognitive Sciences*, 17(8), 413-425. ([DOI](https://doi.org/10.1016/j.tics.2013.06.003), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23856025/))
- Engel, C., & Zhurakhovska, L. (2016). When is the risk of cooperation worth taking? The prisoner's dilemma as a game of multiple motives. *Applied Economics Letters*, 23(16), 1157-1161. ([DOI](https://doi.org/10.1080/13504851.2016.1139672))
- Declerck, C. H., Boone, C., & Emonds, G. (2013). When do people cooperate? The neuroeconomics of prosocial decision making. *Brain and Cognition*, 81(1), 95-117. ([DOI](https://doi.org/10.1016/j.bandc.2012.09.009), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23174433/))
- Peysakhovich, A., Nowak, M. A., & Rand, D. G. (2014). Humans display a 'cooperative phenotype' that is domain general and temporally stable. *Nature Communications*, 5, 4939. ([DOI](https://doi.org/10.1038/ncomms5939), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25225950/))

## External links

- Cognitive Atlas: [prisoner's dilemma (PD)](https://www.cognitiveatlas.org/task/id/tsk_KRl3zbyaJcKWM)

