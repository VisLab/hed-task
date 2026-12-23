# Keles et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Keles, U., Dubois, J., Le, K. J. M., Tyszka, J. M., Kahn, D. A., Reed, C. M., Chung, J. M., Mamelak, A. N., Adolphs, R., &amp; Rutishauser, U. (2024). Multimodal single-neuron, intracranial EEG, and fMRI brain responses during movie watching in human patients. Scientific Data, 11, 214.

**Paper:** DOI [10.1038/s41597-024-03029-1](https://doi.org/10.1038/s41597-024-03029-1); [full text read](https://doi.org/10.1038/s41597-024-03029-1)

**Datasets:** NEMAR [nm000357](https://nemar.org/dataexplorer/detail?dataset_id=nm000357); DANDI [000623](https://dandiarchive.org/dandiset/000623/0.240227.2023); OpenNeuro [ds004798](https://openneuro.org/datasets/ds004798)

**Model file:** `data/paper_models/keles_2024_multimodal_single_neuron.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published data descriptor; full text extracted from the PDF. It has no supplement; it points to Figshare for the answers to the movie questions and the annotations, and to GitHub for code.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset nm000357 (an iEEG-BIDS conversion of the macroelectrode recordings of DANDI 000623): task summary, contents, events and known limitations. The mirror holds no events sidecar for this dataset.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv and participants.json of dataset nm000357: age, sex, diagnosis and the number of EMU and fMRI runs of the 16 participants with intracranial recordings.
- **naci questions** (other; not read): The set of 14 multiple-choice questions about the movie, from Naci et al. (2014, PNAS 111, 14277-14282), seven of which were asked after each fMRI run. Not available here.

**Tasks modeled:** Movie watching followed by a recognition memory test (EMU runs), Movie watching followed by multiple-choice questions (fMRI runs)

## Session structure

**fMRI session (before implantation).** A visit to the MRI scanner, typically several weeks before the depth electrodes were implanted, for 15 of the 20 participants. In each of two runs the participant watched the 8-min movie and then answered seven multiple-choice questions about it; structural T1w and T2w scans were also acquired.

**Order of the parts:** not stated. Methods, Task: "The task consisted of two experimental sessions: one in the MRI scanner (typically several weeks before the implantation) and one in the EMU following depth electrode implantation" Methods, Task: "For the first run, we used the seven odd-numbered questions from the original set. The second run utilized the remaining seven even-numbered questions." Methods, MRI data acquisition: "Two runs were acquired of the movie viewing BOLD acquisition for each participant." Run 1 comes before run 2 (they use the odd and the even questions). Where the structural scans fall relative to the two runs is not stated, so the order of the parts as a whole is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | movie watching followed by seven multiple-choice questions, run 1 (odd-numbered questions) | modeled below: **Movie watching followed by multiple-choice questions (fMRI runs)** | About 8.5 min of BOLD acquisition (500 volumes at TR 1016 ms) per run. |
| 2 | movie watching followed by seven multiple-choice questions, run 2 (even-numbered questions) | modeled below: **Movie watching followed by multiple-choice questions (fMRI runs)** | Same movie as run 1. |
| 3 | structural scans (T1w MEMP-RAGE, T2w SPACE) | not modeled here | What the participant did during these scans is not stated; four T1w and two T2w images per participant, with two exceptions. |

**EMU session (after implantation).** Recording in the epilepsy monitoring unit while the depth electrodes were in place, for 16 of the 20 participants. In each run the participant watched the same 8-min movie and then did a recognition memory test on 40 frames; 13 participants did two runs and 3 did one.

**Order of the parts:** fixed. Methods, Task: "In most sessions, participants completed two runs of the experiment" Methods, Task: "While the retrieval frames varied between the two runs for each participant, consisting of different subsets, the movie segment shown remained identical." Table 1: "# of EMU runs 2 2 2 1 NA NA 2 2 2 NA 2 2 2 2 2 2 1 NA 1 2 Total SU runs: 29" Each run is movie then test, in that order; the second run repeats the first with a different subset of test frames.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | movie watching followed by the recognition memory test, run 1 | modeled below: **Movie watching followed by a recognition memory test (EMU runs)** | 8-min movie, a variable delay with an instruction screen, then 40 test frames. |
| 2 | movie watching followed by the recognition memory test, run 2 | modeled below: **Movie watching followed by a recognition memory test (EMU runs)** | 13 of the 16 participants; same movie, a different set of 40 frames. The interval between the two runs is not stated. |

## Movie watching followed by a recognition memory test (EMU runs)

The participant, told beforehand that a memory test will follow, watches an 8-min black-and-white excerpt of a Hitchcock television drama with sound. Then 40 still frames are shown one by one, half from the excerpt and half from scenes cut from it, and for each the participant gives a rating from 1 (new, sure) to 6 (seen in the movie, sure) by pressing buttons on a response box.

**In the study:** The runs recorded in the epilepsy monitoring unit with depth electrodes (single neurons, LFP, iEEG) and eye tracking. The dataset nm000357 holds the iEEG of these runs under the task label movie.

**In the dataset:** [nm000357](https://nemar.org/dataexplorer/detail?dataset_id=nm000357) `movie`

### Relation to the catalog

**Base form of [Recognition Memory Task](../tasks/hedtsk_recognition_memory.md).** The old/new test with a six-point confidence scale is the base form, but the studied material is one continuous 8-min movie and the test items are frames from it and from scenes cut from it, which no variant describes. The rules can say this only through the nearest value of studied_material.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | Study, then be tested | inferred | Methods, Task: "Each run consisted of two phases: movie watching (both in the EMU and MRI scanner), followed by a recognition memory test in the EMU (Fig. 1b) and an attention test in the scanner."<br>Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>The movie is the material taken in and the frames test what was kept, so the run as a whole is one study-then-test game. The paper treats the recognition test as a separate trial-by-trial task, but its items only make sense against the movie, which is its study phase. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | one | inferred | Methods, Task: "While the retrieval frames varied between the two runs for each participant, consisting of different subsets, the movie segment shown remained identical. This design was intentional to assess the test-retest reliability of the measured neural signals."<br>Methods, Task: "The task consisted of two experimental sessions: one in the MRI scanner (typically several weeks before the implantation) and one in the EMU following depth electrode implantation"<br>Within a run the movie is studied once and tested once. The second run repeats the whole game to measure test-retest reliability, not to learn the movie better, so it is recorded as a second run in the session rather than as repeated_lists. The movie is, however, seen a second time before the second test, and 11 of the 16 participants had already watched it twice in the fMRI session weeks before; see notes. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | nothing | inferred | Usage Notes: "Note that there was a variable delay between the end of the movie and the start of the recognition trials"<br>Data Records, Synchronization (electrophysiology): "instruction screen for the recognition memory task = 52, key press to pass the instruction screen or to record the recognition task confidence rating = 33"<br>Between the movie and the first test frame there is a delay of unstated length and an instruction screen; no other job is described. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Task: "Each run consisted of two phases: movie watching (both in the EMU and MRI scanner), followed by a recognition memory test in the EMU (Fig. 1b) and an attention test in the scanner." |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a> (default) | minutes | inferred | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>Usage Notes: "Note that there was a variable delay between the end of the movie and the start of the recognition trials"<br>The test follows an 8-min movie after a variable delay, so the frames are held for up to several minutes or more. That the test is announced is said in the list of answers. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | items | inferred | Abstract: "Participants watched an 8-min long excerpt from the video"<br>Background &amp; Summary: "During this task, individual frames extracted from the movie were shown while patients performed a recognition confidence judgment"<br>What is studied is one continuous audio-visual episode; the test probes single pictures taken from it. items (single words or pictures) is the nearest value: it describes the test probes, not what was studied. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie."<br>Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>The participant is told to watch and that a memory test follows; nothing is cued to be forgotten. The wording of the instruction is not given. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | view | stated | Background &amp; Summary: "While movie viewing was passive, participants subsequently performed a recognition memory task (Fig. 1b, right)." |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-old-new">old new</a> | old new | stated | Methods, Task: "Participants identified each frame image as novel or familiar using a confidence rating scale from 1 (novel, not seen during movie watching, sure) through 3 (novel, but most unsure) and 4 (familiar, but most unsure) to 6 (familiar, seen during movie watching, sure)"<br>An old/new judgment given with confidence on a single six-point scale; confidence is a manipulation and a measure the catalog task already lists. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a>** | categories (differs) | stated | Methods, Task: "Participants identified each frame image as novel or familiar using a confidence rating scale from 1 (novel, not seen during movie watching, sure) through 3 (novel, but most unsure) and 4 (familiar, but most unsure) to 6 (familiar, seen during movie watching, sure)"<br>The old or new judgment of each frame is the test, the game's own answer in Study, then be tested. No other answer is asked. The six ratings are ordered from surely new to surely seen. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | **6** | 2 (differs) | stated | Methods, Task: "Participants identified each frame image as novel or familiar using a confidence rating scale from 1 (novel, not seen during movie watching, sure) through 3 (novel, but most unsure) and 4 (familiar, but most unsure) to 6 (familiar, seen during movie watching, sure)" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Methods, Task: "Each run consisted of two phases: movie watching (both in the EMU and MRI scanner), followed by a recognition memory test in the EMU (Fig. 1b) and an attention test in the scanner."<br>The time is read against the movie, which is the studied material; the test follows after the movie has ended. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | One rating from 1 (new, sure) to 6 (seen in the movie, sure) holds both old or new and how sure the participant is, so there is no separate line for confidence. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment, reward or feedback is mentioned; the paper says only that participation was voluntary. |
| Phases | none | none | inferred | The movie and the test are the study and test of the game type, not extra phases. The paper calls them phases. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie."<br>The movie has sound; the test frames are visual only. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>** | words (differs) | stated | Methods, Movie stimulus: "a black-and-white drama directed by Alfred Hitchcock and originally aired in the series"<br>Methods, Task: "The same set of 80 frame images (consisting of 40 novel and 40 familiar frames) was used in the recognition memory experiment across all participants."<br>The movie is an 8-min excerpt; the test items are still frames of the episode. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | inferred | Fig. 1 caption: "Face areas, emotions, and head pose were provided for each video frame with a face."<br>The drama shows characters and their faces, annotated by identity and emotion; the participant's job is not about the people. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>** | keys or buttons, computer screen (differs) | stated | Methods, Task: "They provided their answers by pressing buttons on an external response box (Fig. 1b)."<br>Technical Validation, Eye tracking data quality: "either missing data points from the eye tracker or gaze out of the stimulus presentation monitor"<br>Methods, Eye tracking in EMU: "The EyeLink 1000 (SR Research Inc.) eye tracker was used to record monocular gaze position at a sampling rate of 500 Hz"<br>How the movie sound was played in the EMU is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | fixed time trials, deadline trials (differs) | inferred | Background &amp; Summary: "This task was intentionally designed as a classic trial-by-trial design to allow direct comparison of neural responses to continuous versus trial-by-trial protocols."<br>Methods, Task: "The sequence of these images was randomized for each run"<br>The movie runs without trials; the test is a run of trials with novel and familiar frames in random order. How long each frame stays up and whether the next trial waits for the response is not stated; the trigger list has an inter-trial interval that starts at the key press. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | open (not compared) | stated | Methods, Participants: "All electrophysiological recordings took place while patients were in the epilepsy monitoring unit (EMU)"<br>The runs were done in a hospital epilepsy monitoring unit, by in-patients with implanted electrodes. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Table 1: "Age 21 25 42 53 29 41 32 32 24 25 17 60 59 43 48 46 32 34 67 25 Mean (SD): 37.75 (13.86)"<br>Methods, Participants: "We invited 20 patients with intractable epilepsy to participate in two visits"<br>The 16 EMU participants are epilepsy patients aged 17 to 67. |

### Settings and material

**Material:** An 8-min edited excerpt, with sound, of the black-and-white Hitchcock television episode 'Bang! You're Dead' (1961), cut down from 30 min; at test, still frames from the excerpt (familiar) and from the parts of the full episode removed in the edit (novel).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 8 | min (movie) | stated | Abstract: "Participants watched an 8-min long excerpt from the video" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 40 per run (20 familiar, 20 novel), from a fixed pool of 80 | test frames | stated | Methods, Task: "The sequence of these images was randomized for each run, ensuring that the set of 40 frames (20 novel and 20 familiar) displayed differed between two runs for each participant, thereby maintaining the novelty of the task." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 0.5 | proportion of test frames from the movie | stated | Methods, Task: "the set of 40 frames (20 novel and 20 familiar)" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the movie the participant is told that a memory test will follow. | stated | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test." |
| 2 | The participant watches the 8-min movie with sound. | stated | Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie." |
| 3 | After a delay of variable length, an instruction screen for the test appears; the participant presses a key to go on. | inferred | Usage Notes: "Note that there was a variable delay between the end of the movie and the start of the recognition trials"<br>Data Records, Synchronization (electrophysiology): "instruction screen for the recognition memory task = 52, key press to pass the instruction screen or to record the recognition task confidence rating = 33"<br>The paper states the variable delay and, separately, lists an instruction-screen trigger and a key press to pass it; that the screen comes after the delay is read from the trigger list, not stated. |
| 4 | Forty still frames appear one at a time in random order, 20 from the movie and 20 from scenes cut from it; for each the participant gives a rating from 1 (new, sure) to 6 (seen in the movie, sure) by pressing buttons on a response box. | stated | Methods, Task: "In the recognition task phase, participants were presented with 20 novel, unseen movie frames (drawn from sections of the original, full version of the Hitchcock movie that were removed for the edited version; see Stimuli section below) and 20 familiar, viewed frames (taken from the edited version of the movie actually presented)."<br>Methods, Task: "They provided their answers by pressing buttons on an external response box (Fig. 1b)." |
| 5 | An inter-trial interval follows each key press before the next frame. | stated | Data Records, Synchronization (electrophysiology): "start probe for a recognition memory trial (image presentation onset) = 7, start of inter-trial interval (ITI) between the key press and the next recognition trial = 9." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Test frame: familiar (from the movie shown), novel (from scenes cut from it) | stated | Methods, Task: "The same set of 80 frame images (consisting of 40 novel and 40 familiar frames) was used in the recognition memory experiment across all participants." |
| Run: first, second (same movie, a different subset of test frames) | stated | Methods, Task: "While the retrieval frames varied between the two runs for each participant, consisting of different subsets, the movie segment shown remained identical." |
| Scene cut in the movie: continuity cut (80), scene change (13) | inferred | Methods, Movie annotations: "Scene cuts were also categorized into two types based on manual annotations: continuity cuts and scene changes."<br>Methods, Movie annotations: "The movie contained 80 continuity cuts and 13 scene changes."<br>A property of the movie annotated after the fact and compared in the analysis, not a variable the experimenters set. |

| Measurement | Basis | Evidence |
|---|---|---|
| Confidence rating (1-6) for each frame, pooled into novel (1-3) and familiar (4-6); recognition accuracy as the area under the ROC curve | stated | Technical Validation, New-old task performance: "Participants had excellent memory: their average accuracy across all confidence levels was 0.79 ± 0.19 AUC (Fig. 3b)." |
| Accuracy of high- against low-confidence answers | stated | Technical Validation, New-old task performance: "Furthermore, participants provided accurate confidence judgments, with accuracy significantly higher for high compared to low confidence judgments (Fig. 3c)." |
| Firing rate of single neurons, and high-frequency broadband (70-170 Hz) power of microwire LFP and macroelectrode iEEG, 0.2-1.7 s after frame onset: novel against familiar on correct trials | stated | Technical Validation, Neuronal responses (recognition memory phase): "if their response (average firing rate or HFB power, respectively) in a 1.5 s window starting 200 ms after stimulus onset differed significantly between novel and familiar trials" |
| Firing rate and high-frequency broadband power in the 1 s after a scene cut during the movie: scene changes against continuity cuts | stated | Technical Validation, Neuronal responses (movie watching phase): "if their response (average firing rate or HFB power, respectively) in a 1.0 s window starting from a scene cut onset differed significantly between scene changes and continuity cuts" |
| Gaze during the movie: similarity of each participant's gaze heatmap to the group's, and the share of missing gaze data | stated | Technical Validation, Eye tracking data quality: "We found that the individual participant’s gaze patterns were highly correlated with the reference visual salience" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Recognition](../processes/long_term_memory.md#hed-recognition) | authors | Background &amp; Summary: "While movie viewing was passive, participants subsequently performed a recognition memory task (Fig. 1b, right)." |
| [Familiarity](../processes/long_term_memory.md#hed-familiarity) | authors | Technical Validation, Neuronal responses (recognition memory phase): "To validate the neural data, we examined the neural correlates of novelty/familiarity during the recognition memory task." |
| [Declarative memory](../processes/long_term_memory.md#hed-declarative-memory) | authors | Technical Validation, New-old task performance: "Together, this behavioral data indicates that participants attentively watched the movies and that they formed declarative memories59 for the content of the movies." |
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | catalog | The background ties scene changes to the start of a new episodic memory. |
| [Recollection](../processes/long_term_memory.md#hed-recollection) | catalog |  |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | catalog | The paper notes that it does not analyse signals at encoding. |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Background &amp; Summary: "also providing a metric of how well they attended to the movie in the first place"<br>The test is said to measure how well the movie was attended to over its 8 minutes. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | An audio-visual movie. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | An audio-visual movie. |

### Participants and recording

**Participants:** n = 16. Patients with intractable epilepsy monitored with hybrid depth electrodes at Cedars-Sinai Medical Center: 11 who also did the fMRI session and 5 who did only this one; aged 17-67 (Table 1), 10 female and 6 male (dataset participants.tsv, which matches Table 1). 13 did two runs and 3 did one (29 runs). All had normal or corrected-to-normal vision.

**Recorded:** Single neurons and LFP from the microwires of hybrid Behnke-Fried depth electrodes (Neuralynx ATLAS, 32 kHz, 0.1-9000 Hz); 1450 neurons in amygdala, hippocampus, ACC, pre-SMA and vmPFC, iEEG from the macroelectrode contacts of the same depth electrodes (2 kHz, released at 1000 Hz), Eye tracking (EyeLink 1000, monocular, 500 Hz; gaze, fixations, saccades, blinks, pupil size)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `continuous_episode` | One continuous audio-visual episode, such as a film or a story, is studied as a whole, and the test probes parts of it (here still frames). items describes the probes, not the studied material. | Background &amp; Summary: "During this task, individual frames extracted from the movie were shown while patients performed a recognition confidence judgment" |

### Game model limits

What is studied is one continuous audio-visual episode, an 8-minute movie, while the test probes single frames taken from it and from scenes cut from it. The model can only say the studied material as items, the nearest value, which describes the test probes (proposed value of the rule studied_material: continuous_episode). The paper treats the test as a separate task; here the movie is its study phase.

### Notes

Not stated in the paper: the wording of the instructions, how long each test frame stayed on screen, whether a frame stayed up until the response, the length of the inter-trial interval and of the delay between movie and test, how the movie sound was played, practice, and the interval between the two runs. In the second run the participant sees the movie a second time and is tested on new frames; the authors note that familiarity from the first viewing may affect the second run, and found no difference in accuracy between runs. 11 of the 16 participants had also done the fMRI session, typically several weeks before implantation, where they watched the same edited movie in two runs and answered 14 multiple-choice questions about it; for them the first EMU run is the third viewing, for the other 5 it is the first. The novel test frames come from scenes cut from the edit, so they were not seen in the scanner either. The neural analysis of the test excluded runs that failed behavioral criteria (the paper words the first as 'behavioral AUC &gt; 0.6 on all trials', which reads as the opposite of what is meant, and the second as fewer than 10 correct trials per condition): P44CS run 1, P51CS run 2, P56CS run 2, P57CS runs 1 and 2. Dataset differences: the dataset README (README.md line 94) says recording CS53/P53CSR2 has 34 recognition trials instead of 40, as in the source trials table; the paper says every run had 40 test frames. participants.tsv agrees with Table 1 of the paper on age, sex, diagnosis and run counts for all 16 participants. Timing: study to test not given; the test follows the 8-min movie after a variable delay.

## Movie watching followed by multiple-choice questions (fMRI runs)

The participant lies in the scanner and watches the same 8-min Hitchcock excerpt with sound, projected on a screen seen in a mirror. At the end of the run seven multiple-choice questions about events in the movie appear, each with four answers to choose from.

**In the study:** The runs recorded in the MRI scanner before implantation. The BOLD data are on OpenNeuro (ds004798), not in nm000357.

### Relation to the catalog

**New task.** The catalog has no movie-watching task. Recoded 2026-12-18 from experience_passively with report_after comprehension_question to study_then_test (provisional).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-test">Study, then be tested</a> | stated | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie."<br>Provisional ruling of 2026-12-18: watching material and then answering questions about its content is study_then_test when the participant knows the questions are coming. The participants were told before the movie that a memory or attention test would follow, and at the end of each run they answered seven multiple-choice questions about events in the movie; the paper says the questions assessed attention and memory for the movie. This is the pattern of the EMU runs entry of this file. Before this ruling the entry was coded experience_passively with report_after comprehension_question. The paper calls the viewing passive and analyses only the brain response to the movie. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-test-cycles-one">one</a> (default) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>The movie is watched once in a run and tested once; the second run repeats the whole game with the other seven questions, for test-retest. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a> (default) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>The questions come at the end of the run; the paper describes no other job between the movie and the questions. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a> (default) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>The movie is watched first and the questions follow it. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-test-retention-interval-minutes">minutes</a> (default) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>The movie lasts 8 minutes and the questions come at its end, so the material is held for minutes. That the test is announced is said in the list of answers. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-test-studied-material-items">items</a> (default) (nearest value) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>What is taken in is one continuous audio-visual episode, an 8-min movie; items is the nearest value. The same gap is recorded for the EMU runs entry of this file. See not_in_vocabulary. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a> (default) | inferred | Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie."<br>Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>The participant is told to watch the movie and that a memory or attention test follows; nothing is cued to be forgotten. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-test-study-job-view">view</a> (default) | inferred | Background &amp; Summary: "While movie viewing was passive"<br>The participant only watches the movie; the paper calls the viewing passive. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-test-test-form-forced-choice">forced choice</a> (nearest value) | inferred | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>Each of seven questions about events in the movie has four answers to choose from. forced_choice is the nearest value: the alternatives are answers about events, not studied items. See not_in_vocabulary. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Task (fMRI part): "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>Methods, Task (fMRI part): "multiple-choice questions"<br>Methods, Task (fMRI part): "by selecting one of four answer options"<br>The questions about the movie are the test, the game's own answer in Study, then be tested. No other answer is asked. Each question gives the answers to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 4 | stated | Methods, Task (fMRI part): "by selecting one of four answer options" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Methods, Task (fMRI part): "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test."<br>The sentence covers both kinds of session: the memory test in the EMU and the attention test in the scanner, which is these questions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment, reward or feedback is mentioned; the paper says only that participation was voluntary. |
| Phases | none | inferred | A movie and the questions after it; no learning, extinction or transfer phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, Task: "In the movie watching phase, participants were instructed to watch the audio-visual movie." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-video">video</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | inferred | Methods, Movie stimulus: "a black-and-white drama directed by Alfred Hitchcock and originally aired in the series"<br>Methods, Task: "participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options"<br>The questions and their four answers are text; the paper does not say how they were shown, but they were implemented in Psychophysics Toolbox with the movie. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | inferred | Technical Validation, Imaging data quality: "This suggests that the movie content effectively engaged participants in processing social aspects of the narrative."<br>The drama shows people interacting; the participant's job is not about them. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Task: "The movie was presented during MRI scanning using a back-projection system viewed through a head coil-mounted mirror."<br>A back-projection screen seen in a mirror, which computer_screen covers. The device used to answer the questions and the sound system are not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | inferred | The movie plays through with no trials; the seven questions follow it. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Table 1: "Age 21 25 42 53 29 41 32 32 24 25 17 60 59 43 48 46 32 34 67 25 Mean (SD): 37.75 (13.86)"<br>Methods, Participants: "We invited 20 patients with intractable epilepsy to participate in two visits"<br>The 15 participants with fMRI runs in Table 1 are epilepsy patients aged 17 to 67. |

### Settings and material

**Material:** The same 8-min edited excerpt of 'Bang! You're Dead' with sound, projected at 16.5 x 12.6 degrees of visual angle; then seven of the 14 multiple-choice questions of Naci et al. (2014) about events in the movie.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 8 (BOLD run 8 min 28 s) | min | stated | Abstract: "Participants watched an 8-min long excerpt from the video"<br>Methods, MRI data acquisition: "500 acquired volumes, total imaging time 8 min 28 s." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 7 per run (odd-numbered in run 1, even-numbered in run 2, of a set of 14) | questions | stated | Methods, Task: "For the first run, we used the seven odd-numbered questions from the original set. The second run utilized the remaining seven even-numbered questions." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the movie the participant is told that a test will follow. | stated | Methods, Task: "Participants were informed prior to the start of the movie watching phase that it would be followed by a memory or attention test." |
| 2 | The scanner's trigger starts the movie; the participant watches it with sound on a projection screen seen through a mirror on the head coil. | stated | Data Records, Synchronization (fMRI): "The movie presentation was synchronized to the MRI acquisition using a TTL trigger generated by the pulse sequence for the first slice of the first acquired volume."<br>Methods, Task: "The video projection was 29 cm × 22 cm at a viewing distance of 100 cm resulting in an observed angular size of 16.5° × 12.6°." |
| 3 | At the end of the run the participant answers seven multiple-choice questions about events in the movie, choosing one of four answers to each. | stated | Methods, Task: "Instead, at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Run: first (odd-numbered questions), second (even-numbered questions); same movie | stated | Methods, Task: "For the first run, we used the seven odd-numbered questions from the original set. The second run utilized the remaining seven even-numbered questions." |

| Measurement | Basis | Evidence |
|---|---|---|
| Number of questions answered correctly | stated | Methods, Task: "Participants answered on average 5.97 ± 0.98 (mean ± s.d., across participants and runs) questions correctly." |
| BOLD time course; inter-subject correlation across the cortex | stated | Technical Validation, Imaging data quality: "Finally, we used the Inter-subject Correlation (ISC) metric51 to assess the consistency of brain responses to the movie stimulus across participants (see Fig. 5)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | coder | An audio-visual movie; the ISC is high in visual areas. |
| [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception) | coder | An audio-visual movie; the ISC is high in auditory areas. |
| [Social perception](../processes/social_cognition_and_strategic_social_choice.md#hed-social-perception) | authors | Technical Validation, Imaging data quality: "This suggests that the movie content effectively engaged participants in processing social aspects of the narrative." |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | authors | Methods, Task: "that assessed their attention and memory for the movie." |
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | coder | The questions ask about events in the movie. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | coder | The drama has dialogue and the questions are read; inferred, not said by the authors. |

### Participants and recording

**Participants:** n = 15. Patients with intractable epilepsy scanned before implantation: 11 who later also did the EMU session and 4 who did not go on to invasive monitoring; two runs each (30 runs, Table 1). The abstract says fMRI was recorded in 11 participants, which is only those with both sessions.

**Recorded:** fMRI BOLD, 3 T Siemens TIM Trio, 32-channel head coil, multiband EPI, TR 1016 ms, 2.5 mm isotropic (TR 700 ms after an upgrade to Prisma Fit, for three participants), Structural T1w and T2w MRI

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule studied_material | `continuous_episode` | One continuous story, talk or film is taken in as a whole, and the test asks about its content (what happened, what was said) and not whether a single item was seen before. items describes single words or pictures. | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>One 8-minute movie is watched as a whole and asked about. |
| rule test_form | `content_question` | The test is a question about the content of the material (what happened, who did what), with open, yes/no or multiple-choice answers, and not a choice of the studied item or a judgment of whether an item was studied. | Methods, Task: "at the end of each movie watching run, participants responded to seven multiple-choice questions about events that took place in the movie, by selecting one of four answer options that assessed their attention and memory for the movie."<br>Four-answer questions about events in the movie. |

### Game model limits

The material is one continuous 8-minute movie and the test is seven four-answer questions about events in it, which the rules can say only through the nearest values items and forced_choice. The paper calls the questions an attention test as well as a memory test, and only the brain response to the movie is analysed.

### Notes

Not stated in the paper: how the questions were shown and answered (device, time allowed), how the sound was delivered in the scanner, the wording of the instructions, and the questions themselves (they are in Naci et al. 2014, not read). Eye tracking was not reliable in the scanner and is not released. The abstract's '11 of these participants' for fMRI disagrees with Table 1 and the Methods, which give 15 participants with fMRI runs (11 with both sessions and 4 with fMRI only). Dataset differences: none; nm000357 holds only the EMU iEEG, and its participants.tsv lists n_fmri_runs for its 16 participants in agreement with Table 1.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Movie watching followed by a recognition memory test (EMU runs): 1 answers are still `assumed`
- Movie watching followed by a recognition memory test (EMU runs): 1 answers use the nearest value
- Movie watching followed by a recognition memory test (EMU runs): 6 differences from the base form of hedtsk_recognition_memory
- Movie watching followed by a recognition memory test (EMU runs):   game_answer form: 'ordered_scale', catalog 'categories'
- Movie watching followed by a recognition memory test (EMU runs):   game_answer options: '6', catalog '2'
- Movie watching followed by a recognition memory test (EMU runs):   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Movie watching followed by a recognition memory test (EMU runs):   facet stimulus_type: ['pictures', 'video'], catalog ['words']
- Movie watching followed by a recognition memory test (EMU runs):   facet task_io_device: ['computer_screen', 'eye_tracker', 'keys_or_buttons'], catalog ['computer_screen', 'keys_or_buttons']
- Movie watching followed by a recognition memory test (EMU runs):   facet trial_structure: ['continuous_recording', 'interleaved_trials'], catalog ['deadline_trials', 'fixed_time_trials']
- Movie watching followed by multiple-choice questions (fMRI runs): 1 answers are still `assumed`
- Movie watching followed by multiple-choice questions (fMRI runs): 2 answers use the nearest value
