# Vianney et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Vianney, J.-M., Swaminathan, S., Newson, J. J., Parameshwaran, D., Subramaniyam, N. P., Roy, S. S., Machunda, R., Sapuli, A., Pramanik, S., Kumar, J. V. A., Tiwari, P., Mathuram, G. N. M., Bembeleza, L. B., Laiser, J. P., Luhwago, W. J., Maduka, T. P., Mollel, J. O., Mollel, N. G., Mugizi, A. A., Mwamakula, I. L., Rweyemamu, R. E., Samweli, U. F., Simpito, J. I., Shirima, K. E., Anbalagan, A., Arumugam, S. K., Dhanapal, V., Gunasekaran, K., Kashyap, N., Kumar, D., Pandey, D., Pandey, P., Panneerselvam, A., Rai, S., Rajendran, P., Sekar, S., Sivalingam, O., Soni, P., Soni, P., &amp; Thiagarajan, T. C. (2025). EEG Data Quality in Large-Scale Field Studies in India and Tanzania. eNeuro, 12(7), ENEURO.0006-25.2025.

**Paper:** DOI [10.1523/ENEURO.0006-25.2025](https://doi.org/10.1523/ENEURO.0006-25.2025); [full text read](https://doi.org/10.1523/ENEURO.0006-25.2025)

**Datasets:** NEMAR [on007358](https://nemar.org/dataexplorer/detail?dataset_id=on007358); OpenNeuro [ds007358](https://openneuro.org/datasets/ds007358)

**Model file:** `data/paper_models/vianney_2025_eeg_data_quality.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Extended Data of the paper: cumulative distributions of bad channels and epochs (Figs. 3-1, 4-1), the analysis code and sample EEG data. Analysis rather than procedure; not available to the coder.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of NEMAR dataset on007358 (OpenNeuro ds007358): the paper's abstract and a note that the dataset is a subset with participant metadata; nothing on the tasks.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of NEMAR dataset on007358: 2,000 rows with site, age, age group, income, MHQ score and sex.
- **dataset summary** (other; fragments, 2026-12-09): The NEMAR metadata summary of dataset on007358, which lists the task labels found in its file names (ec, eo, pc); the mirror of the dataset holds no task sidecar or events file.

**Tasks modeled:** Resting state with eyes closed and eyes open (dataset labels ec, eo), Raven's progressive matrix task (dataset label pc)

## Session structure

**field visit.** One visit of about an hour at a field site. An approximately 3-minute session information questionnaire on the participant's current physical and mental state comes before the EEG. The EEG protocol is 3 minutes of rest with eyes closed, 3 minutes with eyes open and two to five minutes of Raven's matrices. The Mental Health Quotient and demographic, life-context and lifestyle questions (30 minutes to 1 hour, on a tablet or read out by the researcher) are given along with the EEG protocol.

**Order of the parts:** not stated. Methods, Questionnaires and survey administration: "A session form taking ∼3 min to complete was also administered prior to the start of EEG recording" Methods, Field EEG protocol and data quality monitoring: "A session information questionnaire was administered prior to the start of recording and queried the mental and physical status of the participant" Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min." Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)." Methods, Questionnaires and survey administration: "extensive demographic, life context, and lifestyle questions were administered along with the EEG protocol." Methods, Questionnaires and survey administration: "Depending on the mode of collection, the questionnaires took anywhere from 30 min to 1 h to complete." Results: "Only participants for whom the full EEG and survey protocol was completed were included (total of 1 h per participant)." Only the session information questionnaire is placed (before the recording). The paper lists the eyes-closed, eyes-open and Raven's recordings in that order in the text and in Table 1 but does not say they were run in that order, nor whether the long questionnaires came before or after the EEG.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | session information questionnaire (symptoms, medication, substances, last meal, sleep, mood, alertness) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | About 3 min, before the EEG recording. |
| 2 | resting state with eyes closed and with eyes open, EEG | modeled below: **Resting state with eyes closed and eyes open (dataset labels ec, eo)** | 3 min each. |
| 3 | Raven's progressive matrices, EEG | modeled below: **Raven's progressive matrix task (dataset label pc)** | 2 to 5 min. |
| 4 | Mental Health Quotient and demographic, life-context and lifestyle questions | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | 30 min to 1 h, self-completed on a tablet or administered by a researcher; place relative to the EEG not stated. |

## Resting state with eyes closed and eyes open (dataset labels ec, eo)

The participant sits quietly for 3 minutes with eyes closed and for 3 minutes with eyes open, looking at the surroundings rather than at the laptop or the researcher, while EEG is recorded.

**In the study:** Part of the field EEG protocol recorded from every participant, before or after the Raven's task (order not stated).

**In the dataset:** [on007358](https://nemar.org/dataexplorer/detail?dataset_id=on007358) `ec`, [on007358](https://nemar.org/dataexplorer/detail?dataset_id=on007358) `eo`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** Seated rest with eyes closed and with eyes open, 3 minutes each, the low end of the 3 to 10 minutes of the base form; eye state is a catalog manipulation. In the eyes-open part the participant looks around at the surroundings instead of at a fixation mark. Recorded at field sites, not in a laboratory.

The model does not differ from the base form on any answer.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold a state</a> | Hold a state | inferred | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min."<br>Methods, Field EEG protocol and data quality monitoring: "During the EO task, participants were instructed to look at their surroundings, rather than the laptop or the researcher."<br>The participant is asked to sit quietly with the eyes closed or open for 3 minutes each, with nothing presented and nothing to answer; keeping that state is the whole job, which is Hold a state. The recording is instructed rest at a field site, not a ward recording without instruction, so it is not Be observed. No fixation mark is shown in the eyes-open part, so it is not Fixate either. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | continuous | inferred | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min."<br>Each eye state is one unbroken stretch of rest, and nothing in it marks a trial. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; the paper mentions no reward. Payment for taking part is not stated and would not be a motivator. |
| Phases | none | none | inferred | Two 3-minute recordings, one per eye state, with no parts within them. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-outdoors">outdoors</a> (nearest value) | open (not compared) | stated | Methods, Participant recruitment: "Recordings were carried out in various locations including offices, schools, and open air."<br>Methods, Comparison of conditions: "Within our data, we made comparisons between multiple recording conditions including recordings conducted indoor versus outdoor and during summer versus winter months."<br>Recordings were made by mobile field teams wherever the participants were: offices, schools and open-air locations, rural and urban, never in a laboratory. outdoors fits the open-air recordings; the indoor field recordings (offices, schools) have no value, and the lab default is not true either, so the fit is nearest and a value for a field site is proposed under not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Methods, Participant recruitment: "Participants were age 18+ in Tanzania and age 13+ in India."<br>Methods, Participant recruitment: "Study participants were recruited in multiple locations in India and Tanzania according to a sampling frame designed to cover a broad range of income groups (low, medium, and high) across the lifespan"<br>Results, Comparison of peak alpha frequency: "In India, where data were available for age 13"<br>Participants were 13 and over in India and 18 and over in Tanzania, sampled across the lifespan; the peak alpha analysis runs from age 13-15 to 65-74. So adolescents, young adults, adults and older adults were tested. No group is defined by a diagnosis. |

### Settings and material

**Material:** None: the participant sits with eyes closed, then (or before) with eyes open looking at the surroundings.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 3 per eye state | min | stated | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min."<br>Table 2: "Three minutes of 16-channel EEG with eyes closed"<br>Table 2: "Three minutes of 16-channel EEG with eyes open and looking ahead" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Electrodes are placed and a test recording is checked for signal quality; the protocol starts only when it passes. | stated | Methods, Field EEG protocol and data quality monitoring: "Experimental protocols were initiated only after the test signal passed this quality test." |
| 2 | The participant sits quietly with eyes closed for 3 minutes. | stated | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min." |
| 3 | The participant sits quietly with eyes open for 3 minutes, looking at the surroundings rather than at the laptop or the researcher. | stated | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min."<br>Methods, Field EEG protocol and data quality monitoring: "During the EO task, participants were instructed to look at their surroundings, rather than the laptop or the researcher." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Eye state: closed, open | stated | Methods, Field EEG protocol and data quality monitoring: "Resting-state EEG was collected when participants were sitting quietly with their eyes closed (EC) for 3 min and eyes open (EO) for 3 min." |
| Recording place and season: indoor, outdoor; summer, winter (compared for the eyes-closed recordings only) | stated | Methods, Comparison of conditions: "Within our data, we made comparisons between multiple recording conditions including recordings conducted indoor versus outdoor and during summer versus winter months."<br>These are conditions under which recordings happened to be made, compared afterwards; they were not assigned by design. |
| Country: India, Tanzania; sex: male, female | stated | Methods, EEG data quality analysis: "The quality of EEG recordings from India (EC, N = 3,402; EO, N = 3,413; TASK, N = 3,241) and Tanzania (EC, N = 2,418;"<br>Results, Difference between conditions: "We next compared the percentage of bad channels during the EC condition between measurements conducted in females, who on average tend to have longer hair, versus males (Table 3)."<br>Properties of the participant, not of the task. |

| Measurement | Basis | Evidence |
|---|---|---|
| Percentage of bad channels and of bad 2-s epochs by the FASTER and PREP criteria, compared with lab benchmark datasets | stated | Methods, EEG data quality analysis: "Each EEG recording was evaluated for the percentage of bad epochs and bad channels based on the criteria proposed by the FASTER and PREP methods." |
| Peak alpha frequency (7-12 Hz) in the eyes-closed recording, by age group | stated | Methods, Calculation of peak alpha frequency: "Peak alpha frequency was computed for the resting EC condition by identifying the peak value within the alpha range" |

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

**Participants:** n = 5831. The analyses use the first 5,831 records: 3,413 participants in India (age 13 and over; Tamil Nadu and the National Capital Region) and 2,418 in Tanzania (age 18 and over; Arusha and Manyara regions), sampled across income groups, ages, sexes and settlement types, from Hadzabe hunter-gatherers to office workers. The program had recorded 7,933 participants by the time of writing. Dataset on007358 holds a subset of 2,000 (participants.tsv).

**Recorded:** EEG (16 channels, Emotiv FLEX 2 Gel, wireless)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet experimental_environment | `field_site` | The recording is taken to the participants by a mobile team and made wherever they are found - offices, schools, homes, village or open-air sites - instead of in a laboratory. Defined by the uncontrolled, non-laboratory place of recording, indoors or out; outdoors covers only the open-air part and real_world is for tasks that are themselves everyday activities. Another task in this class: a resting EEG or an auditory oddball recorded in participants' homes or schools with a portable system. No candidate in data/vocabulary_candidates.json is the same idea; the paper model gregory_2021_eeg_alpha_theta proposes the related value online for tasks done over the internet. | Methods, Participant recruitment: "Recordings were carried out in various locations including offices, schools, and open air." |

### Game model limits

The recordings were made at field sites (offices, schools, open air) by mobile teams, and the vocabulary has only outdoors for the open-air part, so experimental_environment is nearest (proposed value field_site).

### Notes

The paper does not say in what order the eyes-closed and eyes-open recordings came, whether they came before or after the Raven's task, or how the participant was told when to open the eyes. The methods text says that in the eyes-open part participants looked at their surroundings, while Table 2 says eyes open and looking ahead; the model follows the methods text. The dataset files say nothing about the task: the labels ec and eo are matched to EC and EO of the paper by name. The dataset participants.tsv lists Tanzanian participants older than the oldest group in the paper's peak alpha analysis (Fig. 5 ends at 65-74): 19 rows in the age group 75-84 and one 85+ (participants.tsv line 1762); the paper gives no upper age limit, so this is a difference of detail, not a contradiction.

## Raven's progressive matrix task (dataset label pc)

While EEG is recorded, the participant works for two to five minutes on Raven's progressive matrices: each item is a pattern with a missing piece, and the participant picks the piece that completes it.

**In the study:** Part of the field EEG protocol recorded from every participant (TASK in the paper), with the resting-state recordings.

**In the dataset:** [on007358](https://nemar.org/dataexplorer/detail?dataset_id=on007358) `pc`

### Relation to the catalog

**Base form of [Matrix Reasoning Task](../tasks/hedtsk_ravens_progressive_matrices.md).** Named Raven's progressive matrix task, citing Raven (2000); the paper gives only its duration (two to five minutes), not the version, items, answer format or device, so the match rests on the name. The device facet is empty because the paper does not say it, not because none was used. No score of the task is reported; the recording serves as a task condition for EEG data quality. The recording lasts only two to five minutes, so at most a few items can have been given: a reduced item set whose size and selection the paper does not state.

The model differs from the base form on 2 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-problem">Solve a puzzle</a> | Solve a puzzle | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Table 2: "Two to five minutes of 16-channel EEG when performing a Raven's progressive matrix task"<br>The paper names the task only as Raven's progressive matrices. In that task the answer to each item has to be worked out by finding the rules of the pattern, which is Solve a puzzle, the game type of the catalog task. The paper does not describe the items or the answer format. |
| Rule: *What does the player produce?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-produced-one-answer">one answer</a> (default) | one answer | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Each item of Raven's progressive matrices has one answer, the missing piece. |
| Rule: *Does the player get feedback on tries before the final answer?* | <a href="../tasks/vocabulary.html#rule-solve-problem-attempts-single-attempt">single attempt</a> (default) | single attempt | assumed | No feedback is mentioned; Raven's items are answered once. |
| Rule: *Does the problem stay in front of the player?* | <a href="../tasks/vocabulary.html#rule-solve-problem-problem-in-view-stays-in-view">stays in view</a> (default) | stays in view | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>In Raven's matrices the pattern stays in front of the participant while the item is worked on. |
| Rule: *What must the player find?* | <a href="../tasks/vocabulary.html#rule-solve-problem-what-is-worked-out-hidden-rule">hidden rule</a> (default) | hidden rule | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Each Raven's item is solved by finding the rules that change the pattern from cell to cell. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Table 2: "Two to five minutes of 16-channel EEG when performing a Raven's progressive matrix task"<br>Each matrix is one problem with its own answer; the paper itself gives only the length of the recording. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>The piece picked for each item is the game's own answer; no other answer is described. The paper names only Raven's progressive matrices, whose items ask the participant to pick the missing piece from alternatives; the answer format itself is not described. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | no number given | open | - | The number of alternatives is not given. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Each Raven's item is answered before the next. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Picking the missing piece has to be explained before the first item; the paper does not describe the instructions. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; the paper mentions no reward. Payment for taking part is not stated and would not be a motivator. |
| Phases | none | none | assumed | The paper describes no parts such as practice items. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Raven's matrices are figures to be looked at; the paper does not describe them. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | abstract patterns | assumed | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Raven's matrices are geometric patterns; taken from the catalog task, as the paper does not describe the items. |
| Facet: Task I/O device | **none** | writing device (differs) | assumed | Methods, Field EEG protocol and data quality monitoring: "During the EO task, participants were instructed to look at their surroundings, rather than the laptop or the researcher."<br>The paper does not say how the items were shown or answered. A laptop was present during the recordings and questionnaires were given on a tablet to those used to one, so a screen is likely, but neither is said of the Raven's task; the facet is left empty rather than guessed. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>** | self paced trials, deadline trials (differs) | assumed | Table 2: "Two to five minutes of 16-channel EEG when performing a Raven's progressive matrix task"<br>The recording lasted two to five minutes, which suggests the participant worked through the items at their own pace; the paper does not say whether there was a time limit or a fixed number of items. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-outdoors">outdoors</a> (nearest value) | open (not compared) | stated | Methods, Participant recruitment: "Recordings were carried out in various locations including offices, schools, and open air."<br>Methods, Comparison of conditions: "Within our data, we made comparisons between multiple recording conditions including recordings conducted indoor versus outdoor and during summer versus winter months."<br>Recordings were made by mobile field teams wherever the participants were: offices, schools and open-air locations, rural and urban, never in a laboratory. outdoors fits the open-air recordings; the indoor field recordings (offices, schools) have no value, and the lab default is not true either, so the fit is nearest and a value for a field site is proposed under not_in_vocabulary. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-older-adults">older adults</a> | not a catalog facet | stated | Methods, Participant recruitment: "Participants were age 18+ in Tanzania and age 13+ in India."<br>Methods, Participant recruitment: "Study participants were recruited in multiple locations in India and Tanzania according to a sampling frame designed to cover a broad range of income groups (low, medium, and high) across the lifespan"<br>Results, Comparison of peak alpha frequency: "In India, where data were available for age 13"<br>Participants were 13 and over in India and 18 and over in Tanzania, sampled across the lifespan; the peak alpha analysis runs from age 13-15 to 65-74. So adolescents, young adults, adults and older adults were tested. No group is defined by a diagnosis. |

### Settings and material

**Material:** Raven's progressive matrices (the version, number of items and number of options are not given).

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2-5 | min | stated | Table 2: "Two to five minutes of 16-channel EEG when performing a Raven's progressive matrix task" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Electrodes are placed and a test recording is checked for signal quality; the protocol starts only when it passes. | stated | Methods, Field EEG protocol and data quality monitoring: "Experimental protocols were initiated only after the test signal passed this quality test." |
| 2 | The participant views matrix patterns with a missing element and chooses the completion, for two to five minutes, while EEG is recorded. | assumed | Methods, Field EEG protocol and data quality monitoring: "In addition, all participants completed a Raven's progressive matrix task (TASK) (Raven, 2000)."<br>Table 2: "Two to five minutes of 16-channel EEG when performing a Raven's progressive matrix task"<br>The paper names the task and gives its duration; the steps of an item are those of Raven's progressive matrices as the catalog describes them. |

| Manipulation | Basis | Evidence |
|---|---|---|
| None within the task; country (India, Tanzania) is compared | inferred | Methods, EEG data quality analysis: "The quality of EEG recordings from India (EC, N = 3,402; EO, N = 3,413; TASK, N = 3,241) and Tanzania (EC, N = 2,418;"<br>The paper describes no condition of the Raven's task; its recordings are compared across the two countries and with a benchmark dataset. |

| Measurement | Basis | Evidence |
|---|---|---|
| Percentage of bad channels and of bad 2-s epochs by the FASTER and PREP criteria, compared with lab benchmark datasets | stated | Methods, EEG data quality analysis: "Each EEG recording was evaluated for the percentage of bad epochs and bad channels based on the criteria proposed by the FASTER and PREP methods."<br>Results, Percentage of bad channels: "In the case of the TASK condition (Fig. 3C), BM1 and BM2 had a significantly lower percentage of bad channels (p &lt; 0.05) using the PREP method" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Inductive reasoning](../processes/reasoning_and_problem_solving.md#hed-inductive-reasoning) | catalog |  |
| [Analogical reasoning](../processes/reasoning_and_problem_solving.md#hed-analogical-reasoning) | catalog |  |
| [Pattern recognition](../processes/face_and_object_perception.md#hed-pattern-recognition) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog |  |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | catalog |  |

### Participants and recording

**Participants:** n = 5831. The analyses use the first 5,831 records: 3,413 participants in India (age 13 and over; Tamil Nadu and the National Capital Region) and 2,418 in Tanzania (age 18 and over; Arusha and Manyara regions), sampled across income groups, ages, sexes and settlement types, from Hadzabe hunter-gatherers to office workers. The Raven's analyses use 5,622 Raven's recordings of these participants (India 3,241, Tanzania 2,381); the paper says all participants completed the task, and the N of each analysis counts the records acquired up to the day the analysis began. The program had recorded 7,933 participants by the time of writing. Dataset on007358 holds a subset of 2,000 (participants.tsv).

**Recorded:** EEG (16 channels, Emotiv FLEX 2 Gel, wireless)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet experimental_environment | `field_site` | The recording is taken to the participants by a mobile team and made wherever they are found - offices, schools, homes, village or open-air sites - instead of in a laboratory. Defined by the uncontrolled, non-laboratory place of recording, indoors or out; outdoors covers only the open-air part and real_world is for tasks that are themselves everyday activities. Another task in this class: a resting EEG or an auditory oddball recorded in participants' homes or schools with a portable system. No candidate in data/vocabulary_candidates.json is the same idea; the paper model gregory_2021_eeg_alpha_theta proposes the related value online for tasks done over the internet. | Methods, Participant recruitment: "Recordings were carried out in various locations including offices, schools, and open air." |

### Game model limits

The rules and the list of answers say that a hidden rule is worked out and one option picked, but not how the items were built. The recordings were made at field sites (offices, schools, open air), for which the vocabulary has only outdoors, so experimental_environment is nearest (proposed value field_site).

### Notes

The paper does not say which version of the matrices was used, how many items, how many options, whether there was a time limit, on what device the items were shown and answered, what instructions were given, or where the task fell relative to the rest recordings. No Raven's score is reported. The dataset label pc is explained nowhere: the README, dataset_description.json, participants.json and CHANGES of on007358 do not mention it, and the local mirror holds no task sidecar or events file (the repository listing in nemar-metadata shows one events file per recording, but every one, pc included, holds only the header row onset, duration, trial_type); the link of pc to this task is inferred from there being three labels and three recordings in the paper. The dataset participants.tsv lists Tanzanian participants older than the oldest group in the paper's peak alpha analysis (Fig. 5 ends at 65-74): 19 rows in the age group 75-84 and one 85+ (participants.tsv line 1762); the paper gives no upper age limit, so this is a difference of detail, not a contradiction.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Resting state with eyes closed and eyes open (dataset labels ec, eo): 1 answers are still `assumed`
- Resting state with eyes closed and eyes open (dataset labels ec, eo): 1 answers use the nearest value
- Resting state with eyes closed and eyes open (dataset labels ec, eo): 0 differences from the base form of hedtsk_rest
- Raven's progressive matrix task (dataset label pc): answer 1: options is empty; the form 'categories' has a number of them
- Raven's progressive matrix task (dataset label pc): 6 answers are still `assumed`
- Raven's progressive matrix task (dataset label pc): 1 answers use the nearest value
- Raven's progressive matrix task (dataset label pc): 2 differences from the base form of hedtsk_ravens_progressive_matrices
- Raven's progressive matrix task (dataset label pc):   facet task_io_device: [], catalog ['writing_device']
- Raven's progressive matrix task (dataset label pc):   facet trial_structure: ['self_paced_trials'], catalog ['deadline_trials', 'self_paced_trials']
