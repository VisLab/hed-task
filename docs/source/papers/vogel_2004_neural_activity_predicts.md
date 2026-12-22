# Vogel and Machizawa (2004)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Vogel, E. K., &amp; Machizawa, M. G. (2004). Neural activity predicts individual differences in visual working memory capacity. Nature, 428(6984), 748-751.

**Paper:** DOI [10.1038/nature02447](https://doi.org/10.1038/nature02447); [full text read](https://doi.org/10.1038/nature02447)

**Model file:** `data/paper_models/vogel_2004_neural_activity_predicts.json` (template version 0.8)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published letter (Nature 428, pages 748-751); full text extracted from the PDF. The PDF pages also carry the end of a preceding article and the start of a following article (Todd and Marois), which were not used.
- **supplement** (supplement; not read): No supplementary information for this letter was saved. The letter's own Methods section is short; the timing of the trial is given only in Fig. 1a, which did not survive text extraction. Whether a supplement with further methods exists is not known.

## Session structure

**experiment 1.** The lateralized change detection task with four squares on each side. Twelve participants, 240 trials per condition.

**Order of the parts:** not stated. Main text, experiment one: "In the first experiment, we recorded ERPs to the onset of a fouritem memory array so that we could observe the sustained electrophysiological response during the memory retention interval." Methods: "Twelve neurologically normal college students participated in each experiment (age range of 21–33) and gave informed consent according to procedures approved by the University of Oregon. Each of these observers performed 240 trials per condition in each experiment." One task; the paper says nothing about blocks, practice or the order of trial types.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | lateralized change detection task | modeled below: **Lateralized visual change detection (cued hemifield)** | Set size 4 per hemifield. |

**experiment 2.** The same task with one to four squares on each side.

**Order of the parts:** not stated. Main text, experiment two: "Memory arrays in this experiment varied from one to four items in each hemifield" Whether set sizes were mixed or blocked is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | lateralized change detection task | modeled below: **Lateralized visual change detection (cued hemifield)** | Set sizes 1, 2, 3 and 4 per hemifield. |

**experiment 3.** The same task with two, four or six squares on each side.

**Order of the parts:** not stated. Main text, experiment three: "The results of the third experiment show that although there was a significant increase in amplitude from arrays of two items per side to arrays of four items per side, there was no increase from four items to six items (Fig. 2b)." The set sizes are read from the results; the paper does not list them as a design.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | lateralized change detection task | modeled below: **Lateralized visual change detection (cued hemifield)** | Set sizes 2, 4 and 6 per hemifield. |

**experiment 4.** The same task with two, four, eight or ten squares on each side.

**Order of the parts:** not stated. Main text, experiment four: "We tested this further in the fourth experiment by following the same experimental design but with larger array sizes (Fig. 2c). Again we found a significant amplitude increase from two to four items per side, but no increase from four items to either eight or ten items per side." The set sizes are read from the results; the paper does not list them as a design.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | lateralized change detection task | modeled below: **Lateralized visual change detection (cued hemifield)** | Set sizes 2, 4, 8 and 10 per hemifield. |

## Lateralized visual change detection (cued hemifield)

An arrow at the centre of the screen points left or right. Then colored squares appear briefly on both sides of a fixation cross, and the participant remembers only the squares on the side the arrow pointed to. About a second later the squares appear again, either all the same or with one square in a new color, and the participant presses one of two buttons to say whether the two displays were identical or different.

**In the study:** Experiments 1 to 4. All four use the same task and differ only in the number of squares on each side: 4 (experiment 1); 1-4 (experiment 2); 2, 4, 6 (experiment 3); 2, 4, 8, 10 (experiment 4).

### Relation to the catalog

**Variant "Change Detection with Filtering" of [Change Detection Task](../tasks/hedtsk_change_detection.md).** Change detection with a whole-array same/different test, made lateral: squares on both sides and an arrow before each trial saying which side to remember, so that contralateral delay activity can be measured. The job is that of the variant Change Detection with Filtering (a cue selects the subset to remember); there the subset is chosen by a feature, here by side, which is delivery.

The model differs from that variant on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | stated | Main text, task description: "Memory was tested one second later with the presentation of a test array that was either identical to the memory array or differed by one colour."<br>A display is studied, held for about a second and then tested; the answer depends on what was kept, not on the test display alone. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | inferred | Methods: "Stimulus positions were randomized on each trial"<br>Each trial has its own memory array, studied once and tested once. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | inferred | Main text, experiment one: "so that we could observe the sustained electrophysiological response during the memory retention interval."<br>No stimulus or job during the retention interval is described; the interval is where the delay activity is measured. Fig. 1a, which would show the blank interval, is not in the extracted text. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | stated | Main text, task description: "Memory was tested one second later with the presentation of a test array" |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a> | seconds | stated | Main text, task description: "Memory was tested one second later"<br>Main text, task description: "Memory was tested one second later with the presentation of a test array" |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | items | inferred | Methods: "The colour of one square in the test array was different from the corresponding item in the memory array in 50% of trials; the colours of the two arrays were identical on the remaining trials."<br>What is kept is a whole display of colored squares at their places, to be compared with a second display; a change is a new color at one place. items, single items such as words or pictures, is the closest value and the catalog's base form uses it, but it does not say that the array as a layout is the material. The register already has the idea as a candidate; see not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-or-forget-by-cue">remember or forget by cue</a> (nearest value) | remember or forget by cue | stated | Methods: "At the beginning of each trial, a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>The arrow, shown before the array, says which half of the array to remember; the squares on the other side are to be left out. remember_or_forget_by_cue is defined for a cue after each item or list, so it is only the nearest value; the catalog uses it for the feature cue of the filtering variant in the same way. A value for a cue that selects the part of the material to remember is proposed in not_in_vocabulary. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | inferred | The squares are only viewed and remembered; nothing else is done with them. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-same-changed">same changed</a> | same changed | stated | Main text, task description: "Subjects pressed one of two buttons to indicate whether the two arrays were identical or different." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Main text, task description: "Subjects pressed one of two buttons to indicate whether the two arrays were identical or different."<br>The two displays are identical or different. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Main text, task description: "Subjects pressed one of two buttons to indicate whether the two arrays were identical or different." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Main text, task description: "Memory was tested one second later with the presentation of a test array"<br>The test comes after the material it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods: "At the beginning of each trial, a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>Main text, task description: "Subjects pressed one of two buttons to indicate whether the two arrays were identical or different."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward, payment or emphasis on speed or accuracy is mentioned. |
| Phases | none | none | inferred | Every trial has the same form; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Main text, task description: "On each trial they were presented with a brief bilateral array of coloured squares" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>** | shapes (differs) | stated | Methods: "Each memory array consisted of 1–10 coloured squares (0.658 £ 0.658) in each hemifield."<br>Methods: "a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>The material is colored squares; the arrow is the cue that says what to do on the trial. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | inferred | Main text, task description: "Subjects pressed one of two buttons"<br>The buttons are stated; the screen is inferred from the displays on a grey background with a fixation cross. The display equipment is not named. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials (differs) | assumed | Methods: "At the beginning of each trial, a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>The side to remember is cued trial by trial, so left and right trials are mixed; whether set sizes were mixed or blocked is not stated. The pacing is not stated in the text (the timeline of Fig. 1a was not extracted); fixed-time trials are taken from the catalog's base form. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods: "Twelve neurologically normal college students participated in each experiment (age range of 21–33)"<br>Ages 21-33 span the young-adult range and reach just into the adult range. |

### Settings and material

**Material:** Small colored squares (about 0.65 by 0.65 degrees) in seven colors, placed at random in two 4 by 7.3 degree regions to the left and right of a central fixation cross on a grey background, preceded by a central arrow pointing left or right.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 (experiment 1); 1, 2, 3, 4 (experiment 2); 2, 4, 6 (experiment 3); 2, 4, 8, 10 (experiment 4) | colored squares in each hemifield | inferred | Main text, experiment one: "we recorded ERPs to the onset of a fouritem memory array"<br>Main text, experiment two: "Memory arrays in this experiment varied from one to four items in each hemifield"<br>Main text, experiment three: "there was a significant increase in amplitude from arrays of two items per side to arrays of four items per side, there was no increase from four items to six items"<br>Main text, experiment four: "Again we found a significant amplitude increase from two to four items per side, but no increase from four items to either eight or ten items per side."<br>Methods: "Each memory array consisted of 1–10 coloured squares (0.658 £ 0.658) in each hemifield."<br>Experiments 1 and 2 state their set sizes; those of experiments 3 and 4 are read from the comparisons in the results and the caption of Fig. 2, so other set sizes there cannot be ruled out. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 240 per condition in each experiment | trials | stated | Methods: "Each of these observers performed 240 trials per condition in each experiment."<br>The paper does not define a condition; it is probably a set size. |
| <a href="../tasks/vocabulary.html#setting-eccentricity">eccentricity</a> | 3 (centre of each stimulus region from fixation) | degrees of visual angle | inferred | Methods: "All stimulus arrays were presented within two 48 £ 7.38 rectangular regions that were centred 38 to the left and right of a central fixation cross on a grey background (8.2 cd m22)."<br>The extracted text writes the degree sign as a trailing 8 and the multiplication sign as a pound sign, so '38' is read as 3 degrees and the regions as 4 by 7.3 degrees. |
| <a href="../tasks/vocabulary.html#setting-spatial-separation">spatial separation</a> | at least 2 (centre to centre, within a hemifield) | degrees of visual angle | inferred | Methods: "Stimulus positions were randomized on each trial, with the constraint that the distance between squares within a hemifield was at least 28 (centre to centre)."<br>'28' is read as 2 degrees, the degree sign having been extracted as 8. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 7 (red, blue, violet, green, yellow, black, white); a color at most twice in an array | colors | stated | Methods: "Each square was selected at random from a set of seven highly discriminable colours (red, blue, violet, green, yellow, black and white), and a given colour could appear no more than twice within an array." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 (change trials) | percent of trials | stated | Methods: "The colour of one square in the test array was different from the corresponding item in the memory array in 50% of trials"<br>The share of change trials is a trial type whose share the design sets; neither answer is a rare target, so target_probability was not used. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A central arrow points left or right: the squares on that side are the ones to remember. | stated | Methods: "At the beginning of each trial, a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield." |
| 2 | The memory array appears briefly: colored squares on both sides of the fixation cross, the same number on each side. | stated | Main text, task description: "On each trial they were presented with a brief bilateral array of coloured squares and were asked to remember the items in only one hemifield, which was indicated with an arrow (Fig. 1a)."<br>Methods: "Each memory array consisted of 1–10 coloured squares (0.658 £ 0.658) in each hemifield."<br>The duration of the array is in Fig. 1a, which was not extracted. |
| 3 | The squares disappear and the participant holds the cued side in memory for about a second. | stated | Main text, task description: "Memory was tested one second later" |
| 4 | The test array appears. On half the trials one square on the cued side has a new color; otherwise the display is identical. The participant presses one of two buttons: identical or different. | stated | Methods: "The colour of one square in the test array was different from the corresponding item in the memory array in 50% of trials; the colours of the two arrays were identical on the remaining trials."<br>Main text, task description: "Subjects pressed one of two buttons to indicate whether the two arrays were identical or different."<br>That the changed square is always on the cued side is implied by the task, not stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Set size per hemifield: 4 (experiment 1); 1, 2, 3, 4 (experiment 2); 2, 4, 6 (experiment 3); 2, 4, 8, 10 (experiment 4) | inferred | Main text, experiment two: "In the second experiment, we tested this by varying the number of items in the memory array to establish whether the amplitude is sensitive to the number of representations that are being held in visual memory."<br>Fig. 2 caption: "No significant differences in amplitude were observed between arrays of four, six, eight or ten items"<br>The levels of experiments 3 and 4 are read from the results. |
| Cued hemifield: left, right | stated | Methods: "a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>The side is the basis of the contralateral and ipsilateral waveforms; its proportion and order are not stated. |
| Test array: identical, one color changed (50% each) | stated | Methods: "The colour of one square in the test array was different from the corresponding item in the memory array in 50% of trials; the colours of the two arrays were identical on the remaining trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy as hit and false-alarm rates, converted to visual memory capacity K = S x (H - F) for each participant | stated | Methods: "The formula is K ¼ S £ (H 2 F), where K is the memory capacity, S is the size of the array, H is the observed hit rate and F is the false alarm rate."<br>The extracted text writes = as a quarter sign, x as a pound sign and the minus as 2. |
| Contralateral delay activity: mean amplitude of contralateral minus ipsilateral waveforms at posterior parietal, lateral occipital and posterior temporal sites, 300-900 ms after memory array onset, for each set size | stated | Methods: "Contralateral delay activity was measured at posterior parietal, lateral occipital and posterior temporal electrode sites as the difference in mean amplitude between the ipsilateral and contralateral waveforms, with a measurement window of 300–900 ms after the onset of the memory array." |
| Contralateral delay activity on correct and on incorrect trials | stated | Main text, experiment two: "we compared the amplitude of the delay activity for correct and incorrect trials." |
| Amplitude of a centrally distributed bilateral wave by set size | stated | Main text, experiments three and four: "Furthermore, we also observed a more centrally distributed bilateral wave during the task that was modulated by the number of items in the memory array."<br>Where and when this wave was measured is not stated. |
| Increase in contralateral delay activity from two to four items per side for each participant, correlated with that participant's K | stated | Main text, individual differences: "Instead, we computed the amplitude increase between two items and four items per side for each subject across all experiments"<br>Experiment 2 has 2 and 4 among its set sizes, as do experiments 3 and 4; experiment 1 has only 4. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual working memory](../processes/short_term_and_working_memory.md#hed-visual-working-memory) | authors | Title: "Neural activity predicts individual differences in visual working memory capacity" |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | authors | Abstract: "Here, we provide electrophysiological evidence for lateralized activity in humans that reflects the encoding and maintenance of items in visual memory." |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | authors | Abstract: "reflects the encoding and maintenance of items in visual memory." |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Spatial attention](../processes/selective_and_sustained_attention.md#hed-spatial-attention) | coder | Methods: "a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield."<br>The participant must attend to one side of the display on the arrow's instruction. The authors mention the attentional spotlight only to argue it does not explain the results. |

### Participants and recording

**Participants:** n = 12. Twelve neurologically normal college students in each experiment, ages 21-33. Whether the same people took part in more than one experiment is not stated.

**Recorded:** ERPs from 22 standard electrode sites (international 10/20 system); trials with blinks or eye movements larger than about 1 degree rejected

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `sample_array` | A display of several items at their places, held as a whole to be compared with a later display; a change can be at any place. Same idea as register candidate cand_study_then_test__studied_material__sample_array (seen in the Change Detection Task). Another task in the class: delayed match-to-sample with a multi-item spatial sample. | Methods: "The colour of one square in the test array was different from the corresponding item in the memory array in 50% of trials; the colours of the two arrays were identical on the remaining trials." |
| rule study_instruction | `remember_cued_subset` | A cue given before or with the material says which part of it to remember - by place (a side, a location) or by a feature (a color) - and the rest is to be ignored. Defined by the selection of a subset at study, as against a remember/forget cue after the item. Other tasks in the class: Change Detection with Filtering (remember the red bars), the color-cued memorize/ignore letters of the modified Sternberg task (the Onton et al. 2005 paper model proposes the same value). No candidate in the register is the same idea. | Methods: "At the beginning of each trial, a central arrow cue instructed the subjects to remember the items in either the left or the right hemifield." |

### Game model limits

What is held is a whole display of colored squares at their places, compared with a second display, and the model can only say it as items, the nearest value (proposed value of the rule studied_material: sample_array). The arrow before the display says which side to remember and which to leave out, which the model can only say as a cue to remember or forget, defined for a cue after the item (proposed value of the rule study_instruction: remember_cued_subset). One entry covers four experiments that differ only in the number of squares.

### Notes

One task entry for the four experiments, because the task, the rules and the stimuli are the same and only the set sizes differ; each experiment is a session. The trial timeline (cue duration, cue-to-array interval, memory array duration, exact retention interval, test array duration, intertrial interval) is in Fig. 1a, which the extracted text does not contain; the text gives only 'one second later'. Not stated in the text: whether set sizes and cued sides were mixed or blocked and in what proportions; what a 'condition' is in '240 trials per condition'; whether the changed square was always on the cued side; whether participants were told to keep their eyes on the fixation cross (eye movements were grounds for rejecting a trial); practice, feedback, response deadline, speed or accuracy emphasis, payment; whether the same participants took part in several experiments; the display and response equipment; reference and filter settings (the paper points to its standard procedures, ref. 30). No supplementary information for this letter was saved. No dataset was used. Timing: study to test about 1 s (from the memory array to the test array).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Lateralized visual change detection (cued hemifield): 3 answers are still `assumed`
- Lateralized visual change detection (cued hemifield): 2 answers use the nearest value
- Lateralized visual change detection (cued hemifield): 2 differences from hedvar_change_detection__change_detection_with_filtering
- Lateralized visual change detection (cued hemifield):   facet stimulus_type: ['shapes', 'symbols'], catalog ['shapes']
- Lateralized visual change detection (cued hemifield):   facet trial_structure: ['fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
