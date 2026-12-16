# Mathewson et al. (2009)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Mathewson, K. E., Gratton, G., Fabiani, M., Beck, D. M., &amp; Ro, T. (2009). To see or not to see: Prestimulus alpha phase predicts visual awareness. The Journal of Neuroscience, 29(9), 2725-2732.

**Paper:** DOI [10.1523/JNEUROSCI.3963-08.2009](https://doi.org/10.1523/JNEUROSCI.3963-08.2009); [full text read](https://doi.org/10.1523/JNEUROSCI.3963-08.2009)

**Model file:** `data/paper_models/mathewson_2009_prestimulus_alpha_phase.json` (template version 0.7)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF. The paper has no supplement.

## Session structure

**recording session.** One EEG session: visual and verbal instructions, a practice block of 40 trials, then 16 blocks of 72 trials of the masking task with short rest breaks between blocks whose length the participant controls.

**Order of the parts:** fixed. Methods, Stimuli and procedures: "Subjects were given both visual and verbal instructions and performed a practice block consisting of 40 trials before the 16 experimental blocks began." Methods, Stimuli and procedures: "Each subject completed 16 blocks, each con-" Methods, Stimuli and procedures: "Short rest breaks, the dura-" Methods, Stimuli and procedures: "were given between blocks." The practice block comes before the experimental blocks; the rest breaks fall between blocks. There is one task, so no order of tasks is set.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | instructions and practice block | not modeled here | 40 practice trials of the same task, after visual and verbal instructions. |
| 2 | metacontrast masking task | modeled below: **Metacontrast masking target detection** | 16 blocks of 72 trials (1152 trials). |
| 3 | rest breaks between blocks | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | Short breaks between the 16 blocks; the participant decides how long. No EEG analysis of them is reported. |

## Metacontrast masking target detection

A fixation cross appears, then a blank screen, then a brief dark gray disk followed by a dark gray ring around where the disk was; on some trials the disk or the ring is left out. The participant presses one of two buttons to say whether they saw the disk; there is no feedback.

**In the study:** The only experiment and the only task of the paper.

### Relation to the catalog

**Base form of [Sensory Masking Task](../tasks/hedtsk_sensory_masking.md).** The procedure is the catalog's base form (metacontrast detection with prestimulus alpha analysis; this paper is among its references). The one computed difference is that mask-only and target-only trials are mixed at random with the masked trials, which the model lists as interleaved_trials and the catalog's base form does not. Mask presence is one of the catalog task's manipulations, so no variant is proposed.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>On each trial the participant applies the instructed rule (report whether the target was seen) to the stimulus in front of them; nothing studied earlier is needed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-noise-or-mask">noise or mask</a> | noise or mask | stated | Methods, Stimuli and procedures: "The dark gray target disk was then centrally presented for 11.7 ms with a 47.0 ms interstimulus interval (ISI) before the dark gray annulus mask appeared for 23.4 ms"<br>Abstract: "in a metacontrast masking paradigm"<br>A metacontrast annulus mask follows the target disk and reduces its visibility. On a quarter of the trials (target-only) the mask is left out; the value describes the main target-plus-mask trials. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Introduction: "the ERPs elicited by a fixation cross signaling the beginning of each trial"<br>Discussion: "there is no reason to expect that increased processing of the fixation cross itself, which is not predictive of target presence"<br>The fixation cross opens every trial at a fixed time before the target and carries no information about whether a target will come; a fixation mark that opens a trial counts as part of the trial, so no cue is coded. Its fixed lead time is recorded as a setting. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>The report depends only on the current display. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | always respond | stated | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>Methods, Stimuli and procedures: "Responses were made on an E-prime button box (1, detected; 5, undetected)"<br>Methods, Stimuli and procedures: "On average, subjects failed to respond on 1% of trials, which were excluded from further analysis."<br>A seen or not-seen button press is made on every trial, including trials with no target; the 1% of trials with no response were discarded. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a> | detect | stated | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>The participant says whether the target was seen; on mask-only trials there is no target, so the report is a yes-no detection. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Stimuli and procedures: "Subjects were given both visual and verbal instructions and performed a practice block consisting of 40 trials before the 16 experimental blocks began."<br>The participant was told what to report. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>The same report is asked on every trial of every block. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Stimuli and procedures: "Each trial began with a black fixation cross presented at the center of the monitor for 247 ms."<br>Each trial starts with its own fixation cross and ends with the response window. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>The target appears on three quarters of the trials (target-plus-mask and target-only) and a response is called for on all of them, so the target is not rare. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Stimuli and procedures: "subjects received no feedback regarding their accuracy."<br>The paper mentions no reward, payment or instructed emphasis on speed or accuracy, and there was no feedback; the participant reports because asked to. |
| Phases | none | none | inferred | Methods, Stimuli and procedures: "Subjects were given both visual and verbal instructions and performed a practice block consisting of 40 trials before the 16 experimental blocks began."<br>The practice block is the same task before the experimental blocks and is recorded in the session, not as a phase; nothing is learned and then tested. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Stimuli and procedures: "The dark gray target disk was then centrally presented for 11.7 ms with a 47.0 ms interstimulus interval (ISI) before the dark gray annulus mask appeared for 23.4 ms" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a> | shapes | stated | Methods, Stimuli and procedures: "The dark gray target disk was then centrally presented for 11.7 ms with a 47.0 ms interstimulus interval (ISI) before the dark gray annulus mask appeared for 23.4 ms"<br>The target is a disk and the mask an annulus, simple geometric forms. The fixation cross is left out as a fixation mark. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Stimuli and procedures: "fortably seated 57 cm away from and at eye level with a 20-inch Sony Trinitron CRT monitor, with a refresh rate of 85 Hz."<br>Methods, Stimuli and procedures: "Responses were made on an E-prime button box (1, detected; 5, undetected)"<br>A CRT monitor shows the stimuli and a response box takes the button presses. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | stated | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>Methods, Stimuli and procedures: "Trial types were ran-"<br>Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>Methods, Stimuli and procedures: "On average, subjects failed to respond on 1% of trials, which were excluded from further analysis."<br>Methods, Stimuli and procedures: "these timings represent multiples of 11.7 ms, which is the duration of one frame at an 85Hz refresh rate"<br>The next trial begins 1500 ms after the mask whether or not a response was made, so the program sets the pace. The three trial types are mixed at random within blocks. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Subjects: "Eighteen subjects (13 females; age range 18 –30) gave informed consent"<br>Methods, Subjects: "Thus the behavioral and electrophysiological (EEG and ERP) data from 11 subjects (8 females; age range 18 –29) were considered."<br>Ages 18 to 30 (18 to 29 in the analyzed sample). |

### Settings and material

**Material:** A small dark gray disk shown at the center for one frame, followed after a blank by a dark gray annulus that surrounds the disk's location (metacontrast mask), on a light gray background, after a black fixation cross.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 50% target-plus-mask, 25% mask-only, 25% target-only | share of trials | stated | Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>Fig. 1 caption: "Note that on 25% of the trials the target was replaced with a blank screen to ... create a mask-only condition and on 25% of the trials the mask was replaced by a blank screen to create a target-only condition."<br>The design sets the share of each of the three trial types. |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.75 | share of trials with a target | inferred | Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>The target is shown on the target-plus-mask and the target-only trials. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 72 per block, 16 blocks (1152); practice block of 40 | trials | stated | Methods, Stimuli and procedures: "Each subject completed 16 blocks, each con-"<br>Methods, Stimuli and procedures: "sisting of 72 trials."<br>Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>Methods, Stimuli and procedures: "Subjects were given both visual and verbal instructions and performed a practice block consisting of 40 trials before the 16 experimental blocks began."<br>The block length of 72 is broken by the figure caption in the extracted text; 16 x 72 = 1152 agrees with the 576 + 288 + 288 trials given. |
| <a href="../tasks/vocabulary.html#setting-number-of-alternatives">number of alternatives</a> | 2 (detected, undetected) | buttons | stated | Methods, Stimuli and procedures: "Responses were made on an E-prime button box (1, detected; 5, undetected)" |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | detection rate between 10% and 90%; a false alarm rate of 85% excluded one subject | inclusion in the analysis | stated | Methods, Subjects: "Six subjects were not included in the analysis because their target detection rate was"<br>Methods, Subjects: "and thus did not have enough trials in one of the two critical conditions."<br>Methods, Subjects: "A seventh subject was excluded because of an extremely high false alarm rate (85%)."<br>Participants were kept for analysis only when their detection rate left enough detected and undetected trials; the criterion was applied after testing, not during it. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits 57 cm from a CRT monitor at eye level and is given visual and verbal instructions, then does a practice block of 40 trials. | stated | Methods, Stimuli and procedures: "fortably seated 57 cm away from and at eye level with a 20-inch Sony Trinitron CRT monitor, with a refresh rate of 85 Hz."<br>Methods, Stimuli and procedures: "Subjects were given both visual and verbal instructions and performed a practice block consisting of 40 trials before the 16 experimental blocks began." |
| 2 | A black fixation cross is shown at the center for 247 ms. | stated | Methods, Stimuli and procedures: "Each trial began with a black fixation cross presented at the center of the monitor for 247 ms." |
| 3 | The screen is blank for 400 ms. | stated | Methods, Stimuli and procedures: "The fixation cross was followed by a blank screen lasting 400 ms." |
| 4 | A dark gray disk is flashed at the center for 11.7 ms; 47 ms later a dark gray ring appears around its location for 23.4 ms. On a quarter of the trials the disk is replaced by a blank screen (mask only), and on another quarter the ring is (target only). | stated | Methods, Stimuli and procedures: "The dark gray target disk was then centrally presented for 11.7 ms with a 47.0 ms interstimulus interval (ISI) before the dark gray annulus mask appeared for 23.4 ms"<br>Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask."<br>Fig. 1 caption: "Note that on 25% of the trials the target was replaced with a blank screen to ... create a mask-only condition and on 25% of the trials the mask was replaced by a blank screen to create a target-only condition." |
| 5 | Within 1500 ms, before the next trial begins, the participant presses button 1 if they saw the disk and button 5 if they did not. No feedback is given. | stated | Methods, Stimuli and procedures: "Subjects then had 1500 ms before the next trial began, during which a response was made to indicate whether or not they had seen the target."<br>Methods, Stimuli and procedures: "Responses were made on an E-prime button box (1, detected; 5, undetected)"<br>Methods, Stimuli and procedures: "subjects received no feedback regarding their accuracy." |
| 6 | Sixteen blocks of 72 trials are run, with short rest breaks of the participant's choosing between blocks. | stated | Methods, Stimuli and procedures: "Each subject completed 16 blocks, each con-"<br>Methods, Stimuli and procedures: "Short rest breaks, the dura-"<br>Methods, Stimuli and procedures: "were given between blocks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Trial type: target plus mask (50%), mask only (25%), target only (25%), randomly intermixed | stated | Methods, Stimuli and procedures: "domly intermixed with the restriction that half of the trials (576) contained both the target and mask, whereas on one quarter of the trials (288) the masks appeared with a blank screen in place of the target and on the remaining quarter (288 trials) the target appeared with a blank screen in place of the mask." |
| Report on target-plus-mask trials: detected, undetected (sorted after the fact; stimuli are identical) | stated | Introduction: "Using constant stimulus parameters"<br>Methods, EEG and ERP recording and analysis: "Separate grand average waveforms were computed for detected and undetected target trials." |
| Prestimulus alpha (10 Hz at Pz) power and phase at target onset: quartiles or a median split of power, two opposite phase bins (sorted after the fact, not manipulated) | stated | Methods, alpha power and phase analysis: "A discrete Fourier Transform with no taper was applied to the raw EEG data from the 200 ms period preceding target onset for the detected and undetected trials at electrode Pz."<br>Methods, alpha power and phase analysis: "Both the power and the phase (in degrees) at a frequency of 10 Hz were extracted from the transformed data for each trial, condition, and subject." |

| Measurement | Basis | Evidence |
|---|---|---|
| Detection (hit) rate on target-plus-mask trials | stated | Results, Behavior: "The 11 subjects had an average detection rate of 70% on the target-plus-mask trials" |
| False alarm rate on mask-only trials | stated | Results, Behavior: "On the mask-only trials, the average false alarm rate was 14%" |
| Signal detection d' and criterion | stated | Results, Behavior: "Signal detection analyses yielded an average criterion of 0.51" |
| Change of detection within a block and dependence on the previous target-plus-mask trial | stated | Results, Behavior: "However, there was evidence of changes in performance within a block"<br>Results, Behavior: "We also analyzed the effect of previous trial type and accuracy on the target detection on subsequent trials." |
| ERPs to the fixation cross (P1, N1, P2) and to the target with the mask-only ERP subtracted (P1, N1, P2, P3), detected versus undetected | stated | Methods, EEG and ERP recording and analysis: "Separate grand average waveforms were computed for detected and undetected target trials."<br>Methods, EEG and ERP recording and analysis: "the mask-only average"<br>Methods, EEG and ERP recording and analysis: "was subtracted from each target-plus-mask average" |
| Power and phase of 10 Hz EEG at Pz in the 200 ms before target onset, related to detection | stated | Methods, alpha power and phase analysis: "A discrete Fourier Transform with no taper was applied to the raw EEG data from the 200 ms period preceding target onset for the detected and undetected trials at electrode Pz."<br>Methods, alpha power and phase analysis: "Both the power and the phase (in degrees) at a frequency of 10 Hz were extracted from the transformed data for each trial, condition, and subject." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Perceptual awareness](../processes/awareness_agency_and_metacognition.md#hed-perceptual-awareness) | authors | Abstract: "which directly influences the probability that an environmental stimulus will reach conscious awareness."<br>The paper's question is whether a masked target reaches visual awareness. |
| [Masking](../processes/awareness_agency_and_metacognition.md#hed-masking) | authors | Abstract: "in a metacontrast masking paradigm" |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Attentional awareness](../processes/awareness_agency_and_metacognition.md#hed-attentional-awareness) | catalog | Introduction: "Several studies have shown that both top-down (Ramachandran and Cobb, 1995; Tata, 2002; Boyer and Ro, 2007) and stimulus-driven (Shelley-Tremblay and Mack, 1999) attention play an important role in the effectiveness of visual masking."<br>The introduction ties masking effectiveness to attention; the catalog links the task to it. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Discussion: "presumably reflecting variations in brain states related to priming, vigilance, preparation, or levels of fatigue"<br>Results, Behavior: "However, there was evidence of changes in performance within a block"<br>Detection fell over the course of each block and the authors name vigilance and fatigue among the states that may explain it; the link is the coder's. |

### Participants and recording

**Participants:** n = 11. Eighteen subjects tested (13 females; age range 18-30); six excluded for a detection rate above 90% or below 10% and one for an 85% false alarm rate, leaving 11 analyzed (8 females; age range 18-29).

**Recorded:** EEG (21 channels, 10/20 layout, average mastoid reference), EOG (vertical and horizontal)

### Notes

The paper does not state payment, the wording of the instructions, any emphasis on speed or accuracy, the hand used to respond, the size and luminance of the disk and annulus (given only in Figure 1, which is not in the extracted text), or the length of the session. Stimulus parameters were the same for every participant: there was no staircase and no per-participant setting of contrast or SOA; instead participants whose detection was too high or too low were dropped after testing. The key comparisons are within participants, between trials on which the identical masked target was or was not seen. The 1500 ms response window is taken as the response deadline because the next trial began after it. Timing: stimulus duration 11.7 ms (target disk); 23.4 (annulus mask); 247 (fixation cross); between stimuli 47.0 ms (target offset to mask onset); 400 (fixation offset to target onset); onset to onset 58.7 ms (target to mask); 647 (fixation onset to target onset); response deadline 1500 ms after the mask; between trials 2147 ms (1500 from the mask to the next fixation cross, the cross for 247, then a blank screen for 400).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Metacontrast masking target detection: 1 answers are still `assumed`
- Metacontrast masking target detection: 1 differences from the base form of hedtsk_sensory_masking
- Metacontrast masking target detection:   facet trial_structure: ['deadline_trials', 'fixed_time_trials', 'interleaved_trials'], catalog ['fixed_time_trials']
