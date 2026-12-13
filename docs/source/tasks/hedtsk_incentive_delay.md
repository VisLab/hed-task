(hedtsk_incentive_delay)=
# Incentive Delay Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** MID, Monetary Incentive Delay, Social Incentive Delay Task, SID, Social Incentive Delay

Each trial begins with a cue that says what can be won or lost, such as money or a smiling face, or that nothing is at stake. After a short wait a target appears and the participant responds as fast as possible; a fast enough response earns the reward or avoids the loss. Responses and brain activity after cues that promise something are compared with those after neutral cues, to measure the anticipation and the receipt of reward.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A cue signals potential reward, loss, or neutral outcome. After a delay, a target appears and participants make a speeded response. Outcome depends on response speed.
- Compares: Trials whose cue promises a reward or threatens a loss against trials whose cue promises nothing.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-incentive-cue">incentive cue</a>
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: <a href="vocabulary.html#motivator-sign-both">both</a>
- Earned by: <a href="vocabulary.html#motivator-earned-by-performance">performance</a>
- What: Depends on the variation
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Cue type (reward magnitude, loss magnitude, neutral)
  - Target duration (titrated to ~66% hit rate)
  - Cue content (drug-related vs. neutral)
  - Response effort (grip force or repeated presses vs. single press)
  - Cue type (social reward, social non-reward, non-social control)
  - Target duration (titrated)
  - Reward magnitude
  - Reward type within session (social vs. monetary, cued per trial)
- Measures:
  - RT by cue condition
  - FMRI activation in ventral striatum (anticipation) and medial PFC (outcome)
  - Hit rate
  - RT by cue type
  - FMRI ventral striatum activation
  - Comparison of social vs. monetary reward anticipation signals

## Cognitive processes

Every variation of the task is designed to engage:

- [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation)
- [Incentive salience](../processes/reward_anticipation_and_motivation.md#hed-incentive-salience)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-mid-with-drug-cues"></span>MID with Drug Cues
  - The cues or rewards are pictures of a substance and the task is run with people who use that substance.
  - - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-patients">patients</a>
    - Also engages: [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)
* - <span id="variation-mid-with-effort-component"></span>MID with Effort Component
  - Instead of one quick press the participant must squeeze a hand grip hard enough or press a key many times to earn the cued reward.
  - - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-grip-force-device">grip force device</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution), [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation)
* - <span id="variation-monetary-incentive-delay"></span>Monetary Incentive Delay

    Cognitive Atlas: [monetary incentive delay task](https://www.cognitiveatlas.org/task/id/trm_4f23fc8c42d28)
  - Provisional: name and description still to be written. Before the 2026-12-13 merge the Monetary Incentive Delay Task record described this form: The Monetary Incentive Delay Task is the dominant paradigm for neuroimaging studies of reward anticipation and consumption. On each trial, a cue signals the potential outcome: reward (gain), loss avoidance, or neutral. After a variable delay period, participants respond to a briefly presented target; successful responses earn the reward (or avoid the loss). The critical contrast is neural activity during the anticipation period (cue-to-target), which robustly activates the ventral striatum/nucleus accumbens, versus the outcome period (after response), which more strongly engages ventromedial prefrontal cortex. The MID has been widely adopted in clinical neuroimaging of addiction, depression, and schizophrenia.
  - - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)
* - <span id="variation-passive-mid"></span>Passive MID
  - The cue and outcome are shown but the participant presses nothing, with wins and losses following a preset schedule.
  - - What: <a href="vocabulary.html#motivator-what-money">money</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)
* - <span id="variation-sid-vs-mid-within-subjects"></span>SID vs. MID within-Subjects
  - Social and monetary trials are run in the same session with the cue saying which kind of reward is at stake.
  - - What: <a href="vocabulary.html#motivator-what-social">social</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
    - Also engages: [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)
* - <span id="variation-sid-with-personalized-social-stimuli"></span>SID with Personalized Social Stimuli
  - The reward faces are photographs of people the participant knows rather than strangers.
  - - What: <a href="vocabulary.html#motivator-what-social">social</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
    - Also engages: [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)
* - <span id="variation-sid-with-real-social-interaction"></span>SID with Real Social Interaction
  - The social reward is delivered live by an experimenter or confederate over a video link instead of by a stored photograph.
  - - What: <a href="vocabulary.html#motivator-what-social">social</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>, <a href="vocabulary.html#facet-social-aspect-social-interaction">social interaction</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
    - Also engages: [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception), [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-social-incentive-delay"></span>Social Incentive Delay
  - Provisional: name and description still to be written. Before the 2026-12-13 merge the Social Incentive Delay Task record described this form: The Social Incentive Delay Task is a variant of the Monetary Incentive Delay Task (Task 63) that replaces monetary outcomes with social rewards and punishments. Cues signal the potential for positive social feedback (e.g., a smiling face with a thumbs-up), negative social feedback (e.g., a frowning face with a thumbs-down), or neutral outcomes. Participants then respond to a target stimulus, and outcome delivery depends on response speed. The SID was developed to compare the neural substrates of social versus non-social reward anticipation and consumption, testing whether social rewards engage the same striatal dopaminergic circuitry as monetary rewards. The task has been particularly impactful in autism spectrum disorder research, where reduced social reward sensitivity is hypothesized.
  - - What: <a href="vocabulary.html#motivator-what-social">social</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-words">words</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Settings: <a href="vocabulary.html#setting-reward-magnitude">reward magnitude</a>
    - Also engages: [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception)
```

## Key references

- Knutson, B., Westdorp, A., Kaiser, E., & Hommer, D. (2000). FMRI visualization of brain activity during a monetary incentive delay task. *NeuroImage*, 12(1), 20-27. ([DOI](https://doi.org/10.1006/nimg.2000.0593), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10875899/))
- Knutson, B., Adams, C. M., Fong, G. W., & Hommer, D. (2001). Anticipation of increasing monetary reward selectively recruits nucleus accumbens. *Journal of Neuroscience*, 21(16), RC159. ([DOI](https://doi.org/10.1523/jneurosci.21-16-j0002.2001), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11459880/))
- Oldham, S., Murawski, C., Fornito, A., Youssef, G., Yücel, M., & Lorenzetti, V. (2018). The anticipation and outcome phases of reward and loss processing: A neuroimaging meta-analysis of the monetary incentive delay task. *Human Brain Mapping*, 39(8), 3398-3418. ([DOI](https://doi.org/10.1002/hbm.24184), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29696725/))
- Spreckelmeyer, K. N., Krach, S., Kohls, G., Rademacher, L., Irmak, A., Konrad, K., ... & Gründer, G. (2009). Anticipation of monetary and social reward differently activates mesolimbic brain structures in men and women. *Social Cognitive and Affective Neuroscience*, 4(2), 158-165. ([DOI](https://doi.org/10.1093/scan/nsn051), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19174537/))
- Rademacher, L., Krach, S., Kohls, G., Irmak, A., Gründer, G., & Spreckelmeyer, K. N. (2010). Dissociation of neural networks for anticipation and consumption of monetary and social rewards. *NeuroImage*, 49(4), 3276-3285. ([DOI](https://doi.org/10.1016/j.neuroimage.2009.10.089), [PubMed](https://pubmed.ncbi.nlm.nih.gov/19913621/))
- Kohls, G., Perino, M. T., Taylor, J. M., Madva, E. N., Cayber, S. J., Troiani, V., ... & Schultz, R. T. (2013). The nucleus accumbens is involved in both the pursuit of social reward and the avoidance of social punishment. *Neuropsychologia*, 51(11), 2062-2069. ([DOI](https://doi.org/10.1016/j.neuropsychologia.2013.07.020), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23911778/))

## Further references

- Wilson, R. P., Colizzi, M., Bossong, M. G., Allen, P., Kempton, M., & Bhattacharyya, S. (2018). The neural substrate of reward anticipation in health: A meta-analysis of fMRI findings in the monetary incentive delay task. *Neuropsychology Review*, 28(4), 496-506. ([DOI](https://doi.org/10.1007/s11065-018-9385-5), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30255220/))
- Balodis, I. M., & Potenza, M. N. (2015). Anticipatory reward processing in addicted populations: A focus on the monetary incentive delay task. *Biological Psychiatry*, 77(5), 434-444. ([DOI](https://doi.org/10.1016/j.biopsych.2014.08.020), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25481621/))
- Nees, F., Vollstädt-Klein, S., Fauth-Bühler, M., Steiner, S., Mann, K., & Poustka, L. (2012). A target sample size for studies of the monetary incentive delay task - power calculation and evaluation of existing studies. *Neuropsychobiology*, 66(3), 193-198.
- Flores, L. E., Jr., Eckstrand, K. L., Silk, J. S., Allen, N. B., Ambrosia, M., Healey, K. L., & Forbes, E. E. (2018). Adolescents' neural response to social reward and real-world emotional closeness and positive affect. *Cognitive, Affective, & Behavioral Neuroscience*, 18(5), 705-717. ([DOI](https://doi.org/10.3758/s13415-018-0598-0), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29943174/))
- Richey, J. A., Rittenberg, A., Hughes, L., Damiano, C. R., Sabatino, A., Miller, S., ... & Dichter, G. S. (2014). Common and distinct neural features of social and non-social reward processing in autism and social anxiety disorder. *Social Cognitive and Affective Neuroscience*, 9(3), 367-377. ([DOI](https://doi.org/10.1093/scan/nss146))
- Cremers, H. R., Veer, I. M., Spinhoven, P., Rombouts, S. A. R. B., & Roelofs, K. (2015). Neural sensitivity to social reward and punishment anticipation in social anxiety disorder. *Frontiers in Behavioral Neuroscience*, 8, 439. ([DOI](https://doi.org/10.3389/fnbeh.2014.00439), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25601830/))

## External links

- Cognitive Atlas: [monetary incentive delay task](https://www.cognitiveatlas.org/task/id/trm_4f23fc8c42d28) (close match)

- CogPO: [Reward Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Reward_Task_Paradigm) (close match)

