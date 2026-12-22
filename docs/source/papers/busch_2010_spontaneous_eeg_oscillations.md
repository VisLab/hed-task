# Busch and VanRullen (2010)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Busch, N. A., &amp; VanRullen, R. (2010). Spontaneous EEG oscillations reveal periodic sampling of visual attention. Proceedings of the National Academy of Sciences of the United States of America, 107(37), 16048-16053.

**Paper:** DOI [10.1073/pnas.1004801107](https://doi.org/10.1073/pnas.1004801107); [full text read](https://doi.org/10.1073/pnas.1004801107)

**Model file:** `data/paper_models/busch_2010_spontaneous_eeg_oscillations.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supporting Information of the paper (SI Materials and Methods, Figs. S1-S5): the ROC analysis, the circular-to-linear correlation and further figures. Not saved, so not read.

## Session structure

**EEG session.** One EEG session of the cued visual detection task, run as a series of runs of nine trials, each run opened by a central arrow cue. The number of runs, any practice and the length of the session are not stated.

**Order of the parts:** not stated. Materials and Methods, Stimuli and Procedure: "Each run comprised nine randomly interleaved trials: two for each combination of cue validity and hemifield and one catch trial without actual stimulus presentation." Materials and Methods, EEG Acquisition: "Continuous EEG was acquired with a 64-channel ActiveTwo system (Biosemi)." The paper describes one task and nothing else that participants did; it does not say whether the session had practice or how the runs were grouped, so the order of parts is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | cued visual detection of threshold light points | modeled below: **Cued detection of threshold light flashes** | Runs of nine trials, each opened by an arrow cue; the number of runs is not stated. |

## Cued detection of threshold light flashes

At the start of each run a central arrow tells the participant to attend to the left or the right while keeping the eyes on a central cross. Over the next nine trials a tiny, very faint point of light flashes for 6 ms at the attended or the unattended side (or not at all), and the participant presses the space bar whenever they see one, wherever it is. The faintness is adjusted so that about half the flashes are seen.

**In the study:** The only experiment and the only task of the paper.

### Relation to the catalog

**New variant of [Posner Spatial Cueing Task](../tasks/hedtsk_posner_spatial_cueing.md).** A Posner detection task with a central arrow cue, but the cue is given once per run of nine trials, does not predict the target side (50% valid), the targets are held at each participant's 50% luminance threshold by staircases, and the measures are thresholds and hit rates rather than response times.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location."<br>Each flash is answered by applying an instructed rule (press if a light is seen) to the stimulus in front of the participant; nothing studied earlier is needed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Materials and Methods, Stimuli and Procedure: "All stimuli were presented on a black background on a 160-Hz cathode ray tube monitor."<br>The target is made hard to see by its low luminance alone, on a black background; no mask, noise, flanker or prime is described. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-location-cue">location cue</a> (nearest value) | location cue | stated | Materials and Methods, Stimuli and Procedure: "Each run started with the presentation of a central arrow pointing leftward or rightward, instructing participants to focus attention at the indicated location while maintaining central fixation."<br>Discussion: "Given that the cue was in fact not predictive of the occurrence of stimuli"<br>The arrow names a location, which is the nearest value, but it does not say where the target will appear: half the targets of a run come at the uncued side. It is an instruction to keep attention on one side for a whole run of nine trials, not a cue before each target. The gap is named in not_in_vocabulary. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Whether to press depends only on whether a light is seen now; nothing is held in mind to compare against. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>** | always respond (differs) | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location."<br>Materials and Methods, Stimuli and Procedure: "Each run comprised nine randomly interleaved trials: two for each combination of cue validity and hemifield and one catch trial without actual stimulus presentation."<br>Results: "The luminance of the stimuli was adjusted by running staircase procedures, such that observers detected only half of the stimuli (hits) and entirely missed the other half (misses)."<br>There is one key, pressed only when a flash is detected. Each run of nine trials has one catch trial with no flash, and by design about half of the flashes are too faint to be seen, so on some trials no response is made. This is the value the catalog gives detection answered with a single key (the Oddball Task: press for the target, nothing otherwise). |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | stated | Materials and Methods, Stimuli and Procedure: "Subjects performed a demanding visual detection task." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Materials and Methods, Stimuli and Procedure: "whenever they detected any stimulus, irrespective of the stimulus’ location."<br>The response rule (press for any light, at either side) never changes. The side to attend changes from run to run, which is a change of where attention goes, not of what is done with the stimuli. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Materials and Methods, Stimuli and Procedure: "The interstimulus intervals varied randomly from 1,500 to 1,900 ms."<br>Each flash is a trial, answered on its own, with 1.5 to 1.9 s between flashes; that is slower than one response per item. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Fig. 1 caption: "Each run of trials consisted of a symbolic cue followed by four targets at the cued location (attended), four targets at the uncued location (unattended), and one catch trial without a target in randomized order."<br>Eight of the nine trials of a run hold a target. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location."<br>A press when a light is seen, no press otherwise. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | **2** | 1 (differs) | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and Methods, Subjects: "Seventeen participants volunteered after giving written informed"<br>Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus"<br>Participants volunteered and nothing is won or lost. The instruction asks for speed, but there is no wrong key to trade speed against, and response times are not analysed; detection is the measure. So the instruction is read as the ordinary one, not an emphasis on speed over accuracy. |
| Phases | none | none | inferred | The task has no learning and no separate phases; the paper describes only the runs of cued detection trials. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Abstract: "Subjects detected brief light flashes that were presented peripherally at locations that were either attended or unattended." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-lights">lights</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>** | shapes, symbols (differs) | stated | Materials and Methods, Stimuli and Procedure: "A target was a very small point of light (diameter: 7′ visual angle) presented for 6 ms at an eccentricity of 5.7° visual angle to the left or to the right of the central fixation cross."<br>Materials and Methods, Stimuli and Procedure: "Each run started with the presentation of a central arrow pointing leftward or rightward"<br>The target is a formless point of light that flashes once, which is lights; it is drawn on the monitor rather than by a lamp, but the value is about what the stimulus is. The arrow cue is a symbol. The fixation cross is left out. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Stimuli and Procedure: "All stimuli were presented on a black background on a 160-Hz cathode ray tube monitor."<br>Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar"<br>The space bar is a key of a keyboard; the CRT monitor is the computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>** | fixed time trials (differs) | stated | Materials and Methods, Stimuli and Procedure: "The interstimulus intervals varied randomly from 1,500 to 1,900 ms."<br>Materials and Methods, Stimuli and Procedure: "Each run comprised nine randomly interleaved trials: two for each combination of cue validity and hemifield and one catch trial without actual stimulus presentation."<br>Materials and Methods, Stimuli and Procedure: "The targets’ luminance was determined with an adaptive staircase procedure (50), which found the individual luminance threshold at which 50% of the stimuli were detected."<br>Materials and Methods, Stimuli and Procedure: "A target was a very small point of light (diameter: 7′ visual angle) presented for 6 ms"<br>The program sets the pace: the next flash comes 1.5 to 1.9 s after the last whether or not the participant pressed (inferred from the random interval and from targets that are missed by design). Validity, hemifield and catch trials are mixed within a run. Luminance follows a staircase. The attended side is constant within a run but is not a condition the paper compares, so blocked_trials is not listed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | inferred | Materials and Methods, Subjects: "subjects in the sample (5 female; mean age 26 y; 11 right handed)."<br>Only the mean age (26 years) is given; the range is not, so some participants may have been over 30. |

### Settings and material

**Material:** A central fixation cross on a black screen, a central arrow pointing left or right at the start of each run, and a tiny near-threshold point of light flashed 5.7 degrees left or right of fixation.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-size">target size</a> | 7 | arcmin diameter | stated | Materials and Methods, Stimuli and Procedure: "A target was a very small point of light (diameter: 7′ visual angle)" |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 5.7, left or right of fixation | degrees of visual angle | stated | Materials and Methods, Stimuli and Procedure: "at an eccentricity of 5.7° visual angle to the left or to the right of the central fixation cross." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | luminance at each participant's 50% detection threshold, set by four separate QUEST staircases (one per cue validity x hemifield) | luminance | stated | Materials and Methods, Stimuli and Procedure: "The targets’ luminance was determined with an adaptive staircase procedure (50), which found the individual luminance threshold at which 50% of the stimuli were detected. Four separate staircases were run: one for each combination of cue validity and hemifield."<br>Reference 50 of the paper is Watson and Pelli's QUEST. The luminance values themselves are shown only in Fig. 1. |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 (4 valid and 4 invalid targets per run) | % valid of target trials | stated | Fig. 1 caption: "Each run of trials consisted of a symbolic cue followed by four targets at the cued location (attended), four targets at the uncued location (unattended), and one catch trial without a target in randomized order." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 8 of 9 trials (1 catch trial per run) | trials with a target | stated | Materials and Methods, Stimuli and Procedure: "Each run comprised nine randomly interleaved trials: two for each combination of cue validity and hemifield and one catch trial without actual stimulus presentation." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 9 per run; the number of runs and the total are not stated | trials | stated | Materials and Methods, Stimuli and Procedure: "Each run comprised nine randomly interleaved trials" |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | d' of at least 0.5 to be kept in the sample | d' | stated | Materials and Methods, Subjects: "Two other subjects were excluded owing to poor behavioral performance (d′ &lt;0.5), which prevented the staircase from converging" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A run starts with a central arrow pointing left or right; the participant is to focus attention on that side while keeping the eyes on the central fixation cross. | stated | Materials and Methods, Stimuli and Procedure: "Each run started with the presentation of a central arrow pointing leftward or rightward, instructing participants to focus attention at the indicated location while maintaining central fixation." |
| 2 | Nine trials follow in random order: on eight a tiny point of light flashes for 6 ms, four times at the cued side and four at the other side; on one (the catch trial) nothing is shown. | stated | Fig. 1 caption: "Each run of trials consisted of a symbolic cue followed by four targets at the cued location (attended), four targets at the uncued location (unattended), and one catch trial without a target in randomized order."<br>Materials and Methods, Stimuli and Procedure: "A target was a very small point of light (diameter: 7′ visual angle) presented for 6 ms at an eccentricity of 5.7° visual angle to the left or to the right of the central fixation cross." |
| 3 | The participant presses the space bar as fast as possible whenever a light is seen, on either side. | stated | Materials and Methods, Stimuli and Procedure: "Participants were instructed to press the space bar as fast as possible whenever they detected any stimulus, irrespective of the stimulus’ location." |
| 4 | The next trial comes 1.5 to 1.9 s later, at a random interval. | stated | Materials and Methods, Stimuli and Procedure: "The interstimulus intervals varied randomly from 1,500 to 1,900 ms." |
| 5 | Across runs, the luminance of the light at each combination of cued or uncued side and left or right hemifield is adjusted by its own staircase so that about half the flashes are seen. | stated | Materials and Methods, Stimuli and Procedure: "The targets’ luminance was determined with an adaptive staircase procedure (50), which found the individual luminance threshold at which 50% of the stimuli were detected. Four separate staircases were run: one for each combination of cue validity and hemifield." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Cue validity: target at the cued side (valid, attended), target at the uncued side (invalid, unattended) | stated | Materials and Methods, Stimuli and Procedure: "Targets were then presented either at the cued location (valid; attended) or at the uncued location (invalid; unattended)." |
| Target hemifield: left, right | stated | Materials and Methods, Stimuli and Procedure: "two for each combination of cue validity and hemifield" |
| Cued side for the run: left, right | stated | Materials and Methods, Stimuli and Procedure: "Each run started with the presentation of a central arrow pointing leftward or rightward"<br>The paper uses this factor in the analysis of alpha power ipsilateral and contralateral to the attended side; how the cued side was ordered across runs is not stated. |
| Trial type: target, catch trial with no target | stated | Materials and Methods, Stimuli and Procedure: "one catch trial without actual stimulus presentation." |

| Measurement | Basis | Evidence |
|---|---|---|
| Luminance detection threshold (50%) for each cue validity and hemifield, from the staircases | stated | Results, Behavioral Results: "Attention was effectively allocated on the cued location, as assessed by the lower detection threshold for cued vs. uncued stimuli" |
| Hit rate (detection of each target, hit or miss) and false-alarm rate on catch trials | stated | Results, Behavioral Results: "The overall false-alarm rate was 1.8%."<br>Results, Behavioral Results: "The staircase procedures were successful at keeping detection performance fixed at 50% in all experimental conditions (attended and unattended) and across hemifields (left and right)." |
| ERP amplitudes at posterior-parietal channels, 200-270 ms and 400-520 ms, for hits and misses, attended and unattended | stated | Materials and Methods, Event-Related Potentials: "ERPs were tested statistically after data were averaged across channels in a posterior–parietal region of interest (Fig. 2) and sampling points in the time windows from 200 ms to 270 ms and from 400 ms to 520 ms." |
| Single-trial global field power (GFP) after the target, at the time it best predicts hit or miss | stated | Results, Electrophysiological Results: "As a measure for the EEG response, we used global field power (GFP)" |
| Prestimulus EEG phase (wavelet, 2-50 Hz) and its circular-linear correlation with GFP, and phase differences between hits and misses | stated | Materials and Methods, Time-Frequency Analysis: "Phase and power were computed by means of a continuous wavelet transform of single-trial data for the frequency range from 2 to 50 Hz."<br>Results, Electrophysiological Results: "Here we used the circular-to-linear correlation (SI Materials and Methods) between prestimulus phase (circular) and poststimulus GFP (linear)." |
| Prestimulus spectral power (alpha) for hits vs misses and at channels ipsilateral vs contralateral to the attended side | stated | Materials and Methods, Analysis of Spectral Power: "Spectral power was tested for effects of perception by computing two-sample t tests between hits and misses after data were averaged across a time–frequency window from −400 to 0 ms." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Abstract: "An important effect of sustained attention is the facilitation of perception."<br>The paper frames the attended side as held by sustained, voluntary attention. |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | authors | Introduction: "One mechanism that limits this input to a manageable amount is selective attention—the ability to enhance processing of a particular object or location." |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Introduction: "One mechanism that limits this input to a manageable amount is selective attention" |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | authors | Abstract: "An important effect of sustained attention is the facilitation of perception." |
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | coder | Discussion: "Most importantly, phase can also influence whether a stimulus is perceived at all"<br>Hits and misses of physically identical threshold flashes are contrasted, which is a contrast of seen versus unseen stimuli. |
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | catalog |  |

### Participants and recording

**Participants:** n = 13. Seventeen volunteers, normal or corrected-to-normal vision; two excluded for EEG artifacts in more than 50% of trials and two for d' below 0.5, leaving 13 (5 female; mean age 26 years; 11 right-handed).

**Recorded:** EEG (64 channels, Biosemi ActiveTwo, 1024 Hz), EOG (vertical and horizontal)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule cue | `attend_instruction_cue` | A cue that tells the player where (or to what) to direct attention for the coming trial or run, without saying where or what the target will be: targets come equally at the cued and the uncued place and all must be reported. Differs from location_cue, which says where the target will appear. Another task in the class: dichotic listening with an instruction to attend one ear while targets in both ears are reported. No candidate in data/vocabulary_candidates.json is the same idea. | Discussion: "Given that the cue was in fact not predictive of the occurrence of stimuli"<br>Discussion: "and to keep attention deployed at that location while a stream of stimuli was presented at either the attended or an unattended location."<br>The arrow comes once per run of nine trials and is an instruction to attend, not a prediction of the target side. |

### Game model limits

The arrow tells the participant to attend to the left or the right for a run of nine trials, but half of the flashes come at the other side and all must be reported. The model can only call it a cue to a location, which says where the target will be (a proposed value, attend_instruction_cue). That the flash is held at each participant's 50% threshold by adjusting it is only in the settings and the trial structure.

### Notes

The Supporting Information (SI Materials and Methods, Figs. S1-S5) was not saved; it holds the ROC analysis, the circular-to-linear correlation and the phase-bin analyses, and may hold task details. The paper does not state: the number of runs or total trials, practice, the duration of the arrow cue and the time from cue to first target, the response window used to score a hit, viewing distance, whether fixation was checked (EOG was recorded for artifact rejection), whether participants were told the cue does not predict the target side, how the cued side was ordered across runs, the age range, or payment. The catalog's base form is combined with a fixation game; here keeping the eyes on the cross is an instruction, said in the procedure, as the brief requires. No dataset was used. Timing: stimulus duration 6 ms; between trials 1500-1900 ms, random.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Cued detection of threshold light flashes: 1 answers are still `assumed`
- Cued detection of threshold light flashes: 1 answers use the nearest value
- Cued detection of threshold light flashes: 5 differences from the base form of hedtsk_posner_spatial_cueing
- Cued detection of threshold light flashes:   rule response_demand: 'withhold_on_some', catalog 'always_respond'
- Cued detection of threshold light flashes:   game_answer options: '2', catalog '1'
- Cued detection of threshold light flashes:   facet stimulus_type: ['lights', 'symbols'], catalog ['shapes', 'symbols']
- Cued detection of threshold light flashes:   facet trial_structure: ['adaptive_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
- Cued detection of threshold light flashes:   combined_with: [], catalog [('hold_state', 'throughout')]
