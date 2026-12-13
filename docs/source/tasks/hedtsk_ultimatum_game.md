(hedtsk_ultimatum_game)=
# Ultimatum Game Task

**Family:** [Social cognition and social choice tasks](families/social_cognition_and_games.md)

**Also known as:** Ultimatum Game, UG

Two players divide a sum of money. The proposer suggests a division; the responder accepts (both get the proposed split) or rejects (both get nothing). Typically played with computer-controlled offers varying from fair (50-50) to unfair (90-10). Unfair offers activate the anterior insula (negative emotion, inequity aversion) and are rejected at high rates, even at personal cost. The task demonstrates the interplay between emotional reactions and rational economic considerations in social decision-making.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A proposer splits a sum of money. The responder can accept (both keep their shares) or reject (neither gets anything).
- Game type: <a href="vocabulary.html#game-interact-with-agent">Play against another player</a>
- Move order: Depends on the variation
- Partner: <a href="vocabulary.html#rule-interact-with-agent-partner-human">human</a>
- Players acting: Depends on the variation
- Repetition: Depends on the variation
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-joint-moves">joint moves</a>
- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
- Material: A proposed split of a sum of money, from fair (50-50) to unfair (90-10).

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Offer fairness (proportion offered)
  - Endowment size
  - Proposer identity (human, computer)
  - Cultural context
  - Response method (strategy method vs. direct response)
  - Number of rounds (repeated play vs. one shot)
  - Punishment by a third party (observer pays to reduce earnings)
  - Number of proposers (competing offers)
  - Information about the sum (asymmetric vs. shared)
- Measures:
  - Rejection rate as function of offer
  - Minimum acceptable offer
  - Proposer strategy (modal offer)
  - FMRI anterior insula activation to unfair offers

## Cognitive processes

Every variation of the task is designed to engage:

- [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making)
- [Reciprocity](../processes/social_cognition_and_strategic_social_choice.md#hed-reciprocity)
- [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation)
- [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation)

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-anonymous-vs-identified-partners"></span>Anonymous vs. Identified Partners
  - Players either stay anonymous or learn who the partner is, see a photo or meet them before playing.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>, <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
* - <span id="variation-multi-round-ultimatum"></span>Multi-Round Ultimatum
  - The same two players repeat the game over several rounds with outcomes shown, possibly swapping roles.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-iterated">iterated</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-proposer-competition"></span>Proposer Competition
  - Several proposers each make an offer to one responder, who may accept at most one.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-several">several</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
* - <span id="variation-strategy-method"></span>Strategy Method
  - The responder commits to a minimum acceptable offer, or an accept/reject answer for every possible offer, before seeing the actual offer, so the two moves are effectively made without knowledge of each other.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-simultaneous">simultaneous</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
* - <span id="variation-third-party-punishment"></span>Third-Party Punishment
  - A third player who is not part of the split can pay from their own money to reduce the proposer's earnings after an unfair offer; this observer is usually the participant of interest.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-several">several</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
* - <span id="variation-ultimatum-game-task-original-form"></span>Ultimatum Game Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
* - <span id="variation-ultimatum-with-earned-vs-windfall-endowment"></span>Ultimatum with Earned vs. Windfall Endowment
  - The proposer either earns the sum in a prior task or is simply given it before the same game is played.
  - - Move order: <a href="vocabulary.html#rule-interact-with-agent-move-order-sequential">sequential</a>
    - Players acting: <a href="vocabulary.html#rule-interact-with-agent-players-acting-both">both</a>
    - Repetition: <a href="vocabulary.html#rule-interact-with-agent-repetition-one-shot">one shot</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
```

## Key references

- Guth, W., Schmittberger, R., & Schwarze, B. (1982). An experimental analysis of ultimatum bargaining. *Journal of Economic Behavior & Organization*, 3(4), 367-388. ([DOI](https://doi.org/10.1016/0167-2681(82)90011-7))
- Sanfey, A. G., Rilling, J. K., Aronson, J. A., Nystrom, L. E., & Cohen, J. D. (2003). The neural basis of economic decision-making in the Ultimatum Game. *Science*, 300(5626), 1755-1758. ([DOI](https://doi.org/10.1126/science.1082976), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12805551/))
- Feng, C., Luo, Y. J., & Krueger, F. (2015). Neural signatures of fairness-related normative decision-making in the ultimatum game: A coordinate-based meta-analysis. *Human Brain Mapping*, 36(2), 591-602. ([DOI](https://doi.org/10.1002/hbm.22649))

## Further references

- Gabay, A. S., Radua, J., Kempton, M. J., & Mehta, M. A. (2014). The Ultimatum Game and the brain: A meta-analysis of neuroimaging studies. *Neuroscience & Biobehavioral Reviews*, 47, 549-558. ([DOI](https://doi.org/10.1016/j.neubiorev.2014.10.014), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25454357/))
- Henrich, J., Boyd, R., Bowles, S., et al. (2005). "Economic man" in cross-cultural perspective: Behavioral experiments in 15 small-scale societies. *Behavioral and Brain Sciences*, 28(6), 795-815. ([DOI](https://doi.org/10.1017/s0140525x05000142), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16372952/))

## External links

- Cognitive Atlas: [Ultimatum Game (UG)](https://www.cognitiveatlas.org/task/id/trm_553e8882e3cb6)

### Datasets

Datasets that may run the task, not yet checked:

- Intraoperative microelectrode recordings in human substantia nigra and globus pallidus during a social ultimatum game: [10.82901/nemar.nm000477](https://doi.org/10.82901/nemar.nm000477)
- Fribourg Ultimatum Game in Schizophrenia Study: [10.82901/nemar.on004000](https://doi.org/10.82901/nemar.on004000)

