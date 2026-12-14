# Hatlestad-Hall et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-10 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hatlestad-Hall, C., Rygvold, T. W., &amp; Andersson, S. (2022). BIDS-structured resting-state electroencephalography (EEG) data extracted from an experimental paradigm. Data in Brief, 45, 108647.

**Paper:** DOI [10.1016/j.dib.2022.108647](https://doi.org/10.1016/j.dib.2022.108647); [full text read](https://doi.org/10.1016/j.dib.2022.108647)

**Datasets:** NEMAR [on003775](https://nemar.org/dataexplorer/detail?dataset_id=on003775); OpenNeuro [ds003775](https://openneuro.org/datasets/ds003775)

**Model file:** `data/paper_models/hatlestad_hall_2022_bids_structured_resting.json` (template version 0.6)

**Sources:**

- **paper** (paper; full text, 2026-12-10): The published data descriptor (Data in Brief 2022); full text extracted from the PDF, page 1 of the PDF checked for the abstract.
- **dataset readme** (dataset file; full text, 2026-12-10): README.md of NEMAR dataset on003775 (OpenNeuro ds003775): the recordings, derived data and test scores.
- **dataset participants** (dataset file; full text, 2026-12-10): participants.tsv and participants.json of NEMAR dataset on003775: 111 rows with age, sex and the neuropsychological test scores.
- **dataset summary** (other; full text, 2026-12-10): dataset_description.json, CHANGES and the NEMAR metadata summary of dataset on003775; the mirror holds no subject folder, task sidecar or events file.

## Session structure

**first timepoint (t1).** One EEG session of the SRM experiment: three ERP paradigms, with four minutes of eyes-closed rest towards the end of the acquisition, about 45 minutes in; neuropsychological testing at the same timepoint.

**Order of the parts:** not stated. 2.2. Experimental protocol outline: "The complete EEG data acquisition included three experimental paradigms; a visual evoked potentials (VEP) paradigm, an auditory evoked potentials (AEP) paradigm, and a loudness-dependent AEP paradigm." 2.2. Experimental protocol outline: "The resting-state (eyes closed) EEG was acquired towards the end of the above-described data acquisition, approximately 45 minutes into the session." 2.4. Neuropsychological tests: "All subjects underwent neuropsychological testing at the ﬁrst timepoint." The rest segment is placed towards the end of the session's data acquisition, but the paper does not say that all three paradigms were finished before it, and does not give the order of the three paradigms, whether anything followed the rest segment, or when the neuropsychological tests were given relative to the EEG, so the order is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | visual evoked potentials (VEP) paradigm of the SRM experiment, EEG (not in the dataset) | not modeled here | Order among the three paradigms not stated; described in the paper's reference 10. |
| 2 | auditory evoked potentials (AEP) paradigm of the SRM experiment, EEG (not in the dataset) | not modeled here | Order among the three paradigms not stated; described in the paper's reference 10. |
| 3 | loudness-dependent auditory evoked potentials paradigm, EEG (not in the dataset) | not modeled here | Order among the three paradigms not stated. |
| 4 | eyes-closed rest, introduced by written instructions on the screen | modeled below: **Resting-state EEG with eyes closed, four minutes near the end of the SRM session (dataset files task-resteyesc in the paper)** | Four minutes, towards the end of the session, about 45 minutes in. |
| 5 | Rey Auditory Verbal Learning Test (scores in participants.tsv; not an EEG recording) | not modeled here; catalog task [Free Recall Task](../tasks/hedtsk_free_recall.md) | Given by a clinical psychologist at the first timepoint; when relative to the EEG is not stated. |
| 6 | WAIS-IV Digit Span, forward, backward and sequencing (scores in participants.tsv) | not modeled here; catalog task [Memory Span Task](../tasks/hedtsk_memory_span.md) | First timepoint; when relative to the EEG is not stated. |
| 7 | D-KEFS Trail Making Test (scores in participants.tsv) | not modeled here; catalog task [Trail Making Task](../tasks/hedtsk_trail_making.md) | First timepoint; when relative to the EEG is not stated. |
| 8 | D-KEFS Colour-Word Interference Test (scores in participants.tsv) | not modeled here; catalog task [Stroop Task](../tasks/hedtsk_stroop.md) | First timepoint; when relative to the EEG is not stated. |
| 9 | D-KEFS Verbal Fluency, phonemic, semantic and switching (scores in participants.tsv) | not modeled here; catalog task [Verbal Fluency Task](../tasks/hedtsk_verbal_fluency.md) | First timepoint; when relative to the EEG is not stated. |

**second timepoint (t2).** A second EEG recording for 42 of the 111 participants, 2-3 months after the first, from which a second four-minute eyes-closed rest segment was extracted.

**Order of the parts:** not stated. Specifications Table, Data format: "A subset of the subjects (n = 42) underwent a second EEG recording, 2-3 months after the initial." README.md, Introduction (lines 15-17): "of which a number underwent an additional EEG recording at a later date (the "t2" session)." (source: dataset readme) The paper says only that a second EEG recording was made; it does not say whether the ERP paradigms were run again before the rest segment, so only the rest segment is listed.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | eyes-closed rest, second recording | modeled below: **Resting-state EEG with eyes closed, four minutes near the end of the SRM session (dataset files task-resteyesc in the paper)** | Four minutes; 42 participants; whether the session repeated the full protocol is not stated. |

## Resting-state EEG with eyes closed, four minutes near the end of the SRM session (dataset files task-resteyesc in the paper)

After reading written instructions on the screen, the participant sits with eyes closed for about four minutes; nothing is shown or played and nothing is to be pressed.

**In the study:** SRM (sensory response modulation) ERP experiment, Department of Psychology, University of Oslo; first session for 111 participants, second session 2-3 months later for 42 of them.

**In the dataset:** [on003775](https://nemar.org/dataexplorer/detail?dataset_id=on003775) (no task label)

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated eyes-closed rest of four minutes, within the 3 to 10 minutes of the base form; recorded at the end of a longer ERP session, with healthy participants aged 17 to 71.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | stated | 2.2. Experimental protocol outline: "Please close your eyes, and remain seated with your eyes closed for approximately four minutes. You will not see any patterns, hear any sounds, nor do you have to press any buttons during this segment"<br>Specifications Table, Description of data collection: "111 participants underwent an experimental, non-invasive long-term potentiation-like stimulation paradigm including a segment of four minutes of resting-state (with eyes closed) recording, from which the current data were extracted."<br>The participant is told to close the eyes and stay seated with them closed for four minutes, and that nothing will be seen or heard and no button pressed. Keeping that state is the whole job, which is Hold a state; it is instructed rest, not Be observed, and no fixation mark is involved, so it is not Fixate. |
| Rule: *What is the player told to do with their attention while holding the state?* | <a href="../tasks/vocabulary.html#rule-hold-state-attention-instruction-none">none</a> (default) | none | inferred | The participant is given no instruction about where to direct attention or what to think, only to stay still with the eyes closed, open or on a target. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | 2.2. Experimental protocol outline: "Please close your eyes, and remain seated with your eyes closed for approximately four minutes. You will not see any patterns, hear any sounds, nor do you have to press any buttons during this segment"<br>The participant is only told what to do; nothing is won or lost, and the paper mentions no reward. |
| Phases | none | none | inferred | README.md, Introduction (lines 13-14): "Each datafile comprises four minutes of uninterrupted EEG acquired while the subjects were resting with their eyes closed." (source: dataset readme)<br>1.2. Subject directories and raw data: "all raw EEG ﬁles are of equal length and sample frequency"<br>Each recording is one uninterrupted four-minute eyes-closed segment with no parts within it. The written instruction that opens it is not a phase of the rest itself. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | continuous recording | stated | README.md, Introduction (lines 13-14): "Each datafile comprises four minutes of uninterrupted EEG acquired while the subjects were resting with their eyes closed." (source: dataset readme)<br>README.md, Raw data files (lines 33-34): "The files contain no events; the whole continuous segment is resting-state data." (source: dataset readme)<br>1.2. Subject directories and raw data: "all raw EEG ﬁles are of equal length and sample frequency"<br>One continuous four-minute recording with no trials or events. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | young adults (not compared) | stated | 2.1. Subjects: "111 healthy control subjects (mean age = 37.6 years; range = 1771; SD = 14.0)"<br>Healthy volunteers aged 17 to 71 (the extracted text prints the range as 1771), mean 37.6; participants.tsv has one participant aged 17 and six aged 65 or over, so adolescents, young adults, adults and older adults were all tested. No patient group. |

### Settings and material

**Material:** None: the participant sits with eyes closed; a written instruction on the screen opens the segment.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 4 | min (one uninterrupted eyes-closed segment) | stated | Specifications Table, Description of data collection: "111 participants underwent an experimental, non-invasive long-term potentiation-like stimulation paradigm including a segment of four minutes of resting-state (with eyes closed) recording, from which the current data were extracted."<br>README.md, Introduction (lines 13-14): "Each datafile comprises four minutes of uninterrupted EEG acquired while the subjects were resting with their eyes closed." (source: dataset readme) |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Towards the end of the EEG data acquisition of the session (visual, auditory and loudness-dependent auditory evoked potential paradigms), about 45 minutes in, written instructions on a 24-inch screen tell the participant to close the eyes and remain seated for about four minutes, and that nothing will be seen or heard and no button pressed. | stated | 2.2. Experimental protocol outline: "The resting-state (eyes closed) EEG was acquired towards the end of the above-described data acquisition, approximately 45 minutes into the session."<br>2.2. Experimental protocol outline: "The segment was introduced with standardised written introductions presented on a 24” LCD screen (BenQ, model ID: XL2420-B)."<br>2.2. Experimental protocol outline: "Please close your eyes, and remain seated with your eyes closed for approximately four minutes. You will not see any patterns, hear any sounds, nor do you have to press any buttons during this segment" |
| 2 | The participant sits with eyes closed in a dimly lit, sound-isolated room while four minutes of EEG are recorded without interruption, with the cap left in place from the earlier paradigms. | stated | Specifications Table, Description of data collection: "During acquisition, the participants were seated in a dimly lit room isolated from environmental noise."<br>2.3. EEG acquisition: "resting-state data were collected without interruption from the same recording sessions (no removal or modiﬁcation of the cap or individual electrodes)"<br>README.md, Introduction (lines 13-14): "Each datafile comprises four minutes of uninterrupted EEG acquired while the subjects were resting with their eyes closed." (source: dataset readme) |
| 3 | 42 of the participants repeat the recording in a second session 2-3 months later. | stated | Specifications Table, Data format: "A subset of the subjects (n = 42) underwent a second EEG recording, 2-3 months after the initial." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Session: first (t1, 111 participants) vs. second (t2, 42 participants, 2-3 months later) | stated | Specifications Table, Data format: "A subset of the subjects (n = 42) underwent a second EEG recording, 2-3 months after the initial."<br>Abstract: "allowing measurement stability to be assessed"<br>A repeat of the same recording for test-retest stability, as the abstract says; the task itself does not change. Eye state is not varied: every recording is eyes closed. |

| Measurement | Basis | Evidence |
|---|---|---|
| Spontaneous EEG, 64 channels, 1024 Hz, raw (average reference) and an automatically cleaned derivative in 4-s epochs | stated | 2.3. EEG acquisition: "The EEG data were recorded using a 64-channel (Ag-AgCl electrodes) BioSemi ActiveTwo system (BioSemi B.V., Amsterdam)."<br>2.3. EEG acquisition: "Data acquisition was done at a sampling rate of 1024 Hz without online ﬁlters, except for the default hardware anti-aliasing ﬁlter."<br>1.3. Derived data and code: "After the preprocessing and cleaning, the continuous data were segmented into non-overlapping 4seconds epochs."<br>README.md, Raw data files (line 32): "The raw EEG data signals are rereferenced to the average reference." (source: dataset readme) |
| Neuropsychological test scores (RAVLT, Digit Span, Trail Making, Colour-Word Interference, Verbal Fluency) at the first timepoint, for brain-behaviour analyses | stated | 2.4. Neuropsychological tests: "All subjects underwent neuropsychological testing at the ﬁrst timepoint."<br>2.4. Neuropsychological tests: "The test battery included Rey Auditory Verbal Learning Test [14] (verbal learning and memory), Wechsler Adult Intelligence Scale-IV [15] Digit Span (attention span and working memory), and the Delis-Kaplan Executive Function System (D-KEFS) [16,17] tests Trail Making Test (psychomotor speed and executive functioning), Colour-Word Interference Test (reading speed and executive functioning), and Verbal Fluency (phonemic and semantic processing)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spontaneous thought](../processes/awareness_agency_and_metacognition.md#hed-mind-wandering) | catalog |  |
| [Self-referential processing](../processes/awareness_agency_and_metacognition.md#hed-self-referential-processing) | catalog |  |
| [Autobiographical memory](../processes/long_term_memory.md#hed-autobiographical-memory) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | catalog |  |

### Participants and recording

**Participants:** n = 111. 111 healthy control subjects (mean age 37.6, range 17-71, SD 14.0), normal or corrected-to-normal vision and normal hearing, recruited through social media and local advertisement; 42 of them recorded a second time 2-3 months later.

**Recorded:** EEG (64 Ag-AgCl electrodes, extended 10-20 system, BioSemi ActiveTwo, ActiView 7.07, 1024 Hz, no online filters)

### Notes

The paper is a data descriptor for the eyes-closed rest segment only; the rest recording is the one task of the dataset and the one entry here. What came before and after it: the rest segment was recorded towards the end of one EEG session, about 45 minutes in, towards the end of the data acquisition of three ERP paradigms of the SRM (sensory response modulation, LTP-like plasticity) experiment - a visual evoked potential paradigm, an auditory evoked potential paradigm and a loudness-dependent auditory evoked potential paradigm - whose data are not in the dataset and are described in Rygvold et al. 2021 (the paper's reference 10). The paper does not say the order of the three paradigms, what if anything came after the rest segment, how the session ended, or whether the rest segment was the last recording. The neuropsychological battery (RAVLT, WAIS-IV Digit Span, D-KEFS Trail Making, Colour-Word Interference and Verbal Fluency) was given at the first timepoint by a clinical psychologist; the paper does not say whether it was on the same day as the EEG or before or after it. Its scores are in participants.tsv, but the tests themselves are not recordings of the dataset, so they get no task entry. For the second session (42 participants, 2-3 months later) the paper does not say whether the ERP paradigms were repeated before the rest segment; only the rest segment is listed for t2. Not stated: whether participants were told to stay awake or were checked for drowsiness, the exact recording length beyond four minutes, whether the room lights were changed for the segment, and how the segment was ended. The paper has no task figure: Figure 1 is the directory structure of the dataset. The extracted text gives the abstract's interval as '23 months' (line 17 of the extracted text); the PDF, page 1, prints '2-3 months' broken across a line, matching the Specifications Table, so 2-3 months is used. Dataset files compared with the paper: participants.tsv has 111 rows with ages 17 to 71, which agrees with the paper's 111 subjects and range 17-71 (printed '1771' in the extracted text); README.md lines 69-70 say the test scores were collected in connection with the t1 session, which agrees with Section 2.4. Differences: (1) the paper (1.2. Subject directories and raw data) names the files sub-###_ses-t#_task-resteyesc_eeg.edf, so the dataset as published carries the task label resteyesc, while the NEMAR task table (hed-task data/mappings/nemar_task_to_hed.tsv line 2013) lists dataset on003775 with an empty task label; the mirror holds no subject folders, so the file names could not be checked. (2) README.md line 8 names the project Stimulus-Selective Response Modulation (SRM); the paper (2.2. Experimental protocol outline) calls the phenomenon sensory response modulation (SRM). (3) README.md lines 15-17 say only that a number of subjects had a second recording at a later date; the paper gives n = 42 and 2-3 months. This is less specific, not contradictory. No other difference was found.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting-state EEG with eyes closed, four minutes near the end of the SRM session (dataset files task-resteyesc in the paper): 0 differences from the base form of hedtsk_rest
