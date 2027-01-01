# Diesburg et al. (2021)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Diesburg, D. A., Greenlee, J. D. W., &amp; Wessel, J. R. (2021). Cortico-subcortical β burst dynamics underlying movement cancellation in humans. eLife, 10, e70270.

**Paper:** DOI [10.7554/eLife.70270](https://doi.org/10.7554/eLife.70270); PMID [34874267](https://pubmed.ncbi.nlm.nih.gov/34874267/); [full text read](https://pmc.ncbi.nlm.nih.gov/articles/PMC8691838/)

**Datasets:** NEMAR [nm000465](https://nemar.org/dataexplorer/detail?dataset_id=nm000465)

**Model file:** `data/paper_models/diesburg_2021_stop_signal_dbs.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-02): README.md of NEMAR dataset nm000465 (read whole).
- **dataset event sidecars** (dataset file; full text, 2026-12-02): task-stopsignal_events.json and task-localizer_events.json of NEMAR dataset nm000465 (read whole; they describe only TDT epoc stores, not task events).

**Tasks modeled:** Stop-signal task (dataset label stopsignal), Go-only localizer (dataset label localizer)

## Session structure

**day of DBS surgery.** Consent was taken earlier, at a clinic visit. On the day of surgery the patient practiced the stop-signal task before surgery began. In the operating room, awake and off sedatives, the patient did a short go-only localizer after the cortical strip electrodes were placed; after the DBS leads were implanted, the patient did the main stop-signal task in four blocks, resting between blocks.

**Order of the parts:** fixed. Methods, Data collection procedure: "surgery began, participants practiced the behavioral task." Methods, Data collection procedure: "During surgery, two recording sessions took place." Methods, Data collection procedure: "a short recording session (a functional localizer) was used to confirm correct placement of the strip electrodes." Methods, Data collection procedure: "Following successful target localization and lead placements, a second recording session took place, which contained the main experiment"

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice of the stop-signal task before surgery (one block of 30 trials, 10 of them stop trials) | not modeled here; catalog task [Stop-Signal Task](../tasks/hedtsk_stop_signal.md) | Not recorded. The same game as the main task, shorter. |
| 2 | placement of the subgaleal strip electrodes over sensorimotor cortex | not modeled here | Surgical step, no task. |
| 3 | go-only localizer, 40 trials | modeled below: **Go-only localizer (dataset label localizer)** | Analyzed in the operating room to check the strip placement; the strips were moved if needed. |
| 4 | implantation of the DBS leads (STN or thalamus) | not modeled here | Surgical step, no task. |
| 5 | main stop-signal task, four blocks of 48 trials | modeled below: **Stop-signal task (dataset label stopsignal)** | Rest as needed and feedback if necessary between blocks. |

## Stop-signal task (dataset label stopsignal)

The patient holds a button in each hand and wears earphones. Every 4 s a short low tone sounds in the left or the right ear, and the patient presses the button on that side as fast as possible. On one trial in three a higher tone sounds in both ears shortly after, and the patient tries to stop the press.

**In the study:** The main experiment, run during awake DBS surgery after the leads were implanted; practiced in one 30-trial block before surgery.

**In the dataset:** [nm000465](https://nemar.org/dataexplorer/detail?dataset_id=nm000465) `stopsignal`

### Relation to the catalog

**New variant of [Stop-Signal Task](../tasks/hedtsk_stop_signal.md).** The standard stop-signal procedure with a staircase SSD, run entirely by ear: the go stimulus is a tone whose side (ear) chooses the hand. No listed variant records an auditory, lateralized go stimulus; the listed ones are fixed SSD, stop-change, proactive manipulation, reaching or saccade, and context-dependent. Patients in the operating room are a population and setting, not a different procedure.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, Behavioral paradigm: "participants were instructed to respond with the button that indicated the side to which the tone was presented."<br>Each tone calls for the press on its side under an instructed rule, and the answer depends only on the tone just heard, which is Respond based on rules. The stop signal on a third of the trials is said by the rule response_demand. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | Only the tone's side is relevant; no distractor or irrelevant feature is described. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Behavioral paradigm: "Participants heard a 100ms long, 500 Hz sine wave tone cuing a response (the go signal) every 4 s."<br>The go tone comes every 4 s; nothing announces it or the chance of a stop signal. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | The response depends on the present tone only. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-cancel-on-signal">cancel on signal</a> | cancel on signal | stated | Methods, Behavioral paradigm: "On one-third of trials, participants heard a second, 1500 Hz tone (the stop signal) presented in both ears"<br>Methods, Behavioral paradigm: "cuing patients to try to stop their response." |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-localize">localize</a>** | classify (differs) | stated | Methods, Behavioral paradigm: "(If the tone was presented in the left ear, the participants pressed the left button, and vice versa.)" |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Behavioral paradigm: "participants were instructed to respond with the button that indicated the side to which the tone was presented." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | fixed | inferred | One mapping of side to button is described for the whole task. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Behavioral paradigm: "Participants had 2 s to respond to the tone, after which the task proceeded to a 2 s inter-trial interval." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Methods, Behavioral paradigm: "Participants heard a 100ms long, 500 Hz sine wave tone cuing a response (the go signal) every 4 s."<br>Methods, Behavioral paradigm: "On one-third of trials, participants heard a second, 1500 Hz tone (the stop signal) presented in both ears"<br>A go tone on every trial; the stop signal is added on one third of them. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Behavioral paradigm: "two USB response buttons held in the hands"<br>Methods, Behavioral paradigm: "(If the tone was presented in the left ear, the participants pressed the left button, and vice versa.)"<br>One of two buttons is pressed for every go tone. A press that is cancelled is not counted, as in the catalog's Stop-Signal Task. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | open | stated | Methods, Behavioral paradigm: "two USB response buttons held in the hands"<br>Methods, Behavioral paradigm: "(If the tone was presented in the left ear, the participants pressed the left button, and vice versa.)" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Behavioral paradigm: "two USB response buttons held in the hands"<br>Methods, Behavioral paradigm: "(If the tone was presented in the left ear, the participants pressed the left button, and vice versa.)"<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Behavioral paradigm: "participants were instructed to respond with the button that indicated the side to which the tone was presented."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Behavioral paradigm: "To prevent proactive strategies, participants were instructed that it was equally important to (1) respond as fast as possible"<br>Methods, Behavioral paradigm: "try to cancel movements successfully when the stop-signal occurred."<br>Acknowledgements: "the patient participants for volunteering their time."<br>Neither instruction is put first, so this is not instructed_emphasis. No reward or payment is mentioned in the paper. |
| Phases | none | none | inferred | No learning or test phase; the pre-surgery practice is a shorter run of the same game and is listed under sessions. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual, auditory (differs) | stated | Methods, Behavioral paradigm: "Task stimuli were played through in-ear headphones"<br>No visual stimulus is described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>** | symbols, tones (differs) | stated | Methods, Behavioral paradigm: "Participants heard a 100ms long, 500 Hz sine wave tone cuing a response (the go signal) every 4 s."<br>Methods, Behavioral paradigm: "a second, 1500 Hz tone"<br>The go tone is a 500 Hz sine tone; the stop signal is a second, higher tone. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>** | headphones, keys or buttons, computer screen (differs) | stated | Methods, Behavioral paradigm: "Task stimuli were played through in-ear headphones"<br>Methods, Behavioral paradigm: "Participants responded using two USB response buttons held in the hands"<br>Two buttons held in the hands, which keys_or_buttons covers. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-adaptive-trials">adaptive trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials, adaptive trials (differs) | stated | Methods, Behavioral paradigm: "Participants heard a 100ms long, 500 Hz sine wave tone cuing a response (the go signal) every 4 s."<br>Methods, Behavioral paradigm: "was adjusted throughout the task to ideally converge on a stopping accuracy of 50%."<br>Methods, Behavioral paradigm: "Participants had 2 s to respond to the tone"<br>Methods, Behavioral paradigm: "Initial SSD was set to 250ms and adjusted in 50ms increments for each hand"<br>Methods, Behavioral paradigm: "subtracting 50ms following failed stops and adding 50ms following successful stops."<br>Methods, Behavioral paradigm: "a 100ms long, 500 Hz sine wave tone"<br>Fixed timing (a tone every 4 s) together with a stop-signal delay that adapts to performance. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a> | open (not compared) | inferred | Methods, Data collection procedure: "Between each block of the main task, the participants rested as needed and received feedback on their performance if necessary."<br>What the feedback was, and how often it was given, is not stated. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods, Data collection procedure: "Data collection for this study took place during awake bilateral DBS lead implantation surgery."<br>The task was done in the operating room during awake surgery to implant stimulation leads. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | inferred | Methods, Participants: "STN DBS patients had a diagnosis of idiopathic PD and thalamic DBS patients had a diagnosis of essential tremor."<br>Methods, Participants: "21 participants (nine female, mean age: 67 years, age range: 52–78)"<br>The ages (adults, older_adults) are stated; patients is inferred: the participants were patients, but the paper does not say the task was adapted for them. |

### Settings and material

**Material:** Two sine tones through in-ear headphones: a 500 Hz go tone in the left or the right ear and a 1500 Hz stop tone in both ears.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 1/3 | proportion of stop trials | stated | Methods, Behavioral paradigm: "On one-third of trials, participants heard a second, 1500 Hz tone (the stop signal)" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 4 blocks of 48 (16 stop each); practice 1 block of 30 (10 stop) | trials | stated | Methods, Data collection procedure: "The main task and recording block following macroelectrode lead placement included four blocks of 48 trials (16 stop)."<br>Methods, Behavioral paradigm: "The pre-surgical practice with the experiment consisted of one block of 30 trials (10 stop)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Every 4 s a 100 ms, 500 Hz tone sounds in the left or the right ear, in random order. | stated | Methods, Behavioral paradigm: "Participants heard a 100ms long, 500 Hz sine wave tone cuing a response (the go signal) every 4 s."<br>Methods, Behavioral paradigm: "Half of the go signals were presented in each ear (in random order)" |
| 2 | The patient presses the button in the hand on the same side, as fast as possible, within 2 s. | stated | Methods, Behavioral paradigm: "participants were instructed to respond with the button that indicated the side to which the tone was presented."<br>Methods, Behavioral paradigm: "Participants had 2 s to respond to the tone, after which the task proceeded to a 2 s inter-trial interval."<br>Methods, Behavioral paradigm: "participants were instructed that it was equally important to (1) respond as fast as possible" |
| 3 | On one trial in three a 1500 Hz tone sounds in both ears after a delay, and the patient tries to stop the press. | stated | Methods, Behavioral paradigm: "On one-third of trials, participants heard a second, 1500 Hz tone (the stop signal) presented in both ears" |
| 4 | The delay starts at 250 ms and, separately for each hand, shortens by 50 ms after a failed stop and lengthens by 50 ms after a successful stop. | stated | Methods, Behavioral paradigm: "Initial SSD was set to 250ms and adjusted in 50ms increments for each hand – subtracting 50ms following failed stops and adding 50ms following successful stops." |
| 5 | A 2 s interval follows the response window; between blocks the patient rests and is given feedback if needed. | stated | Methods, Behavioral paradigm: "Participants had 2 s to respond to the tone, after which the task proceeded to a 2 s inter-trial interval."<br>Methods, Behavioral paradigm: "Between each block of the main task, the participants rested as needed and received feedback on their performance if necessary." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Trial type: go, stop (one third) | stated | Methods, Behavioral paradigm: "On one-third of trials, participants heard a second, 1500 Hz tone (the stop signal) presented in both ears" |
| Go tone side: left ear, right ear | stated | Methods, Behavioral paradigm: "Half of the go signals were presented in each ear (in random order)" |
| Stop-signal delay: adjusted by staircase, per hand | stated | Methods, Behavioral paradigm: "Initial SSD was set to 250ms and adjusted in 50ms increments for each hand – subtracting 50ms following failed stops and adding 50ms following successful stops." |
| Recording site (between patients): STN (Parkinson's disease), thalamus (essential tremor) | stated | Methods, Participants: "STN DBS patients had a diagnosis of idiopathic PD and thalamic DBS patients had a diagnosis of essential tremor." |

| Measurement | Basis | Evidence |
|---|---|---|
| Stop-signal reaction time (integration method with go omission replacement) | stated | Methods, Statistical analysis, Behavioral analysis: "SSRT was calculated using the integration method with go omission replacement" |
| Go accuracy (wrong button or no response within 2 s counted as an error) | stated | Methods, Statistical analysis, Behavioral analysis: "Go trials were considered incorrect if participants pressed the wrong button or missed responding before the 2 s deadline." |
| Stop accuracy | stated | Methods, Statistical analysis, Behavioral analysis: "Mean accuracies for stop and go trials were extracted for each subject." |
| Go RT and failed-stop RT | stated | Methods, Statistical analysis, Behavioral analysis: "Mean RTs for failed stop and successful go trials were extracted for each subject" |
| Beta bursts in STN or thalamic LFP and in sensorimotor cortex strip recordings | stated | Methods, Local field potential recordings: "Local field potentials (LFPs) were recorded from the thalamus or STN using the four macroelectrode contacts on each DBS lead"<br>Methods, beta burst quantification: "β burst detection was performed using the same procedure as in Wessel, 2020 and Shin et al., 2017." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Title: "movement cancellation in humans"<br>Abstract: "Inhibitory commands across these networks are purportedly sent via transient, burst-like signals in the β frequency" |
| [Reactive control](../processes/inhibitory_control_and_conflict_monitoring.md#hed-reactive-control) | catalog | Methods, Behavioral paradigm: "To prevent proactive strategies"<br>The instruction was given to prevent proactive strategies, so stopping has to be reactive. |
| [Motor preparation](../processes/motor_preparation_timing_and_execution.md#hed-motor-preparation) | catalog |  |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | The go tone's side selects one of two hands. |

### Participants and recording

**Participants:** n = 21. Twenty-three adults undergoing awake bilateral DBS lead implantation at the University of Iowa Hospitals and Clinics; two excluded because they performed below chance (50%) on go trials or did not perform the main task correctly, leaving 21 (nine female, mean age 67, range 52 to 78): 9 STN patients with idiopathic Parkinson's disease, 11 thalamic patients with essential tremor, and one with both thalamic and STN leads. Dopaminergic medication was withheld for over 8 hr; sedation (dexmedetomidine) was stopped and patients were awake at least 30 min before recording. A block was excluded if go accuracy in it was below 60% or no stop trial was stopped; six of the 21 had one block of four excluded.

**Recorded:** LFP from the four contacts of each DBS lead (STN or thalamus), Subgaleal strip electrodes over sensorimotor cortex (4 to 8 contacts), Tucker-Davis Technologies system

### Notes

Not stated in what was read: any reward or payment; what the between-block feedback was and how often it was given ('if necessary'); the stop tone's duration and loudness; whether trial order beyond the random go side was constrained. The population facet records patients, but the paper does not say the task was adapted for them beyond being short. Diagnosis and medication state have no place in the facets and are kept in participants. The dataset events files carry only TDT epoc stores; trial-level behavior is in the Dryad sourcedata, which was not read. Timing: onset to onset 250 ms at the start, then adjusted in 50 ms steps per hand (minus 50 after a failed stop, plus 50 after a successful stop) (stop-signal delay); response deadline 2 s; between trials 2 s (after the 2 s response window; a go tone every 4 s); stimulus duration 100 ms (go tone).

## Go-only localizer (dataset label localizer)

The same tones as the main task without any stop signals: a short tone sounds in the left or the right ear and the patient presses the button on that side as fast as possible.

**In the study:** Run during surgery after the cortical strips were placed and before the DBS leads were implanted, to confirm the strip placement.

**In the dataset:** [nm000465](https://nemar.org/dataexplorer/detail?dataset_id=nm000465) `localizer`

### Relation to the catalog

**New task.** An auditory two-choice reaction time task (press on the side of the tone). The catalog has no plain choice reaction time task. Not hedtsk_stop_signal: its inclusion test requires stop signals, and the paper calls this 'purely a two-alternative forced-choice reaction time task' (so the automatic title match to the Stop-Signal Task that the old NEMAR task table made for this dataset, marked for review, is wrong). Not hedtsk_simon: the side is the relevant feature, not an irrelevant one. Not hedtsk_serial_reaction_time: no hidden sequence is described. Not hedtsk_psychomotor_vigilance: two choices, not a single detection response.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | stated | Methods, Data collection procedure: "it was purely a two-alternative forced-choice reaction time task."<br>Each tone calls for the press on its side under an instructed rule, and the answer depends only on the tone just heard, which is Respond based on rules. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Only the tone's side is relevant. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Results: "This short, 40-trial block was identical to the main stop-signal task but did not contain stop signals"<br>The main task has no cue, and the localizer is identical to it apart from the stop signals. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | The response depends on the present tone only. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | stated | Methods, Data collection procedure: "Participants performed a short, 40-trial version of the SST that did not include any stop-signals" |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-localize">localize</a> | inferred | Results: "identical to the main stop-signal task but did not contain stop signals"<br>The localizer is identical to the main task, whose rule is to press on the side of the ear the tone was played in. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | inferred | Identical to the main task, whose rule is instructed. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Identical to the main task. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Identical to the main task: a tone every 4 s, 2 s to respond. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | stated | Results: "it was a speeded two-choice response task"<br>Every trial calls for a press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Data collection procedure: "a two-alternative forced-choice reaction time task."<br>One of two answers is given to every item. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Data collection procedure: "a two-alternative forced-choice reaction time task." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Data collection procedure: "a two-alternative forced-choice reaction time task."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Data collection procedure: "a two-alternative forced-choice reaction time task."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Results: "This short, 40-trial block was identical to the main stop-signal task but did not contain stop signals (in other words, it was a speeded two-choice response task)"<br>Nothing is won or lost in the main task, whose drive is instructions_only; the localizer is identical to it apart from the stop signals. |
| Phases | none | inferred | A single short block. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | inferred | Identical to the main task, played through in-ear headphones. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a> | inferred | Identical to the main task: a 500 Hz go tone. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | inferred | Identical to the main task: in-ear headphones and two buttons held in the hands. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | inferred | Results, Averaged event-related spectral perturbation (ERSP) analysis: "This short, 40-trial block was identical to the main stop-signal task but did not contain stop signals"<br>Identical to the main task: a tone every 4 s. With no stop signals there is no staircase. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | stated | Methods, Data collection procedure: "During surgery, two recording sessions took place."<br>Done in the operating room during the same surgery as the stop-signal task. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | inferred | Methods, Participants: "STN DBS patients had a diagnosis of idiopathic PD and thalamic DBS patients had a diagnosis of essential tremor."<br>Methods, Participants: "21 participants (nine female, mean age: 67 years, age range: 52–78)"<br>Patients with Parkinson's disease or essential tremor, as in the main task. The ages are stated; patients is inferred, since the paper does not say the task was adapted for them. |

### Settings and material

**Material:** A 500 Hz sine tone through in-ear headphones, in the left or the right ear.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 | trials | stated | Methods, Data collection procedure: "Participants performed a short, 40-trial version of the SST that did not include any stop-signals" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A short 500 Hz tone sounds in the left or the right ear. | inferred | Results, Averaged event-related spectral perturbation (ERSP) analysis: "This short, 40-trial block was identical to the main stop-signal task but did not contain stop signals"<br>The tone is not described for the localizer itself; it is the main task's go tone. |
| 2 | The patient presses the button in the hand on the same side, as fast as possible. | inferred | Methods, Data collection procedure: "it was purely a two-alternative forced-choice reaction time task."<br>Results, Averaged event-related spectral perturbation (ERSP) analysis: "it was a speeded two-choice response task"<br>The side-to-button rule is that of the main task, to which the localizer is identical. |
| 3 | There are no stop signals; 40 trials. | stated | Methods, Data collection procedure: "Participants performed a short, 40-trial version of the SST that did not include any stop-signals" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Go tone side: left ear, right ear | inferred | Results, Averaged event-related spectral perturbation (ERSP) analysis: "This short, 40-trial block was identical to the main stop-signal task but did not contain stop signals"<br>The side of the tone is varied in the main task, to which the localizer is identical. |

| Measurement | Basis | Evidence |
|---|---|---|
| Sensorimotor cortex strip ERSP time-locked to the go tone (-100 to 1500 ms), checked by eye for beta suppression to confirm the strip placement | stated | Results, Averaged event-related spectral perturbation (ERSP) analysis: "event-related spectral perturbation (ERSP) was quantified from –100 preceding to 1500 ms following the go-signals in a go-only localizer task."<br>Methods, Analyzing local field potentials: "One of the researchers in the OR (DAD) visually checked these ERSP plots for a visible, circumscribed decrease in average β band amplitude" |
| Event-related spectral perturbation of the strip recordings (Results) | stated | Results, Averaged event-related spectral perturbation (ERSP) analysis: "To confirm accurate electrode placement over hand-related areas of SMC, event-related spectral perturbation (ERSP) was quantified" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Two-choice: the tone's side selects the hand. |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | coder | A speeded button press on every trial. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | The side of a tone must be heard. |

### Participants and recording

**Participants:** n = 21. The same patients as the main task. n is inferred: the paper reports the localizer outcome for the 21 analyzed participants (Methods, Analyzing local field potentials: 'Repositioning of one strip electrode was required in two of the 21 participants and repositioning of both was required in one participant.'), but does not say whether the two excluded participants did the localizer. From the dataset, not the paper: nm000465 has localizer recordings for some of the 23 subjects.

**Recorded:** Subgaleal strip electrodes over sensorimotor cortex (DBS leads not yet implanted), Tucker-Davis Technologies system

### Notes

Most of this entry is inferred from 'identical to the main stop-signal task but did not contain stop signals'; the localizer's own instructions, timing, deadline and feedback are not described. Its purpose is technical (checking electrode placement), which no field records. The catalog has no choice reaction time task to match; a catalog entry for a two-choice reaction time task would make this a base form. Timing: response deadline 2 s; stimulus duration 100 ms (go tone).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Stop-signal task (dataset label stopsignal): 5 differences from the base form of hedtsk_stop_signal
- Stop-signal task (dataset label stopsignal):   rule rule_asks: 'localize', catalog 'classify'
- Stop-signal task (dataset label stopsignal):   facet stimulus_modality: ['auditory'], catalog ['auditory', 'visual']
- Stop-signal task (dataset label stopsignal):   facet stimulus_type: ['tones'], catalog ['symbols', 'tones']
- Stop-signal task (dataset label stopsignal):   facet task_io_device: ['headphones', 'keys_or_buttons'], catalog ['computer_screen', 'headphones', 'keys_or_buttons']
- Stop-signal task (dataset label stopsignal):   facet trial_structure: ['adaptive_trials', 'deadline_trials', 'fixed_time_trials'], catalog ['adaptive_trials', 'fixed_time_trials']
- Go-only localizer (dataset label localizer): 1 answers are still `assumed`
