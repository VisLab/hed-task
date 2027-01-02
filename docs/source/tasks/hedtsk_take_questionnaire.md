(hedtsk_take_questionnaire)=
# Take Questionnaire Task

**Family:** [Self-report tasks](families/self_report.md)

**Also known as:** Questionnaire Block, Questionnaire Administration, Self-Report Block, Survey

The participant reads or hears the items of a self-report questionnaire and answers each in the instrument's response format, as a block before, between or after task blocks, with no time pressure. No answer is correct: to respond, the participant understands the item, recalls what is relevant from their own experience, judges how it applies to them and picks the option that fits. The instrument used is a parameter of the task, not a variation of it.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** The participant reads or hears each item of a questionnaire and records a response to it, in the instrument's format, with no time pressure.

**Compares:** Answers and scale scores of one person or group against another's, or before a task block against after it (there is no contrast between kinds of trial).

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-answer-questionnaire">answer_questionnaire</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: answer each item of the questionnaire as it applies to oneself</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** The instrument administered (a parameter, not a variant); Administration mode (paper, computerized, interviewer-read); Response format (Likert, forced choice, free text); Position relative to task blocks

**Measures:** Item responses and derived scale scores; Per-item response times when computerized; Physiological recording during completion is incidental

## Cognitive processes

Every variation of the task is designed to engage:

- [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory)
- [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing)
- [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection)

Each variation lists the further processes it engages.

## Variations

The 2 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-on-screen-questionnaire" class="variation-anchor"></div>

### On-Screen Questionnaire

Each item appears on a screen with its response options, and the participant answers with a key press or a tap at their own pace; the time of each answer can be recorded.

**Compares:** Answers and scale scores across people or groups, or before against after a task block.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-answer-questionnaire">answer_questionnaire</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: answer each item of the questionnaire as it applies to oneself</div><div class="kv"><a href="vocabulary.html#rule-answer-questionnaire-about">about</a>: <a href="vocabulary.html#rule-answer-questionnaire-about-set-by-questionnaire">set_by_questionnaire</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> the items of a self-report instrument shown on a screen with the instrument&#x27;s response options.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-text">text</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>The questionnaire sets the form; some ask for yes or no, or for an answer in words.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

<div id="variation-interviewer-administered-questionnaire" class="variation-anchor"></div>

### Interviewer-Administered Questionnaire

An interviewer reads each item aloud and the participant answers in speech, and the interviewer records the answers.

**Compares:** Answers given aloud to an interviewer against answers recorded on a screen, or across people or groups.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-answer-questionnaire">answer_questionnaire</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: answer each item of the questionnaire as it applies to oneself</div><div class="kv"><a href="vocabulary.html#rule-answer-questionnaire-about">about</a>: <a href="vocabulary.html#rule-answer-questionnaire-about-set-by-questionnaire">set_by_questionnaire</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> the items of a self-report instrument read aloud by an interviewer, with the instrument&#x27;s response options.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-text">text</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-ordered-scale">ordered_scale</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>The questionnaire sets the form; some ask for yes or no, or for an answer in words.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-examiner">examiner</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Also engages:** [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)

## Studies compared with this task

- [Wakeman and Henson (2015)](../papers/wakeman_2015_multimodal_faces.md), FaceRecognition: new task, compared with the base form; 1 difference (draft model)

## Further references

- Bowling, A. (2005). Mode of questionnaire administration can have serious effects on data quality. *Journal of Public Health*, 27(3), 281-291. ([DOI](https://doi.org/10.1093/pubmed/fdi031))
- Tourangeau, R., Rips, L. J., & Rasinski, K. (2000). *The psychology of survey response*. Cambridge University Press. ([DOI](https://doi.org/10.1017/CBO9780511819322))

## External links

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Face processing MEEG dataset with HED annotation: [10.82901/nemar.on003645](https://doi.org/10.82901/nemar.on003645)

