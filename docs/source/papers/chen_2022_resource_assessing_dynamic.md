# Chen et al. (2022)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Chen, K., Wang, R., Huang, J., Gao, F., Yuan, Z., Qi, Y., &amp; Wu, H. (2022). A resource for assessing dynamic binary choices in the adult brain using EEG and mouse-tracking. Scientific Data, 9, 416.

**Paper:** DOI [10.1038/s41597-022-01538-5](https://doi.org/10.1038/s41597-022-01538-5); [full text read](https://doi.org/10.1038/s41597-022-01538-5)

**Datasets:** NEMAR [on003766](https://nemar.org/dataexplorer/detail?dataset_id=on003766); OpenNeuro [ds003766](https://openneuro.org/datasets/ds003766)

**Model file:** `data/paper_models/chen_2022_resource_assessing_dynamic.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published Data Descriptor; full text extracted from the PDF. It has no supplement.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md, participants.tsv and .nemar/metadata.json of dataset on003766 (OpenNeuro ds003766). The mirror holds no events sidecar.

**Tasks modeled:** Food pre-rating, Food choice task, Image choice task, Word choice task, Resting state with a timed fixation cross (dataset label resting)

## Session structure

**experimental visit.** One visit with EEG throughout the four recorded sessions: resting state, food choice (with the food ratings before it), image choice, and word choice. Each choice task ran in three blocks with two 2-min breaks for impedance checks; breaks were also given between tasks.

**Order of the parts:** fixed. Methods, Participants and task overview: "got the monetary compensation of approximately MOP 60 for one experimental session." Fig. 1 caption: "(d) Timeline of the four different sessions." Methods, Experimental procedures: "Although the time to finish all of the tasks is long, we attempted to give participants enough break time during the task and between the tasks." Methods, Session 2: Food choice task: "Three hundred and twenty pictures depicting various types of food were selected from Food-Pics Extended14 for both the pre-rating and food choice tasks." The paper does not state the order outright. The sessions are numbered 1 to 4, Fig. 1d lays them out on one timeline in that order, and the ratings are called a pre-rating, so a fixed order 1-4 with the ratings before the food choice is inferred. The compensation is given for one experimental session, so all four took place in one visit.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | resting state: fixation cross 7 s then blank 1 s, two blocks of 50 trials | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | About 16 minutes by Fig. 1d, with a 2-min break between blocks. The participant looks at a central fixation cross; the authors analyze microstates. |
| 2 | food pre-rating | modeled below: **Food pre-rating** | Before the food choice task; when, and whether EEG was recorded, is not stated. |
| 3 | food choice task | modeled below: **Food choice task** | About 26 minutes, three blocks. |
| 4 | image choice task | modeled below: **Image choice task** | About 27 minutes, three blocks. |
| 5 | word choice task | modeled below: **Word choice task** | About 26 minutes, three blocks. |

## Food pre-rating

A food picture appears at the center of the screen and the participant rates it on a five-point scale for how much they like its taste, how healthy it is, and how much they want to eat it after the experiment.

**In the study:** Part of Session 2, before the food choice task.

### Relation to the catalog

**New task.** Ratings of pictures, not items of a questionnaire; Take Questionnaire is the nearest catalog task. Recoded 2026-12-17 from report_on_self to respond_based_on_rules with rule_asks evaluate; the relation is still new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>The participant is shown a food picture and rates it on a five-point scale for how much they like it, how healthy it is and how much they want to eat it after the experiment. The pictures are stimuli presented one at a time, each with an instructed judgment, which is Respond based on rules. The rating is the participant's opinion of the item and no rating is correct, so the rule asks the participant to evaluate (provisional ruling of 2026-12-17). The earlier choice, report_on_self, has been removed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Nothing competes with the rating. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Nothing comes before the picture to say what to do. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>The rating depends on the picture and the question; nothing is held for comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Every picture is rated. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-evaluate">evaluate</a> | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>The participant gives an opinion of each food on a five-point scale (liking, healthiness, wanting to eat). The healthiness rating is also an opinion: the paper asks what the participant thinks, not what norms say. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>The participants were told what to rate. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-switches-on-cue">switches on cue</a> | inferred | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>The three aspects are presented in random order and the question names the aspect to rate. The paper does not say whether the three questions alternate from picture to picture or come in separate passes (see notes); if they came in passes the answer would be changes_by_block. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Each rating is a trial of its own. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Every picture is rated, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Five numbered steps with words at both ends. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 5 | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Each of the three ratings is asked for every picture. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>The participants were required to give the rating. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How much the participant likes the taste of the food. | - |  |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Methods, Session 2: Food choice task: "Participants were asked to judge whether the target food was healthy or not"<br>Methods, Session 2: Food choice task: "One denotes “extremely unhealthy” while five denotes “extremely healthy”"<br>Five numbered steps with words at both ends. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 5 | stated | Methods, Session 2: Food choice task: "Participants were asked to judge whether the target food was healthy or not"<br>Methods, Session 2: Food choice task: "One denotes “extremely unhealthy” while five denotes “extremely healthy”" |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Each of the three ratings is asked for every picture. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Methods, Session 2: Food choice task: "Participants were asked to judge whether the target food was healthy or not"<br>The participants were required to give the rating. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How healthy the food is. | - |  |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-ordered-scale">ordered scale</a> | stated | Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>Methods, Session 2: Food choice task: "One denotes “I don’t want it at all” while five denotes “I desperately want it”"<br>Five numbered steps with words at both ends. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 5 | stated | Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>Methods, Session 2: Food choice task: "One denotes “I don’t want it at all” while five denotes “I desperately want it”" |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Each of the three ratings is asked for every picture. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>The participants were required to give the rating. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How much the participant wants to eat the food after the experiment. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Nothing won or lost is described. |
| Phases | none | inferred | No phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a> | stated | Methods, Session 2: Food choice task: "Three hundred and twenty pictures depicting various types of food were selected from Food-Pics Extended14 for both the pre-rating and food choice tasks." |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>The device used to give the rating is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and task overview: "Thirty-one college students (18–33 years old, average: 20.68 years old;"<br>Ages 18 to 33 cover the young-adult range and, at the top, the adult range. |

### Settings and material

**Material:** The 320 food photographs of the choice task, one at a time at the center of the screen, with a five-point scale.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320 pictures, each rated on three aspects | pictures | inferred | Methods, Session 2: Food choice task: "Three hundred and twenty pictures depicting various types of food were selected from Food-Pics Extended14 for both the pre-rating and food choice tasks."<br>Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>The same 320 pictures were used for the ratings and the choice task; the paper does not give the number of rating trials directly. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A food picture appears at the center of the screen. | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale" |
| 2 | The participant rates its taste, its healthiness, or how much they want to eat it after the experiment, on a five-point scale; the three aspects come in random order. | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly."<br>Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Methods, Session 2: Food choice task: "Participants were asked to judge whether the target food was healthy or not"<br>Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Aspect rated: taste, healthiness, wanting to eat | stated | Methods, Session 2: Food choice task: "Firstly, participants were required to rate the target food from three aspects, which were presented randomly." |

| Measurement | Basis | Evidence |
|---|---|---|
| Taste rating (1 extremely unsavory to 5 extremely delicious) | stated | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale" |
| Healthiness rating (1 extremely unhealthy to 5 extremely healthy) | stated | Methods, Session 2: Food choice task: "Participants were asked to judge whether the target food was healthy or not" |
| Wanting rating (1 do not want it at all to 5 desperately want it) | stated | Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | coder | Methods, Session 2: Food choice task: "Participants needed to rate the taste of the target food presented at the center of the screen by a five-point Likert scale"<br>Methods, Session 2: Food choice task: "In the third rating, participants were asked to judge how much they wanted to eat the target food after the experiment"<br>Rating liking and wanting is a judgment of each food's worth to the participant. |

### Participants and recording

**Participants:** n = 31. Thirty-one right-handed college students, 18-33 years old (mean 20.68), 14 male, with normal or corrected-to-normal vision and no reported neurological or psychiatric history. Four were excluded from the authors' validation analyses (one for accuracy below 90% on the semantic tasks, two for 20 Hz EEG noise, one for too few clean epochs).

### Game model limits

The list of answers gives the three ratings of each food picture. That they come in random order is only in the procedure.

### Notes

Not stated in the paper: whether EEG was recorded during the ratings (the behavioral files in the dataset are named only for the three choice tasks, and the authors analyze no rating EEG), the device used to rate, the pacing, whether the three aspects were rated in three passes or together for each picture, how long the ratings took, and when they were done relative to the resting state. The paper does not say how the ratings were used, for example to form the food pairs. Dataset files compared with the paper: README.md and participants.tsv agree with it (31 participants, 14 male, ages 18-33, mean 20.68, all right-handed). .nemar/metadata.json line 6 (a NEMAR summary, not written by the authors) says participants completed resting state and two mouse-tracking tasks (food preference choices and semantic judgments); the paper describes three choice tasks, with image and word semantic judgments as separate sessions. .nemar/metadata.json lines 80-85 list National Natural Science Foundation of China awards 81871504 and 82071935 as funding; the paper's acknowledgements name other funders.

## Food choice task

Two food pictures appear in the upper left and upper right corners of the screen. The participant moves the mouse from a start box at the bottom of the screen to the food they prefer and clicks it; the chosen picture is outlined for a second.

**In the study:** Session 2 of the single experimental visit; preceded by ratings of the same food pictures.

**In the dataset:** [on003766](https://nemar.org/dataexplorer/detail?dataset_id=on003766) `foodchoice`

### Relation to the catalog

**New task.** No catalog task is a report of which of two things the participant prefers. Take Questionnaire is the nearest catalog task of the same game type; the choice tasks with described options (Delay Discounting, Effort-Based Decision Making) state what each option pays, which this task does not. Recoded 2026-12-17 from report_on_self to respond_based_on_rules with rule_asks evaluate; the relation is still new_task. Take Questionnaire, named above, is no longer of the same game type.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>Table 1: "A food preference task based on mouse-tracking."<br>On every trial the participant is shown two foods and moves the mouse to the one they prefer and clicks it. The pair is the stimulus and the instructed choice is applied to it, so the game is Respond based on rules. A preference between two foods is an opinion of the items and no choice is correct, so the rule asks the participant to evaluate (provisional ruling of 2026-12-17: an evaluation may be given by picking the preferred item among those presented). Choose for payoff was rejected because nothing pays: the paper describes no outcome shown, won or delivered, and the options are pictures of foods, not statements of what they pay. This rests on the paper's silence; if a chosen food was given to the participant, the task would be Choose for payoff. Keep control with challenge reach_target was weighed and rejected: the mouse path expresses the choice and nothing makes steering hard. The earlier choice, report_on_self, has been removed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>The second food is the alternative to choose from, not something that calls for a different response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "The participant could click the start box once they were ready."<br>Methods, Session 2: Food choice task: "up for 800 to 1500 ms (mean = 1150 ms)."<br>The start box and the fixation cross come before the pair but say nothing about it. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>The two foods are compared with each other on the screen; nothing is held in mind. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The participant clicks a food on every trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-evaluate">evaluate</a> | inferred | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The participant gives an opinion of the two foods by picking the preferred one, for which no answer is correct (provisional ruling of 2026-12-17: picking the preferred item among those presented is an evaluation). |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The participants were asked to choose the preferred food. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The same choice is asked on every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Session 2: Food choice task: "The participant could click the start box once they were ready."<br>Methods, Session 2: Food choice task: "Upon click, the selected picture would be highlighted in blue for 1000 ms."<br>Methods, Session 2: Food choice task: "up for 800 to 1500 ms (mean = 1150 ms)."<br>Each pair is a trial: start box, pair, click, highlight, fixation cross. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>Every pair is answered, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>One of two foods is picked on every trial, by moving the mouse to it. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen."<br>Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Participants and task overview: "got the monetary compensation of approximately MOP 60 for one experimental session."<br>The paper does not say that a chosen food was given to the participant or that anything was won or lost. The payment for taking part is not a motivator. |
| Phases | none | inferred | The ratings of the same pictures come before the task but are a separate task; within the choice task no phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Experimental procedures: "All stimuli were presented on the screen against a black background (RGB: 0,0,0)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a> | stated | Methods, Session 2: Food choice task: "Three hundred and twenty pictures depicting various types of food were selected from Food-Pics Extended14 for both the pre-rating and food choice tasks."<br>Photographs of food from the Food-Pics Extended set. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Experimental procedures: "Participants were instructed to sit in an adjustable chair, whose eyes were approximately 60 cm away from the monitor"<br>Methods, Session 2: Food choice task: "by continuously moving the mouse to their favorite food box and clicking it." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | stated | Methods, Session 2: Food choice task: "The participant could click the start box once they were ready."<br>The task has no conditions to block or mix. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and task overview: "Thirty-one college students (18–33 years old, average: 20.68 years old;"<br>Ages 18 to 33 cover the young-adult range and, at the top, the adult range. |

### Settings and material

**Material:** Pairs of food photographs from Food-Pics Extended, shown on a black background in the upper left and upper right corners of a monitor, with a grey start box at the bottom center.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320 (160 pairs, each shown twice), in three blocks | trials | stated | Methods, Session 2: Food choice task: "There were 160 pairs of pictures in the formal task, with each pair appearing twice."<br>Methods, Experimental procedures: "All three tasks were divided into three blocks, interleaved with two breaks when the experimenter could check the impedance of the electrodes and supplement saline if necessary."<br>320 is 160 pairs times two. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 26, with two 2-min breaks | min | stated | Methods, Session 2: Food choice task: "This session took about 26 minutes. There were two 2-min breaks in this task." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A grey box with the word start appears at the bottom center of the screen; the participant clicks it when ready. | stated | Methods, Session 2: Food choice task: "The participant could click the start box once they were ready."<br>Methods, Experimental procedures: "at the start of each trial, showing up at the bottom center of the screen." |
| 2 | Two food pictures appear in the upper left and upper right corners of the screen. | stated | Methods, Session 2: Food choice task: "Two pictures of target food appeared in the upper left and upper right corner of the screen." |
| 3 | The participant moves the mouse to the preferred food and clicks it. | stated | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it." |
| 4 | The chosen picture is outlined for 1000 ms. | stated | Methods, Session 2: Food choice task: "Upon click, the selected picture would be highlighted in blue for 1000 ms." |
| 5 | A fixation cross is shown for 800 to 1500 ms. | stated | Methods, Session 2: Food choice task: "up for 800 to 1500 ms (mean = 1150 ms)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Food pair: 160 pairs of food pictures, each pair shown twice | stated | Methods, Session 2: Food choice task: "There were 160 pairs of pictures in the formal task, with each pair appearing twice." |

| Measurement | Basis | Evidence |
|---|---|---|
| Choice (left or right food) | stated | Usage Notes: "The food choice task has two response markers"<br>Technical Validation, Decoding choices with EEG: "For all three tasks, participants needed to click on the left or right option for a given pair of options." |
| Response time | stated | Data Records, Behavioral and mouse-tracking preprocessing steps: "The behavioral analyses were performed separately, including reaction times (RT), accuracy, and mouse trajectory."<br>Fig. 4 caption: "(a) Reaction time distribution of the food choice task." |
| Mouse trajectory, time-normalized to 101 bins and flipped to one side | stated | Technical Validation, Behavioral validation: "We averaged all mouse trajectories in the food choice task and across two conditions (animate vs. inanimate) in the image choice and word choice tasks."<br>Data Records, Behavioral and mouse-tracking preprocessing steps: "the time windows combining trials and responses were sliced into 101 identical time bins using linear interpolation" |
| ERPs at Cz for left versus right choices, and time-frequency power at C3, Cz and C4 | stated | Technical Validation, Food choice task EEG: "For each participant, the data were merged and averaged into two ERPs (left vs. right)." |
| Accuracy of decoding the left or right choice from EEG | stated | Technical Validation, Decoding choices with EEG: "Decoding analyses were performed in MNE-Python combined with Scikit-learn, using the support vector machine classifier" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | authors | Abstract: "intended as a resource for examining the dynamic decision process of semantics and preference choices in the human brain."<br>The authors describe the food task as a preference choice; value-based decision making is the process of choosing by preference. |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | coder | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>Choosing the preferred food requires judging the worth of each. |
| [Choice commitment](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-choice-commitment) | coder | Technical Validation, Behavioral validation: "We averaged all mouse trajectories in the food choice task and across two conditions (animate vs. inanimate) in the image choice and word choice tasks."<br>The trajectory is used to follow the choice as it forms before the click. |
| [Response execution](../processes/motor_preparation_timing_and_execution.md#hed-response-execution) | coder | Methods, Session 2: Food choice task: "The participants were asked to choose the preferred one by continuously moving the mouse to their favorite food box and clicking it."<br>The response is a continuous mouse movement to the chosen box. |

### Participants and recording

**Participants:** n = 31. Thirty-one right-handed college students, 18-33 years old (mean 20.68), 14 male, with normal or corrected-to-normal vision and no reported neurological or psychiatric history. Four were excluded from the authors' validation analyses (one for accuracy below 90% on the semantic tasks, two for 20 Hz EEG noise, one for too few clean epochs).

**Recorded:** EEG (128 channels, EGI, 1000 Hz), mouse tracking (cursor trajectory)

### Game model limits

The rule answers do not say that two foods are shown as a pair and that the preference is given by moving the mouse to one of them and clicking; that is only in the procedure, and the list of answers says only that there are two options.

### Notes

Not stated in the paper: the wording of the instruction (beyond choosing the preferred food), any emphasis on speed, a response deadline, whether the cursor was visible and where it started, how the food pairs were formed, whether the left and right positions of a pair were swapped on its second showing, practice trials, and whether any chosen food was given to the participant (the wanting rating asks about eating after the experiment, but delivery is not described). The paper calls the selection frame blue but gives RGB 0, 255, 0, which is green. Game type: Keep control (challenge reach_target) was weighed and rejected because the cursor movement only carries out a single choice between two fixed boxes; see the game_type reasoning. Dataset files compared with the paper: README.md and participants.tsv agree with it (31 participants, 14 male, ages 18-33, mean 20.68, all right-handed). .nemar/metadata.json line 6 (a NEMAR summary, not written by the authors) says participants completed resting state and two mouse-tracking tasks (food preference choices and semantic judgments); the paper describes three choice tasks, with image and word semantic judgments as separate sessions. .nemar/metadata.json lines 80-85 list National Natural Science Foundation of China awards 81871504 and 82071935 as funding; the paper's acknowledgements name other funders. Timing: between trials 800-1500 ms (mean 1150).

## Image choice task

A picture of an object appears at the center of the screen. The participant moves the mouse from a start box at the bottom of the screen to the upper-left or upper-right option, animate or inanimate, and clicks it; the chosen option is outlined for a second.

**In the study:** Session 3 of the single experimental visit.

**In the dataset:** [on003766](https://nemar.org/dataexplorer/detail?dataset_id=on003766) `imagechoice`

### Relation to the catalog

**New task.** The catalog has no semantic categorization task (judging whether an object is living or not). Its classification tasks either judge a word's lexical status (Lexical Decision) or use semantic categories only as primes or fluency cues.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>Table 1: "A semantic classification task for images based on mouse-tracking."<br>The participant applies an instructed rule (animate or inanimate) to the object in front of them and gives one response, so the game is Respond based on rules. Keep control with challenge reach_target was weighed because the response is a continuous cursor movement to a fixed box: it was rejected because each stimulus calls for one response under a rule, which the definition of Keep control sends to Respond based on rules, and because the measures are accuracy, response time and how far the path bends toward the other option, not how well the cursor is kept under control. Make movement and Find way were rejected because the path matters as an expression of the classification, not as a movement or route in itself. The catalog treats a mouse-tracking response the same way in its Mouse-Tracking Simon variant of the Simon task. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Nothing in the display is arranged to call for the other response; the unchosen option is simply the other label. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Only the start box precedes the object, and it is clicked by the participant, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | The answer depends on the object shown and the rule alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>Every trial ends with a click on one of the two options. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The participant says which of two categories, animate or inanimate, the object belongs to. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | inferred | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The participant is told to decide whether the object is animate or inanimate. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | The same classification is asked throughout. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Session 3: Image choice task: "There were 320 trials in total."<br>Each trial starts with a click on the start box and ends with the choice. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>Every trial calls for the classification response; animate and inanimate objects are equally frequent. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>One of two options is clicked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Participants and task overview: "got the monetary compensation of approximately MOP 60 for one experimental session."<br>Nothing won or lost is described, and no instruction on speed or accuracy is reported. The payment for taking part is not a motivator. |
| Phases | none | inferred | No phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Experimental procedures: "All stimuli were presented on the screen against a black background (RGB: 0,0,0)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a> | stated | Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>Images of animate and inanimate objects made by the authors; the paper does not say whether they are photographs or drawings. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Experimental procedures: "Participants were instructed to sit in an adjustable chair, whose eyes were approximately 60 cm away from the monitor"<br>Methods, Session 3: Image choice task: "by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Session 3: Image choice task: "button at the bottom center of the screen, as shown in Fig. 1b."<br>Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>The participant starts each trial by clicking the start box (stated). Animate and inanimate objects are mixed in a pseudo-random order within the run, which makes the trials interleaved (inferred). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and task overview: "Thirty-one college students (18–33 years old, average: 20.68 years old;"<br>Ages 18 to 33 cover the young-adult range and, at the top, the adult range. |

### Settings and material

**Material:** Pictures of 80 animate and 80 inanimate objects made by the authors, shown at the center of a black screen, with the two category labels in the upper corners and a grey start box at the bottom center.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320 (160 images, each shown twice), in three blocks | trials | stated | Methods, Session 3: Image choice task: "There were 320 trials in total."<br>Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>Methods, Experimental procedures: "All three tasks were divided into three blocks, interleaved with two breaks when the experimenter could check the impedance of the electrodes and supplement saline if necessary." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 27, with two 2-min breaks | min | stated | Methods, Session 3: Image choice task: "It took participants around 27 minutes to complete this session. There were two 2-min breaks in this task." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A grey box with the word start appears at the bottom center of the screen; the participant clicks it. | stated | Methods, Session 3: Image choice task: "button at the bottom center of the screen, as shown in Fig. 1b."<br>Methods, Experimental procedures: "at the start of each trial, showing up at the bottom center of the screen." |
| 2 | A picture of an object appears at the center of the screen, with the two options, animate and inanimate, in the upper left and upper right corners. | stated | Methods, Session 3: Image choice task: "Once started, the target object image would appear at the center."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse." |
| 3 | The participant moves the mouse to the option that fits the object and clicks it. | stated | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse." |
| 4 | The chosen option is outlined for 1000 ms. | stated | Methods, Session 3: Image choice task: "Upon click, the selected option would be highlighted in blue and lasted for 1000 ms." |
| 5 | A fixation cross is shown for 800 to 1500 ms. | stated | Methods, Session 3: Image choice task: "A fixation cross would subsequently show up and last for 800–1500 ms randomly." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Object category: animate, inanimate | stated | Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order." |
| Side of the animate option: left, right (counterbalanced across trials) | stated | Methods, Session 3: Image choice task: "options were counterbalanced across all trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time | stated | Data Records, Behavioral and mouse-tracking preprocessing steps: "The behavioral analyses were performed separately, including reaction times (RT), accuracy, and mouse trajectory." |
| Accuracy | stated | Data Records, Behavioral and mouse-tracking preprocessing steps: "The behavioral analyses were performed separately, including reaction times (RT), accuracy, and mouse trajectory." |
| Mouse trajectory and its deviation toward the other option | stated | Technical Validation, Behavioral validation: "We averaged all mouse trajectories in the food choice task and across two conditions (animate vs. inanimate) in the image choice and word choice tasks."<br>Technical Validation, Behavioral validation: "We observed a larger deviation for the inanimate condition in both image choice and word choice tasks" |
| ERPs at Cz for animate versus inanimate objects, and time-frequency power at C3, Cz and C4 | stated | Technical Validation, Image choice task EEG: "In particular, we observed more positive ERP amplitude over Cz for animate than inanimate stimuli." |
| Accuracy of decoding the left or right choice from EEG | stated | Technical Validation, Decoding choices with EEG: "Decoding analyses were performed in MNE-Python combined with Scikit-learn, using the support vector machine classifier" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Table 1: "A semantic classification task for images based on mouse-tracking."<br>Table 1 calls it a semantic classification task that measures the semantic process. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Table 1: "A semantic classification task for images based on mouse-tracking." |
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | coder | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The object in the picture must be recognized before it can be classified. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>One of two responses is chosen on each trial. |

### Participants and recording

**Participants:** n = 31. Thirty-one right-handed college students, 18-33 years old (mean 20.68), 14 male, with normal or corrected-to-normal vision and no reported neurological or psychiatric history. Four were excluded from the authors' validation analyses (one for accuracy below 90% on the semantic tasks, two for 20 Hz EEG noise, one for too few clean epochs).

**Recorded:** EEG (128 channels, EGI, 1000 Hz), mouse tracking (cursor trajectory)

### Notes

Not stated in the paper: the wording of the instruction, any emphasis on speed or accuracy, a response deadline, whether the cursor was visible and where it started, practice trials, and whether the images are photographs or drawings. The paper calls the selection frame blue but gives RGB 0, 255, 0, which is green. Only correct trials were kept in the authors' analyses. Game type: Keep control (challenge reach_target) was weighed and rejected; see the game_type reasoning. Dataset files compared with the paper: README.md and participants.tsv agree with it (31 participants, 14 male, ages 18-33, mean 20.68, all right-handed). .nemar/metadata.json line 6 (a NEMAR summary, not written by the authors) says participants completed resting state and two mouse-tracking tasks (food preference choices and semantic judgments); the paper describes three choice tasks, with image and word semantic judgments as separate sessions. .nemar/metadata.json lines 80-85 list National Natural Science Foundation of China awards 81871504 and 82071935 as funding; the paper's acknowledgements name other funders. Timing: between trials 800-1500 ms.

## Word choice task

A written Chinese word naming an object appears at the center of the screen. The participant moves the mouse from a start box at the bottom of the screen to the upper-left or upper-right option, animate or inanimate, and clicks it; the chosen option is outlined for a second.

**In the study:** Session 4 of the single experimental visit.

**In the dataset:** [on003766](https://nemar.org/dataexplorer/detail?dataset_id=on003766) `wordchoice`

### Relation to the catalog

**New task.** Same procedure as the image choice task with words; the catalog has no semantic categorization task. Lexical Decision also classifies written words but asks whether the item is a word.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Table 1: "A semantic classification task for written words based on mouse-tracking."<br>The participant applies an instructed rule (animate or inanimate) to the object in front of them and gives one response, so the game is Respond based on rules. Keep control with challenge reach_target was weighed because the response is a continuous cursor movement to a fixed box: it was rejected because each stimulus calls for one response under a rule, which the definition of Keep control sends to Respond based on rules, and because the measures are accuracy, response time and how far the path bends toward the other option, not how well the cursor is kept under control. Make movement and Find way were rejected because the path matters as an expression of the classification, not as a movement or route in itself. The catalog treats a mouse-tracking response the same way in its Mouse-Tracking Simon variant of the Simon task. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | As in the image choice task, from which the procedure is carried over: Nothing in the display is arranged to call for the other response; the unchosen option is simply the other label. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | As in the image choice task, from which the procedure is carried over: Only the start box precedes the object, and it is clicked by the participant, not a cue. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | As in the image choice task, from which the procedure is carried over: The answer depends on the object shown and the rule alone. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>As in the image choice task, from which the procedure is carried over: Every trial ends with a click on one of the two options. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | stated | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Table 1: "A semantic classification task for written words based on mouse-tracking."<br>As in the image choice task, from which the procedure is carried over: The participant says which of two categories, animate or inanimate, the object belongs to. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>As in the image choice task, from which the procedure is carried over: The participant is told to decide whether the object is animate or inanimate. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | As in the image choice task, from which the procedure is carried over: The same classification is asked throughout. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Usage Notes: "There are three types of EEG event markers in all three binary choice tasks. The first is the trial index marker. Its value ranges from “0000” to “0319”, corresponding to the fixation starting from the first trial to the 320th trial"<br>The trial index marker is stated for all three choice tasks, so the word task is run as discrete trials. As in the image choice task, from which the procedure is carried over: Each trial starts with a click on the start box and ends with the choice. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>As in the image choice task, from which the procedure is carried over: Every trial calls for the classification response; animate and inanimate objects are equally frequent. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>One of two options is clicked on every trial, as in the image choice task. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | Methods, Participants and task overview: "got the monetary compensation of approximately MOP 60 for one experimental session."<br>Nothing won or lost is described, and no instruction on speed or accuracy is reported. The payment for taking part is not a motivator. |
| Phases | none | inferred | No phases are described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Experimental procedures: "All stimuli were presented on the screen against a black background (RGB: 0,0,0)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-asian-characters">asian characters</a> | stated | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 4: Word choice task: "two raters of Chinese linguistics background were invited to name the pictures and reached an agreement upon the 80 animate and 80 inanimate nouns."<br>Chinese written nouns: real words, written in Chinese characters. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Technical Validation, Decoding choices with EEG: "For all three tasks, participants needed to click on the left or right option for a given pair of options."<br>Fig. 3 caption: "Data acquisition scenario with the computer mouse"<br>Methods, Experimental procedures: "Participants were instructed to sit in an adjustable chair, whose eyes were approximately 60 cm away from the monitor"<br>The click on the left or right option is stated for all three tasks, and the data were acquired with the computer mouse. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Eighty images of animate objects and 80 inanimate objects were collected and designed by ourselves. Each image appeared twice in a pseudo-randomized order."<br>The procedure is carried over from the image choice task: the participant starts each trial, and animate and inanimate items are mixed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants and task overview: "Thirty-one college students (18–33 years old, average: 20.68 years old;"<br>Ages 18 to 33 cover the young-adult range and, at the top, the adult range. |

### Settings and material

**Material:** Eighty animate and 80 inanimate Chinese written nouns, the names of the image-task pictures, matched on word frequency and number of strokes, shown at the center of a black screen with the two category labels in the upper corners.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 320 (160 words, each shown twice), in three blocks | trials | stated | Usage Notes: "There are three types of EEG event markers in all three binary choice tasks. The first is the trial index marker. Its value ranges from “0000” to “0319”, corresponding to the fixation starting from the first trial to the 320th trial, respectively."<br>Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Experimental procedures: "All three tasks were divided into three blocks, interleaved with two breaks when the experimenter could check the impedance of the electrodes and supplement saline if necessary."<br>The trial index markers run to the 320th trial in all three choice tasks, and all three tasks were divided into three blocks. The words replace the 160 pictures of the image task, each of which was shown twice. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 26, with two 2-min breaks | min | stated | Methods, Session 4: Word choice task: "This session took around 26 minutes. There were two 2-min breaks in this task." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A grey box with the word start appears at the bottom center of the screen; the participant clicks it. | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Experimental procedures: "at the start of each trial, showing up at the bottom center of the screen."<br>Carried over from the image choice task. |
| 2 | A Chinese word naming an object appears at the center of the screen, with the two options, animate and inanimate, in the upper left and upper right corners. | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>The words replace the pictures of the image choice task. |
| 3 | The participant moves the mouse to the option that fits the word and clicks it. | inferred | Technical Validation, Decoding choices with EEG: "For all three tasks, participants needed to click on the left or right option for a given pair of options."<br>Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Participants need to determine whether the object is an animate or inanimate thing by clicking on the corresponding option in the upper left or upper right corner of the screen with a mouse."<br>Carried over from the image choice task. |
| 4 | The chosen option is outlined for 1000 ms. | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "Upon click, the selected option would be highlighted in blue and lasted for 1000 ms."<br>Carried over from the image choice task. |
| 5 | A fixation cross is shown for 800 to 1500 ms. | inferred | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "A fixation cross would subsequently show up and last for 800–1500 ms randomly."<br>Carried over from the image choice task. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Word category: animate, inanimate (matched on word frequency and number of strokes) | stated | Methods, Session 4: Word choice task: "two raters of Chinese linguistics background were invited to name the pictures and reached an agreement upon the 80 animate and 80 inanimate nouns."<br>Methods, Session 4: Word choice task: "Two word types were also matched regarding word frequency" |
| Side of the animate option: left, right | stated | Usage Notes: "In the image choice and word choice task, there are four types of stimulus markers, from “0400” to “0403”, which correspond to: (1) showing an animate object, the animate option appears on the left; (2) showing an animate object, the animate option appears on the right;"<br>Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>Methods, Session 3: Image choice task: "options were counterbalanced across all trials."<br>Counterbalancing is stated for the image task and carried over; the stimulus markers of both tasks code the side of the animate option. |

| Measurement | Basis | Evidence |
|---|---|---|
| Response time | stated | Data Records, Behavioral and mouse-tracking preprocessing steps: "The behavioral analyses were performed separately, including reaction times (RT), accuracy, and mouse trajectory." |
| Accuracy | stated | Data Records, Behavioral and mouse-tracking preprocessing steps: "The behavioral analyses were performed separately, including reaction times (RT), accuracy, and mouse trajectory." |
| Mouse trajectory and its deviation toward the other option | stated | Technical Validation, Behavioral validation: "We averaged all mouse trajectories in the food choice task and across two conditions (animate vs. inanimate) in the image choice and word choice tasks."<br>Technical Validation, Behavioral validation: "We observed a larger deviation for the inanimate condition in both image choice and word choice tasks" |
| ERPs at Cz for animate versus inanimate words, and time-frequency power at C3, Cz and C4 | stated | Technical Validation, Word choice task EEG: "we replicated more positive ERP amplitude over Cz for animate than inanimate words." |
| Accuracy of decoding the left or right choice from EEG | stated | Technical Validation, Decoding choices with EEG: "Decoding analyses were performed in MNE-Python combined with Scikit-learn, using the support vector machine classifier" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | authors | Table 1: "A semantic classification task for written words based on mouse-tracking."<br>Table 1 calls it a semantic classification task for written words. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Table 1: "A semantic classification task for written words based on mouse-tracking." |
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>The item is a written word that must be read. |
| [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition) | coder | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words." |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Methods, Session 4: Word choice task: "The procedure of the word choice task was almost identical with the image choice task, as shown in Fig. 1c. All the pictures from session three were replaced by their corresponding Chinese written words."<br>One of two responses is chosen on each trial. |

### Participants and recording

**Participants:** n = 31. Thirty-one right-handed college students, 18-33 years old (mean 20.68), 14 male, with normal or corrected-to-normal vision and no reported neurological or psychiatric history. Four were excluded from the authors' validation analyses (one for accuracy below 90% on the semantic tasks, two for 20 Hz EEG noise, one for too few clean epochs).

**Recorded:** EEG (128 channels, EGI, 1000 Hz), mouse tracking (cursor trajectory)

### Notes

The paper describes this task only as almost identical to the image choice task with the pictures replaced by their Chinese names, so most of the procedure and settings are inferred from the image task. Not stated: the font and size of the words, the wording of the instruction, any emphasis on speed or accuracy, a response deadline, and practice trials. Game type: Keep control (challenge reach_target) was weighed and rejected; see the game_type reasoning. Dataset files compared with the paper: README.md and participants.tsv agree with it (31 participants, 14 male, ages 18-33, mean 20.68, all right-handed). .nemar/metadata.json line 6 (a NEMAR summary, not written by the authors) says participants completed resting state and two mouse-tracking tasks (food preference choices and semantic judgments); the paper describes three choice tasks, with image and word semantic judgments as separate sessions. .nemar/metadata.json lines 80-85 list National Natural Science Foundation of China awards 81871504 and 82071935 as funding; the paper's acknowledgements name other funders. Timing: between trials 800-1500 ms.

## Resting state with a timed fixation cross (dataset label resting)

The participant looks at a fixation cross in the middle of the screen for 7 seconds, then at a blank screen for 1 second, 50 times in each of two blocks with a 2-minute break between them, while EEG is recorded.

**In the study:** Session 1 of the single experimental visit, before the food rating and the three choice tasks.

**In the dataset:** [on003766](https://nemar.org/dataexplorer/detail?dataset_id=on003766) `resting`

### Relation to the catalog

**Base form of [Rest Task](../tasks/hedtsk_rest.md).** The paper calls the recording resting state and gaze is not monitored, so it is the Rest Task and not the Fixate Task, although the participants were asked to look at the cross. It differs from the base form in that the cross is shown in 7-s trials separated by 1-s blanks rather than throughout a block.

The model differs from the base form on 1 answer; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-hold-state">Hold state</a> | Hold state | inferred | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>The participant is asked to look at the fixation cross and has nothing to answer or report; keeping the eyes on the cross is the whole job, which is Hold state. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default)** | continuous (differs) | stated | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>The paper divides the rest into trials of a 7-s cross and a 1-s blank screen, and the blank marks the end of each one. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Nothing is won or lost; payment for taking part is not a motivator. |
| Phases | none | none | inferred | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>Each trial is a cross and a blank with nothing to do in either; no phase of the vocabulary applies. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | open (not compared) | stated | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>The fixation cross on the screen is what the participant looks at. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a> | open (not compared) | inferred | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>Here the cross is not an aid to another task but the target the participant is asked to look at, so it is the material of the task, as in the catalog's Fixate Task. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | open (not compared) | stated | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>The cross is shown at the center of the screen. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | open (not compared) | stated | Methods, Session 1: Resting-state: "Session 1: Resting-state. The resting-state session consisted of two blocks, with 50 trials in each block."<br>Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>The paper divides each block into 50 trials of a 7-s cross and a 1-s blank, paced by the program; there is no response. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants and task overview: "Thirty-one college students (18–33 years old, average: 20.68 years old;"<br>Ages 18 to 33 cover the young-adult range and, at the top, the adult range. |

### Settings and material

**Material:** A fixation cross at the center of the screen, alternating with a blank screen.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 50 per block, 2 blocks | trials | stated | Methods, Session 1: Resting-state: "Session 1: Resting-state. The resting-state session consisted of two blocks, with 50 trials in each block." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 6.7 | min | inferred | Methods, Session 1: Resting-state: "Session 1: Resting-state. The resting-state session consisted of two blocks, with 50 trials in each block."<br>Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s."<br>50 trials of 7 s plus 1 s each make 400 s per block. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant looks at a fixation cross at the center of the screen for 7 s; the screen then goes blank for 1 s. | stated | Methods, Session 1: Resting-state: "In each trial, participants were asked to look at the fixation cross at the center of the screen for 7 s, followed by a blank lasting for 1 s." |
| 2 | This repeats 50 times in a block; there are two blocks with a 2-minute break between them. | stated | Methods, Session 1: Resting-state: "Session 1: Resting-state. The resting-state session consisted of two blocks, with 50 trials in each block."<br>Methods, Session 1: Resting-state: "There was a 2-min break between the two blocks." |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG microstates of the first 6 s after each cross onset, in 2-s epochs | stated | Methods, EEG preprocessing: "we extracted the first 6-second data after fixation onset and segmented it into 2000 ms epochs"<br>Technical Validation, Resting-state EEG: "We conducted the microstate analysis and identified four topography states" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | catalog |  |

### Participants and recording

**Participants:** n = 31. Thirty-one right-handed college students, 18-33 years old (mean 20.68), 14 male, with normal or corrected-to-normal vision and no reported neurological or psychiatric history. Four were excluded from the authors' validation analyses (one for accuracy below 90% on the semantic tasks, two for 20 Hz EEG noise, one for too few clean epochs).

**Recorded:** EEG (128 channels, EGI, 1000 Hz)

### Notes

The paper and the dataset call this resting state. It is matched to hedtsk_rest although the participants were asked to look at the cross: an eyes-open rest with a fixation mark, called resting state and with gaze not monitored, is the Rest Task. Not stated: whether gaze was monitored, the exact instruction beyond looking at the cross, and whether the eyes were to stay open during the 1-s blanks. The dataset files say nothing about this recording beyond its label and the word resting-state. Timing: stimulus duration 7 s; between trials 1 s.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Food pre-rating: 2 answers are still `assumed`
- Food choice task: 1 answers are still `assumed`
- Image choice task: 1 answers are still `assumed`
- Word choice task: 1 answers are still `assumed`
- Resting state with a timed fixation cross (dataset label resting): 1 answers are still `assumed`
- Resting state with a timed fixation cross (dataset label resting): 1 differences from the base form of hedtsk_rest
- Resting state with a timed fixation cross (dataset label resting):   rule temporal_structure: 'discrete_trials', catalog 'continuous'
- Resting state with a timed fixation cross (dataset label resting): relation is 'base_form' but the job differs (1 of the lines above)
- Resting state with a timed fixation cross (dataset label resting): no session places this task
