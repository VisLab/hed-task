(hedtsk_probabilistic_classification_learning)=
# Probabilistic Classification Learning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** Weather Prediction, Probabilistic Classification Learning, Weather Prediction Task, WPT

The Weather Prediction Task presents 1-3 cues from a set of 4 possible cards; participants predict a binary outcome (rain/sunshine). Each cue is probabilistically associated with outcomes (e.g., 75%/25%), requiring participants to learn from statistical patterns. Feedback is provided after each prediction. Critically, amnesic patients with medial temporal lobe damage show intact learning despite impaired conscious awareness of the task structure, implicating basal ganglia and striatal systems in implicit probabilistic learning.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants predict an outcome (e.g., rain/sun) based on combinations of cues (cards), where each cue is probabilistically (not deterministically) related to outcomes. Learning is incremental across hundreds of trials. Optional: After learning a test phase uses novel card combinations or reversed outcome links.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-learned-from-feedback">learned from feedback</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-feedback-reliability">feedback reliability</a>, <a href="vocabulary.html#setting-set-size">set size</a>
- Material: Four cue cards, one to three shown per trial, each linked with a fixed probability to rain or sunshine.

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

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-feedback-vs-observation-learning"></span>Feedback vs. Observation Learning
  - In the observation version each card set is shown with its outcome and the participant only watches; both versions are then tested without feedback.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
* - <span id="variation-information-integration-category-learning"></span>Information-Integration Category Learning
  - The stimuli become shapes varying continuously on two or more dimensions and the category depends on combining the dimensions in a way that cannot be stated as a rule.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-probabilistic-classification-learning-task-original-form"></span>Probabilistic Classification Learning Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
* - <span id="variation-rule-based-category-learning-comparison"></span>Rule-Based Category Learning (comparison)
  - The stimuli become shapes varying on several continuous dimensions, with the category fixed by one dimension alone so the rule can be found by hypothesis testing.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
    - Also engages: [Hypothesis testing](../processes/reasoning_and_problem_solving.md#hed-hypothesis-testing)
* - <span id="variation-transfer-test-variants"></span>Transfer Test Variants
  - After learning, a test phase uses card combinations never seen in training, or the trained cards with their outcome links reversed.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-game-objects">game objects</a>
    - Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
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

