(hedtsk_category_learning)=
# Category Learning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** Weather Prediction, Probabilistic Classification Learning, Weather Prediction Task, WPT, Probabilistic Classification Learning Task

On each trial the participant sees one or more cues, such as cards or shapes, and predicts the category or outcome they belong to, then gets feedback. The cues are related to the outcome only probabilistically, or the category cannot be put into a simple rule, so learning is gradual and shows as a rising accuracy curve. The task shows how categories are learned from feedback, often without awareness of the rule.

## Base form

What every variation of the task has, unless its row below gives another answer. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants see cues or stimuli and predict an outcome or category on each trial, with feedback. The link between cues and outcome is probabilistic or too complex for a simple rule, so learning is gradual, over many trials. Optional: a later test uses new or reversed combinations, without feedback.
- Compares: Learning of the link between cues and outcome from feedback, compared between category structures, feedback types and stages of learning.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-dependent">stimulus dependent</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability learning</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-feedback-reliability">feedback reliability</a>, <a href="vocabulary.html#setting-set-size">set size</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Cue-outcome probability structure
  - Number of cues per trial
  - Feedback type (corrective, observational)
  - Concurrent vs. single task
  - Category structure (rule-based vs. information-integration)
- Measures:
  - Accuracy learning curve
  - Optimal response rate
  - Strategy analysis (multi-cue vs. single-cue)
  - Comparison to Parkinson patients (basal ganglia involvement)

## Cognitive processes

Every variation of the task is designed to engage:

- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
- [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization)
- [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use)
- [Procedural memory](../processes/implicit_and_statistical_learning.md#hed-procedural-memory)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-cause-outcome-prediction"></span>Cause-Outcome Prediction
  - Before each outcome is shown, the participant predicts whether it will occur and is then told what happened. Afterwards they also rate how strongly the cause produces the outcome.
  - - Compares: Predictions and ratings across conditions that differ in how often the outcome follows the cause.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
    - Settings: <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-target-probability">target probability</a>
    - Combined with: <a href="vocabulary.html#how-inserted">inserted</a>, <a href="vocabulary.html#game-study-then-test">study then test</a> (A rating of how strongly the cause produces the outcome follows the predictions)
    - Also engages: [Causal reasoning](../processes/reasoning_and_problem_solving.md#hed-causal-reasoning), [Probability judgment](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-probability-judgment)
* - <span id="variation-feedback-vs-observation-learning"></span>Feedback vs. Observation Learning
  - In one version the participant predicts each outcome and is told whether it was right. In the other, each card set is shown together with its outcome and the participant only watches. Both versions are then tested without feedback.
  - - Compares: Test accuracy after learning by feedback against after learning by observation.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand. When learning is by watching, a category is asked for only in the test afterwards.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
* - <span id="variation-information-integration-category-learning"></span>Information-Integration Category Learning
  - The stimuli are shapes that vary continuously on two or more dimensions, and the category depends on combining the dimensions in a way that cannot be put into a rule. The participant learns it from feedback.
  - - Compares: Learning of categories defined by combining dimensions against categories defined by a single dimension.
    - Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-rule-learning">rule learning</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-rule-based-category-learning-comparison"></span>Rule-Based Category Learning (comparison)
  - The stimuli are shapes that vary on several continuous dimensions, and the category is fixed by one dimension alone, so the participant can find the rule by testing hypotheses from the feedback.
  - - Compares: Learning of categories defined by a single dimension against categories defined by combining dimensions.
    - Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-rule-learning">rule learning</a>
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
    - Also engages: [Hypothesis testing](../processes/reasoning_and_problem_solving.md#hed-hypothesis-testing)
* - <span id="variation-transfer-test-variants"></span>Transfer Test Variants
  - After learning, a test phase shows card combinations that were never seen in training, or the trained cards with their outcome links reversed.
  - - Compares: Accuracy on new or reversed combinations against trained combinations.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
* - <span id="variation-weather-prediction"></span>Weather Prediction
  - Each trial shows one to three of four cards, and the participant predicts rain or sunshine and is told whether the prediction was right. Each card is linked to the outcome with a fixed probability, so no card set predicts the outcome perfectly.
  - - Compares: Accuracy for card sets that predict the outcome strongly against weakly, over the course of learning.
    - <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of 2 categories, on each item; the player is told beforehand.
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
```

## Key references

- Knowlton, B. J., Squire, L. R., & Gluck, M. A. (1994). Probabilistic classification learning in amnesia. *Learning & Memory*, 1(2), 106-120. ([DOI](https://doi.org/10.1101/lm.1.2.106), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10467589/))
- Poldrack, R. A., Prabhakaran, V., Seger, C. A., & Gabrieli, J. D. (1999). Striatal activation during acquisition of a cognitive skill. *Neuropsychology*, 13(4), 564-574. ([DOI](https://doi.org/10.1037/0894-4105.13.4.564), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10527065/))
- Seger, C. A. (2008). How do the basal ganglia contribute to categorization? Their roles in generalization, response selection, and learning via feedback. *Neuroscience & Biobehavioral Reviews*, 32(2), 265-278. ([DOI](https://doi.org/10.1016/j.neubiorev.2007.07.010), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17919725/))

## Further references

- Knowlton, B. J., & Patterson, T. K. (2018). Habit formation and the striatum. *Current Topics in Behavioral Neurosciences*, 37, 275-295. ([DOI](https://doi.org/10.1007/7854_2016_451))
- Meeter, M., Myers, C. E., Shohamy, D., Hopkins, R. O., & Gluck, M. A. (2006). Strategies in probabilistic categorization: Results from a new way of analyzing performance. *Learning & Memory*, 13(2), 230-239. ([DOI](https://doi.org/10.1101/lm.43006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16547162/))
- Price, A. L. (2009). Distinguishing the contributions of implicit and explicit processes to performance of the weather prediction task. *Memory & Cognition*, 37(2), 210-222. ([DOI](https://doi.org/10.3758/mc.37.2.210), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19223570/))
- Foerde, K., Knowlton, B. J., & Poldrack, R. A. (2006). Modulation of competing memory systems by distraction. *Proceedings of the National Academy of Sciences*, 103(31), 11778-11783. ([DOI](https://doi.org/10.1073/pnas.0602659103), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16868087/))

## External links

- Cognitive Atlas: [Probabilistic classification task](https://www.cognitiveatlas.org/task/id/trm_4cacf22a22d80)

