(hedtsk_interoceptive_detection)=
# Interoceptive Detection Task

**Family:** [Metacognition, agency and interoception tasks](families/metacognition_and_interoception.md)

**Also known as:** Heartbeat Counting Task, Heartbeat Perception Task, Heartbeat Tracking Task, Schandry Task, Cardiac Interoceptive Accuracy Task, Whitehead Heartbeat Discrimination Task, Heartbeat Detection Task, Heartbeat Detection, Interoceptive Accuracy Task

Participants report on a signal from their own body, usually the heartbeat, without feeling for a pulse, while the signal is recorded or controlled. They count their heartbeats during timed intervals, judge whether tones or lights are in time with their heart, or, in one form, say whether a load was added to their breathing. How closely the reports match the real signal measures how well they sense their own body.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants report on a signal from their own body (counting heartbeats over timed intervals, judging whether outside stimuli coincide with beats, or detecting a load added to breathing). The signal itself is recorded or controlled by the experimenter.

**Compares:** Reports of the internal signal (counts, synchrony judgments, detected loads) against the signal actually recorded or delivered.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: notice one&#x27;s own heartbeat or breathing and report on it</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** Task variant (counting vs. discrimination); Interval duration; Stimulus timing relative to R-wave (synchronous vs. delayed); Attention condition (interoceptive focus vs. exteroceptive distraction); Pharmacological manipulation (beta-blockers, isoproterenol); Interoceptive signal (breathing resistance vs. heartbeat)

**Measures:** Interoceptive accuracy score (1 - |counted - actual| / actual); Heartbeat discrimination d-prime; Confidence ratings (interoceptive sensibility); Heart rate variability as a covariate; Heartbeat-evoked potential (HEP) amplitude as a neural index

## Cognitive processes

Every variation of the task is designed to engage:

- [Interoceptive awareness](../processes/awareness_agency_and_metacognition.md#hed-interoceptive-awareness)
- [Self-monitoring](../processes/awareness_agency_and_metacognition.md#hed-self-monitoring)
- [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring)

Each variation lists the further processes it engages.

## Variations

The 5 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-heartbeat-counting-schandry" class="variation-anchor"></div>

### Heartbeat Counting (Schandry)

Without feeling for a pulse, the participant silently counts their own heartbeats during timed intervals, such as 25, 35 and 45 seconds, and reports each count. The real heartbeats are recorded.

**Compares:** Counted heartbeats against recorded heartbeats.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: notice one&#x27;s own heartbeat or breathing and report on it</div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-attention-on">attention_on</a>: <a href="vocabulary.html#rule-monitor-own-state-attention-on-bodily-signal">bodily_signal</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-response-asked">response_asked</a>: <a href="vocabulary.html#rule-monitor-own-state-response-asked-count">count</a></div></td><td><div><b>Presented:</b> the participant&#x27;s own heartbeat, recorded by ECG or pulse oximetry.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-bodily-signal">bodily_signal</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-number">number</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-block-duration">block_duration</a></div></td></tr></table>

<div id="variation-heartbeat-discrimination-whitehead" class="variation-anchor"></div>

### Heartbeat Discrimination (Whitehead)

Tones locked to each heartbeat, either at once or after a delay, are played, and the participant says whether the tones were in time with their heart.

**Compares:** Tones in time with the heartbeat against delayed tones, in how often they are judged to be in time.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: notice one&#x27;s own heartbeat or breathing and report on it</div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-attention-on">attention_on</a>: <a href="vocabulary.html#rule-monitor-own-state-attention-on-bodily-signal">bodily_signal</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-response-asked">response_asked</a>: <a href="vocabulary.html#rule-monitor-own-state-response-asked-compare-with-outside-signal">compare_with_outside_signal</a></div></td><td><div><b>Presented:</b> a train of tones locked to each heartbeat, immediate or delayed.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-bodily-signal">bodily_signal</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-physiological-recording">physiological_recording</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)

<div id="variation-confidence-accuracy-paradigm" class="variation-anchor"></div>

### Confidence-Accuracy Paradigm

On each trial the participant counts their heartbeats over a timed interval, says how many they counted and rates how confident they are in the count.

**Compares:** Confidence in each report against the accuracy of that report.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: notice one&#x27;s own heartbeat or breathing and report on it</div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-attention-on">attention_on</a>: <a href="vocabulary.html#rule-monitor-own-state-attention-on-bodily-signal">bodily_signal</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-response-asked">response_asked</a>: <a href="vocabulary.html#rule-monitor-own-state-response-asked-count">count</a></div></td><td><div><b>Presented:</b> the participant&#x27;s own heartbeat, recorded by ECG or pulse oximetry, and a confidence scale.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-bodily-signal">bodily_signal</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-number">number</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div class="kv"><a href="vocabulary.html#response-label-confidence-in-own-response">confidence_in_own_response</a>: <a href="vocabulary.html#response-form-continuous">continuous</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>A line from no confidence to full confidence in the best-known version; other versions use numbered steps.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-interoceptive-attention-manipulation" class="variation-anchor"></div>

### Interoceptive Attention Manipulation

In alternating blocks the participant attends to their heartbeat or to an outside tone or display, while heart and brain responses are recorded.

**Compares:** Heart and brain responses while attending to the heartbeat against while attending to an outside stimulus.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: keep attention on the heartbeat, or on an outside tone or display <span class="phase-was">(base form: notice one&#x27;s own heartbeat or breathing and report on it)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-attention-on">attention_on</a>: <a href="vocabulary.html#rule-monitor-own-state-attention-on-bodily-signal">bodily_signal</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-response-asked">response_asked</a>: <a href="vocabulary.html#rule-monitor-own-state-response-asked-none">none</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> the participant&#x27;s own heartbeat and an outside tone or display, in alternating blocks.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a>, <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-bodily-signal">bodily_signal</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception), [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)

<div id="variation-respiratory-interoception-variant" class="variation-anchor"></div>

### Respiratory Interoception Variant

The participant breathes through a mouthpiece and says on each breath whether an added resistance made it harder; the load is adjusted until the smallest one they can detect is found.

**Compares:** Breaths with added resistance against breaths without, in the smallest detectable load.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-monitor-own-state">monitor_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: notice one&#x27;s own heartbeat or breathing and report on it</div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-attention-on">attention_on</a>: <a href="vocabulary.html#rule-monitor-own-state-attention-on-bodily-signal">bodily_signal</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-monitor-own-state-response-asked">response_asked</a>: <a href="vocabulary.html#rule-monitor-own-state-response-asked-detect-change">detect_change</a></div></td><td><div><b>Presented:</b> a mouthpiece with an adjustable breathing resistance.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic_presentation</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-categories">categories</a></div><div class="kv"><a href="vocabulary.html#response-options">options</a>: 2</div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-adaptive-trials">adaptive_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

## Studies compared with this task

- [Pereira et al. (2020)](../papers/pereira_2020_disentangling_origins_confidence.md), Observation condition: confidence rating for an observed decision (dataset task label main): new task, compared with the base form; 1 difference (draft model)
- [Veillette et al. (2026)](../papers/veillette_2026_listening_your_heart.md), Heartbeat discrimination task (dataset label discrimination): the variant "Heartbeat Discrimination (Whitehead)"; 2 differences (draft model)

## Key references

- Schandry, R. (1981). Heart beat perception and emotional experience. *Psychophysiology*, 18(4), 483-488. ([DOI](https://doi.org/10.1111/j.1469-8986.1981.tb02486.x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/7267933/))
- Whitehead, W. E., Drescher, V. M., Heiman, P., & Blackwell, B. (1977). Relation of heart rate control to heartbeat perception. *Biofeedback and Self-Regulation*, 2(4), 371-392. ([DOI](https://doi.org/10.1007/bf00998623), [PubMed](https://pubmed.ncbi.nlm.nih.gov/612350/))
- Garfinkel, S. N., Seth, A. K., Barrett, A. B., Suzuki, K., & Critchley, H. D. (2015). Knowing your own heart: Distinguishing interoceptive accuracy from interoceptive sensibility. *Biological Psychology*, 104, 65-74. ([DOI](https://doi.org/10.1016/j.biopsycho.2014.11.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25451381/))

## Further references

- Murphy, J., Brewer, R., Catmur, C., & Bird, G. (2017). Interoception and psychopathology: A developmental neuroscience perspective. *Developmental Cognitive Neuroscience*, 23, 45-56. ([DOI](https://doi.org/10.1016/j.dcn.2016.12.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28081519/))
- Zamariola, G., Maurage, P., Luminet, O., & Corneille, O. (2018). Interoceptive accuracy scores from the heartbeat counting task are problematic: Evidence from simple bivariate correlations. *Biological Psychology*, 137, 12-17. ([DOI](https://doi.org/10.1016/j.biopsycho.2018.06.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29944964/))
- Desmedt, O., Luminet, O., & Corneille, O. (2018). The heartbeat counting task largely measures non-interoceptive processes: Better alternatives exist. *Biological Psychology*, 137, 80-84. ([DOI](https://doi.org/10.1016/j.biopsycho.2018.09.004), [PubMed](https://pubmed.ncbi.nlm.nih.gov/30218689/))

## External links

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Disentangling the origins of confidence in speeded perceptual judgments through multimodal imaging: [10.82901/nemar.on002158](https://doi.org/10.82901/nemar.on002158)
- Auditory Streaming and Interoception: [10.82901/nemar.on007895](https://doi.org/10.82901/nemar.on007895) (variation [Heartbeat Discrimination (Whitehead)](#variation-heartbeat-discrimination-whitehead))
- Auditory Streaming and Interoception: [10.82901/nemar.on007949](https://doi.org/10.82901/nemar.on007949) (variation [Heartbeat Discrimination (Whitehead)](#variation-heartbeat-discrimination-whitehead))

