# Couperus et al. (2021)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Couperus, J. W., Lydic, K. O., Hollis, J. E., Roy, J. L., Lowe, A. R., Bukach, C. M., &amp; Reed, C. L. (2021). Individual differences in working memory and the N2pc. Frontiers in Human Neuroscience, 15, 620413.

**Paper:** DOI [10.3389/fnhum.2021.620413](https://doi.org/10.3389/fnhum.2021.620413); [full text read](https://doi.org/10.3389/fnhum.2021.620413)

**Datasets:** NEMAR [on007137](https://nemar.org/dataexplorer/detail?dataset_id=on007137); OpenNeuro [ds007137](https://openneuro.org/datasets/ds007137)

**Model file:** `data/paper_models/couperus_2021_individual_differences_working.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published paper; full text extracted from the PDF, and Figure 1 looked at on page 5 of the PDF.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of dataset on007137 (OpenNeuro ds007137): sites, years, and the pointer to the ERP CORE task design.
- **dataset sidecar** (dataset file; full text, 2026-12-10): task-VisualSearch_events.json of dataset on007137 (OpenNeuro ds007137): the levels of the event codes (target color, side and gap; correct and incorrect responses).
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of dataset on007137 (OpenNeuro ds007137): age, gender, race and handedness of each participant.

## Session structure

**session 1.** Demographic data and other self-report measures are collected. No EEG.

**Order of the parts:** not stated. Methods, Procedure: "In session 1, primary demographic data was collected including age, gender, handedness, vision, and education as well as other self-report measures." The paper names the contents of the session but not their order.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic and self-report questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Not in the dataset. |

**session 2.** The visual search task with EEG, and the visual and spatial working memory assessments on an iPad without EEG; the order of the tasks is counterbalanced across participants.

**Order of the parts:** counterbalanced. Methods, Procedure: "In session 2, the visual search task was performed while EEG was collected. Computer-based, validated measures of visual and spatial working memory were performed separately on an IPad without EEG recording" Methods, Procedure: "For each task, the experimenter made sure the participant understood the instructions and then left the room while the task was performed. Task order was counterbalanced across participants." The paper says the working memory measures were done separately, right after naming session 2, and that task order was counterbalanced; it does not say outright that the iPad tasks were in session 2, so their place here is inferred from the order of the sentences.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | visual search task (N2pc) with EEG | modeled below: **Visual search task (dataset label VisualSearch)** | 230 trials with a break every 40 trials. |
| 2 | visual working memory assessment (delayed match-to-sample of four colored squares, BrainBaseline battery, iPad) | not modeled here; catalog task [Delayed Match-to-Sample Task](../tasks/hedtsk_delayed_match_to_sample.md) | 10 practice and 68 test trials. Not in the dataset. |
| 3 | spatial working memory assessment (delayed match-to-sample of two or three dot locations, BrainBaseline battery, iPad) | not modeled here; catalog task [Delayed Match-to-Sample Task](../tasks/hedtsk_delayed_match_to_sample.md) | 8 practice and 60 test trials. Not in the dataset. |

## Visual search task (dataset label VisualSearch)

Each display has 24 outlined squares with a gap in one side, 12 on each side of a fixation point: 22 black, one blue and one pink, on opposite sides. The participant presses one of two buttons on a game pad to say whether the gap in the square of the target color (pink or blue, switched halfway through) is at the top or the bottom.

**In the study:** The EEG task of session 2; the only task in the dataset.

**In the dataset:** [on007137](https://nemar.org/dataexplorer/detail?dataset_id=on007137) `VisualSearch`

### Relation to the catalog

**New variant of [Visual Search Task](../tasks/hedtsk_visual_search.md).** As in the ERP CORE N2pc task: a target always present, defined by a color given for half of the task, with a report of a feature (gap position) instead of present or absent, at a fixed set size, and a square of the other pop-out color in the opposite field on every trial. The Guided Search variant is the nearest, but there the target feature comes before each display.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Tasks, Visual Search Task: "The target object (blue or pink) was counterbalanced between participants with half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Participants were asked to ﬁnd either the pink or blue “U” and indicate the direction of the open side (up/down)."<br>The participant reports where the gap is in the square of the target color under an instructed rule, and the answer depends only on the display just shown, which is Respond under a rule. |
| Rule: *What competes with the correct response?* | no value fits | neighbouring items | stated | Methods, Tasks, Visual Search Task: "Of the 12 objects in each visual ﬁeld, 11 were black and had a gap either on the left or right side (randomly and independently determined)."<br>Methods, Tasks, Visual Search Task: "The remaining object was either blue (x = 0.28, y = 0.33, 116 cd/m2) or pink (x = 0.35, y = 0.30, 118 cd/m2) with a gap on the top or bottom (randomly and independently determined)."<br>Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other."<br>The black squares have left or right gaps, which no button answers, so the items around the target do not compete. What competes is the square of the other color: as salient as the target, always in the opposite visual field, with its own top or bottom gap chosen independently, so on about half the trials it calls for the other button. neighbouring_items (items next to the target) does not say this and no other value does; see not_in_vocabulary. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods, Tasks, Visual Search Task: "The target object (blue or pink) was counterbalanced between participants with half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>Nothing comes before each display but the fixation point; the target color is given for each half of the experiment, not per trial (see manipulations). |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | The answer depends on the display and the target color of the current half, which is part of the rule, not an item to compare against. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, Tasks, Visual Search Task: "All responses were made using the index ﬁnger (upper gap trials) and middle ﬁnger (lower gap trials) of their dominant hand on a Logitech Precision Game Pad."<br>Every display holds a target square with a top or bottom gap, so each trial calls for one of the two presses; no trial without a response is described. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default)** | detect (differs) | stated | Methods, Tasks, Visual Search Task: "asked to indicate the location of the gap for the pink squares"<br>The participant says which gap (top or bottom) the target square has: a feature of the target, not whether it is there (it always is) or where it is in the display. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Tasks, Visual Search Task: "half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | stated | Methods, Tasks, Visual Search Task: "Response mapping was maintained throughout the task and across participants as the mapping was natural (upper button press for gap on the top)."<br>The rule is the same throughout: report the gap of the square of the target color, with the same mapping. The target color changes once, at the half; that is a change of the target under the same rule, recorded under manipulations. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Tasks, Visual Search Task: "In total, the task contained 230 trials, with a participant-mediated break provided every 40 trials."<br>Each display is a trial of its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other."<br>A pink and a blue square are in every display, so every display holds the target. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Tasks, Visual Search Task: "All responses were made using the index ﬁnger (upper gap trials) and middle ﬁnger (lower gap trials) of their dominant hand on a Logitech Precision Game Pad."<br>Methods, Tasks, Visual Search Task: "asked to indicate the location of the gap for the pink squares"<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Tasks, Visual Search Task: "All responses were made using the index ﬁnger (upper gap trials) and middle ﬁnger (lower gap trials) of their dominant hand on a Logitech Precision Game Pad."<br>Methods, Tasks, Visual Search Task: "asked to indicate the location of the gap for the pink squares" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Tasks, Visual Search Task: "All responses were made using the index ﬁnger (upper gap trials) and middle ﬁnger (lower gap trials) of their dominant hand on a Logitech Precision Game Pad."<br>Methods, Tasks, Visual Search Task: "asked to indicate the location of the gap for the pink squares"<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Tasks, Visual Search Task: "half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>Methods, Procedure: "For each task, the experimenter made sure the participant understood the instructions and then left the room while the task was performed."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "All participants were ﬁnancially compensated for their time."<br>Payment is for taking part, not for performance; no reward for performance is described. |
| Phases | none | none | inferred | No part beyond the trials and the breaks is described; practice is not mentioned. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Tasks, Visual Search Task: "Stimuli were presented on a 35.5 × 28 cm ViewPixx monitor (43.5 cm diagonal) using Presentation v 19.0 11.02.16 software (Neurobehavioral Systems)." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | shapes, letters (differs) | stated | Methods, Tasks, Visual Search Task: "The objects in the display consisted of a square outline (0.45 × 0.45◦ visual angle) with a gap (0.3◦) on one of the four sides." |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Methods, Tasks, Visual Search Task: "Stimuli were presented on a 35.5 × 28 cm ViewPixx monitor (43.5 cm diagonal) using Presentation v 19.0 11.02.16 software (Neurobehavioral Systems). A Logitech Precision Game Pad recorded responses."<br>A Logitech Precision Game Pad is a hand-held game controller, so its buttons are handheld_controller; the ViewPixx monitor is a computer screen. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, interleaved trials (differs) | stated | Methods, Tasks, Visual Search Task: "Stimulus displays were presented for 500 ms with a central white ﬁxation point (0.15◦ visual angle). The ﬁxation remained visible during the jittered SOA of 1,400–1,600 ms (rectangular distribution average of 1,500 ms)."<br>Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other."<br>Methods, Tasks, Visual Search Task: "half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>Figure 1 (the timings are printed in the figure; the extracted text holds only its caption): "Diagram of the Visual Search Task used to elicit the N2pc."<br>The display and the time to the next display are set, whatever the participant does. The target color is held for each half of the experiment; the target side and gap vary from trial to trial within a half. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Participants: "These 205 participants had a mean age of 19.59 (SD = 1.57, range 18–30 yrs)" |

### Settings and material

**Material:** Outlined squares with a gap in one side on a gray background: 22 black with left or right gaps, and one blue and one pink with a top or bottom gap, in opposite visual fields, around a white fixation point.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 24 (12 per visual field) | squares | stated | Methods, Tasks, Visual Search Task: "The stimulus display consisted of 12 objects in the left visual ﬁeld and 12 in the right visual ﬁeld." |
| <a href="../tasks/vocabulary.html#setting-number-of-distractors">number of distractors</a> | 23 (22 black, 1 in the other color) | squares | inferred | Methods, Tasks, Visual Search Task: "Of the 12 objects in each visual ﬁeld, 11 were black and had a gap either on the left or right side (randomly and independently determined)."<br>Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other."<br>Counted: 11 black squares in each field, plus the square of the color that is not the target. |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | from 0.2, within a 2.5 x 5 box on each side of fixation | degrees of visual angle | stated | Methods, Tasks, Visual Search Task: "Objects were distributed within each half of the display randomly within an invisible box (2.5 × 5◦ visual angle). Objects were positioned starting 0.2◦ from ﬁxation on either side of the display, with a minimum distance of 0.1◦ between items." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 230, with a break every 40 | trials | stated | Methods, Tasks, Visual Search Task: "In total, the task contained 230 trials, with a participant-mediated break provided every 40 trials." |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | 50 | % accuracy; participants below it were excluded from analysis (5 of 242) | stated | Methods, Participants: "An additional 5 participants were excluded due to low behavioral performance (i.e., accuracy under 50%)."<br>The paper does not name the task whose accuracy was used; the exclusion follows the exclusions for the ERP data, so it is read as accuracy on the visual search task recorded with the EEG. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The experimenter makes sure the participant understands the instructions, which include the target color for the first half (pink or blue), and leaves the room. | inferred | Methods, Procedure: "For each task, the experimenter made sure the participant understood the instructions and then left the room while the task was performed."<br>Methods, Tasks, Visual Search Task: "half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>The paper says this of each task; how and when the target color was given is not stated. |
| 2 | A display of 24 outlined squares appears for 500 ms, 12 on each side of a white fixation point: 11 black squares with left or right gaps on each side, and one blue and one pink square with a top or bottom gap, on opposite sides. | stated | Methods, Tasks, Visual Search Task: "The stimulus display consisted of 12 objects in the left visual ﬁeld and 12 in the right visual ﬁeld."<br>Methods, Tasks, Visual Search Task: "Of the 12 objects in each visual ﬁeld, 11 were black and had a gap either on the left or right side (randomly and independently determined)."<br>Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other."<br>Methods, Tasks, Visual Search Task: "Stimulus displays were presented for 500 ms with a central white ﬁxation point (0.15◦ visual angle)." |
| 3 | The participant presses with the index finger if the square of the target color has its gap at the top, and with the middle finger if at the bottom (dominant hand, game pad; the same mapping for all participants). | stated | Methods, Tasks, Visual Search Task: "All responses were made using the index ﬁnger (upper gap trials) and middle ﬁnger (lower gap trials) of their dominant hand on a Logitech Precision Game Pad."<br>Methods, Tasks, Visual Search Task: "Response mapping was maintained throughout the task and across participants as the mapping was natural (upper button press for gap on the top)." |
| 4 | The fixation point stays on the gray screen until the next display, which comes 1400 to 1600 ms after the onset of the last one. | stated | Methods, Tasks, Visual Search Task: "The ﬁxation remained visible during the jittered SOA of 1,400–1,600 ms (rectangular distribution average of 1,500 ms)." |
| 5 | Every 40 trials the participant takes a break of their own length. | stated | Methods, Tasks, Visual Search Task: "In total, the task contained 230 trials, with a participant-mediated break provided every 40 trials." |
| 6 | Halfway through, the target color changes to the other color (pink then blue for half of the participants, blue then pink for the others). | stated | Methods, Tasks, Visual Search Task: "The target object (blue or pink) was counterbalanced between participants with half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half."<br>Methods, Tasks, Visual Search Task: "The order was reversed for the other half of participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Target side: left visual field, right visual field | stated | Methods, Data Analysis and Reduction: "Continuous data were then segmented into epochs (200 ms prestimulus to 600 ms post-stimulus) for two conditions: Targets in the left visual ﬁeld (TL) and Targets in the right visual ﬁeld (TR)." |
| Target gap: top, bottom | stated | Methods, Tasks, Visual Search Task: "The remaining object was either blue (x = 0.28, y = 0.33, 116 cd/m2) or pink (x = 0.35, y = 0.30, 118 cd/m2) with a gap on the top or bottom (randomly and independently determined)." |
| Target color: pink, blue (by halves of the experiment, order counterbalanced across participants) | stated | Methods, Tasks, Visual Search Task: "The target object (blue or pink) was counterbalanced between participants with half of the participants asked to indicate the location of the gap for the pink squares in the ﬁrst half of the experiment and blue in the second half." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy and response time on correct trials | stated | Results, Behavioral Analyses: "Mean accuracy and response times for correct trials were calculated for each participant and condition of the visual search task." |
| N2pc mean amplitude at PO7/PO8, contralateral minus ipsilateral to the target, 240-290 ms | stated | Methods, Data Analysis and Reduction: "The N2pc was based on activity at the P07 and P08 electrodes and calculated as the diﬀerence between electrode sites contralateral and ipsilateral to the targets."<br>Methods, Data Analysis and Reduction: "Thus, the window used in analysis, 240–290 ms falls within this timeframe." |
| N2pc 50% fractional area latency, 200-350 ms | stated | Methods, Data Analysis and Reduction: "In addition to amplitude, fractional area latency was calculated on the N2pc using a 50% fractional area within the 200–350 ms time window." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Introduction: "In the context of visual search, selective attention has often been examined through the N2 posterior contralateral component, or the N2pc." |
| [Object-based attention](../processes/selective_and_sustained_attention.md#hed-object-based-attention) | authors | Abstract: "marker of attentional object selection when elicited in a visual search task"<br>The authors call the N2pc a marker of attentional object selection, the selection of a target object among distractors. |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | authors | Discussion: "given that the N2pc is thought to index spatial attention." |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Abstract: "the visual search process is guided by representations of target features held in working memory at the time of search"<br>The authors hold that the target template is kept in working memory during the search; working memory itself was measured with separate tasks that are not modeled here. |
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | authors | Abstract: "Greater SPWM, but not VWM, ability is correlated with and predicts higher visual search accuracy and greater N2pc amplitudes."<br>The authors conclude that spatial working memory ability bears on the search; this is their interpretation of a correlation with a separate task, not a measure taken in this task. |
| [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |

### Participants and recording

**Participants:** n = 205. 242 adults recorded at Hampshire College, the University of Richmond and Claremont McKenna College; 37 were excluded, leaving 205 (mean age 19.59, SD 1.57, range 18-30; 56 male, 117 female, 15 non-binary or other, 17 not reported). Paid for their time. The dataset's participants.tsv lists 293 participants, ages 18-33.

**Recorded:** EEG (32 channels), EOG

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule competitor | `salient_distractor` | A distractor elsewhere in the display, as salient as the target (here the square of the other pop-out color, always in the opposite visual field), carries the response feature too and calls for a different response on some trials. Defined by a competing item that stands out like the target but is not next to it, as against neighbouring_items (flankers next to the target). The ERP CORE N2pc task in the Kappenman et al. (2021) paper model proposes the same value; no candidate in data/vocabulary_candidates.json names it. | Methods, Tasks, Visual Search Task: "The remaining object was either blue (x = 0.28, y = 0.33, 116 cd/m2) or pink (x = 0.35, y = 0.30, 118 cd/m2) with a gap on the top or bottom (randomly and independently determined)."<br>Methods, Tasks, Visual Search Task: "The locations of the pink and blue squares were randomized across trials and always presented in opposite visual ﬁelds to each other." |

### Game model limits

What competes with the target is the square of the other color, as salient as the target and always in the opposite half of the display, with its own top or bottom gap, so on about half the trials it calls for the other button. The model has no competitor value for this, since neighbouring items are the ones next to the target, and gives none (proposed value of the rule competitor: salient_distractor).

### Notes

Not stated in the paper: how the target color was announced, practice, feedback, any instruction on speed, accuracy, fixation or blinking, and a response deadline (responses under 200 ms or over 1000 ms were dropped in analysis, which is not a deadline). The paper calls the task a modified version of the Luck et al. and ERP CORE task. Against the ERP CORE N2pc task (Kappenman et al. 2021 paper model) it differs in having 230 trials instead of 320 and a ViewPixx monitor; the stimuli, the 500-ms display, the 1400-1600 ms onset-to-onset time (ERP CORE: 500 ms display plus 900-1100 ms interval), breaks every 40 trials, the game pad and the finger mapping are the same. ERP CORE gives the target color per block; this paper gives it by halves of the experiment. Figure 1 prints 1400-1600 ms under the fixation screen, while the text gives that as the SOA; the text is followed. The link to dataset on007137 is likely but not confirmed: the paper names no dataset and says the data were not yet released; the dataset names no paper. What agrees: the authors Couperus, Bukach and Reed (dataset_description.json), the PURSUE project, the three regions (README: Southern California, Massachusetts and Virginia; paper: Claremont McKenna, Hampshire and Richmond), the task (the sidecar codes target color blue or pink, side left or right, gap top or bottom, and correct or incorrect responses) and the ERP CORE design. What differs: the dataset holds 293 participants (participants.tsv, 294 lines with the header), the paper 242 recorded and 205 analyzed; participants.tsv line 160 (sub-2070) gives age 33, outside the paper's range of 18-30 for the 205 analyzed, and line 171 (sub-2089) has no age; the gender counts of participants.tsv (87 male, 179 female, 20 other, 7 prefer not to respond, 1 empty) cover a larger group than the paper's 205 and cannot be compared directly. README.md line 3 points to the ERP CORE supplement for the task details and names the project site as pursureerp.com, where the paper has pursueerp.com. The trial count of each recording was not checked, since the events files are not in the local mirror. The working memory assessments and questionnaires are not in the dataset and have no entry here. Timing: stimulus duration 500 ms; between trials 900-1100 ms (from the end of one display to the next; onset to onset 1400-1600, mean 1500), a fixation point on the gray background.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Visual search task (dataset label VisualSearch): 1 answers have no value that fits
- Visual search task (dataset label VisualSearch): 4 differences from the base form of hedtsk_visual_search
- Visual search task (dataset label VisualSearch):   rule rule_asks: 'classify', catalog 'detect'
- Visual search task (dataset label VisualSearch):   facet stimulus_type: ['shapes'], catalog ['letters', 'shapes']
- Visual search task (dataset label VisualSearch):   facet task_io_device: ['computer_screen', 'handheld_controller'], catalog ['computer_screen', 'keys_or_buttons']
- Visual search task (dataset label VisualSearch):   facet trial_structure: ['blocked_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials', 'interleaved_trials']
