(hedtsk_emotion_regulation)=
# Emotion Regulation Task

**Family:** [Emotion elicitation and regulation tasks](families/emotion.md)

**Also known as:** Cognitive Reappraisal Task, ER Task

Participants view emotionally evocative pictures or film clips and either look as they normally would or are asked to change their emotional response, for example by reinterpreting the scene, hiding their reaction, or doing another task. After each trial they usually rate how they feel, and skin conductance, facial muscle activity and brain activity may be recorded as well. Regulation lowers the reported feeling and changes neural activity: reappraisal raises dorsolateral and ventrolateral prefrontal activity and lowers amygdala activity, which shows top-down prefrontal control of emotion.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants view emotionally evocative pictures or clips. They are told to regulate their emotional response in a specified way, or on comparison trials to simply attend.

**Compares:** Emotional responses when the participant regulates their feelings, or is led to, against responses when they simply view.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: change or hide one&#x27;s reaction to what is shown, or just look, as instructed</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** Regulation strategy (reappraise, distance, suppress, distract, accept, attend); Image valence (negative, positive); Regulation timing (before vs. during viewing); Exposure control (choice or early termination vs. assigned exposure); Regulation instruction (none vs. explicit)

**Measures:** Self-reported affect (valence, arousal); Physiological responses (SCR, corrugator EMG, startle); fMRI prefrontal-amygdala modulation; ERP (LPP reduction)

## Cognitive processes

Every variation of the task is designed to engage:

- [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation)
- [Cognitive reappraisal](../processes/emotion_perception_and_regulation.md#hed-cognitive-reappraisal)
- [Expressive suppression](../processes/emotion_perception_and_regulation.md#hed-expressive-suppression)
- [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
- [Executive attention](../processes/inhibitory_control_and_conflict_monitoring.md#hed-executive-attention)

Each variation lists the further processes it engages.

## Variations

The 5 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-cognitive-reappraisal" class="variation-anchor"></div>

### Cognitive Reappraisal

Emotionally evocative pictures, usually negative photographs, are shown. On some trials the participant just looks; on others they are told to reinterpret what they see so that it feels less emotional, for instance seeing a car accident as a scene in a film. After each picture they rate how they feel.

**Compares:** Pictures viewed with reappraisal against pictures just looked at, in rated feeling and in physiological and brain responses.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: change or hide one&#x27;s reaction to what is shown, or just look, as instructed</div><div class="kv"><a href="vocabulary.html#rule-regulate-own-state-direction">direction</a>: <a href="vocabulary.html#rule-regulate-own-state-direction-weaker">weaker</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#working-regulation-strategy">regulation_strategy</a>: <a href="vocabulary.html#rule-regulate-own-state-method-reinterpret">reinterpret</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> emotionally evocative photographs, typically from the IAPS, of negative or positive valence.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-own-state">own_state</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>How the participant feels after each picture or clip.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-regulation-instruction">regulation_instruction</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-distraction-attentional-deployment" class="variation-anchor"></div>

### Distraction/Attentional Deployment

While a picture is on the screen the participant does a second task, such as mental arithmetic or remembering letters, so that attention is drawn away from the picture; they then rate how they feel.

**Compares:** Pictures viewed during a distracting task against pictures viewed alone.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: change or hide one&#x27;s reaction to what is shown, or just look, as instructed</div><div class="kv"><a href="vocabulary.html#rule-regulate-own-state-direction">direction</a>: <a href="vocabulary.html#rule-regulate-own-state-direction-weaker">weaker</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#working-regulation-strategy">regulation_strategy</a>: <a href="vocabulary.html#rule-regulate-own-state-method-distract">distract</a></div></td><td><div><b>Presented:</b> emotionally evocative pictures shown while an arithmetic or letter task is done.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-own-state">own_state</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>How the participant feels after each picture or clip.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-regulation-instruction">regulation_instruction</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div><div class="kv"><a href="vocabulary.html#ways-of-combining-games">combined_with</a>: <a href="vocabulary.html#game-respond-based-on-rules">respond_based_on_rules</a>, <a href="vocabulary.html#ways-of-combining-games">how</a>: <a href="vocabulary.html#how-throughout">throughout</a></div><div class="phase-sub">An arithmetic or letter task is done during viewing.</div></td></tr></table>

**Also engages:** [Divided attention](../processes/selective_and_sustained_attention.md#hed-divided-attention)

<div id="variation-expressive-suppression" class="variation-anchor"></div>

### Expressive Suppression

The participant is told to keep their face and body still, hiding any sign of feeling, while they watch a picture or a film clip.

**Compares:** Viewing with the expression held back against viewing freely.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: change or hide one&#x27;s reaction to what is shown, or just look, as instructed</div><div class="kv"><a href="vocabulary.html#rule-regulate-own-state-direction">direction</a>: <a href="vocabulary.html#rule-regulate-own-state-direction-hide">hide</a></div><div class="kv"><a href="vocabulary.html#working-regulation-strategy">regulation_strategy</a>: <a href="vocabulary.html#rule-regulate-own-state-method-keep-still">keep_still</a></div></td><td><div><b>Presented:</b> emotionally evocative pictures or film clips.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-own-state">own_state</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>How the participant feels after each picture or clip.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-regulation-instruction">regulation_instruction</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-situation-selection-modification" class="variation-anchor"></div>

### Situation Selection/Modification

The participant chooses which picture or clip to be shown, or ends a clip early, so that they regulate by choosing how much they are exposed rather than by changing how they see what is on screen.

**Compares:** Chosen exposure against assigned exposure to emotional material, in how it is chosen and how it feels.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: choose which picture or clip to see, or end a clip early <span class="phase-was">(base form: change or hide one&#x27;s reaction to what is shown, or just look, as instructed)</span></div><div class="kv"><a href="vocabulary.html#rule-regulate-own-state-direction">direction</a>: <a href="vocabulary.html#rule-regulate-own-state-direction-weaker">weaker</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#working-regulation-strategy">regulation_strategy</a>: <a href="vocabulary.html#rule-regulate-own-state-method-choose-exposure">choose_exposure</a></div></td><td><div><b>Presented:</b> emotionally evocative pictures or clips, with a choice of which to see or a way to stop the clip.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-video">video</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-own-state">own_state</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>How the participant feels after each picture or clip.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-regulation-instruction">regulation_instruction</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-up-regulation" class="variation-anchor"></div>

### Up-Regulation

The participant is told to make their feeling stronger rather than weaker while they view the picture.

**Compares:** Viewing with the instruction to increase the feeling against just looking.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-regulate-own-state">regulate_own_state</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: change or hide one&#x27;s reaction to what is shown, or just look, as instructed</div><div class="kv"><a href="vocabulary.html#rule-regulate-own-state-direction">direction</a>: <a href="vocabulary.html#rule-regulate-own-state-direction-stronger">stronger</a></div><div class="kv"><a href="vocabulary.html#working-regulation-strategy">regulation_strategy</a>: <a href="vocabulary.html#rule-regulate-own-state-method-not-named">not_named</a></div></td><td><div><b>Presented:</b> emotionally evocative photographs, typically from the IAPS.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-own-state">own_state</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>How the participant feels after each picture or clip.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-regulation-instruction">regulation_instruction</a>, <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

## Studies compared with this task

- [Mąka et al. (2026)](../papers/maka_2025_discrepancy_self_report.md), Emotion Processing and Regulation Task (dataset label EmotionProcessingandRegulationtask): base form; 2 differences (draft model)
- [Mąka et al. (2026)](../papers/maka_2025_targeted_neuromodulation_left.md), Emotion Processing and Regulation Task (dataset label EmotionProcessingandRegulationtask): base form; 2 differences (draft model)

## Key references

- Gross, J. J. (1998). The emerging field of emotion regulation: An integrative review. *Review of General Psychology*, 2(3), 271-299. ([DOI](https://doi.org/10.1037/1089-2680.2.3.271))
- Ochsner, K. N., Bunge, S. A., Gross, J. J., & Gabrieli, J. D. E. (2002). Rethinking feelings: An fMRI study of the cognitive regulation of emotion. *Journal of Cognitive Neuroscience*, 14(8), 1215-1229. ([DOI](https://doi.org/10.1162/089892902760807212), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12495527/))
- Ochsner, K. N., Silvers, J. A., & Buhle, J. T. (2012). Functional imaging studies of emotion regulation: A synthetic review and evolving model of the cognitive control of emotion. *Annals of the New York Academy of Sciences*, 1251, E1-E24. ([DOI](https://doi.org/10.1111/j.1749-6632.2012.06751.x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23025352/))

## Further references

- Buhle, J. T., Silvers, J. A., Wager, T. D., et al. (2014). Cognitive reappraisal of emotion: A meta-analysis of human neuroimaging studies. *Cerebral Cortex*, 24(11), 2981-2990. ([DOI](https://doi.org/10.1093/cercor/bht154))
- Kohn, N., Eickhoff, S. B., Scheller, M., Laird, A. R., Fox, P. T., & Habel, U. (2014). Neural network of cognitive emotion regulation: An ALE meta-analysis and MACM analysis. *NeuroImage*, 87, 345-355. ([DOI](https://doi.org/10.1016/j.neuroimage.2013.11.001), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24220041/))
- Dörfel, D., Lamke, J. P., Hummel, F., Wagner, U., Ott, S., & Sammer, G. (2014). Common and differential neural networks of emotion regulation by detachment, reinterpretation, distraction, and expressive suppression. *NeuroImage*, 101, 298-309. ([DOI](https://doi.org/10.1016/j.neuroimage.2014.06.051), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24993897/))
- Morawetz, C., Bode, S., Derntl, B., & Heekeren, H. R. (2017). The effect of strategies, goals and stimulus material on the neural mechanisms of emotion regulation: A meta-analysis of fMRI studies. *Neuroscience & Biobehavioral Reviews*, 72, 111-128. ([DOI](https://doi.org/10.1016/j.neubiorev.2016.11.014), [PubMed](https://pubmed.ncbi.nlm.nih.gov/27894828/))

## External links

- Cognitive Atlas: [Emotion Regulation Task](https://www.cognitiveatlas.org/task/id/trm_56bbea82c12bb)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Targeted Neuromodulation of the Left Dorsolateral Prefrontal Cortex Alleviates Altered Affective Response Evaluation in Lonely Individuals: [10.82901/nemar.on006861](https://doi.org/10.82901/nemar.on006861)
- Discrepancy between self-report and neurophysiological markers of socio-affective responses in lonely individuals: [10.82901/nemar.on006866](https://doi.org/10.82901/nemar.on006866)

