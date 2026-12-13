(hedtsk_balloon_analog_risk)=
# Balloon Analog Risk Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** BART, Balloon Task, Balloon Analog Risk

Participants inflate a virtual balloon by clicking a pump button, earning money with each pump. The balloon may explode at any point, causing loss of all accumulated earnings for that trial. Participants can cash out at any time to save their earnings. The average number of pumps before cashing out indexes risk-taking propensity. BART risk-taking correlates with real-world risky behaviors. fMRI reveals activation in ventromedial PFC, anterior insula, and striatal regions during risk assessment.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants sequentially pump a virtual balloon for incremental monetary reward. Each pump risks the balloon popping and losing that trial's earnings. They can stop and bank at any time.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency cue: Depends on the variation
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-one-option-with-stop">one option with stop</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-risk">amount vs risk</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>, <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
- Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>, <a href="vocabulary.html#setting-reward-probability">reward probability</a>
- Material: A virtual balloon that grows with each pump and may pop, with the money earned on the trial shown.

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

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-balloon-analog-risk-task-original-form"></span>Balloon Analog Risk Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
* - <span id="variation-bart-with-loss-domain"></span>BART with Loss Domain
  - Each balloon starts full of money and every pump removes some while raising the chance of a larger loss, so the same pump-or-stop structure is framed as accepting loss rather than chasing gain.
  - - Sign: <a href="vocabulary.html#motivator-sign-loss">loss</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation)
* - <span id="variation-bart-y-youth-version"></span>BART-Y (Youth Version)
  - A named children's instrument with points toward a prize, a simpler display and a progress meter; the pump-or-collect decision is unchanged.
  - - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Population: <a href="vocabulary.html#facet-population-children">children</a>, <a href="vocabulary.html#facet-population-adolescents">adolescents</a>
* - <span id="variation-social-context-bart"></span>Social Context BART
  - The participant plays while observed, or sees how other people pumped, instead of playing alone.
  - - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-being-observed">being observed</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
* - <span id="variation-variable-explosion-probability"></span>Variable Explosion Probability
  - Balloon color signals which hidden pop schedule applies, so the participant learns within the session which colors are risky.
  - - Contingency cue: <a href="vocabulary.html#rule-choose-for-payoff-contingency-cue-per-trial-cue">per trial cue</a>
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

