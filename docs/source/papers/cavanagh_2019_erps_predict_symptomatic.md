# Cavanagh et al. (2019)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Cavanagh, J. F., Wilson, J. K., Rieger, R. E., Gill, D., Broadway, J. M., Story Remer, J. H., Fratzke, V., Mayer, A. R., &amp; Quinn, D. K. (2019). ERPs predict symptomatic distress and recovery in sub-acute mild traumatic brain injury. Neuropsychologia, 132, 107125.

**Paper:** DOI [10.1016/j.neuropsychologia.2019.107125](https://doi.org/10.1016/j.neuropsychologia.2019.107125); [full text read](https://doi.org/10.1016/j.neuropsychologia.2019.107125)

**Datasets:** NEMAR [on003522](https://nemar.org/dataexplorer/detail?dataset_id=on003522); OpenNeuro [ds003522](https://openneuro.org/datasets/ds003522); NEMAR [on003523](https://nemar.org/dataexplorer/detail?dataset_id=on003523); OpenNeuro [ds003523](https://openneuro.org/datasets/ds003523)

**Model file:** `data/paper_models/cavanagh_2019_erps_predict_symptomatic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary figures S1-S3 (counts reported, clean epochs, ERPs by group); not available.
- **dataset readme on003522** (dataset file; full text, 2026-12-09): README.md of dataset on003522 (OpenNeuro ds003522).
- **dataset description on003522** (dataset file; full text, 2026-12-09): dataset_description.json of dataset on003522 (OpenNeuro ds003522).
- **participants on003522** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of dataset on003522: group, age and sex of 96 participants.
- **dataset readme on003523** (dataset file; full text, 2026-12-09): README.md of dataset on003523 (OpenNeuro ds003523), visual working memory.
- **dataset readme on005114** (dataset file; full text, 2026-12-09): README.md of dataset on005114 (OpenNeuro ds005114), DPX task.

**Tasks modeled:** Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball), Rest recording (dataset label ThreeStimAuditoryOddball)

## Session structure

**session 1 (sub-acute mTBI and controls).** 3-14 days after injury: injury interview (patients), demographic and neuropsychological tests, symptom questionnaires, and EEG with the auditory oddball task. The dataset adds a rest recording and, in separate datasets of the same samples, a visual working memory task and the DPX task.

**Order of the parts:** not stated. Materials and methods, 2.1 Experimental design: "Sub-acute mTBI and control participants were invited to three assessment sessions. Session 1 was from 3 to 14 days post-injury." Materials and methods, 2.1 Experimental design: "Injury history was assessed with a modified version of the Rivermead semi-structured interview" Materials and methods, 2.2 Questionnaires and neuropsychological assessments: "All participants completed demographic and neuropsychological assessments in their first session only. Symptom-related questionnaires were administered in each session (see Fig. 1), including the NSI, the Beck Depression Inventory (BDI), and the Frontal Systems Behavior scale (FrSBe)." Materials and methods, 2.2 Questionnaires and neuropsychological assessments: "Other assessments included the Test of Premorbid Functioning (TOPF), the Wechsler Adult Intelligence Scale (WAIS IV) digit span and coding, the Hopkins Verbal Learning Test-Revised (HVLT-R)." README.md, line 3: "Rest data is also included." (source: dataset readme on003522) README.md, line 3: "Visual working memory in control &amp; sub-acute mild TBI.   Mind wandering probes were inserted between trials." (source: dataset readme on003523) README.md, line 3: "Dot Probe Continuous Performance Task in control &amp; sub-acute mild TBI.   Published here: https://pubmed.ncbi.nlm.nih.gov/31368085/" (source: dataset readme on005114) The paper lists what was done in session 1 but not in what order; the rest, working memory and DPX recordings are known only from the dataset READMEs, which do not place them.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | modified Rivermead semi-structured interview on injury history | not modeled here | Sub-acute mTBI only. |
| 2 | demographic and neuropsychological tests: TOMM, TOPF, WAIS IV digit span and coding, HVLT-R | not modeled here | First session only. |
| 3 | symptom questionnaires: NSI, BDI, FrSBe | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Every session. |
| 4 | rest recording | modeled below: **Rest recording (dataset label ThreeStimAuditoryOddball)** | From the dataset README only; duration and position not known. |
| 5 | three-stimulus auditory oddball with silent counting | modeled below: **Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball)** | About 16 min with instructions. |
| 6 | visual working memory task with mind-wandering probes | not modeled here | Dataset on003523 only; not in the paper. |
| 7 | DPX cognitive control task | not modeled here | Dataset on005114 only; not in the paper. |

**session 2 and session 3 (sub-acute mTBI and controls).** About 2 months (1.5-3) and about 4 months (3-5) after session 1: symptom questionnaires and the oddball task again. The paper reports session 2 only, because of attrition by session 3.

**Order of the parts:** not stated. Materials and methods, 2.2 Questionnaires and neuropsychological assessments: "All participants completed demographic and neuropsychological assessments in their first session only. Symptom-related questionnaires were administered in each session (see Fig. 1), including the NSI, the Beck Depression Inventory (BDI), and the Frontal Systems Behavior scale (FrSBe)." Abstract: "Sub-acute (&lt;2 weeks) mTBI participants (N = 38) and healthy controls (N = 24) were assessed at an initial session as well as a two-month follow-up (sessions 1 and 2)." Materials and methods, 2.2 Questionnaires and neuropsychological assessments: "Due to this high attrition at the third time point, we only report on the first two sessions here." That the oddball task was repeated in session 2 is stated (ERPs are reported for session 2); its repetition in session 3 is inferred from the paper saying all data of the third time point are available.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | symptom questionnaires: NSI, BDI, FrSBe | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | three-stimulus auditory oddball with silent counting | modeled below: **Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball)** | - |

**single session (chronic TBI).** The pre-treatment session of a parallel treatment study: the same assessments and the oddball task, once.

**Order of the parts:** not stated. Materials and methods, 2.1 Experimental design: "Chronic TBI participants were taken from a parallel treatment study and we only report on their first (pre-treatment) session here." README.md, line 3: "For Chronic TBI, there was only one session for this study." (source: dataset readme on003522) The paper reports only this first session of the chronic participants; the dataset README says they had only one session for this study.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | demographic and neuropsychological tests and symptom questionnaires | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | rest recording | modeled below: **Rest recording (dataset label ThreeStimAuditoryOddball)** | From the dataset README only. |
| 3 | three-stimulus auditory oddball with silent counting | modeled below: **Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball)** | - |

## Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball)

Sounds play one at a time from loudspeakers: mostly low tones, now and then a high tone, and now and then an odd natural sound. The participant silently counts the high tones and ignores the rest; nothing is pressed.

**In the study:** The only task the paper reports; run in session 1 and session 2 for sub-acute mTBI and control participants and once for chronic TBI participants.

**In the dataset:** [on003522](https://nemar.org/dataexplorer/detail?dataset_id=on003522) `ThreeStimAuditoryOddball`

### Relation to the catalog

**Variant "Active Counting vs. Button-Press Response" of [Oddball Task](../tasks/hedtsk_oddball.md).** The silent count of the variant hedvar_oddball__active_counting_vs_button_press_response, in the version hedvar_oddball__three_stimulus_novelty_oddball, so no response device; the sounds are played from loudspeakers rather than headphones. As in the model of cavanagh_2016_identification_canonical_neural.

The model differs from that variant on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Each sound is judged against an instructed rule (high tone or not) and the targets are counted; the answer depends only on the present sound and the rule, which is Respond under a rule. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>The novel sounds are rare distractors to be ignored, but with no overt response they favour no response, and the catalog's three-stimulus variant does not code them as a competitor. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>No cue precedes the sounds; each sound is the stimulus itself. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Whether a sound is a target depends on its pitch alone; the running count is the report, not a reference the sound is compared with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a> | covert response | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Materials and methods, 2.3 Auditory oddball task: "This paradigm removes potential confounding influences of motor system activity and decision making on P3 amplitudes"<br>Targets are counted silently and no single sound is answered; the paper chose counting to remove motor activity from the P3. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a> | count | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)." |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>One instruction for the whole task; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and methods, 2.3 Auditory oddball task: "Participants completed 260 trials (184 standard, 38 targets, 38 novel) with a rest break between blocks."<br>Materials and methods, 2.3 Auditory oddball task: "A random inter-trial-interval was selected from a uniform distribution of"<br>The paper describes trials, each a 200-ms sound followed by a random 1000-1500 ms interval. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | stated | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>Targets were 15% of trials. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Materials and methods, 2.4 EEG recording and preprocessing: "There were no significant group differences in the number of oddball targets reported"<br>The total of a silent count, with no fixed set of values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | inferred | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Materials and methods, 2.4 EEG recording and preprocessing: "There were no significant group differences in the number of oddball targets reported"<br>No single sound is answered; the number of targets was reported, and the paper does not say after which stretch of sounds. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | A silent count of the high tones. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and methods, 2.1 Experimental design: "Participants were paid $20, $25, or $30/hr for participation in each respective session."<br>The hourly payment is for taking part in the session, not earned by performance, so it is not a motivator; nothing else is won or lost. |
| Phases | none | none | inferred | One run of trials split into blocks; no phase structure is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | auditory | stated | Materials and methods, 2.3 Auditory oddball task: "Sounds were played on stereo speakers." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a>** | tones (differs) | inferred | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>Introduction: "The P3a is elicited with novel distractor stimuli embedded in the stimulus sequence (e.g. a dog bark randomly embedded in the auditory stream of pure tones described above) and is thought to reflect the operations of the central nervous system orienting response"<br>Standards and targets are sinusoidal tones. The novels are sections of naturalistic sounds from the IADS set; the paper's example of a novel is a dog bark, so nonvocal_sounds is taken. The paper does not say whether any human vocal sounds of that set were used. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-loudspeaker">loudspeaker</a>** | headphones (differs) | stated | Materials and methods, 2.3 Auditory oddball task: "Sounds were played on stereo speakers."<br>Sounds came from stereo speakers. The count is not entered on any device, and the paper does not say how it was reported. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | inferred | Materials and methods, 2.3 Auditory oddball task: "A random inter-trial-interval was selected from a uniform distribution of"<br>Materials and methods, 2.3 Auditory oddball task: "1000–1500 ms. Sounds were played on stereo speakers."<br>With no response, each 200-ms sound is followed by a program-set random interval, so the program sets the pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Materials and methods, 2.1 Experimental design: "All participants were aged 18–55, were fluent in English"<br>Abstract: "Sub-acute (&lt;2 weeks) mTBI participants (N = 38) and healthy controls (N = 24) were assessed at an initial session as well as a two-month follow-up (sessions 1 and 2)."<br>Abstract: "We contrasted the initial assessment to a comparison group of participants with chronic symptomatology following brain injury (N = 23)."<br>Ages were 18 to 55 (group means 27 to 36, Table 1), which spans young_adults and adults. Two of the three groups are defined by a brain injury (sub-acute mild TBI and chronic mild or moderate TBI), so patients applies. |

### Settings and material

**Material:** 440-Hz standard tones, 660-Hz target tones and unique naturalistic novel sounds from the IADS set, 200 ms each, from stereo loudspeakers.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 15 targets; 15 novels; 70 standards | % of trials | stated | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 260 (184 standard, 38 target, 38 novel), in blocks with a rest break between | trials | stated | Materials and methods, 2.3 Auditory oddball task: "Participants completed 260 trials (184 standard, 38 targets, 38 novel) with a rest break between blocks."<br>The paper does not say how many blocks there were. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | tones 80; novels mean 65 (inter-quartile range 6.5) | dB | stated | Materials and methods, 2.3 Auditory oddball task: "All sounds were presented for 200 ms, tones were presented at 80 dB and naturalistic novel sounds had a mean of 65 dB" |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | standard 440; target 660 | Hz | stated | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>The pitch of the two sinusoidal tones, the feature that defines the target. |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 38 (each novel a unique sound section) | novel sounds | inferred | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>Materials and methods, 2.3 Auditory oddball task: "Participants completed 260 trials (184 standard, 38 targets, 38 novel) with a rest break between blocks."<br>Novels were unique sections of the sound set and there were 38 novel trials, so no novel repeats within a run. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 16, including instructions | min | stated | Materials and methods, 2.3 Auditory oddball task: "Including instructions, the task took about 16 min to complete." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to count the high tones and to ignore the low tones and the odd (weird) sounds. | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)." |
| 2 | Sounds play one at a time from stereo speakers, each for 200 ms, with a random gap of 1 to 1.5 s: mostly low tones, about one in seven a high tone, about one in seven a natural sound. | stated | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>Materials and methods, 2.3 Auditory oddball task: "All sounds were presented for 200 ms, tones were presented at 80 dB and naturalistic novel sounds had a mean of 65 dB"<br>Materials and methods, 2.3 Auditory oddball task: "A random inter-trial-interval was selected from a uniform distribution of"<br>Materials and methods, 2.3 Auditory oddball task: "1000–1500 ms. Sounds were played on stereo speakers." |
| 3 | The participant counts the high tones silently and presses nothing. | stated | Materials and methods, 2.3 Auditory oddball task: "Participants were instructed to count the targets (“high tones”) and ignore standards (“low tones”) and novels (“weird tones”)."<br>Materials and methods, 2.3 Auditory oddball task: "This paradigm removes potential confounding influences of motor system activity and decision making on P3 amplitudes" |
| 4 | There is a rest break between blocks; 260 sounds in all, about 16 minutes with instructions. | stated | Materials and methods, 2.3 Auditory oddball task: "Participants completed 260 trials (184 standard, 38 targets, 38 novel) with a rest break between blocks."<br>Materials and methods, 2.3 Auditory oddball task: "Including instructions, the task took about 16 min to complete." |
| 5 | The participant reports the number of high tones counted. | inferred | Materials and methods, 2.4 EEG recording and preprocessing: "There were no significant group differences in the number of oddball targets reported"<br>The paper analyses the number of targets reported, so a count was reported; when (after each block or at the end) and how are not stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Sound type: standard (440-Hz tone, 70%), target (660-Hz tone, 15%), novel (naturalistic sound, 15%) | stated | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)." |

| Measurement | Basis | Evidence |
|---|---|---|
| P3a: mean amplitude 300-450 ms at FCz to novel sounds | stated | Materials and methods, 2.4 EEG recording and preprocessing: "The P3a was defined as the average amplitude from 300 to 450 ms at FCz in the novelty condition, and the P3b was defined as the average amplitude from 400 to 700 ms at the Pz electrode in the target condition." |
| P3b: mean amplitude 400-700 ms at Pz to target tones | stated | Materials and methods, 2.4 EEG recording and preprocessing: "The P3a was defined as the average amplitude from 300 to 450 ms at FCz in the novelty condition, and the P3b was defined as the average amplitude from 400 to 700 ms at the Pz electrode in the target condition." |
| Number of targets reported (the count) | stated | Materials and methods, 2.4 EEG recording and preprocessing: "There were no significant group differences in the number of oddball targets reported" |
| sLORETA source estimates of the P3a and P3b windows, against the standard condition | stated | Materials and methods, 2.5 Source estimation: "The windows for novelty and target conditions were contrasted to the average over the 300" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Orienting](../processes/selective_and_sustained_attention.md#hed-orienting) | authors | Introduction: "The P3a is elicited with novel distractor stimuli embedded in the stimulus sequence (e.g. a dog bark randomly embedded in the auditory stream of pure tones described above) and is thought to reflect the operations of the central nervous system orienting response"<br>The authors take the P3a to novels as the orienting response. |
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Abstract: "The P3a and P3b components reflect bottom-up and top-down processes driving engagement with exogenous stimuli."<br>Bottom-up engagement with the novel sounds; also linked to the catalog task. |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | authors | Introduction: "The P3b is thought to reflect the top-down accumulation of evidence leading to cognitive categorization and context updating"<br>Context updating; also linked to the catalog task. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Introduction: "The P3b is thought to reflect the top-down accumulation of evidence leading to cognitive categorization and context updating" |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |
| [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention) | catalog |  |
| [Auditory tone discrimination](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-tone-discrimination) | coder | Materials and methods, 2.3 Auditory oddball task: "Standards were 440Hz sinusoidal tones (70% of trials), targets were 660 Hz sinusoidal tones (15% of trials) and novel distractors (15% of trials) were unique sections from a naturalistic sounds dataset (Bradley and Lang, 1999)."<br>Targets differ from standards only in pitch (660 against 440 Hz). |

### Participants and recording

**Participants:** n = 85. Session 1: 38 sub-acute mild TBI participants (12 female; 3-14 days after injury), 24 controls (11 female) and 23 chronic mild or moderate TBI participants (10 female); session 2: 30 sub-acute mTBI and 23 controls. Ages 18-55. The dataset participants.tsv lists 96 participants (44 mTBI, 27 controls, 25 chronic TBI).

**Recorded:** EEG (64 channels, Brain Vision), vertical EOG

### Game model limits

The novel sounds, the part of the task the P3a analysis rests on, are not a rule of the game: they show only in the stimulus types, the manipulation and the catalog variant, since competitor none is the closest answer for a distractor that favours no response. The list of answers says only that the count is given later; how and when it was reported is not stated in the paper.

### Notes

Not stated in the paper: how many blocks there were, when and how the count was reported, whether practice was given, whether the 1000-1500 ms interval runs from sound onset or offset, and which kinds of IADS sound were used as novels (nonvocal_sounds is inferred from the dog-bark example). The supplement (Figs. S1-S3) was not available. The idea of novel non-target deviants as a rule is candidate cand_census__respond_under_a_rule__novel_deviants; it was not proposed here because the catalog variant already covers it. Dataset files against the paper: on003522 participants.tsv (lines 2-97) lists 96 participants, 44 in group 0 (mTBI), 27 in group 1 (Control) and 25 in group 2 (Chronic TBI), where the paper reports 38, 24 and 23 at session 1 (one chronic participant removed for the TOMM; other exclusions are not described). The on003522 README (line 3) and dataset title (dataset_description.json line 2) say rest data are included; the paper does not mention a rest recording. dataset_description.json line 4 gives PMID 31228481, which is probably this paper but no source says so, so pmid is left empty. No existing model in data/paper_models/ links on003522, on003523 or on005114 (grep, 2026-12-09). Timing: stimulus duration 200 ms; between stimuli 1000-1500 ms, random from a uniform distribution.

## Rest recording (dataset label ThreeStimAuditoryOddball)

The participant rests while EEG is recorded. Known only from the dataset README and title, which say no more than that rest data are included.

**In the study:** A rest recording held in dataset on003522; the paper does not mention it. Modeled from the dataset files only.

**In the dataset:** [on003522](https://nemar.org/dataexplorer/detail?dataset_id=on003522) `ThreeStimAuditoryOddball`

### Relation to the catalog

**Unclear; compared with [Rest Task](../tasks/hedtsk_rest.md).** The README says only that rest data are included; the events files show eyes-open and eyes-closed periods interspersed (the NEMAR copy of on003522, seen 2026-12-10). Their duration and the instruction are not known, so whether this is the base form of the Rest task cannot be checked.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | README.md, line 3: "Rest data is also included." (source: dataset readme on003522)<br>dataset_description.json, line 2: ""Name": "EEG: Three-Stim Auditory Oddball and Rest in Acute and Chronic TBI"," (source: dataset description on003522)<br>A rest recording in an EEG session is instructed rest, which is Hold a state. That an instruction was given, and whether eyes were open or closed, is not stated in the sources read. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | assumed | README.md, line 3: "Rest data is also included." (source: dataset readme on003522)<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). A rest recording has no trials; the README gives no detail. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost in a rest recording; the sources say nothing about it. |
| Phases | none | none | assumed | No phases are described. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | inferred | Materials and methods, 2.1 Experimental design: "All participants were aged 18–55, were fluent in English"<br>Abstract: "Sub-acute (&lt;2 weeks) mTBI participants (N = 38) and healthy controls (N = 24) were assessed at an initial session as well as a two-month follow-up (sessions 1 and 2)."<br>Abstract: "We contrasted the initial assessment to a comparison group of participants with chronic symptomatology following brain injury (N = 23)."<br>README.md, line 3: "3 stimulus auditory oddball data in control, sub-acute mild TBI, and chronic TBI." (source: dataset readme on003522)<br>Taken to be the same participants as the oddball task, since the dataset holds both. Ages were 18 to 55 (group means 27 to 36, Table 1), which spans young_adults and adults. Two of the three groups are defined by a brain injury (sub-acute mild TBI and chronic mild or moderate TBI), so patients applies. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant rests while EEG is recorded. | stated | README.md, line 3: "Rest data is also included." (source: dataset readme on003522) |

| Measurement | Basis | Evidence |
|---|---|---|
| Resting EEG (no analysis reported) | inferred | README.md, line 3: "Rest data is also included." (source: dataset readme on003522)<br>The paper reports no analysis of the rest data. |

### Participants and recording

**Participants:** Not stated for the rest recording; presumably the participants of the oddball task (participants.tsv of on003522 lists 96).

**Recorded:** EEG

### Notes

The paper does not mention a rest recording. This entry is modeled from the dataset files only, by the rule decided on 2026-12-09 for a rest recording that only the dataset describes; every answer of this entry rests on the dataset files. The on003522 README says only that rest data are included: the duration of the periods, the instruction, and where the periods fall in the session are not stated. The README of the related dataset on003490 (same oddball task, Parkinson's sample) describes instructed one-minute eyes-open and eyes-closed spans before the task; that this dataset followed the same protocol is a guess and is not used as evidence. That the rest data are in the ThreeStimAuditoryOddball files is confirmed: The events.tsv files of the NEMAR copy of the dataset (on003522) carry the oddball label and hold eyes-open and eyes-closed rest periods interspersed (seen 2026-12-10).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball): 1 answers are still `assumed`
- Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball): 2 differences from hedvar_oddball__active_counting_vs_button_press_response
- Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball):   facet stimulus_type: ['nonvocal_sounds', 'tones'], catalog ['tones']
- Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball):   facet task_io_device: ['loudspeaker'], catalog ['headphones']
- Rest recording (dataset label ThreeStimAuditoryOddball): 3 answers are still `assumed`
- Rest recording (dataset label ThreeStimAuditoryOddball): 0 differences from the base form of hedtsk_rest
