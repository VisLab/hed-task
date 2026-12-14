(hedtsk_probabilistic_reward_learning)=
# Probabilistic Reward Learning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** PST, Probabilistic Stimulus Selection Task, PSS, Frank Task, Probabilistic Selection, Reversal Learning Task, PRL, Probabilistic Reversal Learning, Probabilistic Selection Task

Participants choose repeatedly between stimuli, usually in pairs, each rewarded with a fixed probability, and learn from feedback which is better. In some forms the stimuli are then recombined in a test without feedback, which separates learning from positive and from negative outcomes. In others the contingencies reverse or change during the session, and the errors after the change, especially choices of the stimulus that used to be rewarded, show how flexibly the learned values are updated.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants choose between stimuli, usually in pairs, and receive probabilistic feedback. Optional: the stimuli are recombined in a test without feedback. Optional: the contingencies reverse or change during the session.
- Compares: Choices of stimuli learned from probabilistic feedback, compared between stimuli of high and low reward probability, between learning from gains and from losses, or before against after the contingencies change.
- Game type: <a href="vocabulary.html#game-choose-for-payoff">Choose for a payoff</a>
- Contingency stability: Depends on the variation
- Option set: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus pairs</a>
- Outcome knowledge: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a>
- Tradeoff: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability learning</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: Depends on the variation
- Earned by: <a href="vocabulary.html#motivator-earned-by-choice">choice</a>
- What: Depends on the variation
- Real: Depends on the variation
- Settings: <a href="vocabulary.html#setting-feedback-reliability">feedback reliability</a>, <a href="vocabulary.html#setting-number-of-trials">number of trials</a>, <a href="vocabulary.html#setting-set-size">set size</a>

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
  - Number of reversals
  - Deterministic vs. probabilistic feedback
  - Stimulus discriminability
  - Serial vs. spatial reversals
  - Feedback type (reward vs. punishment reversal)
- Measures:
  - Training accuracy
  - Transfer test accuracy (choose-A vs. avoid-B dissociation)
  - Fit to actor-critic or opponent-actor learning models
  - Errors to criterion on initial discrimination and on reversals
  - Perseverative errors (continuing to choose previously correct stimulus)
  - Reversal cost

## Cognitive processes

Every variation of the task is designed to engage:

- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-gain-only-and-loss-only-variants"></span>Gain-Only and Loss-Only Variants
  - Feedback is a win or nothing in some blocks and a loss or nothing in others, instead of 'correct' and 'incorrect'. The participant learns which symbols are best and is then tested on new pairings.
  - - Compares: Learning from win-or-nothing feedback against learning from loss-or-nothing feedback.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
    - Also engages: [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation), [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)
* - <span id="variation-multi-dimensional-reversal"></span>Multi-Dimensional Reversal
  - Stimuli differ on several features, of which only one predicts reward. A reversal can switch the rewarded value within that feature or move reward to a different feature altogether.
  - - Compares: Errors after a reversal within the rewarded feature against after a switch to another feature.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning), [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting)
* - <span id="variation-pst-with-volatility"></span>PST with Volatility
  - The probabilities attached to the symbols change partway through training, so what was learned has to be revised.
  - - Compares: Choices before the probabilities change against choices after.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - What: <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning), [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting), [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation), [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)
* - <span id="variation-reward-vs-punishment-reversal"></span>Reward vs. Punishment Reversal
  - Feedback is a win or no win in some blocks and a loss or no loss in others, and the better stimulus reverses during the session.
  - - Compares: Reversal errors in blocks with win feedback against blocks with loss feedback.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning), [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting)
* - <span id="variation-symbol-pair-pst"></span>Symbol-Pair PST

    Cognitive Atlas: [Probabilistic Selection Task](https://www.cognitiveatlas.org/task/id/trm_5667483dcc371)
  - The participant learns, from feedback saying 'correct' or 'incorrect', which symbol of each pair (AB, CD, EF) is more often right, and is then tested on new pairings of the symbols without feedback.
  - - Compares: Choosing the most reliably correct symbol against avoiding the least reliably correct symbol in new pairings.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a>
    - Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
    - What: <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-transfer">transfer</a>
    - Also engages: [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation), [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)
* - <span id="variation-two-stimulus-reversal"></span>Two-Stimulus Reversal

    Cognitive Atlas: [reversal learning task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949d4e)
  - The participant learns by feedback which of two stimuli is rewarded. Once they reach a criterion the assignment is swapped without warning, and they must find the newly rewarded stimulus.
  - - Compares: Errors after the reversal, including choices of the stimulus that used to be rewarded, against errors before it.
    - Contingency stability: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-reversal">reversal</a>
    - Sign: <a href="vocabulary.html#motivator-sign-gain">gain</a>
    - What: <a href="vocabulary.html#motivator-what-points">points</a>, <a href="vocabulary.html#motivator-what-money">money</a>, <a href="vocabulary.html#motivator-what-signal-only">signal only</a>
    - Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Also engages: [Reversal learning](../processes/associative_learning_and_reinforcement.md#hed-reversal-learning), [Set shifting](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-set-shifting)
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
- Dias, R., Robbins, T. W., & Roberts, A. C. (1996). Dissociation in prefrontal cortex of affective and attentional shifts. *Nature*, 380(6569), 69-72. ([DOI](https://doi.org/10.1038/380069a0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/8598908/))
- Cools, R., Clark, L., Owen, A. M., & Robbins, T. W. (2002). Defining the neural mechanisms of probabilistic reversal learning using event-related functional magnetic resonance imaging. *Journal of Neuroscience*, 22(11), 4563-4567. ([DOI](https://doi.org/10.1523/jneurosci.22-11-04563.2002), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12040063/))

## Further references

- Waltz, J. A., Frank, M. J., Robinson, B. M., & Gold, J. M. (2007). Selective reinforcement learning deficits in schizophrenia support predictions from computational models of striatal-cortical dysfunction. *Biological Psychiatry*, 62(7), 756-764. ([DOI](https://doi.org/10.1016/j.biopsych.2006.09.042), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17300757/))
- Cavanagh, J. F., Frank, M. J., Klein, T. J., & Allen, J. J. B. (2010). Frontal theta links prediction errors to behavioral adaptation in reinforcement learning. *NeuroImage*, 49(4), 3198-3209. ([DOI](https://doi.org/10.1016/j.neuroimage.2009.11.080), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19969093/))
- Doll, B. B., Jacobs, W. J., Sanfey, A. G., & Frank, M. J. (2009). Instructional control of reinforcement learning: A behavioral and neurocomputational investigation. *Brain Research*, 1299, 74-94. ([DOI](https://doi.org/10.1016/j.brainres.2009.07.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19595993/))
- Bodi, N., Keri, S., Nagy, H., Moustafa, A., Myers, C. E., Daw, N., ... & Gluck, M. A. (2009). Reward-learning and the novelty-seeking personality: A between- and within-subjects study of the effects of dopamine agonists on young Parkinson's patients. *Brain*, 132(9), 2385-2395. ([DOI](https://doi.org/10.1093/brain/awp094), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19416950/))
- Izquierdo, A., Brigman, J. L., Bhatt, D. K., et al. (2017). The neural basis of reversal learning: An updated perspective. *Neuroscience*, 345, 12-26. ([DOI](https://doi.org/10.1016/j.neuroscience.2016.03.021), [PubMed](https://pubmed.ncbi.nlm.nih.gov/26979052/))
- den Ouden, H. E. M., Daw, N. D., Fernandez, G., et al. (2013). Dissociable effects of dopamine and serotonin on reversal learning. *Neuron*, 80(4), 1090-1100. ([DOI](https://doi.org/10.1016/j.neuron.2013.08.030), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24267657/))
- Schlagenhauf, F., Huys, Q. J. M., Deserno, L., Rapp, M. A., Beck, A., Heinze, H. J., Dolan, R., & Heinz, A. (2014). Striatal dysfunction during reversal learning in unmedicated schizophrenia patients. *NeuroImage*, 89, 171-180. ([DOI](https://doi.org/10.1016/j.neuroimage.2013.11.034), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24291614/))
- Costa, V. D., Tran, V. L., Turchi, J., & Averbeck, B. B. (2015). Reversal learning and dopamine: A Bayesian perspective. *Journal of Neuroscience*, 35(6), 2407-2416. ([DOI](https://doi.org/10.1523/jneurosci.1989-14.2015), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25673835/))

## External links

- Cognitive Atlas: [Probabilistic Selection Task](https://www.cognitiveatlas.org/task/id/trm_5667483dcc371) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Neural interactions in the human frontal cortex dissociate reward and punishment learning (Combrisson et al., 2024): preprocessed SEEG high-gamma power, 16 patients (derivative): [10.82901/nemar.nm000375](https://doi.org/10.82901/nemar.nm000375)
- EEG: Probabilistic Selection and Depression: [10.82901/nemar.on003474](https://doi.org/10.82901/nemar.on003474)
- EEG: Reinforcement Learning in Parkinson's: [10.82901/nemar.on003506](https://doi.org/10.82901/nemar.on003506)
- MEG: Major Depression & Probabilistic Learning Task: [10.82901/nemar.on005356](https://doi.org/10.82901/nemar.on005356)

Datasets that may run the task, not yet checked:

- EEG: Probabilistic Learning with Affective Feedback: Exp #2: [10.82901/nemar.on003753](https://doi.org/10.82901/nemar.on003753)
- EEG: Probabilistic Learning with Affective Feedback: Exp #1: [10.82901/nemar.on003822](https://doi.org/10.82901/nemar.on003822)
- Reward gain and punishment avoidance reversal learning: [10.82901/nemar.on004295](https://doi.org/10.82901/nemar.on004295)
- Mood Manipulation and PST, Experiment 1: [10.82901/nemar.on004315](https://doi.org/10.82901/nemar.on004315)
- Mood Manipulation and PST, Experiment 2: [10.82901/nemar.on004317](https://doi.org/10.82901/nemar.on004317)
- EEG: Alcohol imagery reinforcement learning task with light and heavy drinker participants: [10.82901/nemar.on004515](https://doi.org/10.82901/nemar.on004515)

