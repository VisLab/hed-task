(hedtsk_affective_picture_viewing)=
# Affective Picture Viewing Task

**Family:** [Emotion elicitation and regulation tasks](families/emotion.md)

**Also known as:** IAPS Viewing, Passive Viewing Task

Participants look at color photographs chosen for their emotional content, such as those of the International Affective Picture System (IAPS), a validated set of 1,182 images that vary in valence (pleasant, unpleasant, neutral) and arousal (calm to exciting). Each picture is shown for a few seconds and no overt response is needed. When each picture is rated, as the participant is told in advance, the task is the Affective Stimulus Rating Task. The task is a standard way to evoke emotion in neuroimaging and psychophysiology, and it consistently activates the amygdala (for high-arousal images), visual cortex (enhanced processing of emotional pictures) and prefrontal regions.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants view emotionally valenced pictures, each shown for several seconds. Participants view without responding while physiological or neural signals are recorded; a rating after the whole set that was not announced in advance is allowed.

**Compares:** Pleasant or unpleasant pictures against neutral pictures, in physiological and neural responses.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-experience-passively">experience_passively</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: look at each picture; nothing is asked</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

**Varies:** Emotional valence (positive, negative, neutral) and arousal level of the images; Viewing instructions (passive, reappraise, suppress); Picture selection (single discrete emotion per block vs. mixed valence and arousal)

**Measures:** Skin conductance; Startle reflex magnitude; Corrugator and zygomatic EMG; ERP components (LPP); fMRI amygdala/PFC activation

## Cognitive processes

Every variation of the task is designed to engage:

- [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition)
- [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation)
- [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation)
- [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation)

## Variations

The 2 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-iaps-picture-viewing" class="variation-anchor"></div>

### IAPS Picture Viewing

The participant looks at color photographs from a validated set such as the International Affective Picture System, each shown for a few seconds with no response needed. Pleasant, unpleasant and neutral pictures are mixed.

**Compares:** Pleasant or unpleasant pictures against neutral pictures, in physiological and neural responses.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-experience-passively">experience_passively</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: look at each picture; nothing is asked</div><div class="kv"><a href="vocabulary.html#rule-experience-passively-instruction">instruction</a>: <a href="vocabulary.html#rule-experience-passively-instruction-attend">attend</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> color photographs from a validated set such as the International Affective Picture System, varying in emotional valence (pleasant, unpleasant, neutral) and arousal.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

<div id="variation-category-specific-selection" class="variation-anchor"></div>

### Category-Specific Selection

Pictures are chosen to evoke one discrete emotion at a time, such as fear or disgust, and are shown in blocks of a single emotion instead of a mixed set that varies in pleasantness and arousal.

**Compares:** Pictures of one discrete emotion against neutral pictures or pictures of another emotion.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-experience-passively">experience_passively</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: look at each picture; nothing is asked</div><div class="kv"><a href="vocabulary.html#rule-experience-passively-instruction">instruction</a>: <a href="vocabulary.html#rule-experience-passively-instruction-attend">attend</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> photographs chosen to evoke a single discrete emotion, shown in blocks of one emotion.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a></div></div><div><b>Responds:</b> nothing</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed_time_trials</a>, <a href="vocabulary.html#facet-trial-structure-blocked-trials">blocked_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-emotional-aspect">emotional_aspect</a>: <a href="vocabulary.html#facet-emotional-aspect-explicit-emotion-task">explicit_emotion_task</a>, <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional_stimuli</a></div></td></tr></table>

## Key references

- Sabatinelli, D., Bradley, M. M., Fitzsimmons, J. R., & Lang, P. J. (2005). Parallel amygdala and inferotemporal activation reflect emotional intensity and fear relevance. *NeuroImage*, 24(4), 1265-1270. ([DOI](https://doi.org/10.1016/j.neuroimage.2004.12.015), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15670706/))
- Phan, K. L., Wager, T., Taylor, S. F., & Liberzon, I. (2002). Functional neuroanatomy of emotion: A meta-analysis of emotion activation studies in PET and fMRI. *NeuroImage*, 16(2), 331-348. ([DOI](https://doi.org/10.1006/nimg.2002.1087), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12030820/))

## Further references

- Lindquist, K. A., Wager, T. D., Kober, H., Bliss-Moreau, E., & Barrett, L. F. (2012). The brain basis of emotion: A meta-analytic review. *Behavioral and Brain Sciences*, 35(3), 121-143. ([DOI](https://doi.org/10.1017/s0140525x11000446), [PubMed](https://pubmed.ncbi.nlm.nih.gov/22617651/))
- Wager, T. D., Kang, J., Johnson, T. D., Nichols, T. E., Satpute, A. B., & Barrett, L. F. (2015). A Bayesian model of category-specific emotional brain responses. *PLoS Computational Biology*, 11(4), e1004066. ([DOI](https://doi.org/10.1371/journal.pcbi.1004066), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25853490/))

## External links

- Cognitive Atlas: [International Affective Picture System](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949aca) (close match)

