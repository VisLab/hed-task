# Pavlov et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Pavlov, Y. G., Kasanov, D., Kosachenko, A. I., Kotyusov, A. I., &amp; Busch, N. A. (2022). Pupillometry and electroencephalography in the digit span task. Scientific Data, 9, 325.

**Paper:** DOI [10.1038/s41597-022-01414-2](https://doi.org/10.1038/s41597-022-01414-2); [full text read](https://doi.org/10.1038/s41597-022-01414-2)

**Datasets:** NEMAR [on003838](https://nemar.org/dataexplorer/detail?dataset_id=on003838); OpenNeuro [ds003838](https://openneuro.org/datasets/ds003838)

**Model file:** `data/paper_models/pavlov_2022_pupillometry_electroencephalography_digit.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published data descriptor; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on003838 (OpenNeuro ds003838): the task in one paragraph and the participants missing each kind of data.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of dataset on003838: age, sex, handedness, dominant eye, NASA-TLX scores and which data are missing, for 86 participants.
- **dataset description** (dataset file; full text, 2026-12-09): dataset_description.json of dataset on003838: name, authors and references.

**Tasks modeled:** Digit span task, memory condition, Digit span task, control condition (passive listening), Resting state, eyes closed

## Session structure

**Single session.** 4 minutes of eyes-closed rest, instructions, 6 practice trials, then 9 blocks of 18 trials (3 control, 12 memory, 3 control) with a self-paced break after each block and a longer break with the NASA-TLX after every third block.

**Order of the parts:** fixed. Methods, Task and procedure: "Before the WM task, we recorded 4 minutes of resting state EEG." Methods, Task and procedure: "After the resting state recording, the participants were given instructions and proceeded with the WM task (see Fig. 1)." Methods, Task and procedure: "Before the main WM task, each participant completed 6 practice trials (3 passive listening and 3 memory trials)." Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials." Methods, Task and procedure: "After each block, the participant had a self-paced break." Methods, Task and procedure: "After every 3 blocks, the participants took a longer break when they could take a snack and filled out a NASA-TLX questionnaire to self-assess the level of mental, physical, and temporal demand they experienced" The order of the parts and of the runs within each block is fixed; only the order of the loads within the memory run is random.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Rest, eyes closed | modeled below: **Resting state, eyes closed** | 4 minutes, first. |
| 2 | Instructions and practice: 3 passive-listening and 3 memory trials | not modeled here | Before the main task. |
| 3 | Control trials | modeled below: **Digit span task, control condition (passive listening)** | Runs of 3 at the start and end of each of the 9 blocks; 54 in all. |
| 4 | Memory trials | modeled below: **Digit span task, memory condition** | A run of 12 in the middle of each of the 9 blocks; 108 in all. |
| 5 | NASA-TLX questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | During a longer break after blocks 3, 6 and 9, rating the preceding three blocks; self-paced breaks after every block. |

## Digit span task, memory condition

After an exclamation mark with the spoken word 'begin' and the instruction to memorize, the participant hears 5, 9 or 13 spoken digits, one every 2 s, while looking at a fixation cross. After a 3-s pause the participant says the digits aloud in the order heard, within 7, 11 or 15 s.

**In the study:** The working memory task of the single session, after the rest recording: in each of 9 blocks, 12 memory trials come between two runs of 3 passive-listening control trials.

**In the dataset:** [on003838](https://nemar.org/dataexplorer/detail?dataset_id=on003838) `memory`

### Relation to the catalog

**New variant of [Memory Span Task](../tasks/hedtsk_memory_span.md).** The relation is new_variant since 2026-12-22 (provisional; base_form before): a questionnaire on how demanding the work was (NASA-TLX) follows every three blocks, an extra answer that the base form does not ask. Spoken digits recalled aloud in order, as in the forward Digit Span; but the list lengths are fixed at 5, 9 and 13 and mixed at random rather than increased until recall fails, most lists are longer than span, the trial is run by a computer with a fixed recall window, and the memory trials are paired with passive-listening trials of the same digits.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>Methods, Task and procedure: "the first one (i.e., serial recall)."<br>A sequence of digits is taken in, held over a 3-s retention interval, and then recalled aloud in order and scored, which is Study, then be tested. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | assumed | Methods, Task and procedure: "Each of the digits from 0 to 9 was used, and the mean duration of each digit was 664 ms (min: 462 ms, max: 813 ms)."<br>Each trial presents a sequence that is recalled once. The paper does not say how the sequences were drawn or whether any sequence was repeated; a new sequence on each trial is assumed. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | nothing | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>Methods, Task and procedure: "During the baseline, encoding, and retention intervals, participants were fixating a cross (1.2 cm in diameter) on the screen."<br>The 3-s retention interval holds only the fixation cross. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>Recall starts after the whole sequence and the retention interval. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | seconds | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>The retention interval is 3 s. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-sequence-order">sequence order</a> | sequence order | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>The participant is told to memorize the digits in the correct order. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1 caption: "The participants were instructed to either memorize or just listen to sequences of 5, 9, or 13 digits, and then in the memory condition, they recalled the whole sequence in the serial order."<br>The whole sequence is to be memorized and recalled. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Methods, Task and procedure: "During the baseline, encoding, and retention intervals, participants were fixating a cross (1.2 cm in diameter) on the screen."<br>The participant listens to the digits while fixating a cross; no other job is given during study. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-serial-recall">serial recall</a> | serial recall | stated | Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>Methods, Task and procedure: "the first one (i.e., serial recall)."<br>The digits are recalled aloud in the order of presentation. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Task and procedure: "Each trial began with an exclamation mark for 0.5 s along with a recorded voice command"<br>Methods, Task and procedure: "The retrieval was followed by an inter-trial interval (ITI) of 5 s."<br>Each run of digits with its recall is one trial, and an interval of 5 s separates it from the next. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>Methods, Task and procedure: "The retrieval was recorded by a computer microphone controlled by PsychoPy"<br>The digits are said aloud as a series; no set of answers is shown to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>The recall follows the retention interval. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1 caption: "The participants were instructed to either memorize or just listen to sequences of 5, 9, or 13 digits, and then in the memory condition, they recalled the whole sequence in the serial order."<br>The instruction before each list says to memorize the digits. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a>** | not asked (differs) | assumed | Methods, Task and procedure: "After every 3 blocks, the participants took a longer break when they could take a snack and filled out a NASA-TLX questionnaire to self-assess the level of mental, physical, and temporal demand they experienced"<br>How demanding the last blocks were is how the participant felt about the work, not an answer about the digits. The paper does not describe the scale. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | not compared | stated | Methods, Task and procedure: "After every 3 blocks, the participants took a longer break when they could take a snack and filled out a NASA-TLX questionnaire to self-assess the level of mental, physical, and temporal demand they experienced"<br>The questionnaire comes after every three blocks and is about those blocks. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a> | not compared | inferred | Methods, Task and procedure: "After every 3 blocks, the participants took a longer break when they could take a snack and filled out a NASA-TLX questionnaire to self-assess the level of mental, physical, and temporal demand they experienced"<br>The paper does not say whether the participants knew of the questionnaire. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: note | Six ratings (NASA-TLX) after every three blocks: mental, physical and temporal demand, performance, effort and frustration. The blocks also hold the passive-listening trials. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions no payment, reward, or emphasis on speed or accuracy. |
| Phases | none | none | inferred | Every trial has the same parts; the practice trials before the main task are not a phase of the game. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | inferred | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1: "Just listen Memorize"<br>The digits are spoken. The instruction that says whether to memorize or just listen is shown on the screen, as Fig. 1 shows the words; the text does not say in which sense the instruction was given. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | numbers (differs) | inferred | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Methods, Task and procedure: "The digits were presented with a female voice in Russian."<br>Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1: "Just listen Memorize"<br>The material is spoken digits. The cue that says what to do on the trial is a word or phrase (Memorize, Just listen), shown on the screen according to Fig. 1. The exclamation mark and spoken word 'begin' that open the trial only announce its start and are left out, as is the fixation cross. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | examiner (differs) | stated | Methods, Recording setup: "Two loudspeakers were placed on the sides of the monitor with 84 cm between them"<br>Methods, Recording setup: "The distance to the monitor was 80 cm."<br>Methods, Task and procedure: "The retrieval was recorded by a computer microphone controlled by PsychoPy"<br>The digits come from two loudspeakers beside the monitor, the instruction and fixation cross are on the monitor, and the spoken recall is recorded by a computer microphone. The wearable eye tracker only records pupil size and gaze and takes no part in the task, so it is listed under recording, not here. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | self paced trials (differs) | inferred | Methods, Task and procedure: "The participants had 7, 11, and 15 seconds for 5, 9, and 13 digit sequences, respectively, to recall the digits."<br>Methods, Task and procedure: "The retrieval was followed by an inter-trial interval (ITI) of 5 s."<br>Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials."<br>Fig. 1<br>The recall window has a fixed length for each load and is followed by a 5-s intertrial interval, so the program sets the pace. Memory and control trials are kept apart in runs within each block (3 control, 12 memory, 3 control), and the three loads are mixed in random order within the run of memory trials. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | inferred | Table 1: "3 ambidextrous, 6 left-, 77 right-handed 25 left, 61 right 74 females, 12 males"<br>participants.tsv, age column (rows sub-017, sub-021, sub-061) (source: dataset participants)<br>The paper gives a mean age of 20.5 years with a standard deviation of 3.9 and no range, so most participants are young adults. The age column of participants.tsv runs from 18 to 44, and three participants are older than 30 (44, 36 and 37), so adults are listed as well. No group is defined by a diagnosis: neurological, psychiatric and hearing disorders were excluded. |

### Settings and material

**Material:** Digits 0 to 9 spoken in Russian by a recorded female voice from two loudspeakers beside the monitor; the instruction 'Memorize' on the screen; a fixation cross.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 5, 9 or 13 | digits | stated | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 108 (12 per block, 36 per load); 3 practice trials | trials | stated | Methods, Task and procedure: "There were 9 blocks in total with 54 passive listening and 108 memory trials overall."<br>Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials."<br>Methods, Task and procedure: "Before the main WM task, each participant completed 6 practice trials (3 passive listening and 3 memory trials)." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 10 | digits (0 to 9) | stated | Methods, Task and procedure: "Each of the digits from 0 to 9 was used, and the mean duration of each digit was 664 ms (min: 462 ms, max: 813 ms)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 70 | dB SPL | stated | Methods, Recording setup: "The measured loudness of the digit sounds was 70 dB SPL." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An exclamation mark appears for 0.5 s while a recorded voice says 'begin'. | stated | Methods, Task and procedure: "Each trial began with an exclamation mark for 0.5 s along with a recorded voice command"<br>Methods, Task and procedure: "indicating the start of the trial." |
| 2 | The instruction to memorize the digits in the correct order appears (1 s in Fig. 1). | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1: "Just listen Memorize"<br>The duration and the on-screen form come from Fig. 1. |
| 3 | A 3-s baseline follows, with a fixation cross on the screen that the participant looks at until recall. | stated | Methods, Task and procedure: "The instruction was followed by a three-second baseline period."<br>Methods, Task and procedure: "During the baseline, encoding, and retention intervals, participants were fixating a cross (1.2 cm in diameter) on the screen." |
| 4 | 5, 9 or 13 digits are spoken, one every 2 s. | stated | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Methods, Task and procedure: "The digits were presented with a female voice in Russian." |
| 5 | A 3-s retention interval follows the last digit. | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval." |
| 6 | The participant says the digits aloud in the order heard, starting from the first, within 7, 11 or 15 s for 5, 9 or 13 digits; a microphone records the answer. | stated | Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>Methods, Task and procedure: "the first one (i.e., serial recall)."<br>Methods, Task and procedure: "The retrieval was recorded by a computer microphone controlled by PsychoPy"<br>Methods, Task and procedure: "The participants had 7, 11, and 15 seconds for 5, 9, and 13 digit sequences, respectively, to recall the digits." |
| 7 | A 5-s intertrial interval follows. | stated | Methods, Task and procedure: "The retrieval was followed by an inter-trial interval (ITI) of 5 s." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Load: 5, 9 or 13 digits (4 trials of each in random order in every block) | stated | Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials." |
| Condition: memorize or just listen; this entry is the memory level (runs of 12 memory trials between runs of 3 control trials in each block) | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of digits recalled in the correct order for each list length, transcribed from the recorded speech | stated | Technical Validation, Behavior: "The average number of recalled digits in the correct order was"<br>Data Records: "The behavioral responses were manually transcribed from the recorded speech by at least two scorers and the mismatching trials were then checked by one of the coauthors." |
| Correctness of each digit's recall, coded in the event codes of the physiological recordings | stated | Fig. 1 caption: "the digit is the second in a sequence of nine digits, and the digit was correctly recalled" |
| Pupil size over the trial, baseline-corrected, against the control condition | stated | Technical Validation, Pupillometry: "we observed an increase in pupil size in the active memory condition, and a sustained downward trend during passive listening" |
| EEG: frontal midline theta and posterior alpha power, and N1-P2 event-related potentials to the digits, against the control condition | stated | Technical Validation, EEG: "we observed an increase in frontal midline theta activity at around 6 Hz in the memory condition compared to the control condition"<br>Technical Validation, EEG: "Event-related potentials in response to the verbal material demonstrated clearly visible early N1-P2 components with near zero baseline amplitude" |
| Heart rate from ECG and PPG during the task, against rest | stated | Technical Validation, ECG and PPG: "fell within the normal range in the resting state" |
| NASA-TLX ratings after every three blocks | stated | Methods, Task and procedure: "After every 3 blocks, the participants took a longer break when they could take a snack and filled out a NASA-TLX questionnaire to self-assess the level of mental, physical, and temporal demand they experienced"<br>The questionnaire covers the preceding three blocks, memory and control trials together. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Verbal working memory](../processes/short_term_and_working_memory.md#hed-verbal-working-memory) | authors | Abstract: "verbal working memory in simple span paradigms" |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | authors | Abstract: "during performance of a classic working memory task" |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | authors | Abstract: "studying neural (event-related potentials and brain oscillations) and peripheral (electrocardiography, photoplethysmography, and pupillometry) physiological signals during encoding and maintenance of each sequentially presented memory item"<br>The authors name encoding and maintenance of each item as what the data are for. |
| [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal) | catalog |  |
| [Chunking](../processes/short_term_and_working_memory.md#hed-chunking) | catalog |  |
| [Speech production](../processes/language_comprehension_and_production.md#hed-speech-production) | coder | Methods, Task and procedure: "In the memory condition, the participants were asked to recall each digit out loud in the correct order starting from"<br>The digits are recalled out loud; the process id is the coder's choice. |

### Participants and recording

**Participants:** n = 86. 86 healthy Russian native speakers (74 female, 12 male; mean age 20.5, SD 3.9; 77 right-handed) with no neurological, psychiatric or hearing disorder and no medication. Behavioral data exist for all 86; EEG for 65, ECG and PPG for 83, pupillometry for 84.

**Recorded:** EEG (64 channels, active electrodes, actiCHamp, 1000 Hz, FCz reference), ECG (one channel, wrist electrodes) and finger PPG through the auxiliary inputs, Pupillometry and gaze (Pupil Labs wearable eye tracker, 120 Hz), Spoken recall (computer microphone)

### Game model limits

The game model does not say that the list lengths are fixed at 5, 9 and 13 and mixed at random, most of them beyond span, rather than increased until recall fails; that is in the settings and manipulations. Nor does it say that the memory trials share their blocks with passive-listening trials of the same digits, which are modeled as a separate entry.

### Notes

Not stated in the paper: how the digit sequences were drawn and whether digits could repeat within a sequence, whether any sequence was used twice, the wording and sense of the instruction (Fig. 1 shows it as words on the screen), any emphasis on speed or accuracy, payment, feedback, and what happened when recall ended before the window closed. The instruction duration (1 s) is read from Fig. 1. Dataset files against the paper: the paper (Data Records) says three EEG recordings were lost to technical failure and 19 to a misplaced cap, which makes 22 and would leave 64, yet it gives 65 EEG recordings; README.md line 14 and the EEG_excluded column of participants.tsv list 21 participants without EEG, which agrees with 65. dataset_description.json lines 8-13 list four authors, without Niko A. Busch, who is the fifth author of the paper. participants.tsv ages run from 18 to 44 (mean 20.53, SD 3.90), which agrees with the paper's 20.5 and 3.9; the paper gives no range. Sex, handedness and dominant eye counts in participants.tsv match Table 1. The paper cites OpenNeuro version 1.0.2; the mirror holds 1.0.6, whose CHANGES add references and the behavioral file of sub-094. Timing: onset to onset 2 s (digit to digit); stimulus duration 664 ms mean (462-813) (spoken digit); stimulus duration 500 ms (exclamation mark with the spoken word 'begin'); stimulus duration 1 s (instruction); between stimuli 3 s (instruction to first digit: the baseline with the fixation cross); response deadline 7, 11 or 15 s (for 5, 9 or 13 digits); between trials 5.5 s (the 5 s interval after retrieval, then a 0.5 s exclamation mark with the spoken word 'begin'); study to test 3 s.

## Digit span task, control condition (passive listening)

After an exclamation mark with the spoken word 'begin' and the instruction to just listen, the participant hears 5, 9 or 13 spoken digits, one every 2 s, while looking at a fixation cross, without trying to remember them. Nothing is asked afterwards; a 3-s delay and a 5-s intertrial interval follow before the next trial.

**In the study:** The control condition of the working memory task: in each of 9 blocks, a run of 3 control trials (one per load) comes before and after the 12 memory trials.

**In the dataset:** [on003838](https://nemar.org/dataexplorer/detail?dataset_id=on003838) `memory`

### Relation to the catalog

**New task.** No catalog task is listening to digit lists without a test. It is the control condition of the Digit Span task (hedtsk_memory_span) here, with the same material and timing, but with no study instruction and no recall it is a different game.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Methods, Task and procedure: "In the control condition (passive listening), presentation of the digits and the delay period was followed immediately by an ITI of the same duration."<br>Background &amp; Summary: "Moreover, we introduced a control condition with passive listening to differentiate pure WM processes from auditory perceptual processes."<br>The participant only listens to the digits, is told not to memorize them, and gives no response or report; the measures are the physiological reactions. That is Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>The participant is told to just listen to the digits; listening is covered by attend. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Task and procedure: "Each trial began with an exclamation mark for 0.5 s along with a recorded voice command"<br>Methods, Task and procedure: "In the control condition (passive listening), presentation of the digits and the delay period was followed immediately by an ITI of the same duration."<br>Each run of digits is one trial, and an interval separates it from the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper mentions no payment or reward, and nothing is asked of the participant to be scored. |
| Phases | none | inferred | Every control trial has the same parts. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Fig. 1: "Just listen Memorize"<br>The digits are spoken; the instruction to just listen is shown on the screen according to Fig. 1. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-numbers">numbers</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | inferred | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds."<br>Methods, Task and procedure: "The digits were presented with a female voice in Russian."<br>Fig. 1: "Just listen Memorize"<br>The material is spoken digits (numbers); the cue that says what to do on the trial is the two-word phrase Just listen, which is text rather than a single word. The wording is read from the English figure; the paper does not give the Russian screen text. The start signal and the fixation cross are left out. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Recording setup: "Two loudspeakers were placed on the sides of the monitor with 84 cm between them"<br>Methods, Recording setup: "The distance to the monitor was 80 cm."<br>The digits come from two loudspeakers beside the monitor; the instruction and fixation cross are on the monitor. No response is collected. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Task and procedure: "In the control condition (passive listening), presentation of the digits and the delay period was followed immediately by an ITI of the same duration."<br>Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials."<br>Each trial runs for a set time and the next follows after the intertrial interval. Control trials come in runs of three, one per load, apart from the memory trials; the paper does not say in what order the loads came within a run. Because each run holds one trial of each load, the load changes from trial to trial within the run, so the loads are interleaved. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | inferred | Table 1: "3 ambidextrous, 6 left-, 77 right-handed 25 left, 61 right 74 females, 12 males"<br>participants.tsv, age column (rows sub-017, sub-021, sub-061) (source: dataset participants)<br>The paper gives a mean age of 20.5 years with a standard deviation of 3.9 and no range, so most participants are young adults. The age column of participants.tsv runs from 18 to 44, and three participants are older than 30 (44, 36 and 37), so adults are listed as well. No group is defined by a diagnosis: neurological, psychiatric and hearing disorders were excluded. |

### Settings and material

**Material:** Digits 0 to 9 spoken in Russian by a recorded female voice from two loudspeakers beside the monitor; the instruction 'Just listen' on the screen; a fixation cross.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 5, 9 or 13 | digits | stated | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 54 (6 per block, 18 per load); 3 practice trials | trials | stated | Methods, Task and procedure: "There were 9 blocks in total with 54 passive listening and 108 memory trials overall."<br>Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials."<br>Methods, Task and procedure: "Before the main WM task, each participant completed 6 practice trials (3 passive listening and 3 memory trials)." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 10 | digits (0 to 9) | stated | Methods, Task and procedure: "Each of the digits from 0 to 9 was used, and the mean duration of each digit was 664 ms (min: 462 ms, max: 813 ms)." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 70 | dB SPL | stated | Methods, Recording setup: "The measured loudness of the digit sounds was 70 dB SPL." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An exclamation mark appears for 0.5 s while a recorded voice says 'begin'. | stated | Methods, Task and procedure: "Each trial began with an exclamation mark for 0.5 s along with a recorded voice command"<br>Methods, Task and procedure: "indicating the start of the trial." |
| 2 | The instruction to just listen, without trying to memorize, appears (1 s in Fig. 1). | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Fig. 1: "Just listen Memorize"<br>The duration and the on-screen form come from Fig. 1. |
| 3 | A 3-s baseline follows, with a fixation cross on the screen that the participant looks at. | stated | Methods, Task and procedure: "The instruction was followed by a three-second baseline period."<br>Methods, Task and procedure: "During the baseline, encoding, and retention intervals, participants were fixating a cross (1.2 cm in diameter) on the screen." |
| 4 | 5, 9 or 13 digits are spoken, one every 2 s. | stated | Methods, Task and procedure: "Then either 5, 9, or 13 digits were presented auditorily with an SOA of 2 seconds." |
| 5 | A 3-s delay follows the last digit, then at once a 5-s intertrial interval; nothing is recalled. | stated | Methods, Task and procedure: "The last digit in the sequence was followed by a 3-sec retention interval."<br>Methods, Task and procedure: "In the control condition (passive listening), presentation of the digits and the delay period was followed immediately by an ITI of the same duration." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Load: 5, 9 or 13 digits (one of each in every run of 3 control trials) | stated | Methods, Task and procedure: "Each block consisted of 3 control (one of each load) followed by 12 memory (4 trials on each level of load, in random order) followed again by 3 control trials." |
| Condition: memorize or just listen; this entry is the control level | stated | Methods, Task and procedure: "The exclamation mark was followed by an instruction to either memorize the subsequent digits in the correct order (memory condition) or to just listen to the digits without attempting to memorize them (control condition)."<br>Background &amp; Summary: "Moreover, we introduced a control condition with passive listening to differentiate pure WM processes from auditory perceptual processes." |

| Measurement | Basis | Evidence |
|---|---|---|
| Pupil size over the trial, against the memory condition (a sustained downward trend in passive listening) | stated | Technical Validation, Pupillometry: "we observed an increase in pupil size in the active memory condition, and a sustained downward trend during passive listening" |
| EEG: frontal midline theta and N1-P2 event-related potentials to the digits, against the memory condition | stated | Technical Validation, EEG: "we observed an increase in frontal midline theta activity at around 6 Hz in the memory condition compared to the control condition"<br>Technical Validation, EEG: "Event-related potentials in response to the verbal material demonstrated clearly visible early N1-P2 components with near zero baseline amplitude" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | authors | Background &amp; Summary: "Moreover, we introduced a control condition with passive listening to differentiate pure WM processes from auditory perceptual processes."<br>The authors introduced the condition to capture auditory perceptual processes. |
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | coder | Methods, Task and procedure: "The digits were presented with a female voice in Russian."<br>The digits are spoken words; the process id is the coder's choice. |

### Participants and recording

**Participants:** n = 86. 86 healthy Russian native speakers (74 female, 12 male; mean age 20.5, SD 3.9; 77 right-handed) with no neurological, psychiatric or hearing disorder and no medication. Behavioral data exist for all 86; EEG for 65, ECG and PPG for 83, pupillometry for 84.

**Recorded:** EEG (64 channels, active electrodes, actiCHamp, 1000 Hz, FCz reference), ECG (one channel, wrist electrodes) and finger PPG through the auxiliary inputs, Pupillometry and gaze (Pupil Labs wearable eye tracker, 120 Hz)

### Game model limits

This control condition is modeled as its own game, Experience passively, with no catalog task; the model does not tie it to the memory trials it controls for beyond the shared dataset label and session.

### Notes

Not stated in the paper: in what order the three loads came within a run of control trials, whether the participants were checked for not memorizing, and the wording and sense of the instruction (Fig. 1 shows it as words on the screen). The behavioral files hold only memory trials (Data Records; README.md line 6). Dataset files against the paper: see the notes of the memory condition (EEG count; author list); nothing differs for the control trials themselves. Timing: onset to onset 2 s (digit to digit); stimulus duration 664 ms mean (462-813) (spoken digit); stimulus duration 500 ms (exclamation mark with the spoken word 'begin'); between stimuli 3 s (instruction to first digit: the baseline with the fixation cross); between trials 5.5 s (the 5 s interval after the delay, then a 0.5 s exclamation mark with the spoken word 'begin').

## Resting state, eyes closed

The participant sits in a comfortable chair with the eyes closed and sits still for 4 minutes while EEG, ECG and PPG are recorded.

**In the study:** The first part of the single session, before the instructions for the working memory task.

**In the dataset:** [on003838](https://nemar.org/dataexplorer/detail?dataset_id=on003838) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Eyes-closed rest for 4 minutes before the task, as a baseline; eye state is a manipulation of the base form.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | stated | Methods, Task and procedure: "Before the WM task, we recorded 4 minutes of resting state EEG."<br>Methods, Task and procedure: "The participants were seated in a comfortable chair and asked to close their eyes and to sit still."<br>The participant is told to close the eyes and sit still; nothing is presented and nothing is answered. Keeping that instructed state is the whole job, which is Hold state. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Task and procedure: "Before the WM task, we recorded 4 minutes of resting state EEG."<br>The rest runs without a break, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; the participant rests because asked to. |
| Phases | none | none | inferred | One unbroken recording. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | inferred | Table 1: "3 ambidextrous, 6 left-, 77 right-handed 25 left, 61 right 74 females, 12 males"<br>participants.tsv, age column (rows sub-017, sub-021, sub-061) (source: dataset participants)<br>The paper gives a mean age of 20.5 years with a standard deviation of 3.9 and no range, so most participants are young adults. The age column of participants.tsv runs from 18 to 44, and three participants are older than 30 (44, 36 and 37), so adults are listed as well. No group is defined by a diagnosis: neurological, psychiatric and hearing disorders were excluded. |

### Settings and material

**Material:** None: the eyes are closed and nothing is presented.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 | min | stated | Methods, Task and procedure: "Before the WM task, we recorded 4 minutes of resting state EEG."<br>Abstract: "recorded during 4 minutes of eyes-closed resting" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a comfortable chair, closes the eyes and sits still for 4 minutes. | stated | Methods, Task and procedure: "Before the WM task, we recorded 4 minutes of resting state EEG."<br>Methods, Task and procedure: "The participants were seated in a comfortable chair and asked to close their eyes and to sit still." |

| Measurement | Basis | Evidence |
|---|---|---|
| Heart rate from ECG and PPG at rest, against the task | stated | Technical Validation, ECG and PPG: "fell within the normal range in the resting state" |
| Resting EEG, ECG and PPG are shared; there is no resting pupillometry | stated | Data Records: "data are available during resting state with eyes closed (“rest” task) and during the working memory task (“memory” task)."<br>Data Records: "There is no resting state data for pupillometry." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 86. 86 healthy Russian native speakers (74 female, 12 male; mean age 20.5, SD 3.9; 77 right-handed) with no neurological, psychiatric or hearing disorder and no medication. Behavioral data exist for all 86; EEG for 65, ECG and PPG for 83, pupillometry for 84.

**Recorded:** EEG (64 channels, active electrodes, actiCHamp, 1000 Hz, FCz reference), ECG (one channel, wrist electrodes) and finger PPG through the auxiliary inputs

### Notes

Not stated in the paper: whether anything was on the screen during the rest, whether the participants were told to stay awake or what to think about, and whether drowsiness was checked. Dataset files against the paper: README.md line 3 and the paper agree on 4 minutes of eyes-closed rest; no contradiction found.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Digit span task, memory condition: answer 2: options is empty; the form 'ordered_scale' has a number of them
- Digit span task, memory condition: 4 answers are still `assumed`
- Digit span task, memory condition: 5 differences from the base form of hedtsk_memory_span
- Digit span task, memory condition:   extra_answer own_state(answer_later): asked, catalog 'not asked'
- Digit span task, memory condition:   facet stimulus_modality: ['auditory', 'visual'], catalog ['auditory']
- Digit span task, memory condition:   facet stimulus_type: ['numbers', 'words'], catalog ['numbers']
- Digit span task, memory condition:   facet task_io_device: ['computer_screen', 'loudspeaker', 'microphone'], catalog ['examiner']
- Digit span task, memory condition:   facet trial_structure: ['blocked_trials', 'deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['self_paced_trials']
- Digit span task, control condition (passive listening): 1 answers are still `assumed`
- Resting state, eyes closed: 1 answers are still `assumed`
- Resting state, eyes closed: 0 differences from the base form of hedtsk_rest
