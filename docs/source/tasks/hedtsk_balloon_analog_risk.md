(hedtsk_balloon_analog_risk)=
# Sequential Risk-Taking Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** Balloon Analog Risk Task, BART, Balloon Task, Balloon Analog Risk

Participants pump a virtual balloon one pump at a time. Each pump changes what is at stake on that balloon and carries a risk that the balloon bursts, which ends the trial and loses what was at stake; the participant can stop at any time and keep what they have, and then a new balloon follows. The number of pumps taken before stopping indexes risk-taking and correlates with risky behavior in everyday life. fMRI shows activation in ventromedial prefrontal cortex, anterior insula and striatal regions during risk assessment.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: The participant pumps a virtual balloon one pump at a time; each pump changes what is at stake and may burst the balloon. The participant can stop at any time and keep what the balloon has earned, after which a new balloon follows.
- Compares: Pumping on against stopping, balloon after balloon, across balloons or conditions that differ in the risk of bursting or in what is at stake.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency cue: Depends on the variation
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-one-option-with-stop">one option with stop</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-risk">amount vs risk</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation
- Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>, <a href="vocabulary.html#setting-reward-probability">reward probability</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Explosion probability function (risk schedule)
  - Reward per pump
  - Number of trials
  - Pump decision (committed in advance vs. during inflation)
  - Outcome domain (loss vs. gain)
- Measures:
  - Adjusted average pumps on un-popped balloons (risk-taking index)
  - Total earnings
  - Pump-by-pump decision sequences
  - Response rate across trial segments

## Cognitive processes

Every variation of the task is designed to engage:

- [Risk processing](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-risk-processing)
- [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making)
- [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)
- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-bart-with-loss-domain"></span>BART with Loss Domain
  - Each balloon starts full of money and every pump removes some of it while raising the chance of a larger loss, so the same pump-or-stop decision is framed as accepting loss rather than chasing gain.
  - - Compares: Pumping on against stopping when each pump costs money instead of earning it.
    - Sign: <a href="vocabulary.html#motivator-sign-loss">loss</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation)
* - <span id="variation-bart-y-youth-version"></span>BART-Y (Youth Version)
  - A version for children and adolescents with a simpler display and a progress meter, in which the points earned count toward a prize. The participant pumps a balloon or collects the points, as in other versions of the task.
  - - Compares: Pumping on against collecting the points, balloon after balloon, in children and adolescents.
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Population: <a href="vocabulary.html#facet-population-children">children</a>, <a href="vocabulary.html#facet-population-adolescents">adolescents</a>
* - <span id="variation-social-context-bart"></span>Social Context BART
  - The participant pumps balloons while being watched, or after seeing how many pumps other people took, instead of playing alone.
  - - Compares: Pumps taken when observed or shown what others did against pumps taken when playing alone.
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-being-observed">being observed</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
* - <span id="variation-standard-bart"></span>Standard BART
  - A balloon appears with a pump button. Each pump adds money to a temporary bank and may burst the balloon, which loses the money of that balloon; the participant can collect the money at any time, and a new balloon follows. The bursting points are random and differ between balloons.
  - - Compares: Pumping on against collecting the money, balloon after balloon.
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
* - <span id="variation-variable-explosion-probability"></span>Variable Explosion Probability
  - The color of the balloon tells which hidden bursting schedule applies, so that over the session the participant learns which colors are risky and which are safe.
  - - Compares: Pumps taken on balloons of colors with a low risk of bursting against colors with a high risk.
    - Contingency cue: <a href="vocabulary.html#rule-choose-for-payoff-contingency-cue-per-trial-cue">per trial cue</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
```

## Key references

- Lejuez, C. W., Read, J. P., Kahler, C. W., et al. (2002). Evaluation of a behavioral measure of risk taking: The Balloon Analogue Risk Task (BART). *Journal of Experimental Psychology: Applied*, 8(2), 75-84. ([DOI](https://doi.org/10.1037/1076-898x.8.2.75), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12075692/))
- Rao, H., Korczykowski, M., Pluta, J., Hoang, A., & Detre, J. A. (2008). Neural correlates of voluntary and involuntary risk taking in the human brain. *NeuroImage*, 42(2), 902-910. ([DOI](https://doi.org/10.1016/j.neuroimage.2008.05.046), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18582578/))
- Schonberg, T., Fox, C. R., & Poldrack, R. A. (2011). Mind the gap: Bridging economic and naturalistic risk-taking with cognitive neuroscience. *Trends in Cognitive Sciences*, 15(1), 11-19. ([DOI](https://doi.org/10.1016/j.tics.2010.10.002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/21130018/))

## Further references

- Pleskac, T. J. (2008). Decision making and learning while taking sequential risks. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 34(1), 167-185. ([DOI](https://doi.org/10.1037/0278-7393.34.1.167), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18194061/))
- Wallsten, T. S., Pleskac, T. J., & Lejuez, C. W. (2005). Modeling behavior in a clinically diagnostic sequential risk-taking task. *Psychological Review*, 112(4), 862-880. ([DOI](https://doi.org/10.1037/0033-295x.112.4.862), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16262471/))
- Hunt, M. K., Hopko, D. R., Bare, R., Lejuez, C. W., & Robinson, E. V. (2005). Construct validity of the Balloon Analog Risk Task (BART). *Assessment*, 12(4), 416-428. ([DOI](https://doi.org/10.1177/1073191105278740), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16244122/))

## External links

- Cognitive Atlas: [balloon analogue risk task](https://www.cognitiveatlas.org/task/id/trm_4d559bcd67c18)

### Datasets

Datasets that may run the task, not yet checked:

- Subthalamic local field potentials during the balloon analogue risk task (Pearson et al., 2017): Parkinson's disease DBS surgery (derivative: decimated LFP): [10.82901/nemar.nm000401](https://doi.org/10.82901/nemar.nm000401)

