(hedtsk_stop_signal)=
# Stop-Signal Task

**Family:** [Response inhibition and stopping tasks](families/response_inhibition.md)

**Also known as:** SST, Stop Task, Stop-Signal, Stop Signal

On most trials the participant makes a speeded response to a go stimulus. On some trials a stop signal follows after a delay and the participant must cancel the response. Because the response is already under way, stopping is a race between going and stopping, and the time a participant needs to stop - the stop-signal reaction time - is estimated from how stopping becomes less successful as the delay grows.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: On most trials, the participant makes a speeded response to a go stimulus. On a minority of trials, a stop signal appears after a delay and tells the participant to cancel the response.
- Compares: Trials on which a stop signal requires the response to be cancelled against trials on which there is no stop signal.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Cue: Depends on the variation
- Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-cancel-on-signal">cancel on signal</a>
- Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a>
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Settings: <a href="vocabulary.html#setting-target-probability">target probability</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Stop-signal delay (SSD, adjusted by staircase)
  - Proportion of stop trials (typically 25%)
  - Go stimulus type
  - Response on signal trials (change to a different response vs. cancel)
  - Stop-signal relevance (every signal vs. only signals or responses of one kind)
  - Context cue paired with stop probability (background color)
- Measures:
  - Stop-signal reaction time (SSRT, estimated via race model)
  - Go RT
  - Probability of stopping at each SSD

## Cognitive processes

Every variation of the task is designed to engage:

- [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition)
- [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
- [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation)
- [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution)
- [Reactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-reactive-control)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-context-dependent-stop-signal"></span>Context-Dependent Stop-Signal
  - A display feature, such as the background color, goes with a probability of a stop signal that the participant is not told and learns from experience.
  - - Compares: Responses in contexts that predict a stop signal against contexts that do not.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-demand-probability-cue">demand probability cue</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Proactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-proactive-control), [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
* - <span id="variation-fixed-ssd-procedure"></span>Fixed SSD Procedure
  - The stop signal comes at a few preset delays that do not depend on the participant's performance.
  - - Compares: Stop trials at each preset delay against go trials.
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
* - <span id="variation-proactive-vs-reactive-inhibition-manipulation"></span>Proactive vs. Reactive Inhibition Manipulation
  - A cue or a block instruction says how likely a stop signal is on the coming trials, and the participant otherwise does the stop-signal task.
  - - Compares: Responses when a stop signal is likely against responses when it is unlikely.
    - Cue: <a href="vocabulary.html#rule-respond-to-rule-cue-demand-probability-cue">demand probability cue</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Proactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-proactive-control)
* - <span id="variation-staircase-stop-signal"></span>Staircase Stop-Signal
  - The participant presses a key quickly for each go stimulus. On a minority of trials a tone or visual signal comes after a delay that is lengthened after a successful stop and shortened after a failed one, so that stopping succeeds about half the time.
  - - Compares: Stop trials against go trials, at delays set by the participant's performance.
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
* - <span id="variation-stop-change"></span>Stop-Change

    Cognitive Atlas: [stop-change task](https://www.cognitiveatlas.org/task/id/trm_4f2447dfa5947)
  - On signal trials the participant cancels the planned response and makes a different one instead.
  - - Compares: Trials on which the response is cancelled and replaced against go trials.
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
    - Also engages: [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)
* - <span id="variation-stop-signal-in-reaching-saccade-tasks"></span>Stop-Signal in Reaching/Saccade Tasks
  - The response to be cancelled is an arm reach or an eye movement instead of a key press, and a stop signal tells the participant to cancel it.
  - - Compares: Stop trials against go trials, for reaches or saccades.
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>
    - Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>
```

## Studies compared with this task

- [Diesburg et al. (2021)](../papers/diesburg_2021_stop_signal_dbs.md), Stop-signal task (dataset label stopsignal): new variant; 5 differences (draft model)

## Key references

- Logan, G. D., & Cowan, W. B. (1984). On the ability to inhibit thought and action: A theory of an act of control. *Psychological Review*, 91(3), 295-327. ([DOI](https://doi.org/10.1037/0033-295x.91.3.295))
- Aron, A. R., & Poldrack, R. A. (2006). Cortical and subcortical contributions to Stop signal response inhibition: Role of the subthalamic nucleus. *Journal of Neuroscience*, 26(9), 2424-2433. ([DOI](https://doi.org/10.1523/jneurosci.4682-05.2006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16510720/))
- Verbruggen, F., & Logan, G. D. (2008). Response inhibition in the stop-signal paradigm. *Trends in Cognitive Sciences*, 12(11), 418-424. ([DOI](https://doi.org/10.1016/j.tics.2008.07.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18799345/))

## Further references

- Verbruggen, F., Aron, A. R., Band, G. P., Beste, C., et al. (2019). A consensus guide to capturing the ability to inhibit actions and impulsive behaviors in the stop-signal task. *eLife*, 8, e46323. ([DOI](https://doi.org/10.7554/elife.46323), [PubMed](https://pubmed.ncbi.nlm.nih.gov/31033438/))
- Matzke, D., Curley, S., Gong, Q., & Heathcote, A. (2019). Bayesian modeling of stop-signal reaction time distributions. *Psychological Review*, 126(5), 663-722.
- Skippen, P., Matzke, D., Heathcote, A., Fulham, W. R., Michie, P., & Karayanidis, F. (2019). Reliability of triggering inhibitory process is a better predictor of impulsivity than SSRT. *Acta Psychologica*, 192, 104-117. ([DOI](https://doi.org/10.1016/j.actpsy.2018.10.016), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30469044/))
- Bissett, P. G., Hagen, M. P., Jones, H. M., & Poldrack, R. A. (2021). Design issues and solutions for stop-signal data from the Adolescent Brain Cognitive Development (ABCD) study. *eLife*, 10, e60185. ([DOI](https://doi.org/10.7554/elife.60185), [PubMed](https://pubmed.ncbi.nlm.nih.gov/33661097/))

## External links

- Cognitive Atlas: [stop signal task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949e1a)

- CogPO: [Go/No-Go Paradigm](http://www.wiki.cogpo.org/index.php?title=Go%2FNo-Go_Paradigm) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Intraoperative STN/thalamic DBS-lead LFP with subgaleal sensorimotor strips during a stop-signal task (Diesburg, Greenlee & Wessel, 2021): [10.82901/nemar.nm000465](https://doi.org/10.82901/nemar.nm000465)

Datasets that may run the task, not yet checked:

- Effect of obesity on inhibitory control in preadolescents during stop-signal task. An event-related potentials study: [10.82901/nemar.on004151](https://doi.org/10.82901/nemar.on004151)

