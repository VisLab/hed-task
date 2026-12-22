(hedtsk_causal_learning)=
# Causal Learning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** Contingency Judgment Task, Contingency Learning Task, Causal Judgment Task, Causal Induction Task, Delta-P Task, Allergy Prediction Task

Participants observe a series of cases in each of which a possible cause is present or absent and an outcome occurs or does not, such as a food and an allergic reaction. They then rate how strongly the cause produces the outcome, or predict the outcome case by case. The ratings are set against the real contingency between cause and outcome, which shows how people infer causal strength from co-occurrence.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants observe cases showing whether a candidate cause is present and whether an outcome follows. They judge how strongly the cause produces the outcome, or predict the outcome case by case.
- Compares: Ratings for causes after which the outcome is more frequent than without them against causes after which it is as frequent or less frequent.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-pairs">pairs</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-cued-recall">cued recall</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-set-size">set size</a>, <a href="vocabulary.html#setting-target-probability">target probability</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Contingency (delta-P value: positive, zero, negative)
  - Outcome base rate (common vs. rare outcomes)
  - Cue competition (blocking, backward blocking, overshadowing, relative validity)
  - Number of trials
  - Trial-by-trial vs. summary presentation
  - Number of candidate causes
  - Temporal contiguity between cause and outcome
- Measures:
  - Causal strength ratings
  - Trial-by-trial prediction accuracy
  - Judgment latency
  - Sensitivity to contingency components (P(O|C) and P(O|~C) separately)
  - Blocking magnitude
  - Correspondence between judgments and normative models (delta-P, causal power, Rescorla-Wagner)

## Cognitive processes

Every variation of the task is designed to engage:

- [Causal reasoning](../processes/reasoning_and_problem_solving.md#hed-causal-reasoning)
- [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)
- [Probability judgment](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-probability-judgment)

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-causal-direction-manipulation"></span>Causal Direction Manipulation
  - The same cases are judged in two ways: predictively, asking whether the cause produces the effect, or diagnostically, asking which cause lies behind an observed effect.
  - - Compares: Predictive judgments against diagnostic judgments on the same cases.
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one step on an ordered scale, asked later; the player is told beforehand. In the diagnostic condition the question is which cause lies behind the effect.
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-contingency-judgment"></span>Contingency Judgment
  - Cases appear one at a time, each showing whether the candidate cause (a food, a medicine, a button press) is present and whether the outcome (an allergic reaction, a light) occurs. After the series the participant rates how strongly the cause produces the outcome.
  - - Compares: Ratings when the outcome follows the cause more often than it occurs without it against when it follows equally often or less often.
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one step on an ordered scale, asked later; the player is told beforehand. The rating says how strongly the cause produces the outcome.
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-summary-vs-sequential-presentation"></span>Summary vs. Sequential Presentation
  - The numbers of the four kinds of case (cause with outcome, cause without, no cause with, no cause without) are shown at once in a table, and the participant rates the causal strength. There is no series of trials.
  - - Compares: Ratings from a summary table against ratings of the same cases seen one at a time.
    - <a href="vocabulary.html#answer-answer-main-answer">Main answer</a>: one step on an ordered scale, on each item; the player is told beforehand. The rating says how strongly the cause produces the outcome.
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>
```

## Key references

- Shanks, D. R., & Dickinson, A. (1987). Associative accounts of causality judgment. *Psychology of Learning and Motivation*, 21, 229-261. ([DOI](https://doi.org/10.1016/s0079-7421(08)60030-4))
- Cheng, P. W. (1997). From covariation to causation: A causal power theory. *Psychological Review*, 104(2), 367-405. ([DOI](https://doi.org/10.1037/0033-295x.104.2.367))
- Dickinson, A., Shanks, D., & Evenden, J. (1984). Judgement of act-outcome contingency: The role of selective attribution. *Quarterly Journal of Experimental Psychology Section A*, 36(1), 29-50. ([DOI](https://doi.org/10.1080/14640748408401502))

## Further references

- De Houwer, J., & Beckers, T. (2002). A review of recent developments in research and theories on human contingency learning. *Quarterly Journal of Experimental Psychology Section B*, 55(4), 289-310. ([DOI](https://doi.org/10.1080/02724990244000034), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12350283/))
- Griffiths, T. L., & Tenenbaum, J. B. (2005). Structure and strength in causal induction. *Cognitive Psychology*, 51(4), 334-384. ([DOI](https://doi.org/10.1016/j.cogpsych.2005.05.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16168981/))
- Perales, J. C., Catena, A., Shanks, D. R., & Gonzalez, J. A. (2005). Dissociation between judgments and outcome-expectancy measures in covariation learning: A signal detection theory approach. *Journal of Experimental Psychology: Learning, Memory, and Cognition*, 31(5), 1105-1120. ([DOI](https://doi.org/10.1037/0278-7393.31.5.1105), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16248753/))
- Lu, H., Yuille, A. L., Liljeholm, M., Cheng, P. W., & Holyoak, K. J. (2008). Bayesian generic priors for causal learning. *Psychological Review*, 115(4), 955-984. ([DOI](https://doi.org/10.1037/a0013256), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18954210/))

