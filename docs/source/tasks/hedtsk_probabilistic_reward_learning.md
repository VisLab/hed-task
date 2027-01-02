(hedtsk_probabilistic_reward_learning)=
# Probabilistic Reward Learning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** PST, Probabilistic Stimulus Selection Task, PSS, Frank Task, Probabilistic Selection, Probabilistic Selection Task

Participants choose repeatedly between stimuli, usually in pairs, each rewarded with a fixed probability, and learn from feedback which is better. In some forms the stimuli are then recombined in a test without feedback, which separates learning from positive and from negative outcomes.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants choose between stimuli, usually in pairs, and receive probabilistic feedback. Optional: the stimuli are recombined in a test without feedback. Optional: the contingencies reverse or change during the session.

**Compares:** Choices of stimuli learned from probabilistic feedback, compared between stimuli of high and low reward probability, or between learning from gains and from losses.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-choose-for-payoff">choose_for_payoff</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: learn which symbol of each pair is more often right</div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-option-set">option_set</a>: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus_pairs</a></div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-tradeoff">tradeoff</a>: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability_learning</a></div></td><td></td></tr><tr><td class="kv">2. <a href="vocabulary.html#working-phase-take-test">take_test</a></td><td><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: pick the better symbol of each new pairing</div><div class="kv"><a href="vocabulary.html#working-tested-on">tested_on</a>: <a href="vocabulary.html#working-tested-on-new-material-or-conditions">new_material_or_conditions</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-feedback-reliability">feedback_reliability</a>, <a href="vocabulary.html#setting-number-of-trials">number_of_trials</a>, <a href="vocabulary.html#setting-set-size">set_size</a></div></td></tr></table>

**Varies:** Feedback probability; Number of training pairs; Transfer test composition; Dopaminergic manipulation (medication status in Parkinson's); Amount of training (extended or to criterion); Feedback type (win-only vs. loss-only vs. correct/incorrect); Stimulus discriminability

**Measures:** Training accuracy; Transfer test accuracy (choose-A vs. avoid-B dissociation); Fit to actor-critic or opponent-actor learning models

## Cognitive processes

Every variation of the task is designed to engage:

- [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)
- [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error)

Each variation lists the further processes it engages.

## Variations

The 2 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-symbol-pair-pst" class="variation-anchor"></div>

### Symbol-Pair PST

The participant learns, from feedback saying 'correct' or 'incorrect', which symbol of each pair (AB, CD, EF) is more often right, and is then tested on new pairings of the symbols without feedback.

**Compares:** Choosing the most reliably correct symbol against avoiding the least reliably correct symbol in new pairings.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-choose-for-payoff">choose_for_payoff</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: learn which symbol of each pair is more often right</div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-contingency-cue">contingency_cue</a>: <a href="vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-contingency-stability">contingency_stability</a>: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-choose-for-payoff-option-set">option_set</a>: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus_pairs</a></div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge">outcome_knowledge</a>: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-choose-for-payoff-tradeoff">tradeoff</a>: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability_learning</a></div></td><td><div><b>Presented:</b> pairs of symbols (AB, CD, EF), each rewarded with a fixed probability such as 80 or 20 percent.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div></td></tr><tr><td class="kv phase-same">2. <a href="vocabulary.html#working-phase-take-test">take_test</a></td><td><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: pick the better symbol of each new pairing</div><div class="kv phase-same"><a href="vocabulary.html#working-tested-on">tested_on</a>: <a href="vocabulary.html#working-tested-on-new-material-or-conditions">new_material_or_conditions</a></div></td><td><div><b>Presented:</b> new pairings of the symbols, with no feedback.</div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div></td></tr><tr class="phase-all"><td>Every phase</td><td></td><td><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-feedback">feedback</a>: <a href="vocabulary.html#facet-feedback-trial-feedback">trial_feedback</a></div></td></tr></table>

**Also engages:** [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation), [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)

**Cognitive Atlas:** [Probabilistic Selection Task](https://www.cognitiveatlas.org/task/id/trm_5667483dcc371)

<div id="variation-gain-only-and-loss-only-variants" class="variation-anchor"></div>

### Gain-Only and Loss-Only Variants

Feedback is a win or nothing in some blocks and a loss or nothing in others, instead of 'correct' and 'incorrect'. The participant learns which symbols are best and is then tested on new pairings.

**Compares:** Learning from win-or-nothing feedback against learning from loss-or-nothing feedback.

<div class="phase-gaps"><b>Not written yet.</b> The description does not say whether feedback is given in the test of new pairings.</div>

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-choose-for-payoff">choose_for_payoff</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: learn which symbol of each pair is more often right</div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-contingency-cue">contingency_cue</a>: <a href="vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-contingency-stability">contingency_stability</a>: <a href="vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-choose-for-payoff-option-set">option_set</a>: <a href="vocabulary.html#rule-choose-for-payoff-option-set-stimulus-pairs">stimulus_pairs</a></div><div class="kv"><a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge">outcome_knowledge</a>: <a href="vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-choose-for-payoff-tradeoff">tradeoff</a>: <a href="vocabulary.html#rule-choose-for-payoff-tradeoff-probability-learning">probability_learning</a></div></td><td><div><b>Presented:</b> pairs of symbols, each linked with a fixed probability to a win or nothing, or to a loss or nothing.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value_amounts</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div></td></tr><tr><td class="kv phase-same">2. <a href="vocabulary.html#working-phase-take-test">take_test</a></td><td><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: pick the better symbol of each new pairing</div><div class="kv phase-same"><a href="vocabulary.html#working-tested-on">tested_on</a>: <a href="vocabulary.html#working-tested-on-new-material-or-conditions">new_material_or_conditions</a></div></td><td><div><b>Presented:</b> new pairings of the symbols.</div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div></td></tr><tr class="phase-all"><td>Every phase</td><td></td><td><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-both">both</a></div><div class="kv"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-choice">choice</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-money">money</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-paid">paid</a></div><div class="kv"><a href="vocabulary.html#facet-feedback">feedback</a>: <a href="vocabulary.html#facet-feedback-trial-feedback">trial_feedback</a></div></td></tr></table>

**Also engages:** [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation), [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation), [Value learning](../processes/associative_learning_and_reinforcement.md#hed-value-learning)

## Studies compared with this task

- [Cavanagh et al. (2017)](../papers/cavanagh_2017_cognitive_states_influence.md), Value of volition task: new variant; 8 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_multiple_dissociations_comorbid.md), Probabilistic learning task: base form; 2 differences (draft model)
- [Combrisson et al. (2024)](../papers/combrisson_2024_neural_interactions_human.md), Probabilistic instrumental learning task (dataset label pblt): new variant; 9 differences (draft model)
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
- Mood Manipulation and PST, Experiment 1: [10.82901/nemar.on004315](https://doi.org/10.82901/nemar.on004315)
- Mood Manipulation and PST, Experiment 2: [10.82901/nemar.on004317](https://doi.org/10.82901/nemar.on004317)
- EEG: Alcohol imagery reinforcement learning task with light and heavy drinker participants: [10.82901/nemar.on004515](https://doi.org/10.82901/nemar.on004515)

