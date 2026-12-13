(hedtsk_monetary_incentive_delay)=
# Monetary Incentive Delay Task

**Family:** [Reward, risk and value-based choice tasks](families/reward_and_value_choice.md)

**Also known as:** MID, Monetary Incentive Delay

The Monetary Incentive Delay Task is the dominant paradigm for neuroimaging studies of reward anticipation and consumption. On each trial, a cue signals the potential outcome: reward (gain), loss avoidance, or neutral. After a variable delay period, participants respond to a briefly presented target; successful responses earn the reward (or avoid the loss). The critical contrast is neural activity during the anticipation period (cue-to-target), which robustly activates the ventral striatum/nucleus accumbens, versus the outcome period (after response), which more strongly engages ventromedial prefrontal cortex. The MID has been widely adopted in clinical neuroimaging of addiction, depression, and schizophrenia.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A cue signals potential reward, loss, or neutral outcome. After a delay, a target appears and participants make a speeded response. Outcome depends on response speed.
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
- What: <a href="vocabulary.html#motivator-what-money">money</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
- Feedback: <a href="vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>
- Material: A cue signalling a possible money gain, a possible loss or nothing, a briefly shown target, and the outcome of the trial.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Cue type (reward magnitude, loss magnitude, neutral)
  - Target duration (titrated to ~66% hit rate)
  - Cue content (drug-related vs. neutral)
  - Response effort (grip force or repeated presses vs. single press)
- Measures:
  - RT by cue condition
  - FMRI activation in ventral striatum (anticipation) and medial PFC (outcome)
  - Hit rate

## Cognitive processes

Every variation of the task is designed to engage:

- [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation)
- [Incentive salience](../processes/reward_anticipation_and_motivation.md#hed-incentive-salience)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)
- [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)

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
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-patients">patients</a>
* - <span id="variation-mid-with-effort-component"></span>MID with Effort Component
  - Instead of one quick press the participant must squeeze a hand grip hard enough or press a key many times to earn the cued reward.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-grip-force-device">grip force device</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
    - Also engages: [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation)
* - <span id="variation-monetary-incentive-delay-task-original-form"></span>Monetary Incentive Delay Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
* - <span id="variation-passive-mid"></span>Passive MID
  - The cue and outcome are shown but the participant presses nothing, with wins and losses following a preset schedule.
  - - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
    - Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
```

## Key references

- Knutson, B., Westdorp, A., Kaiser, E., & Hommer, D. (2000). FMRI visualization of brain activity during a monetary incentive delay task. *NeuroImage*, 12(1), 20-27. ([DOI](https://doi.org/10.1006/nimg.2000.0593), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10875899/))
- Knutson, B., Adams, C. M., Fong, G. W., & Hommer, D. (2001). Anticipation of increasing monetary reward selectively recruits nucleus accumbens. *Journal of Neuroscience*, 21(16), RC159. ([DOI](https://doi.org/10.1523/jneurosci.21-16-j0002.2001), [PubMed](https://pubmed.ncbi.nlm.nih.gov/11459880/))
- Oldham, S., Murawski, C., Fornito, A., Youssef, G., Yücel, M., & Lorenzetti, V. (2018). The anticipation and outcome phases of reward and loss processing: A neuroimaging meta-analysis of the monetary incentive delay task. *Human Brain Mapping*, 39(8), 3398-3418. ([DOI](https://doi.org/10.1002/hbm.24184), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29696725/))

## Further references

- Wilson, R. P., Colizzi, M., Bossong, M. G., Allen, P., Kempton, M., & Bhattacharyya, S. (2018). The neural substrate of reward anticipation in health: A meta-analysis of fMRI findings in the monetary incentive delay task. *Neuropsychology Review*, 28(4), 496-506. ([DOI](https://doi.org/10.1007/s11065-018-9385-5), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30255220/))
- Balodis, I. M., & Potenza, M. N. (2015). Anticipatory reward processing in addicted populations: A focus on the monetary incentive delay task. *Biological Psychiatry*, 77(5), 434-444. ([DOI](https://doi.org/10.1016/j.biopsych.2014.08.020), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25481621/))
- Nees, F., Vollstädt-Klein, S., Fauth-Bühler, M., Steiner, S., Mann, K., & Poustka, L. (2012). A target sample size for studies of the monetary incentive delay task - power calculation and evaluation of existing studies. *Neuropsychobiology*, 66(3), 193-198.

## External links

- Cognitive Atlas: [monetary incentive delay task](https://www.cognitiveatlas.org/task/id/trm_4f23fc8c42d28)

- CogPO: [Reward Task Paradigm](http://www.wiki.cogpo.org/index.php?title=Reward_Task_Paradigm) (close match)

