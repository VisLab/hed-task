(hedtsk_probabilistic_selection)=
# Probabilistic Selection Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** PST, Probabilistic Stimulus Selection Task, PSS, Frank Task, Probabilistic Selection

The Probabilistic Selection Task, developed by Frank and colleagues, assesses the separable contributions of positive and negative reinforcement learning, linked to striatal Go and NoGo pathway function respectively. During training, participants learn to choose between pairs of stimuli (AB, CD, EF) where each stimulus has a fixed probability of reward (e.g., A=80%, B=20%). At test, stimuli are recombined into novel pairs (e.g., A vs. C, B vs. D). Choosing A in novel contexts indexes Go learning (approach from positive feedback), while avoiding B indexes NoGo learning (avoidance from negative feedback). The task was specifically designed to probe basal ganglia dopaminergic mechanisms and is sensitive to dopaminergic medication effects in Parkinson's disease.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants learn to choose between stimulus pairs through probabilistic feedback (80/20 or 70/30 contingencies), then are tested on novel recombinations without feedback to dissociate Go learning (choose A) from NoGo learning (avoid B).
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: Depends on the variation
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus pairs</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability learning</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-feedback-reliability">feedback reliability</a>, <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-set-size">set size</a>
- Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
- Material: Pairs of stimuli (AB, CD, EF), each stimulus rewarded with a fixed probability such as 80 or 20 percent.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Feedback probability
  - Number of training pairs
  - Transfer test composition
  - Dopaminergic manipulation (medication status in Parkinson's)
  - Amount of training (extended or to criterion)
  - Feedback type (win-only vs. loss-only vs. correct/incorrect)
  - Probability stability (volatile vs. stable)
- Measures:
  - Training accuracy
  - Transfer test accuracy (choose-A vs. avoid-B dissociation)
  - Fit to actor-critic or opponent-actor learning models

## Cognitive processes

Every variation of the task is designed to engage:

- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)
- [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation)
- [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-gain-only-and-loss-only-variants"></span>Gain-Only and Loss-Only Variants
  - Feedback is win-or-nothing in some blocks and lose-or-nothing in others instead of "correct" and "incorrect".
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
* - <span id="variation-probabilistic-selection-task-original-form"></span>Probabilistic Selection Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - What: <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-pst-with-volatility"></span>PST with Volatility
  - The probabilities attached to the symbols change partway through training.
  - - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - What: <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning)
```

## Studies compared with this task

- [Cavanagh et al. (2017)](../papers/cavanagh_2017_cognitive_states_influence.md), Value of volition task: new variant; 6 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_multiple_dissociations_comorbid.md), Probabilistic learning task: base form; 2 differences (draft model)
- [Combrisson et al. (2024)](../papers/combrisson_2024_neural_interactions_human.md), Probabilistic instrumental learning task (dataset label pblt): new variant; 6 differences (draft model)
- [Frank et al. (2005)](../papers/frank_2005_error_related_negativity.md), Probabilistic selection task (probabilistic cognitive reinforcement learning task): base form; 2 differences (draft model)
- [Pirrung et al. (2025)](../papers/pirrung_2024_hypoactivation_ventromedial_frontal.md), Probabilistic selection task (PST): base form; 2 differences (draft model)

## Key references

- Frank, M. J., Seeberger, L. C., & O'Reilly, R. C. (2004). By carrot or by stick: Cognitive reinforcement learning in parkinsonism. *Science*, 306(5703), 1940-1943. ([DOI](https://doi.org/10.1126/science.1102941), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15528409/))
- Frank, M. J., Moustafa, A. A., Haughey, H. M., Curran, T., & Hutchison, K. E. (2007). Genetic triple dissociation reveals multiple roles for dopamine in reinforcement learning. *Proceedings of the National Academy of Sciences*, 104(41), 16311-16316. ([DOI](https://doi.org/10.1073/pnas.0706111104), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17913879/))
- Frank, M. J. (2005). Dynamic dopamine modulation in the basal ganglia: A neurocomputational account of cognitive deficits in medicated and nonmedicated parkinsonism. *Journal of Cognitive Neuroscience*, 17(1), 51-72. ([DOI](https://doi.org/10.1162/0898929052880093), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15701239/))

## Further references

- Waltz, J. A., Frank, M. J., Robinson, B. M., & Gold, J. M. (2007). Selective reinforcement learning deficits in schizophrenia support predictions from computational models of striatal-cortical dysfunction. *Biological Psychiatry*, 62(7), 756-764. ([DOI](https://doi.org/10.1016/j.biopsych.2006.09.042), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17300757/))
- Cavanagh, J. F., Frank, M. J., Klein, T. J., & Allen, J. J. B. (2010). Frontal theta links prediction errors to behavioral adaptation in reinforcement learning. *NeuroImage*, 49(4), 3198-3209. ([DOI](https://doi.org/10.1016/j.neuroimage.2009.11.080), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19969093/))
- Doll, B. B., Jacobs, W. J., Sanfey, A. G., & Frank, M. J. (2009). Instructional control of reinforcement learning: A behavioral and neurocomputational investigation. *Brain Research*, 1299, 74-94. ([DOI](https://doi.org/10.1016/j.brainres.2009.07.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19595993/))
- Bodi, N., Keri, S., Nagy, H., Moustafa, A., Myers, C. E., Daw, N., ... & Gluck, M. A. (2009). Reward-learning and the novelty-seeking personality: A between- and within-subjects study of the effects of dopamine agonists on young Parkinson's patients. *Brain*, 132(9), 2385-2395. ([DOI](https://doi.org/10.1093/brain/awp094), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19416950/))

## External links

- Cognitive Atlas: [Probabilistic Selection Task](https://www.cognitiveatlas.org/task/id/trm_5667483dcc371)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Neural interactions in the human frontal cortex dissociate reward and punishment learning (Combrisson et al., 2024): preprocessed SEEG high-gamma power, 16 patients (derivative): [10.82901/nemar.nm000375](https://doi.org/10.82901/nemar.nm000375)
- EEG: Probabilistic Selection and Depression: [10.82901/nemar.on003474](https://doi.org/10.82901/nemar.on003474)
- EEG: Reinforcement Learning in Parkinson's: [10.82901/nemar.on003506](https://doi.org/10.82901/nemar.on003506)
- MEG: Major Depression & Probabilistic Learning Task: [10.82901/nemar.on005356](https://doi.org/10.82901/nemar.on005356)

Datasets that may run the task, not yet checked:

- EEG: Probabilistic Learning with Affective Feedback: Exp #2: [10.82901/nemar.on003753](https://doi.org/10.82901/nemar.on003753)
- EEG: Probabilistic Learning with Affective Feedback: Exp #1: [10.82901/nemar.on003822](https://doi.org/10.82901/nemar.on003822)
- Mood Manipulation and PST, Experiment 1: [10.82901/nemar.on004315](https://doi.org/10.82901/nemar.on004315)
- Mood Manipulation and PST, Experiment 2: [10.82901/nemar.on004317](https://doi.org/10.82901/nemar.on004317)
- EEG: Alcohol imagery reinforcement learning task with light and heavy drinker participants: [10.82901/nemar.on004515](https://doi.org/10.82901/nemar.on004515)

