(hedtsk_prisoners_dilemma)=
# Prisoner's Dilemma Task

**Family:** [Social cognition and social choice tasks](families/social_cognition_and_games.md)

**Also known as:** Prisoner's Dilemma, PD, Iterated Prisoner's Dilemma, Iterated PD

Players choose whether to cooperate or defect, or how much to cooperate, and what each earns depends on all the choices. Mutual cooperation pays more than mutual defection, but defecting against a cooperator pays the most and leaves the cooperator with the least. Defection is the best reply in single-shot play, yet people often cooperate, especially when the game is repeated. The task is central to research on trust, reciprocity and the neural basis of social decision-making.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Players choose whether (or how much) to cooperate; the payoffs depend on all the choices. Mutual cooperation pays more than mutual defection, but defecting against a cooperator pays the most.
- Compares: Cooperating against defecting, when the payoffs make defection individually tempting but mutual cooperation better for all.
- Game type: <a href="vocabulary.html#game-interact-with-agent">Play against another player</a>
- Exit option: Depends on the variation
- Move order: Depends on the variation
- Other player move: <a href="vocabulary.html#rule-interact-with-agent-other-player-move-same-choice">same choice</a>
- Partner: Depends on the variation
- Players acting: Depends on the variation
- Repetition: Depends on the variation
- Transfer transformation: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-joint-moves">joint moves</a>
- What: Depends on the variation
- Real: Depends on the variation
- Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>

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

Every variation listed here also has, beyond the base form:

- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
- Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-continuous-pd"></span>Continuous PD
  - Each player chooses how much to cooperate on a scale, for example how much of an endowment to give the partner, instead of making a yes-or-no choice.
  - - Compares: Amounts given to the partner against amounts kept, on a scale.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a number, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-iterated-pd-repeated-games"></span>Iterated PD (Repeated Games)
  - The same two players choose repeatedly and see each other's past choices after every round, so strategies that depend on the partner's earlier choices become possible.
  - - Compares: Cooperation after the partner cooperated against cooperation after the partner defected.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-iterated">iterated</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-multiplayer-public-goods-version"></span>Multiplayer/Public Goods Version
  - Several players each decide how much of their money to put into a shared pool, which is multiplied and divided equally among all; each chooses an amount, not simply cooperate or defect.
  - - Compares: Amounts put into the shared pool against amounts kept.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-group">group</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-several">several</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Transfer transformation: <a href="vocabulary.html#rule-interact-with-agent-transfer-transformation-multiplied">multiplied</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a number, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-one-shot-prisoner-s-dilemma"></span>One-Shot Prisoner's Dilemma
  - Two players choose at the same time, without knowing the other's choice, whether to cooperate or defect, once. Mutual cooperation pays moderately, mutual defection pays little, and defecting against a cooperator pays the most.
  - - Compares: Cooperating against defecting, with a payoff matrix that makes defection individually tempting.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-optional-prisoner-s-dilemma"></span>Optional Prisoner's Dilemma
  - Each player may opt out for a guaranteed small payoff, and those who play make the usual choice between cooperating and defecting.
  - - Compares: Cooperation among players who chose to play against opting out for the small payoff.
    - Exit option: <a href="vocabulary.html#rule-interact-with-agent-exit-option-available">available</a>
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 3 categories, on each item; the player is told beforehand. Cooperate, defect or opt out.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-pd-against-computer-opponents"></span>PD against Computer Opponents
  - The other player is a program that follows a fixed strategy, such as always cooperate, always defect or tit-for-tat, and the participant may or may not be told that it is a program.
  - - Compares: Cooperation against programs that follow different strategies.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-computer">computer</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-pd-with-punishment-option"></span>PD with Punishment Option
  - After the choices are revealed, a player or an observing third party can pay from their own money to reduce a defector's earnings.
  - - Compares: Cooperation and costly punishment of defectors against play without a punishment option.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. Cooperate or defect.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: a number, on each item; the player is told beforehand. How much to pay to reduce a defector's earnings, once the choices are shown; asked of a player or of an onlooker.
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
* - <span id="variation-pd-with-reputation-information"></span>PD with Reputation Information
  - Before choosing, the participant is shown how often the current partner cooperated in earlier games with other people.
  - - Compares: Cooperation with partners who cooperated often against partners who cooperated rarely.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
* - <span id="variation-sequential-pd"></span>Sequential PD
  - One player chooses first, and the second player sees that choice before choosing to cooperate or defect.
  - - Compares: Cooperation by the second player after the first cooperated against after the first defected.
    - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. The first player's answer: cooperate or defect.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. The second player's answer, once the first choice is shown: cooperate or defect.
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

- BrainMap: [Competition/Cooperation](https://www.brainmap.org/taxonomy/paradigms/Competition-Cooperation.html) (close match, provisional)

