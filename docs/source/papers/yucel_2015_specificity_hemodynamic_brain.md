# Yücel et al. (2015)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Yücel, M. A., Aasted, C. M., Petkov, M. P., Borsook, D., Boas, D. A., &amp; Becerra, L. (2015). Specificity of hemodynamic brain responses to painful stimuli: a functional near-infrared spectroscopy study. Scientific Reports, 5, 9469.

**Paper:** DOI [10.1038/srep09469](https://doi.org/10.1038/srep09469); [full text read](https://doi.org/10.1038/srep09469)

**Datasets:** NEMAR [on005776](https://nemar.org/dataexplorer/detail?dataset_id=on005776); OpenNeuro [ds005776](https://openneuro.org/datasets/ds005776)

**Model file:** `data/paper_models/yucel_2015_specificity_hemodynamic_brain.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF. It has no supplement.
- **dataset description** (dataset file; full text, 2026-12-04): dataset_description.json of dataset on005776 (OpenNeuro ds005776): dataset name, authors, and the two papers to cite.
- **dataset metadata** (dataset file; full text, 2026-12-04): NEMAR metadata of dataset on005776 (.nemar/metadata.json): title, description and methods description.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv of dataset on005776: the list of participant ids, with no other columns.
- **companion paper** (other; not read): Yücel et al. (2015), Short separation regression improves statistical significance and better localizes the hemodynamic response obtained by near-infrared spectroscopy for tasks with differing autonomic responses, Neurophotonics 2(3), 035005. Named by the dataset as a second paper on the same data; it probably describes the thermal and finger-tapping runs. Not available.

**Tasks modeled:** Innocuous and noxious electrical stimulation of the left thumb, Pain rating of rising electrical stimulation (current setting)

## Session structure

**electrical stimulation session.** The session the paper describes: the participant first rates rising electrical stimulation of the left thumb to set a non-painful and a painful current, then receives 12 non-painful and 12 painful 5-s stimuli in random order during a 12.5-min fNIRS run; afterwards the optode positions are digitized.

**Order of the parts:** fixed. Methods, Subjects and Experimental Design: "Prior to the actual experiment, electrical stimulation was applied to each subject" Methods, Subjects and Experimental Design: "These current values were used in the actual experiment." Methods, Subjects and Experimental Design: "Following the NIRS acquisition, the 3D positions of the sources and detectors were obtained using a 3D digitizer (Polhemus Inc., VT)." The paper says the current setting comes before the experiment and the digitizing after it. It does not say how many stimulation runs each participant did; it speaks of a run. The 66 trials it counts across the 11 subjects is 6 per subject, which matches one three-minute epoch at 30 s per trial (the epoch its main comparisons use), so it need not conflict with 24 stimuli per run.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | setting the stimulus currents by pain rating | modeled below: **Pain rating of rising electrical stimulation (current setting)** | Before the fNIRS run. |
| 2 | electrical stimulation run | modeled below: **Innocuous and noxious electrical stimulation of the left thumb** | 12.5 min; number of runs per participant not stated. |
| 3 | 3D digitizing of the optode positions | not modeled here | After the fNIRS acquisition; not a task for the participant. |

**other runs named only by the dataset.** The dataset is named and described as holding responses to thermal painful stimuli and to finger tapping as well as to electrical stimuli. The paper does not mention either, so they are not modeled; where they fall relative to the electrical run is unknown.

**Order of the parts:** not stated. Name: "Electrical_Thermal_FingerTapping_2015" (source: dataset description) description: "A functional near-infrared spectroscopy (fNIRS) dataset of hemodynamic brain responses to electrical and thermal painful stimuli and to a finger-tapping task." (source: dataset metadata) Only the dataset names these runs; their details are probably in the companion Neurophotonics paper, which was not read. Whether they were recorded in the same session as the electrical run is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | thermal painful stimulation | not modeled here | Named only by the dataset; no catalog task for receiving somatic stimuli. |
| 2 | finger tapping | not modeled here; catalog task [Rhythmic Movement Task](../tasks/hedtsk_rhythmic_movement.md) | Named only by the dataset; form not described. |

## Innocuous and noxious electrical stimulation of the left thumb

Electrodes on the left thumb deliver 5-second trains of 5 Hz electrical current, half at a level the participant earlier rated 3 of 10 (not painful) and half at a level rated 7 of 10 (painful), in random order with 25 s of rest after each. No response is described: the participant receives the stimuli while fNIRS records over the sensorimotor and frontal cortex.

**In the study:** The only task the paper analyzes: the fNIRS run of electrical stimuli.

**In the dataset:** [on005776](https://nemar.org/dataexplorer/detail?dataset_id=on005776) `Electrical`

### Relation to the catalog

**New task.** The catalog has no task in which the participant only receives painful and non-painful somatic stimuli. The nearest in kind are other experience_passively tasks with other stimuli; hedtsk_pavlovian_conditioning uses shocks but as an outcome to be learned.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Subjects and Experimental Design: "During the actual experiment, randomized innocuous and noxious electrical stimuli at 5 Hz were applied by a neurometer (Neurotron Inc. Baltimore, MD). Each stimulus lasted 5 seconds, followed by a 25 second rest."<br>Abstract: "Here we used functional NIRS to evaluate brain activation to an innocuous and a noxious electrical stimulus on healthy human subjects"<br>Stimuli are applied to the participant and the measure is the hemodynamic response to them. The methods describe no judgment, choice or response during the run, so the participant only receives what is presented. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | assumed | The paper does not say what participants were told to do during the run. The default is taken; none (no instruction) is as likely. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | inferred | Methods, Subjects and Experimental Design: "Each run lasted 12.5 minutes and consisted of 12 innocuous and 12 noxious stimuli which were randomly ordered (Figure 7, panel C)."<br>Half of the stimuli are set to a pain rating of 7 of 10; they come in a random order fixed in advance, whatever the participant does. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-loss">loss</a> | inferred | The only outcome delivered is an unpleasant (painful) or a neutral stimulus; nothing is gained. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-nothing">nothing</a> | inferred | The stimuli follow a random schedule, not anything the participant does. |
| Motivator: *What is the outcome?* | <a href="../tasks/vocabulary.html#motivator-what-aversive">aversive</a> | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject."<br>The noxious stimulus is an electrical current rated 7 of 10 for pain. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | stated | Methods, Subjects and Experimental Design: "These current values were used in the actual experiment."<br>The stimuli are really delivered. |
| Phases | none | inferred | The run is one phase. The current setting before it is modeled as its own task; the vocabulary's calibration phase means a recording used to set up a decoder, which is not what happens here. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-somatic">somatic</a> | stated | Methods, Subjects and Experimental Design: "randomized innocuous and noxious electrical stimuli at 5 Hz were applied by a neurometer"<br>Electrical stimulation and pain are somatic in the vocabulary's definition. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pain">pain</a> | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject."<br>An electric current on the skin; the noxious level is meant to hurt. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | Methods, Subjects and Experimental Design: "randomized innocuous and noxious electrical stimuli at 5 Hz were applied by a neurometer (Neurotron Inc. Baltimore, MD)."<br>The task is delivered by an electrical stimulator with electrodes on the thumb, a stimulator, and no response is collected. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | stated | Methods, Subjects and Experimental Design: "Each stimulus lasted 5 seconds, followed by a 25 second rest. Each run lasted 12.5 minutes and consisted of 12 innocuous and 12 noxious stimuli which were randomly ordered (Figure 7, panel C)."<br>A fixed 5-s stimulus and 25-s rest; the two intensities are mixed in random order within the run. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Subjects and Experimental Design: "Eleven healthy subjects were included in the study (right handed, male, 28 6 5 (mean 6 std) years old)."<br>The extracted text reads as a mean age of 28 with a standard deviation of 5, which spans the young-adult and adult ranges. |

### Settings and material

**Material:** Trains of 5 Hz electrical current, 5 s long, delivered through electrodes on the left thumb by a Neurometer stimulator at two individually set intensities, one non-painful and one painful.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | the current each participant rated 3/10 (innocuous) and 7/10 (noxious) for pain | mA, set per participant | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject."<br>Methods, Subjects and Experimental Design: "These current values were used in the actual experiment."<br>The currents themselves are not reported. |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 5 | Hz | stated | Methods, Subjects and Experimental Design: "randomized innocuous and noxious electrical stimuli at 5 Hz were applied by a neurometer" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 24 per run (12 innocuous, 12 noxious) | stimuli | stated | Methods, Subjects and Experimental Design: "Each run lasted 12.5 minutes and consisted of 12 innocuous and 12 noxious stimuli" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 12.5 | min per run | stated | Methods, Subjects and Experimental Design: "Each run lasted 12.5 minutes" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Electrodes are placed on the participant's left thumb. | inferred | Fig. 1 caption: "Localized hemodynamic response to left thumb innocuous and noxious electrical stimuli."<br>Methods, Subjects and Experimental Design: "left thumb through electrodes with a 5 Hz electrical stimulator"<br>The methods say electrodes on the left thumb for the current setting; the figure captions place the experiment's stimuli on the left thumb too. |
| 2 | A 5 Hz electrical stimulus is applied for 5 s, at either the non-painful (3/10) or the painful (7/10) current. | stated | Methods, Subjects and Experimental Design: "During the actual experiment, randomized innocuous and noxious electrical stimuli at 5 Hz were applied by a neurometer (Neurotron Inc. Baltimore, MD). Each stimulus lasted 5 seconds" |
| 3 | 25 s of rest follow each stimulus. | stated | Methods, Subjects and Experimental Design: "Each stimulus lasted 5 seconds, followed by a 25 second rest." |
| 4 | 12 non-painful and 12 painful stimuli come in random order over a 12.5-min run. | stated | Methods, Subjects and Experimental Design: "Each run lasted 12.5 minutes and consisted of 12 innocuous and 12 noxious stimuli which were randomly ordered (Figure 7, panel C)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulus intensity: innocuous (rated 3/10), noxious (rated 7/10) | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject." |
| Time in the run: first, second, third, fourth three-minute epoch (to test habituation) | inferred | Results, Habituation: "We have performed a similar analysis to compare the 1st three minute epoch to the 3rd and 4th three minute epochs."<br>Not set by the design but used as a factor in the analysis; 6-, 3- and 2-min epochs were tried and 3-min epochs were used. |

| Measurement | Basis | Evidence |
|---|---|---|
| Changes in HbO, HbR and HbT concentration over contralateral and ipsilateral sensorimotor channels, averaged 4-6 s after stimulus onset | stated | Results, Specificity of the Nociceptive Responses: "Figure 1 shows the group averaged (n 5 11) changes in HbO, HbR and HbT concentrations in response to innocuous and noxious electrical stimuli."<br>Results, Specificity of the Nociceptive Responses: "We have chosen this time range since our stimulus lasts 5 seconds and we expect to see the peak response around 5 seconds." |
| Changes in HbO and HbR over frontal channels (superior and middle frontal gyrus), 4-6 s and 10-14 s after onset | stated | Results, Specificity of the Nociceptive Responses: "The channels used for frontal region analysis cover the superior frontal gyrus and middle frontal gyrus" |
| Habituation: the response in later three-minute epochs compared with the first | stated | Results, Habituation: "The changes in HbO and HbR in response to noxious stimuli significantly decreased in the second three minutes as compared to the first three minutes of the experiment" |
| Superficial (skin) response at short-separation channels | stated | Results, Sympathetic Skin Response vs. Brain Response: "This result shows that the pain stimuli trigger both a sympathetic skin response, as revealed by the short-separation responses seen in Figure 6, as well as a brain response (Figure 1)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | authors | Introduction: "a NIRS signal will be observed in the primary somatosensory cortex (S1) contralateral to the stimulus"<br>The authors hypothesize and test a response of the primary somatosensory cortex to nociceptive and non-nociceptive stimulation. Pain perception itself has no process id in the catalog. |

### Participants and recording

**Participants:** n = 11. Eleven healthy right-handed men, 28 +/- 5 years old (mean +/- SD); excluded were those with neurological trauma or psychiatric disorders, or unable to keep the head still.

**Recorded:** fNIRS (TechEn CW6, 690 and 830 nm; 11 sources, 16 long-separation detectors at about 3 cm and 11 short-separation detectors at about 8 mm, over somatosensory, motor and frontal cortex)

### Notes

Not stated in the paper: what participants were told to do or attend to during the run, whether they rated the stimuli afterwards, whether eyes were open, the actual currents, how many runs each participant did (the paper counts 66 trials across the 11 subjects, 6 per subject, which matches one three-minute epoch at 30 s per trial rather than the 24 stimuli of a whole run; the paper does not say which trials these are), and payment. Dataset differences: dataset_description.json line 2 names the dataset Electrical_Thermal_FingerTapping_2015 and .nemar/metadata.json lines 5-6 describe responses to electrical and thermal painful stimuli and to a finger-tapping task (line 6: finger-tapping tasks with thermal and electrical stimulation); the paper describes electrical stimulation only. dataset_description.json line 7 lists Juliette Selb as an author, who is an author of the companion Neurophotonics paper, not of this one. participants.tsv lists 11 participants, as the paper does. Timing: stimulus duration 5 s; between stimuli 25 s.

## Pain rating of rising electrical stimulation (current setting)

Electrical stimulation of the left thumb starts at 0.7 mA and is raised in 0.05 mA steps; the participant says when it reaches a pain level of 3 and then of 7 on a 0 to 10 scale. The two currents are used in the experiment.

**In the study:** Before the fNIRS run, to set the two currents used in it.

### Relation to the catalog

**New task.** A pain-threshold procedure (ascending method of limits with pain ratings). The catalog has no task for setting stimulus intensity by self-report. Recoded 2026-12-17 from report_on_self to assess_own_state; the relation is still new_task. Recoded 2026-12-18 from assess_own_state to respond_to_rule with rule_asks estimate (provisional); the relation is still new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>The current is raised step by step and the participant says when the stimulus reaches pain level 3 and then level 7 on a 0 to 10 scale. The stimulation is delivered by the experimenter and the instructed judgment is applied to the stimulation, so the game is Respond under a rule, and the judgment is of a magnitude, so the rule asks the participant to estimate. Provisional ruling of 2026-12-18: a rating of the sensation caused by a stimulus delivered on that trial (how painful, how loud, how bright, how visible) is an estimate; Assess your own state is for a state not tied to one delivered stimulus. The paper words the answer as a judgment of the stimulus (when the electrical stimulus reaches a pain level). From 2026-12-17 to 2026-12-18 the entry was coded Assess your own state. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Nothing competes with the judgment. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Nothing is said to come before a step of the current. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>The levels to report, 3 and 7, are given by instruction; nothing presented earlier is held for comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a> (nearest value) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The participant says nothing while the current is below the level and reports once when the level is reached. withhold_on_some is the nearest value: its steps without a response are not a kind of stimulus that calls for holding back, they are the part of a rising series before the level. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-estimate">estimate</a> | stated | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>The participant judges how painful the stimulation is, a magnitude of the sensation the stimulation causes, and says when that magnitude reaches 3 and then 7 of 10. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The participant is told which levels to report. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>The same judgment is asked throughout; only the level to report changes, from 3 to 7. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | assumed | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Each increment of 0.05 mA is taken as a trial. The paper does not say whether the stimulation ran without a break while the current was raised; if so, continuous would be the value. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The step that calls for the report, the one at which the level is reached, comes once in each rising series of steps. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>At each step of the current the participant says that the level is reached or says nothing. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Reached or not yet. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The current is raised step by step, and each step can be the one that is reported. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale."<br>The participant has to know the two levels before the current is raised. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Reported once for pain level 3 and once for level 7, on a scale from 0 to 10. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>A painful stimulus is delivered in the task. A delivered painful stimulus is an aversive outcome earned by nothing, whether the stimulus is only received, rated or judged (provisional, 2026-12-24). The paper names no reward or penalty beyond the stimulus. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-loss">loss</a> | inferred | The only thing delivered is unpleasant; nothing is gained. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-nothing">nothing</a> | inferred | The current rises in fixed steps; the report does not bring on or avoid a stimulus. |
| Motivator: *What is the outcome?* | <a href="../tasks/vocabulary.html#motivator-what-aversive">aversive</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The stimulus is painful. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | inferred | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>The stimuli are really delivered. |
| Phases | none | inferred | One ascending series; no phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-somatic">somatic</a> | stated | Methods, Subjects and Experimental Design: "left thumb through electrodes with a 5 Hz electrical stimulator (Neurometer CPT, Neurotron, Baltimore, MD)" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pain">pain</a> | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject."<br>The current is raised until it hurts at a rating of 7. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | Methods, Subjects and Experimental Design: "left thumb through electrodes with a 5 Hz electrical stimulator (Neurometer CPT, Neurotron, Baltimore, MD)"<br>The stimulus comes from an electrical stimulator with electrodes on the thumb, a stimulator. How the participant gave the rating (aloud, by button) is not stated. |
| Facet: Trial structure | no value fits | stated | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments"<br>An ascending series in fixed steps until the participant reports a level (method of limits). adaptive_trials is for difficulty that tracks performance in a staircase, which this is not. See not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Subjects and Experimental Design: "Eleven healthy subjects were included in the study (right handed, male, 28 6 5 (mean 6 std) years old)."<br>Mean age 28, SD 5, as the extracted text reads. |

### Settings and material

**Material:** 5 Hz electrical stimulation of the left thumb through electrodes, rising from 0.7 mA in 0.05 mA steps; pain rated on a 0 to 10 scale.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | from 0.7, in steps of 0.05 | mA | stated | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments" |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 5 | Hz | stated | Methods, Subjects and Experimental Design: "left thumb through electrodes with a 5 Hz electrical stimulator" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Electrodes on the left thumb deliver 5 Hz stimulation, starting at 0.7 mA. | stated | Methods, Subjects and Experimental Design: "left thumb through electrodes with a 5 Hz electrical stimulator (Neurometer CPT, Neurotron, Baltimore, MD)"<br>Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA)" |
| 2 | The current is raised in 0.05 mA steps. | stated | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments" |
| 3 | The participant says when the stimulation reaches a pain level of 3, and then of 7, on a 0 to 10 scale. | stated | Methods, Subjects and Experimental Design: "while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3"<br>Methods, Subjects and Experimental Design: "(innocuous) and 7 (noxious) on a 0 to 10 scale." |
| 4 | The two currents are kept for the experiment. | stated | Methods, Subjects and Experimental Design: "These current values were used in the actual experiment." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Current: rising from 0.7 mA in 0.05 mA steps | stated | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments" |

| Measurement | Basis | Evidence |
|---|---|---|
| The current at which the participant reports pain level 3 and pain level 7 | stated | Methods, Subjects and Experimental Design: "to determine current levels that elicited subjective ratings of 3/10 (innocuous) and 7/10 (noxious) from each subject." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Somatosensory perception](../processes/face_and_object_perception.md#hed-somatosensory-perception) | coder | The participant judges the strength of a somatic stimulus. |

### Participants and recording

**Participants:** n = 11. The same eleven healthy right-handed men, 28 +/- 5 years old.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet trial_structure | `ascending_series` | Stimulus intensity is stepped in one direction in fixed steps until the participant reports a set level (method of limits); differs from a staircase, which reverses with the responses. | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments" |
| rule response_demand | `respond_when_level_reached` | The player gives one response at the moment a stimulus that is stepped or changing reaches a named level, and none before (ascending method of limits). Differs from withhold_on_some, where some stimuli call for a response and others for none by their kind. Another task in the class: a hearing threshold found by raising a tone until the listener reports hearing the tone. | Methods, Subjects and Experimental Design: "The electrical stimulus was increased from baseline (0.7 mA) by 0.05 mA increments, while the subjects were expected to specify when the electrical stimulus reaches to a pain level of 3" |

### Game model limits

The rule answers do not say that the current is raised in steps of 0.05 mA from 0.7 mA until the participant says that the stimulus reaches a pain level of 3 and then of 7, so that one report ends each rise; that is only in the procedure and the settings. The vocabulary has no trial structure for an ascending series (proposed value of the facet trial_structure: ascending_series) and no response demand for one report given when a rising stimulus reaches a named level (proposed value: respond_when_level_reached).

### Notes

Not stated: whether the stimulation was continuous or in trains while the current was raised, how the participant gave the rating, whether 3 and 7 were found in one series or two, whether the procedure was repeated, and whether fNIRS was recorded during it. Dataset differences: none beyond those noted for the stimulation run.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Innocuous and noxious electrical stimulation of the left thumb: 1 answers are still `assumed`
- Pain rating of rising electrical stimulation (current setting): 1 answers are still `assumed`
- Pain rating of rising electrical stimulation (current setting): 1 answers use the nearest value
- Pain rating of rising electrical stimulation (current setting): 1 answers have no value that fits
