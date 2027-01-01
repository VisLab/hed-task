# Anderson et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-07 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Anderson, J. E., Carlton, L. B., Kura, S., O’Brien, W. J., Rogers, D., Rahimi, P., Farzam, P. Y., Zaman, M. H., Boas, D. A., &amp; Yücel, M. A. (2025). High-density multidistance fNIRS enhances detection of brain activity during a word-color Stroop task. Neurophotonics, 12(3), 035010.

**Paper:** DOI [10.1117/1.NPh.12.3.035010](https://doi.org/10.1117/1.NPh.12.3.035010); [full text read](https://doi.org/10.1117/1.nph.12.3.035010)

**Datasets:** NEMAR [on006459](https://nemar.org/dataexplorer/detail?dataset_id=on006459); OpenNeuro [ds006459](https://openneuro.org/datasets/ds006459); NEMAR [on006460](https://nemar.org/dataexplorer/detail?dataset_id=on006460); OpenNeuro [ds006460](https://openneuro.org/datasets/ds006460)

**Model file:** `data/paper_models/anderson_2025_high_density_multidistance.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-07): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Material of the paper (Figs. S1-S12, Tables S1-S2: HbR results, individual-subject maps, channel-length comparisons, pruned channels). The paper cites it only for results, not for the task. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-07): README.md of datasets on006459 (sparse array, OpenNeuro ds006459) and on006460 (high-density array, OpenNeuro ds006460). Both hold only the NEMAR provenance note; nothing about the task.
- **dataset participants** (dataset file; full text, 2026-12-07): participants.tsv and participants.json of datasets on006459 and on006460 (the two tsv files are identical): age, sex, handedness, head measurements, which array was worn first, cap size, for 17 participants. dataset_description.json was also read.

## Session structure

**recording session.** One session of about 2 to 2.5 h. The participant does the word-color Stroop run once wearing one fNIRS array, rests about 30 min while the optodes are moved to the other cap, and does the run again wearing the other array. Instructions and practice come before each run. Which array came first was randomized so that about half the participants started with each.

**Order of the parts:** fixed. Methods, 2.3.1 Experimental procedure: "For a given session, a subject first wore one array while performing the task, then after an ∼30- min break during which optodes were moved to the other cap, the subject repeated the task while wearing the other array." Methods, 2.3.1 Experimental procedure: "We randomized the order in which the arrays are worn to ensure roughly half the data was from subjects who first wore the sparse array and half from subjects who first wore the HD array." Methods, 2.3.2 Paradigm: "Instructions and practices were repeated when the subject performed another run for the second array." Methods, 2.3.1 Experimental procedure: "The duration of sessions from the time of consent to completion was ∼2 to 2.5 h." The order of the parts is the same for everyone; only which fNIRS array is worn in the first run varies, and that is a recording condition, not a task. The participants file gives the array worn first for each participant (9 sparse, 8 high-density).

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | instructions and practice for both conditions | not modeled here | Instructions on screen and read aloud; practices twice with feedback for each condition, more if needed. |
| 2 | word-color Stroop run, first array | modeled below: **Word-color Stroop (WCS) task** | About 11 min: 20 s rest, then 18 blocks of 18 s. |
| 3 | break while the optodes are moved to the other cap | not modeled here | About 30 min; not recorded. |
| 4 | instructions and practice again | not modeled here | - |
| 5 | word-color Stroop run, second array | modeled below: **Word-color Stroop (WCS) task** | Same run, recorded with the other array. |

## Word-color Stroop (WCS) task

Color words printed in colored letters appear on a black screen, in 18-s blocks of six 3-s trials. In congruent blocks two words appear and the participant presses the left or right arrow key for the word printed in the color it names. In incongruent blocks one word appears with three words above it, and the participant presses the left, up or right arrow key for the top word that names the print color of the lower word; every word is printed in a color other than the one it names.

**In the study:** The only task of the study, run twice in one session, once with a sparse 30 mm grid fNIRS array and once with a high-density multidistance array over the prefrontal cortex.

**In the dataset:** [on006459](https://nemar.org/dataexplorer/detail?dataset_id=on006459) `WordStroop`, [on006460](https://nemar.org/dataexplorer/detail?dataset_id=on006460) `WordStroop`

### Relation to the catalog

**New variant of [Stroop Task](../tasks/hedtsk_stroop.md).** A manual Stroop (hedvar_stroop__manual_button_press_stroop: keys, not speech) in a color-word matching form after Jahani et al.: the participant picks, by the arrow key for its position, which of two or three displayed words meets the rule, so the key-to-color mapping changes on every trial. The congruent condition is not congruent trials of the catalog form: each display holds one congruent and one incongruent word, and the task is to find the congruent one. Blocked design of 18-s blocks for fNIRS. No catalog variant has option words chosen by position.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>Each display calls for one key press under an instructed rule, and the answer depends only on the words on the screen. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-irrelevant-dimension">irrelevant dimension</a> | irrelevant dimension | inferred | Methods, 2.3.2 Paradigm: "The design of the incongruent task ensured all four words (the prompt word and three option words) were always incongruent to their own font color."<br>Discussion, 4.2 Capturing different cognitive load: "This is expected since the congruent condition does not require interference resolution and response inhibition to identify the correct response, which supplies noninterfering information."<br>In incongruent blocks the meaning of the lower word, which is to be ignored, names a color other than its print color and so favours a different option; this is the Stroop competitor. The paper does not say in so many words that the word meaning competes with the correct answer; that is the Stroop logic applied to this design. Congruency is recorded as a manipulation rather than as a second competitor value. The congruent condition is easier but not conflict-free: each display holds one word printed in the color it names and one that is not, and the task is to find the former. The paper does not say whether one of the three option words is always the one that the lower word itself names, which would make the competing answer one of the choices; that is likely but not stated. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | assumed | Methods, 2.3.2 Paradigm: "After completing instruction and practice, a run began with a 20 s rest, then 18 × 18 s blocks with interstimulus rest jittered between 10 and 15 s."<br>No cue before a trial or a block is described. The block type is evident from the display itself (two words or four), so nothing is needed to announce it; whether a cue marked block onset is not stated. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | The answer comes from the words on the screen; nothing has to be held in mind from earlier trials. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | always respond | inferred | Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "In both conditions, the location of the correct response was randomized."<br>Every trial has a correct key and there are no trials on which the participant is to hold back. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) (nearest value) | classify | inferred | Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>The participant does not name the print color or press a key fixed to a color, as in the catalog form. The participant picks, from two or three words shown together, the one that meets the rule, and answers with the key for its position, which changes from trial to trial. In incongruent blocks this amounts to reporting the print color of the lower word, which is classify; in congruent blocks it is a match between each word's meaning and its own print color, which is nearer compare, but compare is defined as a yes-or-no match. classify is the nearest value; the proposed value is in not_in_vocabulary. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, 2.3.2 Paradigm: "Prior to a run, instructions for the congruent condition were provided on the screen and read aloud to the subject as follows" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, 2.3.2 Paradigm: "There were 9 blocks of each condition, with the total block order randomized."<br>In both block types the participant judges a print color against the meaning of a color word and presses the key for the position of the word that matches; what changes between blocks is the display (two words or four) and the number of keys in use, which are recorded as the congruency manipulation and as settings. The two conditions are given separate instructions, so a reading as changes_by_block is possible, but the dimension judged does not change and nothing before a block announces a rule. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, 2.3.2 Paradigm: "Each block had 6 trials with a duration of 3 s per trial"<br>One display at a time, each a 3-s trial, with no pause between trials inside a block. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | inferred | Methods, 2.3.2 Paradigm: "In both conditions, the location of the correct response was randomized."<br>Every trial has a word that meets the rule and calls for the main response; there is no rare target. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>The participant picks one of the words on the screen by the key for its place. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, 2.3.2 Paradigm: "Prior to a run, instructions for the congruent condition were provided on the screen and read aloud to the subject as follows"<br>Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Two words to pick from in the congruent blocks, three in the incongruent blocks. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no reward, payment or points, and the quoted instructions put neither speed nor accuracy first. |
| Phases | none | none | inferred | Practice comes before each run and is placed under sessions; the run itself has no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, 2.3.2 Paradigm: "A trial of the congruent condition would display two words on a black background."<br>The instructions are also read aloud, but general instructions are left out. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | words | stated | Methods, 2.3.2 Paradigm: "A trial of the incongruent condition would display four words on a black background."<br>Color words printed in colored letters. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>** | computer screen, microphone (differs) | stated | Methods, 2.3.1 Experimental procedure: "To prevent effects on frontal detectors from ambient signal emitted by the paradigm-presentation laptop"<br>Fig. 2 caption: "The lower-right legend demonstrates accurate user keyboard press for each condition."<br>The words are shown on a laptop screen and the answer is a press of an arrow key on a keyboard; the answer is not spoken. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | stated | Methods, 2.3.2 Paradigm: "Each block had 6 trials with a duration of 3 s per trial, and a given block was either all congruent or all incongruent trials with no feedback on accuracy provided to the subject."<br>Six 3-s trials fill each 18-s block, so the program sets the pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | inferred | Methods, 2.1 Participants: "Their demographics are as follows: mean age = 25.8 ± 4.3 years"<br>participants.tsv, column age (source: dataset participants)<br>The paper gives only the mean and SD of age for the 17 analysed participants, healthy adults. The participants file gives ages 19 to 36, so most are young adults and a few are 31 or over. |

### Settings and material

**Material:** Color words printed in colored letters on a black background: two words, one on the left and one on the right (implied by the left and right arrow keys), one printed in the color it names and one not (congruent), or one word below a row of three words, all printed in colors other than those they name (incongruent).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 6 per block; 18 blocks per run (9 congruent, 9 incongruent), 108 trials per run | trials | stated | Methods, 2.3.2 Paradigm: "There were 9 blocks of each condition, with the total block order randomized."<br>Methods, 2.3.2 Paradigm: "Each block had 6 trials with a duration of 3 s per trial"<br>108 is 18 blocks of 6 trials. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 18 | s per block | stated | Methods, 2.3.2 Paradigm: "After completing instruction and practice, a run began with a 20 s rest, then 18 × 18 s blocks with interstimulus rest jittered between 10 and 15 s." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 11 | min per run | stated | Methods, 2.3.2 Paradigm: "The total run time was ∼11 min." |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 2 (congruent), 4 (incongruent) | words per display | stated | Methods, 2.3.2 Paradigm: "A trial of the congruent condition would display two words on a black background."<br>Methods, 2.3.2 Paradigm: "A trial of the incongruent condition would display four words on a black background." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50 (9 of 18 blocks) | % of blocks | stated | Methods, 2.3.2 Paradigm: "There were 9 blocks of each condition, with the total block order randomized." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 2 to 2.5 | h, from consent to completion | stated | Methods, 2.3.1 Experimental procedure: "The duration of sessions from the time of consent to completion was ∼2 to 2.5 h." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the run, the instructions for each condition are shown on the screen and read aloud, and the participant practices twice with feedback for each condition, more if needed. | stated | Methods, 2.3.2 Paradigm: "Prior to a run, instructions for the congruent condition were provided on the screen and read aloud to the subject as follows"<br>Methods, 2.3.2 Paradigm: "The subject practiced twice with feedback, with additional practice if needed for a clearer understanding."<br>Methods, 2.3.2 Paradigm: "Again, the subject practiced twice with feedback, with additional practice if needed for clearer understanding." |
| 2 | The run starts with 20 s of rest, then 18 blocks of 18 s, 9 congruent and 9 incongruent in random order, separated by 10 to 15 s of rest. | stated | Methods, 2.3.2 Paradigm: "After completing instruction and practice, a run began with a 20 s rest, then 18 × 18 s blocks with interstimulus rest jittered between 10 and 15 s."<br>Methods, 2.3.2 Paradigm: "There were 9 blocks of each condition, with the total block order randomized." |
| 3 | In a congruent block, each trial shows two color words, one printed in the color it names and one not; the participant presses the left or right arrow key for the one printed in its own color. | stated | Methods, 2.3.2 Paradigm: "Press either the Left Arrow or Right Arrow to indicate which word matches its font color."<br>Methods, 2.3.2 Paradigm: "The design of the congruent task ensured that per trial, one word was congruent to its font color and the other was incongruent to its font color." |
| 4 | In an incongruent block, each trial shows one color word in the middle and three above it, all printed in colors other than the ones they name; the participant presses the left, up or right arrow key for the top word that names the print color of the lower word. | stated | Methods, 2.3.2 Paradigm: "For the following, a word will appear in the middle and a set of three words will appear above it."<br>Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below."<br>Methods, 2.3.2 Paradigm: "The design of the incongruent task ensured all four words (the prompt word and three option words) were always incongruent to their own font color." |
| 5 | The position of the correct word varies at random; each block has six 3-s trials and no feedback is given. | stated | Methods, 2.3.2 Paradigm: "In both conditions, the location of the correct response was randomized."<br>Methods, 2.3.2 Paradigm: "Each block had 6 trials with a duration of 3 s per trial, and a given block was either all congruent or all incongruent trials with no feedback on accuracy provided to the subject." |
| 6 | After a break of about 30 min the instructions, practice and run are repeated while the participant wears the other fNIRS array. | stated | Methods, 2.3.1 Experimental procedure: "For a given session, a subject first wore one array while performing the task, then after an ∼30- min break during which optodes were moved to the other cap, the subject repeated the task while wearing the other array."<br>Methods, 2.3.2 Paradigm: "Instructions and practices were repeated when the subject performed another run for the second array." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Condition, by block: congruent (two words, one printed in the color it names), incongruent (four words, none printed in the color it names) | stated | Methods, 2.3.2 Paradigm: "Our WCS had two conditions: an easier congruent task and a more difficult incongruent task." |
| fNIRS array worn (a recording condition, not part of the task): sparse 30 mm grid, high-density multidistance; order randomized across participants | stated | Methods, 2.3.1 Experimental procedure: "We randomized the order in which the arrays are worn to ensure roughly half the data was from subjects who first wore the sparse array and half from subjects who first wore the HD array." |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy, per condition and array | stated | Results, 3.2 Performance metrics: "Table 1 provides the group accuracy and response times (RT) per array and WCS condition, based on data from 16 subjects whose performance metrics were available for analysis." |
| Response time, per condition and array (Stroop effect: slower in incongruent blocks) | stated | Results, 3.2 Performance metrics: "Response times differed significantly between the conditions, with slower responses in the incongruent task" |
| Block-averaged change in oxygenated and deoxygenated hemoglobin (7-18 s after block onset minus the 2 s before), with t-statistics, in dorsolateral prefrontal channels and in reconstructed images | stated | Methods, 2.6.2 Array comparison statistics: "we calculated a delta concentration by subtracting the mean of the concentration time course from −2 to 0 s prior to block onset from the mean of the concentration time course between 7 and 18 s after the block onset." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Introduction: "The WCS paradigm has been shown to elicit activation in the dorsolateral prefrontal cortex (dlPFC) due to the required response inhibition processing" |
| [Interference control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-interference-control) | authors | Discussion, 4.2 Capturing different cognitive load: "This is expected since the congruent condition does not require interference resolution and response inhibition to identify the correct response, which supplies noninterfering information."<br>The authors' interference resolution is the catalog's interference control. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response conflict](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-conflict) | catalog |  |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | catalog |  |

### Participants and recording

**Participants:** n = 17. Twenty-three healthy adults recruited (eligible ages 18 to 89); 17 analysed after exclusions for technical errors and poor data quality: mean age 25.8 +/- 4.3 years, 8 female and 9 male, 14 right-handed, 2 left-handed, 1 not reported. Performance data were available for 16.

**Recorded:** fNIRS, sparse array over the prefrontal cortex (30 mm grid, 52 long and 8 short channels; NIRSport2, 24.4 Hz), fNIRS, high-density multidistance array over the prefrontal cortex (19 and 33 mm channels, 206 long and 8 short channels; NIRSport2, 17.5 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule rule_asks | `choose_matching_option` | Several items are shown together and the player picks the one that meets the rule (names a given color, matches a sample, differs from the others), answering with the key or touch for its position, so the answer is not tied to a fixed key per category. Here the participant picks which of two words is printed in its own color, or which of three option words names the print color of a fourth. Another task in the class: a respond-under-a-rule match-to-sample with choices, or an odd-one-out display. No candidate in data/vocabulary_candidates.json is the same idea; cand_solve_puzzle__answer_form__choose_option is the nearest, but for puzzles. | Methods, 2.3.2 Paradigm: "Press the Left Arrow, Up Arrow, or Right Arrow to indicate which word of the top row (left, middle, and right, respectively) describes the font color of the word below." |

### Game model limits

The participant does not name a print color or press a key tied to a color. From two or three words shown together, the participant picks the one that meets the rule and answers with the key for its position, which changes from trial to trial. The model gives the nearest answer, classify, and says nothing of choosing among displayed options (a proposed value of the rule question rule_asks, choose_matching_option). In congruent blocks the task is to find the word printed in its own color, which the model also does not say.

### Notes

Not stated in the paper: whether the words stay on the screen for the whole 3-s trial or go off at the key press, whether a response after 3 s counts, the set of colors and color words, whether one of the three option words in incongruent trials always names the lower word's meaning (the competing answer), any cue at block onset, the wording on speed or accuracy, and payment. The supplement was not read; the paper cites it only for results. The paper's ethnicity counts (10 White, 8 Asian, 1 not reported) add to 19, not 17. The Methods say the cap was chosen from the measurement made at the session; the Discussion says the cap was assembled beforehand from each participant's self-reported head size and kept even when the measurement differed by up to 2 cm, which is what participants.json says. Dataset files that differ from the paper: dataset_description.json line 5 (both datasets) cites the paper as under review at Neurophotonics, with a preprint DOI, and leaves Rahimi and Farzam out of the author list, while the published paper has ten authors; participants.json line 29 (both datasets) describes NasiontoInion as a measurement from nasion to nasion, while the paper measures from inion to nasion. participants.tsv agrees with the paper on the 17 participants' sex, handedness and mean age (25.8 years) and gives 9 who wore the sparse array first and 8 who wore the high-density array first, which fits the paper's roughly half. The citation given with the brief named Kura as first author; the paper's first author is Jessica E. Anderson, and the citation here follows the paper. Timing: onset to onset 3 s, trial to trial; between stimuli 10-15 s, jittered of rest between blocks.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Word-color Stroop (WCS) task: answer 1: options is empty; the form 'categories' has a number of them
- Word-color Stroop (WCS) task: 2 answers are still `assumed`
- Word-color Stroop (WCS) task: 1 answers use the nearest value
- Word-color Stroop (WCS) task: 2 differences from the base form of hedtsk_stroop
- Word-color Stroop (WCS) task:   facet task_io_device: ['computer_screen', 'keys_or_buttons'], catalog ['computer_screen', 'microphone']
- Word-color Stroop (WCS) task:   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Word-color Stroop (WCS) task: relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
