# Aguilar Gonzales et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-24 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Aguilar Gonzales, C. B., Rosales, M. G., Mista, C. A., Arévalo, D., Tabernig, C. B., &amp; Biurrun Manresa, J. A. (2026). EEG alpha rhythm modulation using sham neurofeedback during attentional control in a virtual reality environment. Cortex, 200, 14-35.

**Paper:** DOI [10.1016/j.cortex.2026.03.020](https://doi.org/10.1016/j.cortex.2026.03.020); [full text read](https://doi.org/10.1016/j.cortex.2026.03.020)

**Datasets:** NEMAR [on006839](https://nemar.org/dataexplorer/detail?dataset_id=on006839); OpenNeuro [ds006839](https://openneuro.org/datasets/ds006839)

**Model file:** `data/paper_models/aguilargonzales_2026_eeg_alpha_rhythm.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-24): The published Stage 2 registered report; full text extracted from the PDF, and Fig. 1 seen in the PDF.
- **supplement** (supplement; not read): Supplementary material at the journal and in the OSF repository of the authors (Table S1 on the order of conditions, Figs. S1 to S12, a video of the virtual room).

**Tasks modeled:** Attention to the sound of one named object in a virtual room, with or without sham neurofeedback (dataset labels positive, negative, control), Resting-state EEG with eyes open and eyes closed (dataset label resting)

## Session structure

**the single session.** One visit of about an hour: consent, questionnaire, cap and headset, a short time to get used to the virtual room, rest, and three conditions of the attention task with breaks.

**Order of the parts:** mixed. 2.3. Experimental procedure: "The whole experiment lasted approximately 1 h, including the demographic assessment and the EEG cap placement (20 min), the VR familiarization (2 min), the restingstate measurements (3 min), the conditions with their respective breaks between blocks (9 min each)" 2.3. Experimental procedure: "The order of conditions was randomized across participants" 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)." Fig. 1 caption: "Participants subsequently underwent the three conditions (positive, negative, and control) presented in a counterbalanced and randomized order." The frame is fixed; the order of the three conditions and of the four objects within each is random. Fig. 1B shows the rest recording once, before the first condition, and the 3 min given for it fit that; one sentence of the text places it before each condition.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | consent, instructions, demographic data and fitting of the EEG cap and headset | not modeled here | 20 min with the questionnaire. Not a task. |
| 2 | Rumination Reflective Questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Within the first 20 min. |
| 3 | getting used to the virtual room, sound volume test and rating of comfort with the headset (1 to 5) | not modeled here | 2 min; a comfort rating of 2 or lower would have ended the session. Not modeled: a screening step. |
| 4 | rest with eyes open and eyes closed | modeled below: **Resting-state EEG with eyes open and eyes closed (dataset label resting)** | 3 min; once before the conditions by Fig. 1B, before each condition by one sentence of the text. |
| 5 | positive, negative and control condition of the attention task | modeled below: **Attention to the sound of one named object in a virtual room, with or without sham neurofeedback (dataset labels positive, negative, control)** | About 9 min each with the breaks between blocks; random order; at most 2 min between conditions with the headset off. |

## Attention to the sound of one named object in a virtual room, with or without sham neurofeedback (dataset labels positive, negative, control)

Wearing a virtual-reality headset, the participant is in a living room with a clock, a television, a fireplace and a bell outside the window, each with its own sound. For 2 minutes the participant looks at one named object, keeps attention on its sound and ignores the other sounds. In two of the three conditions the object grows brighter and louder or dimmer and quieter, which the participant is told follows their attention but which a script decides. After each block the participant moves a slider to say how focused they were.

**In the study:** The three conditions of the single session, in random order: positive sham neurofeedback, negative sham neurofeedback and control (no feedback), four 2-min blocks each.

**In the dataset:** [on006839](https://nemar.org/dataexplorer/detail?dataset_id=on006839) `positive`, [on006839](https://nemar.org/dataexplorer/detail?dataset_id=on006839) `negative`, [on006839](https://nemar.org/dataexplorer/detail?dataset_id=on006839) `control`

### Relation to the catalog

**New task.** No catalog task asks the participant to attend to one of several running sounds with no answer about them. The nearest is the Meditation Task (hedtsk_meditation), where attention is also held for minutes and brought back when it wanders, but there it is held on a signal of the participant's own body or mind and nothing is presented. The Affective Picture Viewing Task and the Mismatch Negativity Task are the same game type with another instruction and another comparison. The catalog has no neurofeedback task; the neurofeedback variation of the Motor Imagery Task has another job.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | 2.4.2. Attentional task: "Focus your attention to the sound of the bell, pay attention to this sound. Ignore all other sounds around you. No other sound matters. You may hear them, but try to focus all your attention on the sound of the bell."<br>2.3.1. Thought probe: "A thought probe was presented right after each block as a behavioural measure of attentional state."<br>2.3. Experimental procedure: "No feedback was provided in the control condition regarding the level of attentional control, although participants were still asked to actively attempt to control their attention."<br>The participant takes in running sounds and keeps attention on one of them. Nothing about the sounds is judged, chosen or answered while they run, and the main measure is the EEG. This is Experience passively with attention to one source, with or without the scripted feedback (provisional, 2026-12-21). The rating of focus is asked only after a block, about the block as a whole, with nothing asked item by item, so it is an extra answer that does not change the game (provisional, 2026-12-24). Other types considered: Monitor yourself, whose boundary leaves out attention to something the experimenter presents; Regulate your own state, because the participant tries to raise their own focus and is told that the object shows it; and Respond under a rule, for which there is no judgment of an item. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend-one-source">attend one source</a> | stated | 2.4.2. Attentional task: "Focus your attention to the sound of the bell, pay attention to this sound. Ignore all other sounds around you. No other sound matters. You may hear them, but try to focus all your attention on the sound of the bell."<br>2.4.2. Attentional task: "The only part of the instruction that changed was the name of the object."<br>2.4.2. Attentional task: "at the beginning of each block, for all conditions, participants were presented with an audio instruction to focus attention on a particular object"<br>Several objects sound at once and the participant is told to attend to one of them and to ignore the rest. The gaze rests on the same object. The instruction is the same in the control condition as in the two feedback conditions. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | 2.3. Experimental procedure: "Each condition consisted of four blocks of 2 min each."<br>2.3. Experimental procedure: "The order of conditions was randomized across participants"<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). A block is 2 minutes of unbroken attention with no trials. Each condition is run in its own four blocks. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | 2.3.1. Thought probe: "During the block, how focused were you on the task?"<br>2.3.1. Thought probe: "The response was recorded on a continuous scale presented via a slider ranging from 0% to 100%."<br>The question is about the state of the participant, how focused they were, and not about the sound or the object. It looks back over the 2-minute block and is not about the present moment alone; the definition of the label covers what the player was thinking and ratings made after a block, so the fit is exact. The answer is a place on a slider. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | 2.3.1. Thought probe: "A thought probe was presented right after each block as a behavioural measure of attentional state."<br>The rating comes after the block that it is about has ended. The paper calls it a thought probe, but no block is interrupted. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | 2.3. Experimental procedure: "After signing the informed consent and receiving written and oral instructions explaining the procedure"<br>2.3.1. Thought probe: "Participants were instructed that focusing attention on the task referred to the degree of immersion in it"<br>2.3.1. Thought probe: "A thought probe was presented right after each block as a behavioural measure of attentional state."<br>The participants had written and oral instructions on the procedure at the start of the session, before any task, and they were taught what the ends of the rating scale mean. The paper does not say outright that the first instructions included the second, and the general spoken instruction that the paper quotes does not mention the rating, so the answer is an inference. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-own-state">own state</a>: note | One rating after each of the 12 blocks (4 in each condition), about the block just ended. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | 2.4.1. Sham neurofeedback rationale: "were informed that the more they focus their attention on the object, the brighter it would become, and its sound would be amplified relative to the sounds of other objects"<br>2.4.2. Attentional task: "the goal is to practice focusing your attention"<br>Nothing is won or lost. The change of light and sound tells the participant how well they are said to be doing, and being told how one did is feedback, not an outcome. The authors call the two kinds of feedback reinforcement and penalization; the game model does not count them as such. No payment is mentioned. |
| Phases | none | inferred | 2.3. Experimental procedure: "“System Calibration” for the control condition"<br>No phase in the sense of the vocabulary. The control condition was announced as a calibration, but nothing was set up from it, and no system acts on the recorded signal in the other two conditions. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | 2.4.2. Attentional task: "In addition to the auditory stimulus, a visual stimulus was added, represented by the image of the object producing the sound" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | inferred | 2.4.3.1. Virtual reality environment: "participants were situated in a room with 4 objects (a bell, a clock, a TV, and a fireplace)"<br>2.4.3.3. Stimulus characteristics: "each object was associated with a characteristic sound and a dynamic lighting adjustment"<br>2.4.2. Attentional task: "Focus your attention to the sound of the bell, pay attention to this sound. Ignore all other sounds around you. No other sound matters. You may hear them, but try to focus all your attention on the sound of the bell."<br>The sounds are ticking, waves, crackling and a bell (nonvocal_sounds). The clock, television, fireplace and bell are rendered things (pictures) in a rendered room (scenes). The spoken sentence that names the object of the block is the cue that says what to do (text). The sea video on the virtual television is part of one object, and the glow that carries the feedback belongs to the object; neither is listed on its own. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a>, <a href="../tasks/vocabulary.html#facet-deception-purpose">purpose</a> | stated | 2.4.1. Sham neurofeedback rationale: "participants were led to believe they were engaged in a real neurofeedback task, where they could control sensory elements in the VR environment through attentional modulation"<br>2.4.3.4. Stimulus control: "a random value was generated from a discrete uniform distribution between 0 and 1, simulating attentional states"<br>2.1. Participants: "described the study as a conventional neurofeedback experiment"<br>The feedback is scripted: random draws against a fixed threshold decide each change of light and sound, and the change is presented as the result of the participant's own attention (result). The study was presented as a test of two EEG processing algorithms, and the control condition as a system calibration (purpose). The value result holds for the positive and the negative condition only; the value purpose holds for all three. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-immersive-display">immersive display</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a> | stated | 2.4.3.1. Virtual reality environment: "The Meta Quest 2 Virtual Reality Head-Mounted Display (HMD) device (Meta Platforms, Inc., USA) was used for the experiment."<br>2.3.1. Thought probe: "To respond, participants used the touch controller to move the slider cursor, initially positioned at the centre of the slider, to the desired position."<br>The controller is used only for the rating. The device that plays the sound is not named, so no value is given for it. brain_computer_interface is left out: the participant believes that their brain signal drives the display, but the recorded signal is not an input to the task. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | 2.3. Experimental procedure: "Each condition consisted of four blocks of 2 min each."<br>2.3. Experimental procedure: "The order of conditions was randomized across participants"<br>A block is 2 minutes of unbroken attention with no trials. Each condition is run in its own four blocks. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | stated | 2.4.1. Sham neurofeedback rationale: "were informed that the more they focus their attention on the object, the brighter it would become, and its sound would be amplified relative to the sounds of other objects"<br>2.4.3.4. Stimulus control: "The update interval (4 s) was adjustable."<br>2.3. Experimental procedure: "No feedback was provided in the control condition regarding the level of attentional control, although participants were still asked to actively attempt to control their attention."<br>Light and sound change throughout the block and are presented as showing how well the participant attends. True of the positive and the negative condition; the control condition has no feedback. That the feedback is not real is said under deception. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | 2.4.3.1. Virtual reality environment: "The sham neurofeedback was delivered in a VR environment"<br>The participant is inside a computer-generated room. The participant does not move through it; the view is turned to the object of the block by the program. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | 2.1. Participants: "Participants were aged between 18 and 60 years and had normal or corrected vision."<br>3.2.1. Demographic and clinical results: "The age range of the sample was 20—53 years (mean = 34.3, SD = 11.6)"<br>The sample runs from 20 to 53 years, so both young adults and adults were tested. The participants were healthy. |

### Settings and material

**Material:** A rendered living room with a ticking wall clock, a television showing a sea shore, a crackling fireplace and a church bell seen through the window, one in the direction of each wall, each with its own sound and a lavender light; a spoken instruction before each block names one of them.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2 | min | stated | 2.3. Experimental procedure: "Each condition consisted of four blocks of 2 min each." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 4 per condition, 12 in all | blocks | inferred | 2.3. Experimental procedure: "Each condition consisted of four blocks of 2 min each."<br>Three conditions of four blocks. The run has no trials; the count is of blocks. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 | objects with a sound | stated | 2.4.3.1. Virtual reality environment: "participants were situated in a room with 4 objects (a bell, a clock, a TV, and a fireplace)" |
| <a href="../tasks/vocabulary.html#setting-display-update-interval">display update interval</a> | 4 | s | stated | 2.4.3.4. Stimulus control: "The update interval (4 s) was adjustable."<br>The display is presented as driven by the recorded signal; in fact a script drives it. Each change is smoothed over 1 s. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 0 to 100 in steps of 10 | relative scale of light and of sound volume | stated | 2.4.3.3. Stimulus characteristics: "The point light intensity and sound volume varied on a relative scale from 0 to 100 in steps of 10" |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 1 | h | stated | 2.3. Experimental procedure: "The whole experiment lasted approximately 1 h, including the demographic assessment and the EEG cap placement (20 min), the VR familiarization (2 min), the restingstate measurements (3 min), the conditions with their respective breaks between blocks (9 min each)" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A spoken explanation tells the participant to keep the eyes on the object that will be named, to attend to its sound, and not to mind thoughts that come up. | stated | 2.4.2. Attentional task: "Try to keep your eyes fixed on the object that I indicate and pay attention to its sound." |
| 2 | The participant is told that the more they attend to the object, the brighter and louder it becomes, and that if it does not respond, the algorithm being tested may be the cause. The participant is encouraged to use the same mental strategy in all conditions. | stated | 2.4.1. Sham neurofeedback rationale: "were informed that the more they focus their attention on the object, the brighter it would become, and its sound would be amplified relative to the sounds of other objects"<br>2.4.1. Sham neurofeedback rationale: "it was not their fault but possibly due to the algorithm being tested, and they should constantly try to keep their focus on the object"<br>2.3. Experimental procedure: "Participants were told that conditions implement two different online EEG processing algorithms and were encouraged to consistently use the same mental strategy for the attention task across conditions." |
| 3 | A written sign names the condition: Reinforcement Algorithm Training (positive), Adaptive Algorithm Training (negative) or System Calibration (control). | stated | 2.3. Experimental procedure: "This cue was presented as a written sign indicating the condition" |
| 4 | A spoken instruction names the object of the block and tells the participant to attend to its sound and ignore all others. The view is turned to face that object. | stated | 2.4.2. Attentional task: "Focus your attention to the sound of the bell, pay attention to this sound. Ignore all other sounds around you. No other sound matters. You may hear them, but try to focus all your attention on the sound of the bell."<br>2.4.3.2. Stimulus locations: "automatically adjusted its direction to face the perpendicular plane where the object was located" |
| 5 | For 2 minutes the participant looks at the object and keeps attention on its sound, keeping head movements small and making no response. | inferred | 2.3. Experimental procedure: "Each condition consisted of four blocks of 2 min each."<br>2.4.2. Attentional task: "Try to keep your eyes fixed on the object that I indicate and pay attention to its sound."<br>2.3. Experimental procedure: "Participants were instructed to minimize head movements during EEG measurements"<br>No response during the block is described; the only one described is the rating after it. |
| 6 | Meanwhile the light and the volume of the object go up or down every 4 seconds, mostly up in the positive condition and mostly down in the negative one, by a script that takes nothing from the EEG. The light of the room changes the opposite way, so that the change of the object stands out. In the control condition neither the light nor the sound of the object changes. | stated | 2.4.3.4. Stimulus control: "if the threshold was exceeded, light intensity and volume were increased, otherwise, they were decreased"<br>2.4.3.3. Stimulus characteristics: "Specifically, when the objects became brighter, the ambient luminance was at its minimum value, and vice versa."<br>Fig. 1 caption: "In the control condition, neither sound nor brightness were modified (no feedback)" |
| 7 | A window asks how focused the participant was during the block, and the participant moves a slider from 0% (not focused at all) to 100% (fully focused). | stated | 2.3.1. Thought probe: "During the block, how focused were you on the task?"<br>2.3.1. Thought probe: "To respond, participants used the touch controller to move the slider cursor, initially positioned at the centre of the slider, to the desired position." |
| 8 | After a short break the next block names another object; after four blocks the headset comes off for a rest and the next condition follows. | stated | 2.3. Experimental procedure: "the headset was removed to allow the participant to rest for as long as needed before the next condition"<br>Fig. 1 caption: "each block corresponded to one of the four objects, presented in a randomized sequence" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Condition (within participants): positive sham feedback, negative sham feedback, control with no feedback | stated | 2.3. Experimental procedure: "all participants experienced two different sham neurofeedback conditions (positive and negative) and a control condition within a single experimental session" |
| Chance that light and volume go up at an update, one value for each block: 85, 80, 75, 70% (positive); 30, 25, 20, 15% (negative) | stated | 2.4.3.4. Stimulus control: "In the positive condition, the thresholds were .15, .20, .25 and .30 corresponding to an 85%, 80%, 75% and 70% chance of increasing light intensity and volume, respectively."<br>2.4.3.4. Stimulus control: "corresponding to a 30%, 25%, 20% and 15% chance of increasing light intensity and volume" |
| Attended object, one for each block: bell, clock, television, fireplace | stated | Fig. 1 caption: "each block corresponded to one of the four objects, presented in a randomized sequence" |

| Measurement | Basis | Evidence |
|---|---|---|
| Relative EEG alpha power (8 to 12 Hz over 4 to 30 Hz) at temporo-parietal channels, by condition; the primary measure | stated | 2.2. Endpoint: "The primary endpoint was relative EEG alpha power (αrel) decrease" |
| Relative theta and beta power, by condition (exploratory) | stated | 3.4.1. EEG theta and beta relative power: "we additionally examined relative theta power" |
| Rating of focus after each block, by condition, and its correlation with relative alpha power (exploratory) | stated | 3.3.1. Thought probe for behavioural assessment: "We examined the thought probe scores self-reported by participants after each block." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | authors | Article info, keywords: "Metacognition Selective attention"<br>Selective attention is a keyword, and the instruction is to attend to one sound and ignore the others. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | 2.3.1. Thought probe: "ask participants about their attentional state during a sustained attention task"<br>The authors describe the thought probe as a method for a sustained attention task, and attention is held for 2 minutes. |
| [Metacognitive monitoring](../processes/awareness_agency_and_metacognition.md#hed-metacognitive-monitoring) | coder | 2.3.1. Thought probe: "During the block, how focused were you on the task?"<br>The participant judges their own focus after each block. Metacognition is a keyword, but the authors do not tie it to the rating. |
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | coder | 2.3.1. Thought probe: "indicates an off-task state, meaning my thoughts are completely unrelated to the attention task"<br>The low end of the rating is defined as thought unrelated to the task. |
| [Sense of agency](../processes/awareness_agency_and_metacognition.md#hed-sense-of-agency) | authors | 2.4.1. Sham neurofeedback rationale: "To maintain the illusion of agency"<br>5. Conclusion: "considering feedback valence and perceived agency when interpreting the effects of neurofeedback"<br>The participant is led to feel that their attention changes the room, and the authors name this feeling as agency. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | 2.4.2. Attentional task: "Focus your attention to the sound of the bell, pay attention to this sound. Ignore all other sounds around you. No other sound matters. You may hear them, but try to focus all your attention on the sound of the bell."<br>What is attended to is a sound. |

### Participants and recording

**Participants:** n = 36. 36 healthy participants, 18 women and 18 men, aged 20 to 53 (mean 34.3, SD 11.6), 22 of them 18 to 40 years and 14 of them 41 to 60 years; no earlier neurofeedback experiment; no diagnosed psychiatric illness, hearing loss, photosensitive epilepsy or history of migraine.

**Recorded:** EEG (32 Ag/AgCl passive electrodes, 31 of them recording channels, SynAmps RT amplifier, 1000 Hz)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| setting favorable_feedback_rate | `favorable_feedback_rate` | Share of the feedback, set by the design, that tells the participant they are doing well. Different from feedback_reliability (the share that is correct) and from reward_probability (the chance that an option pays). | 2.4.3.4. Stimulus control: "In the positive condition, the thresholds were .15, .20, .25 and .30 corresponding to an 85%, 80%, 75% and 70% chance of increasing light intensity and volume, respectively."<br>2.4.1. Sham neurofeedback rationale: "our approach deliberately manipulated the feedback to provide either positive or negative motivational reinforcement"<br>The only difference between the positive and the negative condition is how often the feedback is favorable. No setting, facet or motivator says it: the feedback facet says when feedback comes, deception says that it is not real, and the motivators do not count feedback as an outcome. The value is given under manipulations. No entry of the candidates file says the same. |

### Game model limits

The positive and the negative condition differ only in how often the feedback is favorable, and the model has no slot for that (a proposed setting, favorable_feedback_rate). One entry holds the control condition and the two feedback conditions, so the facets feedback and deception (result) are true of two conditions of the three. The game type says that the participant only takes the sounds in; it does not say that the participant works at raising their own focus, believes that the room answers to it, and expects to be asked how focused they were.

### Notes

Not stated: the wording of the instruction about the rating and when it was given, the wording for the feedback, the device that plays the sound, whether the gaze was checked, whether all four objects sounded at the same level at the start of a block, the length of the break between blocks, and payment. The paper is inconsistent on two points. The Results text says that the negative condition did not differ from the control condition (p = .037, against the set level of .02), while the abstract and the Fig. 2 caption say that it was lower. The Fig. 1 caption gives the feedback as 75-90 of 100 (positive) and 10-25 of 100 (negative), while section 2.4.3.4 gives chances of an increase of 70 to 85% and 15 to 30%. The rating data of one participant are missing, and so are two further condition means (one in the control and one in the positive condition), because some ratings were not recorded. The task figure is Fig. 1 (page 18). Timing: the update interval of light and volume was 4 s, each update smoothed over 1 s.

## Resting-state EEG with eyes open and eyes closed (dataset label resting)

The participant sits still with the virtual-reality headset on, for 1.5 minutes with eyes open and 1.5 minutes with eyes closed, while EEG is recorded.

**In the study:** Before the conditions of the single session; used as a check that the participant's alpha rhythm changes when the eyes close.

**In the dataset:** [on006839](https://nemar.org/dataexplorer/detail?dataset_id=on006839) `resting`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated rest with eyes open and eyes closed, the Resting-State Recording of the catalog, shorter than usual (1.5 min for each eye state) and with a virtual-reality headset on.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)."<br>The paper calls the recording resting state and describes no stimulus, no instruction about attention and no answer; keeping the eyes open or closed at rest is the whole job. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)."<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). Each eye state is one span of 1.5 min with no trials. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | The paper mentions nothing to be won or lost. |
| Phases | none | none | inferred | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)."<br>Two spans that differ only in the state of the eyes. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | 2.1. Participants: "Participants were aged between 18 and 60 years and had normal or corrected vision."<br>3.2.1. Demographic and clinical results: "The age range of the sample was 20—53 years (mean = 34.3, SD = 11.6)"<br>The sample runs from 20 to 53 years, so both young adults and adults were tested. The participants were healthy. |

### Settings and material

**Material:** None described; the headset is on.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 1.5 per eye state | min | stated | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in a comfortable chair in a dim, silent room with the headset on. | inferred | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)."<br>2.3. Experimental procedure: "Participants sat in a comfortable chair in a dim, silent room."<br>The sentence on the chair and the room is about the conditions that follow; the same place is taken for the rest recording. |
| 2 | EEG is recorded for 1.5 minutes with the eyes open and 1.5 minutes with the eyes closed. | stated | 2.3. Experimental procedure: "Before each experimental condition, participants underwent resting-state EEG measurements with opened and closed eyes (1.5 min each, with the VR headset mounted)."<br>Fig. 1 caption: "Resting-state EEG was recorded with eyes closed and open (1.5 min each)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: open, closed | stated | Fig. 1 caption: "Resting-state EEG was recorded with eyes closed and open (1.5 min each)." |

| Measurement | Basis | Evidence |
|---|---|---|
| Relative EEG alpha power at temporo-parietal channels, eyes closed against eyes open | stated | 3.2.3. EEG alpha power as a positive control: "alpha power was higher during the eyes closed condition compared with the eyes open condition" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |

### Participants and recording

**Participants:** n = 36. 36 healthy participants, 18 women and 18 men, aged 20 to 53 (mean 34.3, SD 11.6), 22 of them 18 to 40 years and 14 of them 41 to 60 years; no earlier neurofeedback experiment; no diagnosed psychiatric illness, hearing loss, photosensitive epilepsy or history of migraine.

**Recorded:** EEG (32 Ag/AgCl passive electrodes, 31 of them recording channels, SynAmps RT amplifier, 1000 Hz)

### Notes

Not stated: the instruction for rest, what the headset showed, whether there was a fixation mark, and the order of the two eye states (the text names open first, the Fig. 1 caption closed first). The paper is not clear on how often rest was recorded: section 2.3 says before each experimental condition, while the total of 3 min in the same section and Fig. 1B place it once, before the first condition. The degrees of freedom of the rest analysis fit 35 participants, while the Fig. 3 caption says 36. Timing: 1.5 min with eyes open and 1.5 min with eyes closed.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Attention to the sound of one named object in a virtual room, with or without sham neurofeedback (dataset labels positive, negative, control): not_in_vocabulary name 'favorable_feedback_rate' is not a name the vocabulary has for the part setting
- Resting-state EEG with eyes open and eyes closed (dataset label resting): 4 answers are still `assumed`
- Resting-state EEG with eyes open and eyes closed (dataset label resting): 0 differences from the base form of hedtsk_rest
