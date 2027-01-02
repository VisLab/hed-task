# Reinke et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Reinke, P., Deneke, L., &amp; Ocklenburg, S. (2026). Hemispheric asymmetries in the EEG: Is there an association between N1 lateralization and alpha asymmetry? Laterality: Asymmetries of Brain, Behaviour, and Cognition, 31(1), 40-89. Published online 27 November 2025.

**Paper:** DOI [10.1080/1357650X.2025.2591660](https://doi.org/10.1080/1357650X.2025.2591660); [full text read](https://doi.org/10.1080/1357650X.2025.2591660)

**Datasets:** NEMAR [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172); OpenNeuro [ds007172](https://openneuro.org/datasets/ds007172)

**Model file:** `data/paper_models/reinke_2025_hemispheric_asymmetries_eeg.json` (template version 0.10)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Online supplements A-D (topographies, ERP figures, ANOVA and model tables, mean-amplitude analyses, correlations). The paper cites them for results only; the methods are in the paper.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on007172 (OpenNeuro ds007172): dataset description and trigger codes of each task.
- **dataset listing** (dataset file; fragments, 2026-12-09): The list of event files of dataset on007172 in the NEMAR repository (path, size and git hash of each file), used to check the label emotios.

**Tasks modeled:** Resting state (dataset label rest), Words task (dataset label words), Faces task (dataset label faces), Emotions task (dataset labels emotions and emotios), Houses task (dataset label houses)

## Session structure

**testing session.** One visit: hand-performance tests and questionnaires while the EEG cap is prepared, then in the EEG cabin the resting-state recording, then the four target-detection tasks in random order. A line bisection task is also part of the study, at a place the paper does not give.

**Order of the parts:** mixed. Methods, Procedure, Behavioural tasks: "After giving written consent, the participants started with the behavioural tasks to assess hand performance (Pegboard and Alphabet test), which were followed by digital questionnaires" Methods, Procedure, Behavioural tasks: "During this time, the EEG cap was prepared." Methods, Stimuli and materials: "The study consisted of three behavioural (Pegboard task, alphabet task, and line bisection task) and five EEG tasks (RS, words task, faces task, emotions task, and houses task)." Methods, Procedure, EEG tasks: "All participants started with the RS measurement." Methods, Procedure, EEG tasks: "The order of the other four EEG tasks was randomized." Methods, Procedure, EEG tasks: "Between different tasks, they were allowed to move their heads freely and relax to minimize tiredness and neck strains." The behavioural tests come first and the resting state always opens the EEG part; the four tasks after it are in random order, so the order is mixed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Pegboard and Alphabet tests of hand performance | not modeled here | Not modeled; not analysed in this paper. |
| 2 | Questionnaires: demographics, PANAS, Edinburgh Handedness Inventory, Waterloo Footedness Questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | While the EEG cap is prepared; only the handedness inventory is used in this paper. |
| 3 | Line bisection task | not modeled here | Named as one of the behavioural tasks; where it falls in the session is not stated. |
| 4 | Resting-state EEG | modeled below: **Resting state (dataset label rest)** | Always first in the EEG cabin; about 8 minutes. |
| 5 | Words task | modeled below: **Words task (dataset label words)** | One of four tasks in random order; a rest of the head between tasks. |
| 6 | Faces task | modeled below: **Faces task (dataset label faces)** | One of four tasks in random order. |
| 7 | Emotions task | modeled below: **Emotions task (dataset labels emotions and emotios)** | One of four tasks in random order. |
| 8 | Houses task | modeled below: **Houses task (dataset label houses)** | One of four tasks in random order. |

## Resting state (dataset label rest)

In the darkened EEG cabin the participant relaxes and lets the thoughts wander for about 8 minutes. Every 63 s a voice over the speakers says to open or to close the eyes; with eyes open the participant looks at a grey screen with a white fixation cross.

**In the study:** The first EEG recording of the session, before the four target-detection tasks.

**In the dataset:** [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `rest`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Rest with the eye state alternated on a spoken instruction in 63-s periods (four open, four closed, about 8 minutes) instead of one block in one eye state, with a fixation cross on a screen when the eyes are open. The catalog has no variant for alternating short eye-state periods; babayan_2019_mind_brain_body and chenot_2024_investigating_relationship_resting model similar designs as new variants.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | inferred | Methods, Procedure, EEG tasks: "Participants were instructed not to think of anything specific, to let their thoughts wander and relax."<br>Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, Procedure, EEG tasks: "they were instructed to look directly at the screen (a grey screen with a white fixation cross in the middle)."<br>The participant is told to relax and let the thoughts wander, with the eyes open or closed as instructed; nothing calls for a response and nothing is reported, so keeping the instructed state is the whole job (Hold state). The fixation cross of the eyes-open periods is something to look at during rest, which makes this the Rest task, not Fixate. |
| Responses | no response is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Procedure, EEG tasks: "Participants were instructed not to think of anything specific, to let their thoughts wander and relax."<br>The participant rests because asked to; nothing is won or lost. |
| Phases | none | none | inferred | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>The eye-state periods alternate within one recording; none is a phase in the sense of the vocabulary. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>The only thing presented is the instruction over the speakers to open or close the eyes, which says what to do in the next period. The fixation cross on the screen is a fixation mark and is left out. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | open (not compared) | inferred | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>The participants were instructed via speakers to open or close their eyes, which reads as a spoken instruction; the paper does not give its wording or say that it was a voice. If it was a tone the value would be tones. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, Procedure, EEG tasks: "they were instructed to look directly at the screen (a grey screen with a white fixation cross in the middle)."<br>Speakers give the eye-state instructions and the monitor shows the grey screen with the cross. No response is collected; the EEG cap is the recording, not the task's equipment. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | open (not compared) | inferred | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, EEG processing: "RS data were segmented into eight segments of 63 s length, with half of the epochs reflecting the eyes-open condition (four epochs) and the other half the eyes-closed condition."<br>One continuous recording made of alternating 63-s periods of eyes open and eyes closed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The mean age within our sample was 25.62 years (18–39 years, SD = 4.91)."<br>Methods, Participants: "All participants reported normal or corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses or neurologic"<br>Healthy adults aged 18 to 39; no group is defined by a diagnosis. |

### Settings and material

**Material:** None to process: spoken instructions to open or close the eyes, and a grey screen with a white fixation cross in the eyes-open periods.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 63 per eye-state period | s | stated | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, EEG processing: "RS data were segmented into eight segments of 63 s length, with half of the epochs reflecting the eyes-open condition (four epochs) and the other half the eyes-closed condition." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 8 (8 periods of 63 s, 4.2 min with eyes open and 4.2 with eyes closed) | min | stated | Methods, EEG processing: "RS data were segmented into eight segments of 63 s length, with half of the epochs reflecting the eyes-open condition (four epochs) and the other half the eyes-closed condition."<br>README.md line 20, Dataset description: "All participants started with a resting state (RS) of approximately eight minutes, where periods of open and closed eyes were included (each period was 63seconds, leading to 4.2 minutes of open eyes and 4.2 minutes of closed eyes resting state)." (source: dataset readme)<br>The paper gives eight 63-s segments; the README gives the total of about eight minutes. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits with the head on a chin rest in front of the monitor; the light is turned off and the cabin door closed. | stated | Methods, Procedure, EEG tasks: "all participants were asked to rest their head on a chin rest during the whole EEG measurement, which was placed at 57 cm in front of the monitor."<br>Methods, Procedure, EEG tasks: "During the RS task, the light was turned off and the door of the EEG cabin was closed." |
| 2 | The participant is told not to think of anything in particular, to let the thoughts wander and to relax. | stated | Methods, Procedure, EEG tasks: "Participants were instructed not to think of anything specific, to let their thoughts wander and relax." |
| 3 | Every 63 s an instruction over the speakers says to open or to close the eyes; with eyes open the participant looks at the grey screen with a white cross in the middle. | stated | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, Procedure, EEG tasks: "they were instructed to look directly at the screen (a grey screen with a white fixation cross in the middle)." |
| 4 | After eight periods (four with eyes open, four with eyes closed; about 8 minutes) the recording ends and the target-detection tasks follow. | stated | Methods, EEG processing: "RS data were segmented into eight segments of 63 s length, with half of the epochs reflecting the eyes-open condition (four epochs) and the other half the eyes-closed condition."<br>README.md line 20, Dataset description: "All participants started with a resting state (RS) of approximately eight minutes, where periods of open and closed eyes were included (each period was 63seconds, leading to 4.2 minutes of open eyes and 4.2 minutes of closed eyes resting state)." (source: dataset readme)<br>Methods, Procedure, EEG tasks: "The order of the other four EEG tasks was randomized." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open (looking at a fixation cross), closed; alternating every 63 s | stated | Methods, Procedure, EEG tasks: "In regular intervals of 63 s, the participants were instructed via speakers to either open or close their eyes."<br>Methods, EEG processing: "RS data were segmented into eight segments of 63 s length, with half of the epochs reflecting the eyes-open condition (four epochs) and the other half the eyes-closed condition."<br>README.md lines 27-29, Trigger description: "Rest/Open: 1" (source: dataset readme)<br>README.md lines 27-29, Trigger description: "Rest/Closed: 2" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| Alpha power (8-13 Hz) at 13 electrode pairs in each eye state (Welch's method, 1-s Hamming window), log-transformed, compared between hemispheres | stated | Methods, EEG processing: "The PSD of the RS data was computed using Welch’s method (1s Hamming window)"<br>Methods, Statistical analysis: "To investigate whether there are significant alpha asymmetries during RS, a 2 Hemisphere (left, right) x 13 Location" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | authors | Methods, Procedure, EEG tasks: "Participants were instructed not to think of anything specific, to let their thoughts wander and relax."<br>The participants are told to let their thoughts wander. |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | catalog |  |

### Participants and recording

**Participants:** n = 98. The same 98 analysed participants as the tasks (100 recorded); healthy native German speakers aged 18-39.

**Recorded:** EEG (32 active electrodes, actiCHamp, 500 Hz)

### Game model limits

Hold state has no rule answers, so the model does not say that the eye state alternates every 63 s on a spoken instruction, four times each; that is only in the procedure, settings and manipulations.

### Notes

Neither the paper nor the README says whether the recording started with the eyes open or closed, or what the spoken instruction said. The paper describes the recording; the README agrees with it (63-s periods, about 8 minutes) and adds event codes 1 (open) and 2 (closed). Dataset files against the paper: no difference found.

## Words task (dataset label words)

Common German words of four or five letters appear one at a time in the centre of the screen. The participant presses the space bar only when the word is an animal name (one word in five) and does nothing for the other words; the hand used for the press changes after 80 words.

**In the study:** One of four target-detection tasks run in random order after the resting-state recording, in one EEG session.

**In the dataset:** [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `words`

### Relation to the catalog

**Base form of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual oddball with 20% targets and a press for targets only, as in the catalog, but the target is defined by meaning (animal names among other words), not by a physical feature, and the response hand changes between blocks. The Visual Oddball variant has shapes or letters; no variant has words or a semantic target category.

The model differs from the base form on 1 response; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is shown on its own and the participant applies the instructed rule to it: press the space bar if it is one of the animal names, do nothing otherwise. The answer depends only on the item in view and the rule, not on studied material, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Each item is shown alone and has no second feature that calls for another response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is followed by a fixation cross of 500-700 ms that is the same on every trial and says nothing about the next item; it is the time between trials, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Whether an item is one of the animal names is read off the item itself; nothing from earlier trials is held to compare with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The space bar is pressed for animal names only; the other words get no response. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The press says only that the item is a target (animal names); non-targets are not classified by a response, so the rule asks whether a target is there. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>What is a target stays the same throughout. Only the hand that presses changes after 80 stimuli; the response to each class (press or no press) is unchanged, so this is not a rule change and is recorded under manipulations. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, Stimuli and materials: "Target stimuli (animal names) had a frequency of 20%."<br>The animal names make up 20% of the items. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *In what form is the response given?* | <a href="../tasks/vocabulary.html#response-form-categories">categories</a> | categories | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>A press or no press. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *How many categories or scale steps is the response picked from?* | 2 | 2 | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *When is the response asked?* | <a href="../tasks/vocabulary.html#response-when-respond-each-item">respond each item</a> | respond each item | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>One answer is asked on every trial. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *Was the player told beforehand that the response would be asked?* | <a href="../tasks/vocabulary.html#response-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "received either two course credits or 24€ for participation"<br>Course credit or 24 euros was paid for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>A short practice block comes before the two test blocks; practice is not one of the phases of the vocabulary, and nothing is learned in one phase and tested in another. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | open (not compared) | stated | Methods, Stimuli and materials: "The stimuli for the words task were 160 common German words, consisting of four to five letters."<br>Single words. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>The space bar of a keyboard and a computer monitor. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Each item is shown for 1 s and followed by the fixation cross whether or not the participant presses, so the program sets the pace. The response hand is a condition run in its own block of 80 stimuli. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The mean age within our sample was 25.62 years (18–39 years, SD = 4.91)."<br>Methods, Participants: "All participants reported normal or corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses or neurologic"<br>Healthy adults aged 18 to 39 (mean 25.6), so mostly young adults with some in the adult range; no group is defined by a diagnosis. |

### Settings and material

**Material:** 160 common German words of four or five letters (one or two syllables), white on grey; animal names (20%) are the targets.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % | stated | Methods, Stimuli and materials: "Target stimuli (animal names) had a frequency of 20%." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 160 (80 per response hand), after a short practice block | trials | stated | Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 160 | items | stated | Methods, Stimuli and materials: "The stimuli for the words task were 160 common German words, consisting of four to five letters."<br>The set has 160 items and the task 160 presentations, which suggests each item is shown once; the paper does not say so. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark, electrically shielded room with the head on a chin rest 57 cm from the monitor. | stated | Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>Methods, Procedure, EEG tasks: "all participants were asked to rest their head on a chin rest during the whole EEG measurement, which was placed at 57 cm in front of the monitor." |
| 2 | Before the task the participant is told, aloud and in writing, to press the space bar only for animal names. | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 3 | A short practice block is run. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| 4 | Each item appears in the centre of the screen for 1 s and is followed by a fixation cross for 500-700 ms; the participant presses the space bar if it is a target and does nothing otherwise. | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 5 | After 80 items answered with one hand, the response hand changes for another 80; which hand starts is randomized across participants. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item class: target (animal names, 20%), non-target (other words, 80%) | stated | Methods, Stimuli and materials: "Target stimuli (animal names) had a frequency of 20%." |
| Response hand: right, left (in separate blocks of 80; starting hand randomized across participants) | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants."<br>README.md line 32, Trigger description: "Right Hand &amp; animal name: 13" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| N1 peak-to-peak amplitude (P1 to the negative peak at about 130-220 ms) over parieto-occipital electrodes, and its hemispheric asymmetry index; mean amplitude 130-220 ms as an exploratory measure | stated | Methods, EEG processing: "the N1/N170 was defined as the peak-to-peak amplitude (reflecting the difference between P1 and N1/N170) over parietooccipital electrodes (CP5/CP6, P3/P4, P7/8, TP9/TP10, and O1/O2)"<br>Methods, EEG processing: "Visual inspection of the ERP curves revealed a prominent negative peak over parieto-occipital regions (N1/N170) around 130–220 ms"<br>Results, Words task: "we exploratorily also investigated asymmetries using the mean amplitude between 130 and 220 ms" |
| VPP (vertex positive potential) peak-to-peak amplitude over frontocentral electrodes (130-250 ms), and its asymmetry index | stated | Methods, EEG processing: "while the VPP was defined as the peak-to-peak differences over frontocentral electrodes"<br>Methods, EEG processing: "Therefore, we opted to investigate the VPP between 130 and 250 ms." |
| Alpha power (8-13 Hz) from 0 to 250 ms after stimulus onset and its asymmetry index; beta power (13-30 Hz) added exploratorily | stated | Methods, EEG processing: "The power spectral density (PSD) was computed for the alpha (8–13 Hz) and beta (13–30 Hz) bands using custom Python scripts."<br>Methods, EEG processing: "PSD was computed as the absolute power between 0 and 250 ms after the stimulus for each frequency band"<br>Methods, Statistical analysis: "and oscillation asymmetries were calculated using the formula AIPower = ln (powerRight)"<br>Methods, Statistical analysis: "As beta-power is known to be related to cognitive processes, we exploratorily added beta-power-asymmetries to our model" |
| Errors (misses and false alarms), reported as the median count per task; not used to select trials | stated | Results, Event-related asymmetries: "Throughout the experiment, the median number of errors (misses and false alarms) was two in the words task, and one in the emotions and faces tasks. However, during the houses task, the median error was higher (median = 22), with most of these errors resulting from false alarms" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition) | authors | Introduction, hypotheses: "We expect to find an LH asymmetry during the words task"<br>Introduction, hypotheses: "We expect to find less pronounced leftward asymmetries for females during the language task."<br>The authors treat the words task as their language task and expect left-hemisphere dominance for visual word processing. |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | coder | Methods, Stimuli and materials: "Target stimuli (animal names) had a frequency of 20%."<br>Picking out animal names requires access to word meaning. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |

### Participants and recording

**Participants:** n = 98. 100 native German speakers recorded (53 female, 46 male, 1 diverse); 98 analysed after excluding one noisy recording and the one diverse participant. Mean age 25.6 (18-39); 40 right-, 31 mixed- and 27 left-handed by the Edinburgh inventory; healthy, normal or corrected vision. Fewer were kept in each ERP analysis after outlier removal.

**Recorded:** EEG (32 active electrodes, actiCHamp, 500 Hz)

### Game model limits

The four target-detection tasks of this paper get the same game answers; what makes an item a target (animal names) is said only in the summary, material and manipulations. The change of response hand between blocks is not a rule change in the vocabulary and appears only under manipulations.

### Notes

Not stated in the paper: whether a press ended the stimulus or the time allowed for it (the fixed 1 s plus 500-700 ms is taken as the trial length), how many items the practice block had and whether it gave feedback, whether any item was shown more than once (160 items and 160 presentations suggest each once), and the order of targets and non-targets. The paper says the answers were not collected within the EEG, yet it also says the error rate was very low; where the presses were recorded is not said, and the README's event codes hold no response code. The paper uses 'trial' for a whole task ('Each trial consisted of three blocks'). Participant sex and handedness group are between-participant factors of the analysis, not manipulations of the task. Dataset files against the paper: on007172 .nemar/metadata.json line 5 calls the four tasks 'lateralized visual tasks', while the paper shows every stimulus in the centre of the screen; the lateralization studied is of the EEG, not of the display. No other difference was found between the README, participants.tsv and the paper. Timing: stimulus duration 1 s; between trials 500-700 ms.

## Faces task (dataset label faces)

Grey-scale photographs of faces appear one at a time in the centre of the screen. The participant presses the space bar only when the face is a woman's (one face in five) and does nothing for men's faces; the hand used for the press changes after 80 faces.

**In the study:** One of four target-detection tasks run in random order after the resting-state recording, in one EEG session.

**In the dataset:** [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `faces`

### Relation to the catalog

**Base form of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual oddball with 20% targets and a press for targets only, but the stimuli are face photographs and the target is a category (female faces among male), with the response hand changed between blocks. The catalog's Face Processing task uses faces but is passive viewing; the job here is oddball detection, so the Oddball task is the match. No variant has faces with a category target. Run as in the catalog version "Visual Oddball" (hedvar_oddball__visual_oddball).

The model differs from the base form on 1 response; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is shown on its own and the participant applies the instructed rule to it: press the space bar if it is one of the female faces, do nothing otherwise. The answer depends only on the item in view and the rule, not on studied material, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Each item is shown alone and has no second feature that calls for another response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is followed by a fixation cross of 500-700 ms that is the same on every trial and says nothing about the next item; it is the time between trials, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Whether an item is one of the female faces is read off the item itself; nothing from earlier trials is held to compare with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The space bar is pressed for female faces only; the male faces get no response. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The press says only that the item is a target (female faces); non-targets are not classified by a response, so the rule asks whether a target is there. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>What is a target stays the same throughout. Only the hand that presses changes after 80 stimuli; the response to each class (press or no press) is unchanged, so this is not a rule change and is recorded under manipulations. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, Stimuli and materials: "The stimuli contained 128 male and 32 female faces (female faces served as target stimuli and had a frequency of 20%)."<br>The female faces make up 20% of the items. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *In what form is the response given?* | <a href="../tasks/vocabulary.html#response-form-categories">categories</a> | categories | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>A press or no press. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *How many categories or scale steps is the response picked from?* | 2 | 2 | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *When is the response asked?* | <a href="../tasks/vocabulary.html#response-when-respond-each-item">respond each item</a> | respond each item | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>One answer is asked on every trial. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *Was the player told beforehand that the response would be asked?* | <a href="../tasks/vocabulary.html#response-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "received either two course credits or 24€ for participation"<br>Course credit or 24 euros was paid for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>A short practice block comes before the two test blocks; practice is not one of the phases of the vocabulary, and nothing is learned in one phase and tested in another. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a> | open (not compared) | stated | Methods, Stimuli and materials: "The 160 facial stimuli for the faces task were taken from the Chicago Face Database (CFD; Ma et al., 2015), but transformed to grey scale."<br>Photographs of human faces. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | stated | Methods, Stimuli and materials: "The stimuli contained 128 male and 32 female faces (female faces served as target stimuli and had a frequency of 20%)."<br>The stimuli are faces of people. The judgment is of the sex of the face, which the facet definition names as the implicit form, so explicit_social_task is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>The space bar of a keyboard and a computer monitor. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Each item is shown for 1 s and followed by the fixation cross whether or not the participant presses, so the program sets the pace. The response hand is a condition run in its own block of 80 stimuli. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The mean age within our sample was 25.62 years (18–39 years, SD = 4.91)."<br>Methods, Participants: "All participants reported normal or corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses or neurologic"<br>Healthy adults aged 18 to 39 (mean 25.6), so mostly young adults with some in the adult range; no group is defined by a diagnosis. |

### Settings and material

**Material:** 160 grey-scale face photographs from the Chicago Face Database, 128 male and 32 female (the targets), half of persons of black and half of white heritage.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % | stated | Methods, Stimuli and materials: "The stimuli contained 128 male and 32 female faces (female faces served as target stimuli and had a frequency of 20%)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 160 (80 per response hand), after a short practice block | trials | stated | Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 160 | items | stated | Methods, Stimuli and materials: "The 160 facial stimuli for the faces task were taken from the Chicago Face Database (CFD; Ma et al., 2015), but transformed to grey scale."<br>The set has 160 items and the task 160 presentations, which suggests each item is shown once; the paper does not say so. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark, electrically shielded room with the head on a chin rest 57 cm from the monitor. | stated | Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>Methods, Procedure, EEG tasks: "all participants were asked to rest their head on a chin rest during the whole EEG measurement, which was placed at 57 cm in front of the monitor." |
| 2 | Before the task the participant is told, aloud and in writing, to press the space bar only for female faces. | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 3 | A short practice block is run. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| 4 | Each item appears in the centre of the screen for 1 s and is followed by a fixation cross for 500-700 ms; the participant presses the space bar if it is a target and does nothing otherwise. | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 5 | After 80 items answered with one hand, the response hand changes for another 80; which hand starts is randomized across participants. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item class: target (female faces, 20%), non-target (male faces, 80%) | stated | Methods, Stimuli and materials: "The stimuli contained 128 male and 32 female faces (female faces served as target stimuli and had a frequency of 20%)." |
| Heritage of the face: black, white (50% each) | stated | Methods, Stimuli and materials: "The faces were taken from persons of white and black heritage (50% white, 50% black)."<br>README.md line 38, Trigger description: "Right Hand – Male – Black: 117" (source: dataset readme) |
| Response hand: right, left (in separate blocks of 80; starting hand randomized across participants) | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants."<br>README.md line 38, Trigger description: "Right Hand – Male – Black: 117" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| N170 peak-to-peak amplitude (P1 to the negative peak at about 130-220 ms) over parieto-occipital electrodes, and its hemispheric asymmetry index; mean amplitude 130-220 ms as an exploratory measure | stated | Methods, EEG processing: "the N1/N170 was defined as the peak-to-peak amplitude (reflecting the difference between P1 and N1/N170) over parietooccipital electrodes (CP5/CP6, P3/P4, P7/8, TP9/TP10, and O1/O2)"<br>Methods, EEG processing: "Visual inspection of the ERP curves revealed a prominent negative peak over parieto-occipital regions (N1/N170) around 130–220 ms"<br>Results, Words task: "we exploratorily also investigated asymmetries using the mean amplitude between 130 and 220 ms" |
| VPP (vertex positive potential) peak-to-peak amplitude over frontocentral electrodes (observed at 130-220 ms; the paper's analysis window, 130-250 ms, was widened for the delayed peaks of the words task, and the paper does not say whether it was used for every task), and its asymmetry index | stated | Methods, EEG processing: "while the VPP was defined as the peak-to-peak differences over frontocentral electrodes"<br>Methods, EEG processing: "between 130 and 220 ms was observed, which was preceded by a smaller"<br>Methods, EEG processing: "Therefore, we opted to investigate the VPP between 130 and 250 ms." |
| Alpha power (8-13 Hz) from 0 to 250 ms after stimulus onset and its asymmetry index; beta power (13-30 Hz) added exploratorily | stated | Methods, EEG processing: "The power spectral density (PSD) was computed for the alpha (8–13 Hz) and beta (13–30 Hz) bands using custom Python scripts."<br>Methods, EEG processing: "PSD was computed as the absolute power between 0 and 250 ms after the stimulus for each frequency band"<br>Methods, Statistical analysis: "and oscillation asymmetries were calculated using the formula AIPower = ln (powerRight)"<br>Methods, Statistical analysis: "As beta-power is known to be related to cognitive processes, we exploratorily added beta-power-asymmetries to our model" |
| Errors (misses and false alarms), reported as the median count per task; not used to select trials | stated | Results, Event-related asymmetries: "Throughout the experiment, the median number of errors (misses and false alarms) was two in the words task, and one in the emotions and faces tasks. However, during the houses task, the median error was higher (median = 22), with most of these errors resulting from false alarms" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Introduction, hypotheses: "We expect to find an RH asymmetry during the faces task"<br>The faces task is the authors' face-processing task, with the N170 as its measure. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Methods, Stimuli and materials: "The stimuli contained 128 male and 32 female faces (female faces served as target stimuli and had a frequency of 20%)."<br>Each face is sorted by sex to decide whether to press. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |

### Participants and recording

**Participants:** n = 98. 100 native German speakers recorded (53 female, 46 male, 1 diverse); 98 analysed after excluding one noisy recording and the one diverse participant. Mean age 25.6 (18-39); 40 right-, 31 mixed- and 27 left-handed by the Edinburgh inventory; healthy, normal or corrected vision. Fewer were kept in each ERP analysis after outlier removal.

**Recorded:** EEG (32 active electrodes, actiCHamp, 500 Hz)

### Game model limits

The four target-detection tasks of this paper get the same game answers; what makes an item a target (female faces) is said only in the summary, material and manipulations. The change of response hand between blocks is not a rule change in the vocabulary and appears only under manipulations.

### Notes

The README event codes also code the heritage of each face (black, white), as the paper's stimulus description does. Not stated in the paper: whether a press ended the stimulus or the time allowed for it (the fixed 1 s plus 500-700 ms is taken as the trial length), how many items the practice block had and whether it gave feedback, whether any item was shown more than once (160 items and 160 presentations suggest each once), and the order of targets and non-targets. The paper says the answers were not collected within the EEG, yet it also says the error rate was very low; where the presses were recorded is not said, and the README's event codes hold no response code. The paper uses 'trial' for a whole task ('Each trial consisted of three blocks'). Participant sex and handedness group are between-participant factors of the analysis, not manipulations of the task. Dataset files against the paper: on007172 .nemar/metadata.json line 5 calls the four tasks 'lateralized visual tasks', while the paper shows every stimulus in the centre of the screen; the lateralization studied is of the EEG, not of the display. No other difference was found between the README, participants.tsv and the paper. Timing: stimulus duration 1 s; between trials 500-700 ms.

## Emotions task (dataset labels emotions and emotios)

Photographs of faces with angry, fearful or happy expressions appear one at a time in the centre of the screen. The participant presses the space bar only when the face is a woman's (one face in five) and does nothing for men's faces, whatever the expression; the hand used for the press changes after 80 faces.

**In the study:** One of four target-detection tasks run in random order after the resting-state recording, in one EEG session.

**In the dataset:** [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `emotions`, [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `emotios`

### Relation to the catalog

**Base form of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual oddball with 20% targets and a press for targets only, but the stimuli are emotional face photographs and the target is the sex of the face, not the emotion, with the response hand changed between blocks. The catalog's Emotional Oddball variant makes the rare events the emotional ones; here every face is emotional and the emotion is irrelevant to the rule. Run as in the catalog version "Visual Oddball" (hedvar_oddball__visual_oddball).

The model differs from the base form on 1 response; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is shown on its own and the participant applies the instructed rule to it: press the space bar if it is one of the female faces, do nothing otherwise. The answer depends only on the item in view and the rule, not on studied material, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Methods, Stimuli and materials: "Here again, females served as the target stimuli (20%), while male faces (80%) should be ignored."<br>The expression of the face is irrelevant to the rule, but no response is attached to it, so it does not call for a different response; nothing competes with the correct response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is followed by a fixation cross of 500-700 ms that is the same on every trial and says nothing about the next item; it is the time between trials, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Whether an item is one of the female faces is read off the item itself; nothing from earlier trials is held to compare with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The space bar is pressed for female faces only; the male faces get no response. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The press says only that the item is a target (female faces); non-targets are not classified by a response, so the rule asks whether a target is there. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>What is a target stays the same throughout. Only the hand that presses changes after 80 stimuli; the response to each class (press or no press) is unchanged, so this is not a rule change and is recorded under manipulations. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, Stimuli and materials: "40 faces showed an angry expression (32 males, 8 females), 80 faces showed a happy expression (8 females with open mouth, 8 females with closed mouth, 32 males with open mouth, 32 males with closed mouth), and 40 faces presented a fearful expression (8 females, 32 males)."<br>The female faces make up 20% of the items. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *In what form is the response given?* | <a href="../tasks/vocabulary.html#response-form-categories">categories</a> | categories | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>A press or no press. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *How many categories or scale steps is the response picked from?* | 2 | 2 | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *When is the response asked?* | <a href="../tasks/vocabulary.html#response-when-respond-each-item">respond each item</a> | respond each item | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>One answer is asked on every trial. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *Was the player told beforehand that the response would be asked?* | <a href="../tasks/vocabulary.html#response-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "received either two course credits or 24€ for participation"<br>Course credit or 24 euros was paid for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>A short practice block comes before the two test blocks; practice is not one of the phases of the vocabulary, and nothing is learned in one phase and tested in another. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a> | open (not compared) | stated | Methods, Stimuli and materials: "For the emotions task, 160 emotional faces were taken from the CFD (Ma et al., 2015)."<br>Photographs of human faces. |
| Facet: Emotional aspect | <a href="../tasks/vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a> | open (not compared) | stated | Methods, Stimuli and materials: "40 faces showed an angry expression (32 males, 8 females), 80 faces showed a happy expression (8 females with open mouth, 8 females with closed mouth, 32 males with open mouth, 32 males with closed mouth), and 40 faces presented a fearful expression (8 females, 32 males)."<br>Methods, Stimuli and materials: "Here again, females served as the target stimuli (20%), while male faces (80%) should be ignored."<br>The faces show angry, fearful or happy expressions, but the rule is about the sex of the face, so the job is not about the emotion (the implicit form; explicit_emotion_task is not listed). |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | stated | Methods, Stimuli and materials: "Here again, females served as the target stimuli (20%), while male faces (80%) should be ignored."<br>The stimuli are faces of people. The judgment is of the sex of the face, which the facet definition names as the implicit form, so explicit_social_task is not listed. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>The space bar of a keyboard and a computer monitor. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Each item is shown for 1 s and followed by the fixation cross whether or not the participant presses, so the program sets the pace. The response hand is a condition run in its own block of 80 stimuli. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The mean age within our sample was 25.62 years (18–39 years, SD = 4.91)."<br>Methods, Participants: "All participants reported normal or corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses or neurologic"<br>Healthy adults aged 18 to 39 (mean 25.6), so mostly young adults with some in the adult range; no group is defined by a diagnosis. |

### Settings and material

**Material:** 160 face photographs from the Chicago Face Database: 40 angry, 40 fearful and 80 happy (half with open, half with closed mouth); 32 female faces (the targets) and 128 male.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % | stated | Methods, Stimuli and materials: "40 faces showed an angry expression (32 males, 8 females), 80 faces showed a happy expression (8 females with open mouth, 8 females with closed mouth, 32 males with open mouth, 32 males with closed mouth), and 40 faces presented a fearful expression (8 females, 32 males)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 160 (80 per response hand), after a short practice block | trials | stated | Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 160 | items | stated | Methods, Stimuli and materials: "For the emotions task, 160 emotional faces were taken from the CFD (Ma et al., 2015)."<br>The set has 160 items and the task 160 presentations, which suggests each item is shown once; the paper does not say so. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark, electrically shielded room with the head on a chin rest 57 cm from the monitor. | stated | Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>Methods, Procedure, EEG tasks: "all participants were asked to rest their head on a chin rest during the whole EEG measurement, which was placed at 57 cm in front of the monitor." |
| 2 | Before the task the participant is told, aloud and in writing, to press the space bar only for female faces. | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 3 | A short practice block is run. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| 4 | Each item appears in the centre of the screen for 1 s and is followed by a fixation cross for 500-700 ms; the participant presses the space bar if it is a target and does nothing otherwise. | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 5 | After 80 items answered with one hand, the response hand changes for another 80; which hand starts is randomized across participants. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item class: target (female faces, 20%), non-target (male faces, 80%) | stated | Methods, Stimuli and materials: "40 faces showed an angry expression (32 males, 8 females), 80 faces showed a happy expression (8 females with open mouth, 8 females with closed mouth, 32 males with open mouth, 32 males with closed mouth), and 40 faces presented a fearful expression (8 females, 32 males)." |
| Expression: angry, fearful, happy with open mouth, happy with closed mouth; analysed as valence negative (angry and fearful) and positive (happy), 80 faces each | stated | Methods, Stimuli and materials: "40 faces showed an angry expression (32 males, 8 females), 80 faces showed a happy expression (8 females with open mouth, 8 females with closed mouth, 32 males with open mouth, 32 males with closed mouth), and 40 faces presented a fearful expression (8 females, 32 males)."<br>Methods, Stimuli and materials: "This led to 80 faces showing negative emotions and 80 faces showing positive emotions."<br>README.md line 48, Trigger description: "Right Hand – Male – Angry: 111" (source: dataset readme) |
| Response hand: right, left (in separate blocks of 80; starting hand randomized across participants) | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants."<br>README.md line 48, Trigger description: "Right Hand – Male – Angry: 111" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| N170 peak-to-peak amplitude (P1 to the negative peak at about 130-220 ms) over parieto-occipital electrodes, and its hemispheric asymmetry index; mean amplitude 130-220 ms as an exploratory measure | stated | Methods, EEG processing: "the N1/N170 was defined as the peak-to-peak amplitude (reflecting the difference between P1 and N1/N170) over parietooccipital electrodes (CP5/CP6, P3/P4, P7/8, TP9/TP10, and O1/O2)"<br>Methods, EEG processing: "Visual inspection of the ERP curves revealed a prominent negative peak over parieto-occipital regions (N1/N170) around 130–220 ms"<br>Results, Words task: "we exploratorily also investigated asymmetries using the mean amplitude between 130 and 220 ms" |
| VPP (vertex positive potential) peak-to-peak amplitude over frontocentral electrodes (observed at 130-220 ms; the paper's analysis window, 130-250 ms, was widened for the delayed peaks of the words task, and the paper does not say whether it was used for every task), and its asymmetry index | stated | Methods, EEG processing: "while the VPP was defined as the peak-to-peak differences over frontocentral electrodes"<br>Methods, EEG processing: "between 130 and 220 ms was observed, which was preceded by a smaller"<br>Methods, EEG processing: "Therefore, we opted to investigate the VPP between 130 and 250 ms." |
| Alpha power (8-13 Hz) from 0 to 250 ms after stimulus onset and its asymmetry index; beta power (13-30 Hz) added exploratorily | stated | Methods, EEG processing: "The power spectral density (PSD) was computed for the alpha (8–13 Hz) and beta (13–30 Hz) bands using custom Python scripts."<br>Methods, EEG processing: "PSD was computed as the absolute power between 0 and 250 ms after the stimulus for each frequency band"<br>Methods, Statistical analysis: "and oscillation asymmetries were calculated using the formula AIPower = ln (powerRight)"<br>Methods, Statistical analysis: "As beta-power is known to be related to cognitive processes, we exploratorily added beta-power-asymmetries to our model" |
| Errors (misses and false alarms), reported as the median count per task; not used to select trials | stated | Results, Event-related asymmetries: "Throughout the experiment, the median number of errors (misses and false alarms) was two in the words task, and one in the emotions and faces tasks. However, during the houses task, the median error was higher (median = 22), with most of these errors resulting from false alarms" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Introduction, hypotheses: "We expect to find an RH asymmetry during the emotions task"<br>The emotions task is a face task with the N170 as its measure. |
| [Emotion recognition](../processes/emotion_perception_and_regulation.md#hed-emotion-recognition) | coder | Methods, Statistical analysis: "For the emotions task, a second ANOVA was calculated containing the emotionality (positive vs. negative) as a further factor."<br>The authors test whether emotional valence modulates the asymmetry. The rule does not ask for the emotion to be recognized, so this is the nearest process for implicit processing of the expressions, not a demand of the task. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Methods, Stimuli and materials: "Here again, females served as the target stimuli (20%), while male faces (80%) should be ignored."<br>Each face is sorted by sex to decide whether to press. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |

### Participants and recording

**Participants:** n = 98. 100 native German speakers recorded (53 female, 46 male, 1 diverse); 98 analysed after excluding one noisy recording and the one diverse participant. Mean age 25.6 (18-39); 40 right-, 31 mixed- and 27 left-handed by the Edinburgh inventory; healthy, normal or corrected vision. Fewer were kept in each ERP analysis after outlier removal.

**Recorded:** EEG (32 active electrodes, actiCHamp, 500 Hz)

### Game model limits

The four target-detection tasks of this paper get the same game answers; what makes an item a target (female faces) is said only in the summary, material and manipulations. The change of response hand between blocks is not a rule change in the vocabulary and appears only under manipulations.

### Notes

The dataset label emotios is a misspelling of emotions: the file listing of the dataset has task-emotios event files only for sub-044, and its task-emotios_events.tsv has the same size (12004 bytes) and git hash as its task-emotions_events.tsv, so both labels are linked to this entry. Whether the EEG recording itself is also stored twice was not checked (the listing covers event files only). The paper does not give the heritage of the emotional faces. The authors grouped angry and fearful faces as negative for the analysis. Not stated in the paper: whether a press ended the stimulus or the time allowed for it (the fixed 1 s plus 500-700 ms is taken as the trial length), how many items the practice block had and whether it gave feedback, whether any item was shown more than once (160 items and 160 presentations suggest each once), and the order of targets and non-targets. The paper says the answers were not collected within the EEG, yet it also says the error rate was very low; where the presses were recorded is not said, and the README's event codes hold no response code. The paper uses 'trial' for a whole task ('Each trial consisted of three blocks'). Participant sex and handedness group are between-participant factors of the analysis, not manipulations of the task. Dataset files against the paper: on007172 .nemar/metadata.json line 5 calls the four tasks 'lateralized visual tasks', while the paper shows every stimulus in the centre of the screen; the lateralization studied is of the EEG, not of the display. No other difference was found between the README, participants.tsv and the paper. Timing: stimulus duration 1 s; between trials 500-700 ms.

## Houses task (dataset label houses)

Grey-scale pictures of houses appear one at a time in the centre of the screen. The participant presses the space bar only when the house has a pitched roof (one house in five) and does nothing for flat-roofed houses; the hand used for the press changes after 80 pictures.

**In the study:** One of four target-detection tasks run in random order after the resting-state recording, in one EEG session; the authors expected no asymmetry here, so it serves as a comparison task.

**In the dataset:** [on007172](https://nemar.org/dataexplorer/detail?dataset_id=on007172) `houses`

### Relation to the catalog

**Base form of [Oddball Task](../tasks/hedtsk_oddball.md).** A visual oddball with 20% targets and a press for targets only, but the stimuli are pictures of houses and the target is defined by roof shape (pitched among flat), with the response hand changed between blocks. The Visual Oddball variant has shapes or letters.

The model differs from the base form on 1 response; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is shown on its own and the participant applies the instructed rule to it: press the space bar if it is one of the houses with a pitched roof, do nothing otherwise. The answer depends only on the item in view and the rule, not on studied material, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Each item is shown alone and has no second feature that calls for another response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Each item is followed by a fixation cross of 500-700 ms that is the same on every trial and says nothing about the next item; it is the time between trials, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Whether an item is one of the houses with a pitched roof is read off the item itself; nothing from earlier trials is held to compare with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The space bar is pressed for houses with a pitched roof only; the houses with a flat roof get no response. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-detect">detect</a> | detect | inferred | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>The press says only that the item is a target (houses with a pitched roof); non-targets are not classified by a response, so the rule asks whether a target is there. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>What is a target stays the same throughout. Only the hand that presses changes after 80 stimuli; the response to each class (press or no press) is unchanged, so this is not a rule change and is recorded under manipulations. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-rare">rare</a> | rare | stated | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a ... pitched (target stimuli, 20% frequency) or a flat (non-target, 80% frequency) roof."<br>The houses with a pitched roof make up 20% of the items. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *In what form is the response given?* | <a href="../tasks/vocabulary.html#response-form-categories">categories</a> | categories | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>A press or no press. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *How many categories or scale steps is the response picked from?* | 2 | 2 | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *When is the response asked?* | <a href="../tasks/vocabulary.html#response-when-respond-each-item">respond each item</a> | respond each item | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>One answer is asked on every trial. |
| Response 1, <a href="../tasks/vocabulary.html#response-label-game-response">game response</a>: *Was the player told beforehand that the response would be asked?* | <a href="../tasks/vocabulary.html#response-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Participants: "received either two course credits or 24€ for participation"<br>Course credit or 24 euros was paid for taking part, which is not a motivator; nothing is won or lost in the task. |
| Phases | none | none | inferred | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>A short practice block comes before the two test blocks; practice is not one of the phases of the vocabulary, and nothing is learned in one phase and tested in another. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | open (not compared) | stated | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a ... pitched (target stimuli, 20% frequency) or a flat (non-target, 80% frequency) roof."<br>Grey-scale pictures of houses: photographs of a building rather than of a place to be in, so pictures and not scenes. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar."<br>Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>The space bar of a keyboard and a computer monitor. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>** | fixed time trials (differs) | inferred | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Each item is shown for 1 s and followed by the fixation cross whether or not the participant presses, so the program sets the pace. The response hand is a condition run in its own block of 80 stimuli. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The mean age within our sample was 25.62 years (18–39 years, SD = 4.91)."<br>Methods, Participants: "All participants reported normal or corrected-to-normal vision, had no unilateral sensory or motor deficits, no history of mental illnesses or neurologic"<br>Healthy adults aged 18 to 39 (mean 25.6), so mostly young adults with some in the adult range; no group is defined by a diagnosis. |

### Settings and material

**Material:** 160 grey-scale pictures of houses from the DAL-Houses set; houses with a pitched roof (20%) are the targets, houses with a flat roof the non-targets.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % | stated | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a ... pitched (target stimuli, 20% frequency) or a flat (non-target, 80% frequency) roof." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 160 (80 per response hand), after a short practice block | trials | stated | Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 160 | items | stated | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a"<br>The set has 160 items and the task 160 presentations, which suggests each item is shown once; the paper does not say so. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a dark, electrically shielded room with the head on a chin rest 57 cm from the monitor. | stated | Methods, Procedure, EEG tasks: "Participants sat in a dark, electrically shielded room directly in front of a computer monitor."<br>Methods, Procedure, EEG tasks: "all participants were asked to rest their head on a chin rest during the whole EEG measurement, which was placed at 57 cm in front of the monitor." |
| 2 | Before the task the participant is told, aloud and in writing, to press the space bar only for houses with a pitched roof. | stated | Methods, Procedure, EEG tasks: "The participants were instructed verbally as well as in written form directly before each trial began."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 3 | A short practice block is run. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand." |
| 4 | Each item appears in the centre of the screen for 1 s and is followed by a fixation cross for 500-700 ms; the participant presses the space bar if it is a target and does nothing otherwise. | stated | Methods, Procedure, EEG tasks: "During the trials, words (words task) or pictures (faces, emotions, and houses task) were shown in the centre of the screen for one second, followed ... by a fixation cross for 500–700 ms."<br>Methods, Procedure, EEG tasks: "They were told to only react to the target stimuli (animal names, female faces, and houses with pitched roofs) via a press on the space bar." |
| 5 | After 80 items answered with one hand, the response hand changes for another 80; which hand starts is randomized across participants. | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "After 80 stimuli, the response hand was changed, leading to a total of 160 stimuli presentations for each task."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item class: target (houses with a pitched roof, 20%), non-target (houses with a flat roof, 80%) | stated | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a ... pitched (target stimuli, 20% frequency) or a flat (non-target, 80% frequency) roof." |
| Response hand: right, left (in separate blocks of 80; starting hand randomized across participants) | stated | Methods, Procedure, EEG tasks: "Each trial consisted of three blocks: one short practice block, one block where answers should be given with the right hand, and one block where answers should be given with the left hand."<br>Methods, Procedure, EEG tasks: "The starting hand was randomized across participants."<br>README.md line 66, Trigger description: "Right Hand &amp; Pitched Roof: 11" (source: dataset readme) |

| Measurement | Basis | Evidence |
|---|---|---|
| N1 peak-to-peak amplitude (P1 to the negative peak at about 130-220 ms) over parieto-occipital electrodes, and its hemispheric asymmetry index; mean amplitude 130-220 ms as an exploratory measure | stated | Methods, EEG processing: "the N1/N170 was defined as the peak-to-peak amplitude (reflecting the difference between P1 and N1/N170) over parietooccipital electrodes (CP5/CP6, P3/P4, P7/8, TP9/TP10, and O1/O2)"<br>Methods, EEG processing: "Visual inspection of the ERP curves revealed a prominent negative peak over parieto-occipital regions (N1/N170) around 130–220 ms"<br>Results, Words task: "we exploratorily also investigated asymmetries using the mean amplitude between 130 and 220 ms" |
| VPP (vertex positive potential) peak-to-peak amplitude over frontocentral electrodes (observed at 130-220 ms; the paper's analysis window, 130-250 ms, was widened for the delayed peaks of the words task, and the paper does not say whether it was used for every task), and its asymmetry index | stated | Methods, EEG processing: "while the VPP was defined as the peak-to-peak differences over frontocentral electrodes"<br>Methods, EEG processing: "between 130 and 220 ms was observed, which was preceded by a smaller"<br>Methods, EEG processing: "Therefore, we opted to investigate the VPP between 130 and 250 ms." |
| Alpha power (8-13 Hz) from 0 to 250 ms after stimulus onset and its asymmetry index; beta power (13-30 Hz) added exploratorily | stated | Methods, EEG processing: "The power spectral density (PSD) was computed for the alpha (8–13 Hz) and beta (13–30 Hz) bands using custom Python scripts."<br>Methods, EEG processing: "PSD was computed as the absolute power between 0 and 250 ms after the stimulus for each frequency band"<br>Methods, Statistical analysis: "and oscillation asymmetries were calculated using the formula AIPower = ln (powerRight)"<br>Methods, Statistical analysis: "As beta-power is known to be related to cognitive processes, we exploratorily added beta-power-asymmetries to our model" |
| Errors (misses and false alarms), reported as the median count per task; not used to select trials | stated | Results, Event-related asymmetries: "Throughout the experiment, the median number of errors (misses and false alarms) was two in the words task, and one in the emotions and faces tasks. However, during the houses task, the median error was higher (median = 22), with most of these errors resulting from false alarms" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | coder | Introduction, hypotheses: "We expect to find no asymmetry during the houses task"<br>Pictures of houses are recognized as objects and judged by roof shape; the authors use the task as one with no expected asymmetry. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Methods, Stimuli and materials: "The houses task consisted of 160 grey-scale pictures of houses (DAL-Houses; Filliter et al., 2016) with either a ... pitched (target stimuli, 20% frequency) or a flat (non-target, 80% frequency) roof."<br>Each house is sorted by roof shape to decide whether to press. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |

### Participants and recording

**Participants:** n = 98. 100 native German speakers recorded (53 female, 46 male, 1 diverse); 98 analysed after excluding one noisy recording and the one diverse participant. Mean age 25.6 (18-39); 40 right-, 31 mixed- and 27 left-handed by the Edinburgh inventory; healthy, normal or corrected vision. Fewer were kept in each ERP analysis after outlier removal.

**Recorded:** EEG (32 active electrodes, actiCHamp, 500 Hz)

### Game model limits

The four target-detection tasks of this paper get the same game answers; what makes an item a target (houses with a pitched roof) is said only in the summary, material and manipulations. The change of response hand between blocks is not a rule change in the vocabulary and appears only under manipulations.

### Notes

Not stated in the paper: whether a press ended the stimulus or the time allowed for it (the fixed 1 s plus 500-700 ms is taken as the trial length), how many items the practice block had and whether it gave feedback, whether any item was shown more than once (160 items and 160 presentations suggest each once), and the order of targets and non-targets. The paper says the answers were not collected within the EEG, yet it also says the error rate was very low; where the presses were recorded is not said, and the README's event codes hold no response code. The paper uses 'trial' for a whole task ('Each trial consisted of three blocks'). Participant sex and handedness group are between-participant factors of the analysis, not manipulations of the task. Dataset files against the paper: on007172 .nemar/metadata.json line 5 calls the four tasks 'lateralized visual tasks', while the paper shows every stimulus in the centre of the screen; the lateralization studied is of the EEG, not of the display. No other difference was found between the README, participants.tsv and the paper. Timing: stimulus duration 1 s; between trials 500-700 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting state (dataset label rest): 0 differences from the base form of hedtsk_rest
- Words task (dataset label words): 1 answers are still `assumed`
- Words task (dataset label words): 1 differences from the base form of hedtsk_oddball
- Words task (dataset label words):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Faces task (dataset label faces): 1 answers are still `assumed`
- Faces task (dataset label faces): 1 differences from the base form of hedtsk_oddball
- Faces task (dataset label faces):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Emotions task (dataset labels emotions and emotios): 1 answers are still `assumed`
- Emotions task (dataset labels emotions and emotios): 1 differences from the base form of hedtsk_oddball
- Emotions task (dataset labels emotions and emotios):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Houses task (dataset label houses): 1 answers are still `assumed`
- Houses task (dataset label houses): 1 differences from the base form of hedtsk_oddball
- Houses task (dataset label houses):   facet trial_structure: ['blocked_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
