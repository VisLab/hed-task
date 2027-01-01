# Dougherty et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Dougherty, M. R., Chang, W., Rudoler, J. H., Katerman, B. S., Halpern, D. J., Bruska, J. P., Diamond, N. B., &amp; Kahana, M. J. (2024). Neural correlates of memory in a naturalistic spatiotemporal context. Journal of Experimental Psychology: Learning, Memory, and Cognition, 50(9), 1404-1420.

**Paper:** DOI [10.1037/xlm0001341](https://doi.org/10.1037/xlm0001341); [full text read](https://doi.org/10.1037/xlm0001341)

**Datasets:** NEMAR [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706); OpenNeuro [ds004706](https://openneuro.org/datasets/ds004706)

**Model file:** `data/paper_models/dougherty_2024_neural_correlates_memory.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published journal version (Journal of Experimental Psychology: Learning, Memory, and Cognition, 2024, 50(9), 1404-1420, with the APA copyright notice); full text extracted from the PDF. It refers no methods to a supplement.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on004706 (OpenNeuro ds004706): the read-only and closed-loop phases of the experiment. The mirror holds no events sidecar for this dataset.

**Tasks modeled:** Town learning task, Courier task delivery day with immediate free recall, Cued recall task, Cumulative free recall

## Session structure

**first session.** Town learning, then a first block of one practice delivery day and two test delivery days followed by cumulative free recall; a break of about 10 min; then a block of five delivery days and cumulative free recall. Each delivery day is followed by immediate free recall and then cued recall.

**Order of the parts:** fixed. Method, Courier task, Game Play: "The first session was a special case, in which the first block of trials prior to the break consisted of the town learning phase, one practice delivery day, two test delivery days, and cumulative free recall." Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks." The paper describes one fixed sequence.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | town learning | modeled below: **Town learning task** | Once, before the first delivery day. |
| 2 | practice delivery day | not modeled here | One practice delivery day; its tests are not described. |
| 3 | delivery day with immediate free recall | modeled below: **Courier task delivery day with immediate free recall** | Two test delivery days in the first block, five in the second. |
| 4 | cued recall | modeled below: **Cued recall task** | After the free recall of each delivery day. |
| 5 | cumulative free recall | modeled below: **Cumulative free recall** | 2 min, at the end of each block. |
| 6 | break | not modeled here | About 10 min between the blocks; electrode gel was reapplied. |

**later sessions.** Two identical blocks, each of five delivery days (each followed by immediate free recall and cued recall) and a 2-min cumulative free recall, separated by a break of about 10 min. About 90 min in all; two to seven such sessions per participant.

**Order of the parts:** fixed. Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks." Method, Courier task, Game Play: "Sessions varied in timing based on the efficiency of navigation, with an average duration of roughly 90 min."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | delivery day with immediate free recall | modeled below: **Courier task delivery day with immediate free recall** | Five per block. |
| 2 | cued recall | modeled below: **Cued recall task** | After the free recall of each delivery day. |
| 3 | cumulative free recall | modeled below: **Cumulative free recall** | At the end of each block. |
| 4 | break | not modeled here | About 10 min between the two blocks. |

## Town learning task

Riding a bicycle through a virtual town with a game controller, the participant goes to each of the 17 businesses in turn as on-screen instructions name them. Nothing is delivered and nothing is to be remembered; an arrow on the street shows the way if the participant takes longer than 12 s.

**In the study:** Done once, at the start of the first session, before the first delivery day.

**In the dataset:** [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierClosedLoop`, [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierReadOnly`

### Relation to the catalog

**New task.** The find_way tasks of the catalog are the virtual radial arm maze and the virtual Morris water maze; going to named landmarks in a town follows neither procedure.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-find-way">Find way</a> | inferred | Method, Courier task, Game Play: "Before starting the first delivery day of the first session, subjects participated in a “town learning” task. During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items."<br>The job is to travel through the town to each named business; there is no memory test or response other than the travel. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Method, Courier task, Game Play: "During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items."<br>Each ride to a named business is one trial, which starts with the instruction on the screen and ends on arrival. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | No payment for performance, points or reward is mentioned. The courier role is a cover story for the job, not something won or lost. |
| Phases | none | inferred | A single familiarization run with no phases of its own; it serves as a lead-in to the delivery days. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Method, Courier task, Game Play: "Before starting the first delivery day of the first session, subjects participated in a “town learning” task. During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items."<br>Instructions are on screen and the town is seen; no sound is described for this task. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a> | inferred | Method, Courier task, Virtual Town: "The virtual town consisted of 17 businesses and 13 nonidentified buildings"<br>Method, Courier task, Virtual Town: "All businesses were visually distinct, with various unique features (including large banners displaying the businesses’ names) identifiable from a distance"<br>The rendered town, its businesses and street views are computer-rendered places. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Method, Courier task, Game Play: "Subjects navigated using the joystick and buttons on a video game controller."<br>Abstract: "subjects delivered items to landmarks in a desktop virtual environment and later recalled the delivered items."<br>A video game controller with a joystick and buttons; the town was shown on a desktop display. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | inferred | Method, Courier task, Game Play: "During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items."<br>Each next business is named when the participant reaches the current one, so the run waits for the participant's travel; the paper implies this rather than stating it. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | stated | Abstract: "subjects delivered items to landmarks in a desktop virtual environment and later recalled the delivered items."<br>Method, Courier task, Game Play: "Subjects played the role of a courier in a hybrid spatial-episodic memory task, riding a bicycle and delivering parcels to businesses located within a virtual town using a video game controller."<br>A virtual town shown on a desktop screen, which the participant moves through. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Method, Subjects: "The 30 remaining young adults (ages 18–27, 13 Females) each contributed between three and eight sessions of navigation and recall data." |

### Settings and material

**Material:** A virtual town of 17 businesses with name banners, 13 unnamed buildings, a park and props; on-screen instructions naming the next business.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 17 | businesses to reach | stated | Method, Courier task, Game Play: "Before starting the first delivery day of the first session, subjects participated in a “town learning” task. During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An on-screen instruction names a business to go to. | stated | Method, Courier task, Game Play: "Before starting the first delivery day of the first session, subjects participated in a “town learning” task. During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items." |
| 2 | The participant rides through the town with the controller's joystick and buttons to reach it. | stated | Method, Courier task, Game Play: "Subjects navigated using the joystick and buttons on a video game controller." |
| 3 | If the participant has been travelling for 12 s, an arrow on the street points toward the business. | stated | Method, Courier task, Game Play: "In the town learning phase and on each delivery day, an arrow dynamically pointing in the direction of the target location appeared on the street after 12 s of navigating to ensure the experiment ran within a reasonable window of time." |
| 4 | On arrival the next business is named, until all 17 have been visited in a pseudorandom order. | inferred | Method, Courier task, Game Play: "Before starting the first delivery day of the first session, subjects participated in a “town learning” task. During this time, subjects navigated between each of the 17 target locations according to on-screen instructions generated in pseudorandom order without delivering items."<br>The paper gives the order and the on-screen instructions; that each comes on arrival follows from the delivery-day procedure. |

| Measurement | Basis | Evidence |
|---|---|---|
| None reported for this task. | inferred | The paper reports no measure taken from town learning; excess path length is reported for the delivery days. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | coder | Method, Courier task, Virtual Town: "For a given subject, the locations of businesses remained consistent across all sessions."<br>The run lets the participant learn where the businesses are, and the layout stays the same in later sessions. |

### Participants and recording

**Participants:** n = 30. Thirty young adults (ages 18-27, 13 female) from the students and staff of the University of Pennsylvania and nearby institutions, each with three to eight sessions; 50 consented, 9 dropped for scheduling and 11 for motion sickness.

**Recorded:** EEG (128 channels, BioSemi Active-Two, 2048 Hz), Audio of spoken recalls, Navigation path in the virtual town

### Game model limits

The game type Navigate has no rule answers, so the model does not say that the participant rides to each of 17 businesses in turn as they are named, or that an arrow shows the way after 12 s; that is only in the procedure and the settings.

### Notes

The paper does not say whether EEG was analyzed or recorded in usable form during town learning, how long it took, or whether the participant was told the layout would matter later.

## Courier task delivery day with immediate free recall

The participant rides a bicycle through a virtual town to a series of named businesses. On reaching each of the first 15, a word naming the item delivered there is shown and spoken. At the 16th business the screen goes black, a beep sounds, and the participant has 90 s to say aloud as many of the day's 15 items as possible, in any order.

**In the study:** The main task: 10 delivery days per session (two blocks of five), 8 in the first session (a first block of one practice and two test days); 27 to 77 test delivery days per participant over three to eight sessions. Each delivery day is followed by the cued recall task, and each block of five by cumulative free recall, modeled as separate entries.

**In the dataset:** [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierClosedLoop`, [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierReadOnly`

### Relation to the catalog

**New variant of [Free Recall Task](../tasks/hedtsk_free_recall.md).** Free recall of a list, with each item delivered at a place in a virtual town after a self-guided journey; no catalog variant has a navigation job between study items. The delayed free recall variant fills only the interval before recall.

The model differs from the base form on 9 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>Items are taken in during the route and recalled at its end; the travel between items is a second game, recorded under combined_with. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Method, Courier task, Game Play: "These words, aka delivered items, are never repeated within a session."<br>Each delivery day has its own 15 items, studied once; items are not repeated within a session. |
| Rule: *What fills the interval?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-distraction">distraction</a>** | nothing (differs) | inferred | Method, Courier task, Game Play: "At the 16th location, rather than item presentation, subjects saw a black screen and heard a beep, indicating the beginning of the free recall phase."<br>Between the last item and the recall, the participant rides to a 16th business; travelling is a job unrelated to the items. The same travel comes between items, recorded under combined_with. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Method, Courier task, Game Play: "Each delivery day consisted of a navigation phase followed by two recall tasks"<br>All items of a delivery day are delivered before any test. |
| Rule: *How long is it held?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-minutes">minutes</a> (default)** | seconds (differs) | inferred | Results, Spectral Correlates of Successful Memory Encoding and Retrieval: "subjects must navigate to a business at the beginning of the encoding period prior to the presentation of the first to-be-remembered item, which takes 16 s on average."<br>A day's 15 items are spread over 15 journeys through the town (about 16 s on average for the first), so the early items are held for minutes before recall; the paper does not give the length of a delivery day. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items-with-context">items with context</a>** | items (differs) | inferred | Introduction: "Upon arrival at each location, subjects learned what item they delivered."<br>Method, Courier task, Game Play: "Each delivered item was semantically related to its target business. However, items within a delivery day bore no particular semantic relation to one another."<br>Each item is learned at a particular business in a place in the town, and the paper analyzes recall by the spatial distance between delivery locations as well as by order; the item comes with where it was delivered. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>The participant is asked to recall all delivered items; the wording of the study instruction is not given. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>At the moment of study the word is shown and spoken and nothing is asked about it; the travel between items is modeled as a combined game. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-free-recall">free recall</a> | free recall | stated | Method, Courier task, Game Play: "During free recall, subjects had 90 s to recall as many items from this delivery day as they could in any order." |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Method, Courier task, Game Play: "Each experimental session consisted of a series of delivery days (trials) during which subjects navigated to deliver items and subsequently recalled these items"<br>Each delivery day is one trial, made of a run of deliveries and the recall of that day's items. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Method, Courier task, Game Play: "During free recall, subjects had 90 s to recall as many items from this delivery day as they could in any order."<br>Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The items are said aloud, with no set to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>Method, Courier task, Game Play: "During free recall, subjects had 90 s to recall as many items from this delivery day as they could in any order."<br>The recall comes at the end of the delivery day. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment for performance, points or reward is mentioned. The courier role is a cover story for the job, not something won or lost. |
| Phases | **<a href="../tasks/vocabulary.html#phase-calibration">calibration</a>** | none (differs) | inferred | Method, Subjects: "The data collected from this experiment acted as training data for a separate experiment."<br>README: "There are two phases - "read-only" and "closed-loop". In read-only sessions, there is no classifier-based timing manipulation and participants simply perform the task in order to generate training data for the models used in subsequent closed-loop sessions." (source: dataset readme)<br>The sessions of this paper had no classifier acting on the recording; the paper says their data were the training data for a separate experiment, and the dataset README calls them read-only sessions that train the models for later closed-loop sessions. The paper does not describe the phase that follows, which belongs to the separate experiment. The closed-loop sessions are not part of this paper and are not modeled. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>Each word is shown and dictated aloud; the town is seen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-tones">tones</a>** | words (differs) | stated | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>Method, Courier task, Game Play: "At the 16th location, rather than item presentation, subjects saw a black screen and heard a beep, indicating the beginning of the free recall phase."<br>Words for the items and the rendered town. The beep that starts recall is a simple signal sound, which tones covers. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | computer screen, microphone (differs) | inferred | Method, Courier task, Game Play: "Subjects navigated using the joystick and buttons on a video game controller."<br>Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The controller and screen are stated; a microphone is inferred from the recorded vocal responses. The device that played the spoken words and the beep is not stated. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>Method, Courier task, Game Play: "Immediately following word presentation, the next onscreen navigation instruction appeared"<br>Method, Courier task, Game Play: "During free recall, subjects had 90 s to recall as many items from this delivery day as they could in any order."<br>Each item appears when the participant reaches the business, so the run waits for the participant's travel and is not on a fixed clock. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | open (not compared) | stated | Abstract: "subjects delivered items to landmarks in a desktop virtual environment and later recalled the delivered items."<br>Method, Courier task, Game Play: "Subjects played the role of a courier in a hybrid spatial-episodic memory task, riding a bicycle and delivering parcels to businesses located within a virtual town using a video game controller."<br>A virtual town shown on a desktop screen, which the participant moves through. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, Subjects: "The 30 remaining young adults (ages 18–27, 13 Females) each contributed between three and eight sessions of navigation and recall data." |

### Settings and material

**Material:** Concrete words naming items, each semantically related to the business it is delivered to and unrelated to the other items of the day, never repeated within a session; a virtual town of 17 businesses whose layout is fixed for each participant across sessions.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 15 | items per delivery day | stated | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 10 per session in two blocks of five; 8 in the first session (a first block of 1 practice and 2 test days); 27 to 77 test delivery days per participant (the Introduction gives 30 to 80); 1,840 in all | delivery days | stated | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>Method, Courier task, Game Play: "The first session was a special case, in which the first block of trials prior to the break consisted of the town learning phase, one practice delivery day, two test delivery days, and cumulative free recall."<br>Introduction: "A cumulative final free-recall task followed each five delivery days. Across multiple sessions, subjects completed between 30 and 80 delivery days with the same subject-specific virtual town layout"<br>Results, Recall Dynamics in Immediate Free-Recall Task: "As each subject contributed data from 27 to 77 lists (across 3 to 8 sessions)"<br>Method, Subjects: "The final data comprised 1,840 lists across 30 subjects" |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 90 min; three to eight sessions per participant | min | stated | Method, Courier task, Game Play: "Sessions varied in timing based on the efficiency of navigation, with an average duration of roughly 90 min."<br>Method, Subjects: "The 30 remaining young adults (ages 18–27, 13 Females) each contributed between three and eight sessions of navigation and recall data." |

### Combined games

- find way, inserted. Before each item and before the recall, the participant rides to the next named business; an arrow shows the way after 12 s. The next business is never visible from the current one. Navigation efficiency (excess path length) is a reported measure.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | An on-screen instruction names a business (for example, please find the Pet Store). | stated | Method, Courier task, Game Play: "Immediately following word presentation, the next onscreen navigation instruction appeared" |
| 2 | The participant rides there with the game controller; after 12 s an arrow on the street points toward it. The next business cannot be seen from the current one. | stated | Method, Courier task, Game Play: "In the town learning phase and on each delivery day, an arrow dynamically pointing in the direction of the target location appeared on the street after 12 s of navigating to ensure the experiment ran within a reasonable window of time."<br>Method, Courier task, Game Play: "For the navigation phase of each delivery day, 16 of the 17 total businesses were chosen as target locations in a pseudorandom sequence subject to the constraint that business i + 1 could not be seen from the location of business i." |
| 3 | On arrival, after 1000 ms plus or minus 250 ms, a word naming the delivered item is shown for 1600 ms and spoken aloud. | stated | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud." |
| 4 | The next business is named at once, and the ride and delivery repeat for 15 businesses. | stated | Method, Courier task, Game Play: "Immediately following word presentation, the next onscreen navigation instruction appeared"<br>Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day." |
| 5 | At the 16th business the screen goes black and a beep sounds. | stated | Method, Courier task, Game Play: "At the 16th location, rather than item presentation, subjects saw a black screen and heard a beep, indicating the beginning of the free recall phase." |
| 6 | The participant has 90 s to say aloud as many of the day's items as possible, in any order. | stated | Method, Courier task, Game Play: "During free recall, subjects had 90 s to recall as many items from this delivery day as they could in any order." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Serial position of the item in the delivery day: 1 to 15 (analyzed, not manipulated) | inferred | Results, Recall Dynamics in Immediate Free-Recall Task: "Figure 3A illustrates the serial position effect in our data."<br>Serial position is used in the analyses; nothing is varied by design. |
| Delivery location: one of 17 businesses, in a pseudorandom order chosen so that successive businesses are not visible from each other (analyzed through spatial distance) | stated | Method, Courier task, Game Play: "For the navigation phase of each delivery day, 16 of the 17 total businesses were chosen as target locations in a pseudorandom sequence subject to the constraint that business i + 1 could not be seen from the location of business i." |
| Experience with the town: session 1 to 3-8 (analyzed) | inferred | Results, Recall Dynamics in Immediate Free-Recall Task: "excess path decreased as sessions progressed, indicating increased knowledge of the spatial environment with time"<br>Session number is used as a measure of experience; it is not a designed condition. |

| Measurement | Basis | Evidence |
|---|---|---|
| Proportion of items recalled and its serial position curve | stated | Results, Recall Dynamics in Immediate Free-Recall Task: "Figure 3A illustrates the serial position effect in our data."<br>Results, Recall Dynamics in Immediate Free-Recall Task: "Overall, subjects exhibited high levels of overall recall (M = 71.5%, SD = 12.1%)" |
| Serial position of the first recalled item (recall initiation) | stated | Results, Recall Dynamics in Immediate Free-Recall Task: "Recall initiation showed a marked effect of Serial Position (Figure 3B)" |
| Temporal clustering: conditional response probability by lag and temporal clustering score | stated | Results, Recall Dynamics in Immediate Free-Recall Task: "Subjects exhibited a robust temporal clustering effect, successively recalling items delivered at proximate times during a given delivery day." |
| Spatial clustering: conditional response probability by distance between delivery locations and spatial clustering score | stated | Results, Recall Dynamics in Immediate Free-Recall Task: "Subjects exhibited a strong spatial clustering effect (Figure 3D)" |
| Inter-response times by output position, lag and distance | stated | Results, Recall Dynamics in Immediate Free-Recall Task: "we also analyzed IRTs as a joint function of output position and the number of items recalled." |
| Excess path length of each journey (actual minus shortest path) | stated | Method, Excess Path Length Analyses: "We then calculated the excess path length by subtracting the shortest navigation distance from the actual navigation distance" |
| EEG spectral power at encoding, subsequently recalled versus forgotten items | stated | Results, Spectral Correlates of Successful Memory Encoding and Retrieval: "comparing spectral estimates for the encoding of subsequently remembered and forgotten items." |
| EEG spectral power before correct recalls versus matched silent deliberation periods | stated | Results, Spectral Correlates of Successful Memory Encoding and Retrieval: "We compared average power estimates for successful recall versus matched deliberation events" |
| Classifier accuracy (AUC) for predicting encoding and retrieval success from EEG spectral features | stated | Results, Multivariate Analysis of Mnemonic Success: "We trained subject-specific multivariate classifiers to decode successful encoding and retrieval epochs on the basis of spectral features across all electrodes." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | authors | Keywords: "Keywords: spatial memory, episodic memory, theta oscillations, theta rhythm, gamma activity" |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | authors | Keywords: "Keywords: spatial memory, episodic memory, theta oscillations, theta rhythm, gamma activity" |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | authors | Abstract: "We investigated memory encoding and retrieval during a quasinaturalistic spatial-episodic memory task" |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | authors | Abstract: "We investigated memory encoding and retrieval during a quasinaturalistic spatial-episodic memory task" |
| [Recall](../processes/long_term_memory.md#hed-recall) | catalog |  |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | catalog | Linked to the catalog task; the paper does not analyze semantic clustering. |
| [Rehearsal](../processes/short_term_and_working_memory.md#hed-rehearsal) | catalog | Linked to the catalog task; the paper suggests navigation between items may limit rehearsal. |

### Participants and recording

**Participants:** n = 30. Thirty young adults (ages 18-27, 13 female) from the students and staff of the University of Pennsylvania and nearby institutions, each with three to eight sessions; 50 consented, 9 dropped for scheduling and 11 for motion sickness.

**Recorded:** EEG (128 channels, BioSemi Active-Two, 2048 Hz), Audio of spoken recalls, Navigation path in the virtual town

### Game model limits

The rule answers describe the items and their recall. The ride from one business to the next is a second, inserted game with no rule answers, so the model does not say that each item is met at the place it is delivered to, after a ride whose path is measured; that is only in the note of the combined game and the procedure.

### Notes

Not stated: the wording of the instructions, whether participants were told at the start that items would be tested, the word pool, how the spoken words were played (headphones or speakers), the length of a delivery day, and any payment. EEG analyses use only this immediate free recall. The PDF is the journal version (APA, J Exp Psychol Learn Mem Cogn 2024, 50(9)); the dataset README links the bioRxiv preprint under a different title. Timing: stimulus duration 1600 ms; response deadline 90 s of free recall.

## Cued recall task

Each business of the day is shown on screen for 6 s, one at a time in random order, and the participant tries to say aloud the item delivered there.

**In the study:** After the immediate free recall of each delivery day.

**In the dataset:** [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierClosedLoop`, [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierReadOnly`

### Relation to the catalog

**New variant of [Paired Associates Learning Task](../tasks/hedtsk_paired_associates_learning.md).** Cued recall of an item from the place where it was learned; nearest to the object-location pairs variant, but the pairs are a delivered word and a business in a navigated town, and the test follows a free recall of the same items.

The model differs from the base form on 6 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>A test of the items delivered during the day, cued by the place of delivery. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Method, Courier task, Game Play: "These words, aka delivered items, are never repeated within a session."<br>The items of the delivery day were studied once; this is a second test of them. |
| Rule: *What fills the interval?* | no value fits | nothing | inferred | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>The interval holds the ride to the 16th business and the 90-s free recall of the same items. An earlier test of the same material is neither an unrelated job nor another list, so no value fits; see not_in_vocabulary. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Method, Courier task, Game Play: "Each delivery day consisted of a navigation phase followed by two recall tasks"<br>All items of a delivery day are delivered before any test. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-minutes">minutes</a> (default) | minutes | inferred | The test follows the delivery day and its 90-s free recall, so items are held for minutes. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items-with-context">items with context</a>** | pairs (differs) | inferred | Introduction: "Upon arrival at each location, subjects learned what item they delivered."<br>Method, Courier task, Game Play: "Each delivered item was semantically related to its target business. However, items within a delivery day bore no particular semantic relation to one another."<br>Each item is learned at a particular business in a place in the town, and the paper analyzes recall by the spatial distance between delivery locations as well as by order; the item comes with where it was delivered. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>The participant is asked to recall all delivered items; the wording of the study instruction is not given. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>At the moment of study the word is shown and spoken and nothing is asked about it; the travel between items is modeled as a combined game. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-cued-recall">cued recall</a> (default) | cued recall | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Results, Cued and Cumulative Recall: "Our experiment, however, also included two supplementary memory tests: A cued recall test for each delivered item (with each business serving as a cue) and a cumulative free recall test following each block of five delivery days." |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Each business shown is one trial, with 6 s to recall the item delivered there. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The item delivered at the place is named aloud, with no set to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>The test follows the delivery day and its free recall. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>The test follows every trial or list, so the participant knows of it from the instructions or the first trials on; the paper does not quote the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment for performance, points or reward is mentioned. The courier role is a cover story for the job, not something won or lost. |
| Phases | **<a href="../tasks/vocabulary.html#phase-calibration">calibration</a>** | none (differs) | inferred | Method, Subjects: "The data collected from this experiment acted as training data for a separate experiment."<br>README: "There are two phases - "read-only" and "closed-loop". In read-only sessions, there is no classifier-based timing manipulation and participants simply perform the task in order to generate training data for the models used in subsequent closed-loop sessions." (source: dataset readme)<br>Results, Cued and Cumulative Recall: "We restricted our EEG analyses to the initial free recall task performed by subjects upon completion of each delivery day."<br>The sessions of this paper had no classifier acting on the recording. The paper says their data were training data for a separate experiment but not which recordings; its own EEG analyses and classifiers use only the immediate free recall, and it analyzes no EEG from this test. Only the dataset README, which calls the whole session read-only and its data training data for the models of later closed-loop sessions, places this test in a calibration phase. The paper does not describe the phase that follows. The closed-loop sessions are not part of this paper and are not modeled. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>Each word is shown and dictated aloud; the town is seen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>** | words (differs) | assumed | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Items studied as words in the town (inferred); the cue is a business shown on screen, assumed to be a rendered view of it (scenes). The paper does not say whether the cue showed the building or only its name; if only the name, the value would be words alone. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a>** | keys or buttons, computer screen (differs) | inferred | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The cue is on screen; spoken answers were recorded. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Each cue stays 6 s. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | open (not compared) | stated | Abstract: "subjects delivered items to landmarks in a desktop virtual environment and later recalled the delivered items."<br>Method, Courier task, Game Play: "Subjects played the role of a courier in a hybrid spatial-episodic memory task, riding a bicycle and delivering parcels to businesses located within a virtual town using a video game controller."<br>A virtual town shown on a desktop screen, which the participant moves through. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, Subjects: "The 30 remaining young adults (ages 18–27, 13 Females) each contributed between three and eight sessions of navigation and recall data." |

### Settings and material

**Material:** The businesses of the just-completed delivery day as cues; the items delivered there as answers.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 15 | cues per delivery day | inferred | Results, Cued and Cumulative Recall: "Our experiment, however, also included two supplementary memory tests: A cued recall test for each delivered item (with each business serving as a cue) and a cumulative free recall test following each block of five delivery days."<br>One cue for each delivered item; a delivery day has 15. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After free recall, a business of the day appears on screen for 6 s. | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location." |
| 2 | The participant tries to say aloud the item delivered there. | stated | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location."<br>Method, Courier task, Game Play: "Vocal responses were recorded and" |
| 3 | The businesses are cued one at a time in random order until each delivered item has been cued. | stated | Introduction: "Following the free recall, subjects completed a cued recall task, attempting to recall the item delivered at each (randomly) cued business location."<br>Results, Cued and Cumulative Recall: "Our experiment, however, also included two supplementary memory tests: A cued recall test for each delivered item (with each business serving as a cue) and a cumulative free recall test following each block of five delivery days." |

| Measurement | Basis | Evidence |
|---|---|---|
| Whether each item was recalled to its business cue, used to sort cumulative recall | stated | Figure 9 caption: "We categorized recall events at cumulative free recall into four conditions: FR (±) indicates whether subjects recalled a given item during immediate free recall, and CR (±) indicates whether subjects recalled a given item during cued recall." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | authors | Keywords: "Keywords: spatial memory, episodic memory, theta oscillations, theta rhythm, gamma activity" |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | coder | The cue is the place of delivery. |
| [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |

### Participants and recording

**Participants:** n = 30. Thirty young adults (ages 18-27, 13 female) from the students and staff of the University of Pennsylvania and nearby institutions, each with three to eight sessions; 50 consented, 9 dropped for scheduling and 11 for motion sickness.

**Recorded:** EEG (128 channels, BioSemi Active-Two, 2048 Hz), Audio of spoken recalls, Navigation path in the virtual town

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule interval_filler | `earlier_test` | The interval before the test holds an earlier test of the same material (here a free recall), which is neither unrelated distraction nor a new list. | Method, Courier task, Game Play: "Following completion of the free recall task, subjects completed a cued recall task. One business at a time appeared on screen for 6 seconds, during which subjects attempted to recall the item they delivered at this location." |

### Game model limits

Before the cued test the participant has already recalled the same items freely, in the 90 s at the end of each delivery day. The interval holds an earlier test of the same material, which is neither unrelated distraction nor a new list, so the model has no answer for it (a proposed value, earlier_test).

### Notes

The paper reports cued recall only as a way to sort items in cumulative recall; it gives no cued recall accuracy. It does not say whether the cue showed the building, its name, or both, nor whether the 16th business was cued. EEG from cued recall was not analyzed. Timing: stimulus duration 6 s per business cue; response deadline 6 s per cue.

## Cumulative free recall

The participant is asked to recall the items from the previous five delivery days and has 2 minutes to say aloud as many as possible, in any order.

**In the study:** After each block of five delivery days (after the first three in the first session), twice per session.

**In the dataset:** [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierClosedLoop`, [on004706](https://nemar.org/dataexplorer/detail?dataset_id=on004706) `NiclsCourierReadOnly`

### Relation to the catalog

**New variant of [Free Recall Task](../tasks/hedtsk_free_recall.md).** Closest to the final free recall variant (hedvar_free_recall__final_free_recall), but the paper does not say the test was unannounced, it comes after each block of five lists rather than once at the end, and the items were not studied again.

The model differs from the base form on 7 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | stated | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>A later test of all items of a block. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | Method, Courier task, Game Play: "These words, aka delivered items, are never repeated within a session."<br>Each item was studied once; it was tested before, in immediate free and cued recall, but not studied again. |
| Rule: *What fills the interval?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-interference-list">interference list</a>** | nothing (differs) | inferred | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>Between the delivery of an early item and this test come further delivery days, each with its own list to learn. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Method, Courier task, Game Play: "Each delivery day consisted of a navigation phase followed by two recall tasks"<br>All items of a delivery day are delivered before any test. |
| Rule: *How long is it held?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-minutes">minutes</a> (default)** | seconds (differs) | inferred | A block of five delivery days precedes the test; a session of two blocks lasts about 90 min, so items are held for minutes, up to most of an hour. |
| Rule: *What is studied?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items-with-context">items with context</a>** | items (differs) | inferred | Introduction: "Upon arrival at each location, subjects learned what item they delivered."<br>Method, Courier task, Game Play: "Each delivered item was semantically related to its target business. However, items within a delivery day bore no particular semantic relation to one another."<br>Each item is learned at a particular business in a place in the town, and the paper analyzes recall by the spatial distance between delivery locations as well as by order; the item comes with where it was delivered. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | inferred | Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>The participant is asked to recall all delivered items; the wording of the study instruction is not given. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | view | inferred | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>At the moment of study the word is shown and spoken and nothing is asked about it; the travel between items is modeled as a combined game. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-free-recall">free recall</a> | free recall | stated | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days" |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>The single 2-min recall period that closes each block of five delivery days is one trial with a set start and end. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-free-response">free response</a> | free response | stated | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The items are said aloud, with no set to pick from. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | stated | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>The recall comes after five delivery days. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | **<a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a>** | told in advance (differs) | inferred | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>The paper does not say whether the participant knew that all five days would be tested together. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No payment for performance, points or reward is mentioned. The courier role is a cover story for the job, not something won or lost. |
| Phases | **<a href="../tasks/vocabulary.html#phase-calibration">calibration</a>** | none (differs) | inferred | Method, Subjects: "The data collected from this experiment acted as training data for a separate experiment."<br>README: "There are two phases - "read-only" and "closed-loop". In read-only sessions, there is no classifier-based timing manipulation and participants simply perform the task in order to generate training data for the models used in subsequent closed-loop sessions." (source: dataset readme)<br>Results, Cued and Cumulative Recall: "We restricted our EEG analyses to the initial free recall task performed by subjects upon completion of each delivery day."<br>The sessions of this paper had no classifier acting on the recording. The paper says their data were training data for a separate experiment but not which recordings; its own EEG analyses and classifiers use only the immediate free recall, and it analyzes no EEG from this test. Only the dataset README, which calls the whole session read-only and its data training data for the models of later closed-loop sessions, places this test in a calibration phase. The paper does not describe the phase that follows. The closed-loop sessions are not part of this paper and are not modeled. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a>** | visual (differs) | stated | Method, Courier task, Game Play: "Upon arrival at the first 15 businesses, subjects waited for 1,000 ms ± a 250 ms jitter, after which a word appeared on screen for 1,600 ms while it was dictated aloud."<br>Each word is shown and dictated aloud; the town is seen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a> | words | inferred | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>Items studied as words; the recall prompt is text on screen. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-microphone">microphone</a> | computer screen, microphone | inferred | Method, Courier task, Game Play: "Vocal responses were recorded and"<br>The prompt is shown on screen (Figure 1B); spoken answers were recorded. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials (differs) | inferred | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>A single 2-min recall period; there is no run of trials. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | open (not compared) | stated | Abstract: "subjects delivered items to landmarks in a desktop virtual environment and later recalled the delivered items."<br>Method, Courier task, Game Play: "Subjects played the role of a courier in a hybrid spatial-episodic memory task, riding a bicycle and delivering parcels to businesses located within a virtual town using a video game controller."<br>A virtual town shown on a desktop screen, which the participant moves through. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Method, Subjects: "The 30 remaining young adults (ages 18–27, 13 Females) each contributed between three and eight sessions of navigation and recall data." |

### Settings and material

**Material:** All items delivered in the preceding five delivery days.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-list-length">list length</a> | 75 (items of five delivery days of 15) | items | inferred | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>Introduction: "subjects completed a route and delivered 15 unique items to unique businesses along the way. Then, after navigation to a 16th business, a blank screen prompted subjects to freely recall all of the delivered items from this delivery day."<br>Five delivery days of 15 items; fewer in the first block of the first session, which has two test days and one practice day. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 2 per session | recall periods | stated | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | After the fifth delivery day of a block (and its cued recall), the participant is asked to recall the items of the previous five delivery days. | stated | Results, Cued and Cumulative Recall: "In cumulative free recall, subjects attempted to recall all delivered items across the five preceding delivery days"<br>Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks." |
| 2 | For 2 minutes the participant says aloud as many of these items as possible, in any order. | stated | Method, Courier task, Game Play: "Each session consisted of two identical blocks, each consisting of five delivery days and a 2-min cumulative free recall of the preceding five delivery days (see Figure 1B). A break of approximately 10 min separated these two blocks."<br>Method, Courier task, Game Play: "Vocal responses were recorded and" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Item history in the immediate tests: recalled or not in free recall, recalled or not in cued recall (analyzed) | stated | Figure 9 caption: "We categorized recall events at cumulative free recall into four conditions: FR (±) indicates whether subjects recalled a given item during immediate free recall, and CR (±) indicates whether subjects recalled a given item during cued recall." |
| Delivery day within the block: 1 to 5, and serial position within the day (analyzed) | stated | Results, Cued and Cumulative Recall: "we see a long-term recency effect, with recall rates being highest for the final delivery day and lowest for the first delivery day." |

| Measurement | Basis | Evidence |
|---|---|---|
| Probability of recall by delivery day and serial position, split by the item's immediate recall history | stated | Figure 9 caption: "We categorized recall events at cumulative free recall into four conditions: FR (±) indicates whether subjects recalled a given item during immediate free recall, and CR (±) indicates whether subjects recalled a given item during cued recall."<br>Results, Cued and Cumulative Recall: "we see a long-term recency effect, with recall rates being highest for the final delivery day and lowest for the first delivery day." |
| Temporal and spatial clustering of recalls | stated | Results, Cued and Cumulative Recall: "subjects exhibited robust temporal (permutation test p &lt; .001, see the Method section) and spatial (permutation test p &lt; .001, see the Method section) clustering in cumulative free recall" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Episodic memory](../processes/long_term_memory.md#hed-episodic-memory) | authors | Keywords: "Keywords: spatial memory, episodic memory, theta oscillations, theta rhythm, gamma activity" |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | authors | Results, Cued and Cumulative Recall: "subjects exhibited robust temporal (permutation test p &lt; .001, see the Method section) and spatial (permutation test p &lt; .001, see the Method section) clustering in cumulative free recall"<br>The paper analyzes spatial clustering across delivery days. |
| [Recall](../processes/long_term_memory.md#hed-recall) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |

### Participants and recording

**Participants:** n = 30. Thirty young adults (ages 18-27, 13 female) from the students and staff of the University of Pennsylvania and nearby institutions, each with three to eight sessions; 50 consented, 9 dropped for scheduling and 11 for motion sickness.

**Recorded:** EEG (128 channels, BioSemi Active-Two, 2048 Hz), Audio of spoken recalls, Navigation path in the virtual town

### Notes

Not stated: whether participants expected the cumulative test the first time, and whether the practice delivery day's items were included in the first cumulative recall of the first session. EEG from cumulative recall was not analyzed. Timing: response deadline 2 min.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Town learning task: 2 answers are still `assumed`
- Courier task delivery day with immediate free recall: 2 answers are still `assumed`
- Courier task delivery day with immediate free recall: 9 differences from the base form of hedtsk_free_recall
- Courier task delivery day with immediate free recall:   rule interval_filler: 'distraction', catalog 'nothing'
- Courier task delivery day with immediate free recall:   rule retention_interval: 'minutes', catalog 'seconds'
- Courier task delivery day with immediate free recall:   rule studied_material: 'items_with_context', catalog 'items'
- Courier task delivery day with immediate free recall:   phases: ['calibration'], catalog []
- Courier task delivery day with immediate free recall:   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Courier task delivery day with immediate free recall:   facet stimulus_type: ['scenes', 'tones', 'words'], catalog ['words']
- Courier task delivery day with immediate free recall:   facet task_io_device: ['computer_screen', 'handheld_controller', 'microphone'], catalog ['computer_screen', 'microphone']
- Courier task delivery day with immediate free recall:   facet trial_structure: ['deadline_trials', 'self_paced_trials'], catalog ['fixed_time_trials']
- Courier task delivery day with immediate free recall:   combined_with: [('find_way', 'inserted')], catalog []
- Cued recall task: 3 answers are still `assumed`
- Cued recall task: 1 answers have no value that fits
- Cued recall task: 6 differences from the base form of hedtsk_paired_associates_learning
- Cued recall task:   rule studied_material: 'items_with_context', catalog 'pairs'
- Cued recall task:   phases: ['calibration'], catalog []
- Cued recall task:   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Cued recall task:   facet stimulus_type: ['scenes', 'words'], catalog ['words']
- Cued recall task:   facet task_io_device: ['computer_screen', 'microphone'], catalog ['computer_screen', 'keys_or_buttons']
- Cued recall task:   facet trial_structure: ['deadline_trials', 'fixed_time_trials'], catalog ['fixed_time_trials']
- Cumulative free recall: 2 answers are still `assumed`
- Cumulative free recall: 7 differences from the base form of hedtsk_free_recall
- Cumulative free recall:   rule interval_filler: 'interference_list', catalog 'nothing'
- Cumulative free recall:   rule retention_interval: 'minutes', catalog 'seconds'
- Cumulative free recall:   rule studied_material: 'items_with_context', catalog 'items'
- Cumulative free recall:   game_answer told: 'not_stated', catalog 'told_in_advance'
- Cumulative free recall:   phases: ['calibration'], catalog []
- Cumulative free recall:   facet stimulus_modality: ['auditory', 'visual'], catalog ['visual']
- Cumulative free recall:   facet trial_structure: ['deadline_trials'], catalog ['fixed_time_trials']
