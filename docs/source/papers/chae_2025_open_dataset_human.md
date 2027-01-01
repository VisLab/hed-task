# Chae et al. (2026)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Chae, V. J., Grootswagers, T., Bode, S., &amp; Feuerriegel, D. (2026). An open dataset of human electroencephalographic and behavioural responses to food images. Scientific Data, 13, 1562.

**Paper:** DOI [10.1038/s41597-026-07920-x](https://doi.org/10.1038/s41597-026-07920-x); [full text read](https://doi.org/10.1038/s41597-026-07920-x)

**Datasets:** NEMAR [on007012](https://nemar.org/dataexplorer/detail?dataset_id=on007012); OpenNeuro [ds007012](https://openneuro.org/datasets/ds007012)

**Model file:** `data/paper_models/chae_2025_open_dataset_human.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper (Scientific Data 13, 1562, 2026); full text extracted from the PDF. The file name keeps the year of the 2025 preprint.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on007012 (OpenNeuro ds007012): experiment details, main files and additional data.
- **dataset sidecar** (dataset file; full text, 2026-12-09): task-categorisation_events.json of dataset on007012 (OpenNeuro ds007012): event and column descriptions of the categorisation recording.
- **dataset participants** (dataset file; full text, 2026-12-09): participants.tsv and participants.json of dataset on007012 (OpenNeuro ds007012): age, gender codes and suggested exclusions.

**Tasks modeled:** Food categorisation task, Healthiness, tastiness and willingness to eat ratings, Food go/no-go task, Paired food choice task

## Session structure

**Session 1 (in person, EEG).** In a testing booth with EEG: five practice trials, then the food categorisation task (about 45 min with breaks), then the ratings of the same images in Qualtrics. Participants had not eaten for at least three hours.

**Order of the parts:** fixed. Methods: "In Session 1, participants performed a food categorisation task (Fig. 1B) in a testing booth while EEG was recorded. Participants then rated the same food images on healthiness, tastiness, and willingness to eat." Methods, Participants: "Participants were instructed to refrain from eating any food for a minimum of three hours prior to both in-person sessions."

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | practice trials of the categorisation task | not modeled here | Five trials. |
| 2 | food categorisation task | modeled below: **Food categorisation task** | 360 trials in six blocks of 60. |
| 3 | healthiness, tastiness and willingness to eat ratings | modeled below: **Healthiness, tastiness and willingness to eat ratings** | In Qualtrics, not recorded with EEG. |

**Session 2 (in person, behavioural).** About one week after Session 1: the food go/no-go task and the paired food choice task in PsychoPy, with foods chosen from the participant's own Session 1 ratings, and questionnaires in Qualtrics.

**Order of the parts:** not stated. Methods, Procedure: "Participants attended the two in-person sessions on different days, approximately 1 week apart." Methods, Procedure: "During the second session, participants completed two behavioural tasks" Experiment details: "At the end of Session 2, participants completed questionnaires assessing dietary styles, food motivations, general motivational tendencies, and hedonism." (source: dataset readme) The paper names the go/no-go task before the choice task but does not say they were run in that order. The dataset README puts the questionnaires at the end of the session.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | food go/no-go task | modeled below: **Food go/no-go task** | Four blocks of 100 trials, in random order. |
| 2 | paired food choice task | modeled below: **Paired food choice task** | Five blocks of 60 trials. |
| 3 | questionnaires: Dutch Eating Behaviour Questionnaire, Three Factor Eating Questionnaire R21, Food Choice Questionnaire subscales, Eating Motivation Survey Brief, BIS/BAS scales, Present Time Orientation Scale | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At the end of the session according to the dataset README (line 39); the paper does not give the order. |

**Online rating study (separate sample).** A separate online sample of 624 students reported hunger, fullness and time since eating, then rated 40 of the 120 images on 12 of 22 attributes with a 0-100 slider. These people did none of the in-person tasks.

**Order of the parts:** not stated. Methods, Online food attribute ratings: "Participants recorded their current hunger (“How hungry are you currently?”) and satiety (“How full are you currently?”) level on a sliding scale from ‘Not at all’ to ‘Very much’" Methods, Online food attribute ratings: "Each participant rated a third of the full set of food images (40 out of the 120 images) on 12 (out of 22) food attributes." The paper describes the hunger, fullness and time-since-eating questions before the ratings but does not say that the two parts were always given in that order. The randomisation it reports is of the images and of the attributes inside the rating part, not of the parts of the session.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | hunger, fullness and time-since-eating questions | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | - |
| 2 | online food attribute ratings | not modeled here | The same form as the Session 1 ratings entry (a picture of a food, a question, a 0-100 slider with the mouse) with 12 of 22 attributes; the order of the images and the order of each image's attributes were randomised for each participant (Methods, Online food attribute ratings). Not modeled as its own entry because it is a different sample and in no dataset. |

## Food categorisation task

A photograph of a food appears for 2 s beside a fixation cross. Then a question appears - Healthy?, Tasty? or Like to eat? - with the keys that mean yes and no on this trial, and the participant presses the left or right key as quickly as possible to answer yes or no for that food.

**In the study:** Session 1, recorded with EEG. The dataset's EEG recordings hold only this task.

**In the dataset:** [on007012](https://nemar.org/dataexplorer/detail?dataset_id=on007012) `categorisation`

### Relation to the catalog

**New task.** No catalog task asks for a yes/no judgment of one's own view of a pictured item on an attribute named by a prompt that follows the item. Take Questionnaire is the nearest catalog task of the same game type; Affective Picture Viewing shows pictures but asks no judgment of them. Recoded 2026-12-17 from report_on_self to respond_based_on_rules with rule_asks evaluate; the relation is still new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Background &amp; Summary: "In this task, participants were presented with a food image and were asked to evaluate the food on one of three attributes: healthiness, tastiness, and willingness to eat."<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>Technical Validation, Event-related potentials: "For each participant, we split the trials according to the participants’ responses during the food categorisation task on healthiness and tastiness trials (Healthy versus Not-Healthy, Tasty versus Not-Tasty)."<br>The participant is told, on every trial, to say yes or no to a prompt about the food just shown: healthy, tasty, or one they would like to eat. The participant applies an instructed judgment to each stimulus, which is Respond based on rules. The answer is the participant's own opinion of the food and no answer is scored as correct, so the rule asks the participant to evaluate. The yes/no form is a two-way opinion and not a point on a scale, which fits the value evaluate only roughly (reported in the recoding note, provisional). The earlier choice, report_on_self, has been removed. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>Nothing in or beside the food image calls for a different answer; the response mapping that changes from trial to trial is a change of keys and is described in the procedure. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>Nothing comes before the food image to say what to do. The question prompt that says which attribute to judge comes after the 2 s viewing phase, so it is part of the trial and not a cue before the target. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>The answer depends on the food image and the prompt; nothing earlier is held for comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "Participants were instructed to respond as quickly and accurately as possible, and to monitor the switching of the response mapping carefully as it could change for each trial."<br>The participant answers yes or no on every trial; nothing is withheld. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-evaluate">evaluate</a> | inferred | Background &amp; Summary: "In this task, participants were presented with a food image and were asked to evaluate the food on one of three attributes: healthiness, tastiness, and willingness to eat."<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>The participant gives an opinion of each food on the attribute named by the prompt (healthy, tasty, like to eat). That is the provisional ruling of 2026-12-17: an opinion of an item as the game's own answer is evaluate. The answer is yes or no, not a point on a scale. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Background &amp; Summary: "In this task, participants were presented with a food image and were asked to evaluate the food on one of three attributes: healthiness, tastiness, and willingness to eat."<br>The participants were told which attribute to judge on each trial. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-switches-on-cue">switches on cue</a> | inferred | Methods, Food categorisation task with EEG recording: "For each participant, the trial types (healthiness, tastiness, and willingness to eat) were intermixed and presented in a randomised order, as was the order of food images within the sequence."<br>The attribute to judge changes from trial to trial in a random order, and the question prompt says which attribute applies on the trial. The prompt comes after the image, but it is the cue that says which judgment to make. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "Each trial started with the presentation of a fixation cross for 1 s"<br>Each trial has its own fixation cross, image, prompt and response. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>Every food image is answered, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Food categorisation task with EEG recording: "keyboard keys represented a ‘Yes’ and ‘No’ responses"<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>Yes or no, by the key that carries the answer on that trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Food categorisation task with EEG recording: "keyboard keys represented a ‘Yes’ and ‘No’ responses"<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Food categorisation task with EEG recording: "keyboard keys represented a ‘Yes’ and ‘No’ responses"<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type: “Healthy?” in a healthiness trial, “Tasty?” in a tastiness trial, and “Like to eat?” in a willingness to eat trial."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Background &amp; Summary: "In this task, participants were presented with a food image and were asked to evaluate the food on one of three attributes: healthiness, tastiness, and willingness to eat."<br>Methods, Food categorisation task with EEG recording: "Participants were instructed to respond as quickly and accurately as possible, and to monitor the switching of the response mapping carefully as it could change for each trial."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Whether the food is healthy, is tasty, or is one the participant would like to eat; the prompt of the trial says which. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Food categorisation task with EEG recording: "Participants were instructed to respond as quickly and accurately as possible"<br>The participant is asked to respond quickly and accurately, the ordinary instruction; nothing is won or lost on a trial. The AUD 50 for taking part is not a motivator. |
| Phases | none | inferred | One kind of trial throughout; the five practice trials are a session part, not a phase of the game. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Food categorisation task with EEG recording: "Food images were presented centrally on an ASUS ROG Swift PG258Q monitor" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimuli: "The stimuli consisted of 120 colour images of food items against a white background."<br>Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type"<br>Colour photographs of foods (pictures, food). The prompt that says which attribute to judge is a cue for the trial: a single word for healthiness and tastiness (words) and a short phrase for willingness to eat (text). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Food categorisation task with EEG recording: "Food images were presented centrally on an ASUS ROG Swift PG258Q monitor"<br>Fig. 1 caption: "one of two keyboard press response mappings" |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Food categorisation task with EEG recording: "For each participant, the trial types (healthiness, tastiness, and willingness to eat) were intermixed and presented in a randomised order, as was the order of food images within the sequence."<br>resp_too_slow: "Whether the response exceeded 5 sec (0 = did not exceed, 1 = exceeded)" (source: dataset sidecar)<br>Technical Validation, Data processing: "Epochs from trials in which the participant’s response time exceeded 5 s"<br>Methods, Food categorisation task with EEG recording: "after which the food image appeared alongside the fixation cross for 2 s. The participants were then shown a question prompt corresponding to the trial type"<br>The three attributes are mixed within blocks (stated). No response deadline is stated; that trials with responses slower than 5 s exist and are flagged in the events file and excluded in the analysis suggests the response screen waited for the key press, so the trial is taken as ending with the response (inferred from the dataset sidecar and the paper's exclusion rule). |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "The sample had a mean age of 26.8 years (SD = 8.50, range 18–57 years)."<br>Ages 18 to 57 with a mean of 26.8: mostly young adults, some adults up to 57. |

### Settings and material

**Material:** 120 colour photographs of single foods on a white background (91 from Food-pics, 29 from online searches, chosen to include less palatable or familiar but edible foods), shown at 6.6 x 3.5 degrees of visual angle, followed by a one- or three-word question and a yes/no key mapping.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 360, in six blocks of 60 | trials | stated | Methods, Food categorisation task with EEG recording: "Participants completed six blocks of 60 trials each, with self-paced breaks between each block." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 120 food images, each shown three times (once per attribute) | images | stated | Methods, Food categorisation task with EEG recording: "each food item was presented to the participants three times (once per trial type: healthiness, tastiness, and willingness to eat)" |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | one third each of healthiness, tastiness and willingness-to-eat trials | share of trials | inferred | Methods, Food categorisation task with EEG recording: "each food item was presented to the participants three times (once per trial type: healthiness, tastiness, and willingness to eat)"<br>Each of the 120 images is judged once on each attribute, so each attribute takes 120 of the 360 trials. |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 0.5 left key = yes, 0.5 right key = yes | probability per trial | stated | Methods, Food categorisation task with EEG recording: "The assignment of keys to responses was equally likely to be the left keyboard press indicating a ‘Yes’ response and the right keyboard press indicating a ‘No’ response, as the reverse left/right mapping, on any given trial." |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 | min, including breaks | stated | Methods, Food categorisation task with EEG recording: "The task took approximately 45 minutes to complete, including breaks." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation cross appears for 1 s; it stays on screen through the block and the participant keeps the eyes on it. | stated | Methods, Food categorisation task with EEG recording: "Each trial started with the presentation of a fixation cross for 1 s"<br>Methods, Food categorisation task with EEG recording: "participants were asked maintain fixation on the central cross, which remained on screen throughout each experimental block." |
| 2 | A food photograph appears at the centre, with the cross, for 2 s. | stated | Methods, Food categorisation task with EEG recording: "after which the food image appeared alongside the fixation cross for 2 s" |
| 3 | A question appears - Healthy?, Tasty? or Like to eat? - with the keys that mean yes and no on this trial (left z and right m, either way round at random). | stated | Methods, Food categorisation task with EEG recording: "The participants were then shown a question prompt corresponding to the trial type"<br>Methods, Food categorisation task with EEG recording: "Response mapping was presented alongside the prompt to indicate which of the left (‘z’) and the right (‘m’) keyboard keys represented a ‘Yes’ and ‘No’ responses." |
| 4 | The participant presses a key as quickly and accurately as possible to answer yes or no. | stated | Methods, Food categorisation task with EEG recording: "Participants were instructed to respond as quickly and accurately as possible, and to monitor the switching of the response mapping carefully as it could change for each trial." |
| 5 | After five practice trials, the participant does six blocks of 60 trials with self-paced breaks between blocks. | stated | Methods, Food categorisation task with EEG recording: "Prior to the main experiment, participants completed five practice trials and confirmed that they had understood the task."<br>Methods, Food categorisation task with EEG recording: "Participants completed six blocks of 60 trials each, with self-paced breaks between each block." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Attribute judged: healthiness, tastiness, willingness to eat (mixed at random within blocks) | stated | Methods, Food categorisation task with EEG recording: "For each participant, the trial types (healthiness, tastiness, and willingness to eat) were intermixed and presented in a randomised order" |
| Response mapping: yes on the left key, yes on the right key (random on each trial) | stated | Methods, Food categorisation task with EEG recording: "The randomisation of the trial type order and response mapping prevented participants from planning a keypress motor action in advance during the image presentation period." |
| Food image: 120 foods varying in healthiness, tastiness, palatability and familiarity | stated | Background &amp; Summary: "The food image stimuli were carefully curated to ensure that there was substantial variance in key food attributes." |

| Measurement | Basis | Evidence |
|---|---|---|
| Yes/no categorisation of each food on the attribute asked | stated | Technical Validation, EEG data validation: "both binary categorisations and continuous ratings on food attributes covary with patterns of EEG data" |
| Response time from the onset of the prompt to the key press | stated | Methods, Food categorisation task with EEG recording: "Response time (the interval between the prompt and response mapping presentation and the participant’s keypress) was recorded for each trial." |
| EEG: ERPs to the food image (P1, N1, P2, a late parietal positivity) by the participant's answer, and decoding of continuous (0-100) healthiness and tastiness ratings from the EEG | stated | Technical Validation, Event-related potentials: "We compared ERPs following Tasty and Not-Tasty food images, and Healthy and Not-Healthy food images"<br>Technical Validation, Multivariate pattern analysis: "Linear support vector regression (SVR) models were implemented using the Decision Decoding Toolbox v1.0.572 to examine whether continuous food attribute ratings were decodable from the EEG signals during food viewing." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | authors | Background &amp; Summary: "The EEG task was carefully designed to separately measure the appraisal and decision stages of food evaluation (Fig. 1A)."<br>The authors present the task as a measure of food appraisal and evaluation. |
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | authors | Background &amp; Summary: "Users interested in the neural correlates of food-related decision-making processes can instead examine relationships between choice behaviour (e.g., response times) and neural activity in the response phase." |
| [Visual object recognition](../processes/face_and_object_perception.md#hed-visual-object-recognition) | authors | Background &amp; Summary: "This task design allows for investigations into the neural mechanisms underlying food appraisal and the visual processing of foods" |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Methods, Food categorisation task with EEG recording: "Participants were instructed to respond as quickly and accurately as possible, and to monitor the switching of the response mapping carefully as it could change for each trial."<br>The key that means yes changes at random from trial to trial, so each answer has to be mapped onto a key afresh. |

### Participants and recording

**Participants:** n = 117. 117 adults (84 female, 32 male, one other), mean age 26.8 (SD 8.50, range 18-57), recruited at the University of Melbourne; fluent in English, no history of eating disorders, not on a calorie-restricted diet, no dietary restrictions; asked not to eat for at least three hours before each session; paid AUD 50 for both sessions.

**Recorded:** EEG (Biosemi Active II, 64 scalp electrodes and 8 external electrodes around the eyes and on the mastoids, 512 Hz)

### Game model limits

The rule answers say that the judgment asked changes from trial to trial on a cue, but not that the cue is a prompt shown after the image, that three attributes are mixed at random within blocks, or that the yes/no key mapping changes at random from trial to trial; that is only in the procedure, the manipulations and the settings.

### Notes

Not stated in the paper: a response deadline (the dataset sidecar flags responses slower than 5 s, and the analysis drops them), any feedback, whether the image stays on screen during the prompt, and the time from the response to the next fixation cross. The sidecar calls the willingness-to-eat trial type decision. Dataset files that differ from the paper: (1) on007012 participants.json lines 12-14 code gender 1 as Male and 2 as Female, and participants.tsv then has 84 participants coded 1 and 32 coded 2, which would be 84 male and 32 female; the paper says 84 identified as female and 32 as male, so the codes or the labels in the dataset are swapped. (2) README.md line 35 says the derivatives hold cleaned EEG for 110 participants, with seven excluded; the paper (Data Records) says the derivatives folder holds the cleaned recordings for all subjects. (3) README.md line 25 cites the 2025 bioRxiv preprint; the model cites the published paper (Scientific Data 2026). The README, the events sidecar and participants.tsv otherwise agree with the paper (two sessions, 2 s images, yes/no on three attributes, six blocks of 60, 360 trials, seven participants marked for exclusion with the reasons the paper gives). Timing: stimulus duration 2 s (food image, before the prompt); onset to onset 2 s (food image onset to prompt onset); between trials 1 s (fixation cross that opens each trial).

## Healthiness, tastiness and willingness to eat ratings

The participant sees each of the 120 food images again and, with the mouse, marks on a continuous scale from Not at all to Very much how healthy the food is, how tasty it is, and how much they would like to eat it.

**In the study:** Session 1, after the food categorisation task, in Qualtrics; not recorded with EEG. The ratings are on the Open Science Framework, not in the NEMAR dataset; they choose the foods of the Session 2 tasks.

### Relation to the catalog

**New task.** Ratings of pictures, not items of a questionnaire; Take Questionnaire is the nearest catalog task. The same form as the food pre-rating in the Chen 2022 paper model. Recoded 2026-12-17 from report_on_self to respond_based_on_rules with rule_asks evaluate; the relation is still new_task.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The participant is shown each of the 120 food images in turn, as stimuli, and rates how healthy, how tasty and how much they would like to eat the food. The images are trials of the experiment, not items of a set questionnaire, so the game is Respond based on rules and not Answer questionnaire. The rating is the participant's opinion of the item, so the rule asks the participant to evaluate (provisional ruling of 2026-12-17). |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Nothing competes with the rating. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Nothing comes before the image; the question is asked about the image. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>The rating depends on the image and the question; nothing is held for comparison. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Every image is rated. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-evaluate">evaluate</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The participant gives an opinion of each food on a continuous scale from Not at all to Very much. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>The participants were told what to rate. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | assumed | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>The paper does not say whether the three questions alternate on each image or come in separate runs. Nothing says the rule switches during play, so fixed was taken. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>The ratings are given trial by trial. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Every image is rated, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>A place on a scale from not at all to very much, marked with the mouse. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>One rating is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The scale has to be shown before it can be used, so the participant knew of the rating. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How healthy the food is. | - |  |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>A place on a scale from not at all to very much, marked with the mouse. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>One rating is asked on every trial. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The scale has to be shown before it can be used, so the participant knew of the rating. |
| Answer 2, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How tasty the food is. | - |  |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-continuous">continuous</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>A place on a scale from not at all to very much, marked with the mouse. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>One rating is asked on every trial. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness (“How healthy is this food?”), tastiness (“How tasty is this food?”) and how willing they were to eat it (“How much would you like to eat this food?”)."<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The scale has to be shown before it can be used, so the participant knew of the rating. |
| Answer 3, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | How much the participant would like to eat the food. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Nothing is won or lost; the paper gives no instruction beyond what to rate. |
| Phases | none | inferred | One kind of trial throughout. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Food images and written questions on a computer screen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness"<br>Methods, Healthiness, tastiness, and willingness to eat ratings: "How much would you like to eat this food?"<br>Photographs of food, each with a written question that says which attribute to rate. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from"<br>The screen is inferred from the Qualtrics survey. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>A survey in Qualtrics waits for each answer (self-paced, inferred from the medium; no time limit is mentioned). That one image cannot appear on two consecutive trials implies each trial is one image with one question, and the three questions of an image fall on separate trials in a mixed order. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "The sample had a mean age of 26.8 years (SD = 8.50, range 18–57 years)."<br>Ages 18 to 57 with a mean of 26.8: mostly young adults, some adults up to 57. |

### Settings and material

**Material:** The 120 food photographs of the categorisation task, each with the question How healthy is this food?, How tasty is this food? or How much would you like to eat this food?, and a continuous scale from Not at all to Very much.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 120 | food images | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness"<br>Each image of the categorisation task is rated. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 360 (120 images x 3 questions) | ratings | inferred | Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials."<br>Each image is rated on three attributes, and the rule against an image on two consecutive trials implies one question per trial. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A food image appears with one question: how healthy it is, how tasty it is, or how much the participant would like to eat it. | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "How healthy is this food?" |
| 2 | The participant marks the answer with the mouse on a continuous scale from Not at all to Very much. | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "Participants were asked to use a computer mouse to indicate their response on a continuous rating scale ranging from" |
| 3 | The images come in a random order, never the same image twice in a row. | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "We randomised image presentation order for each participant, while ensuring that the same food image was not presented across two consecutive trials." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Attribute rated: healthiness, tastiness, willingness to eat | stated | Methods, Healthiness, tastiness, and willingness to eat ratings: "After the food categorisation task, participants rated each food image on healthiness" |
| Food image: 120 foods | stated | Methods, Stimuli: "The stimuli consisted of 120 colour images of food items against a white background." |

| Measurement | Basis | Evidence |
|---|---|---|
| Rating of each food on each attribute (0-100) | stated | Methods, Paired food choice task: "Out of the food images that had been rated over 50 (scale: 0–100) on willingness to eat in Session 1, 25 food images were selected." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | coder | Rating how tasty a food is and how much one would like to eat it is an assessment of its value to oneself. |

### Participants and recording

**Participants:** n = 117. 117 adults (84 female, 32 male, one other), mean age 26.8 (SD 8.50, range 18-57), recruited at the University of Melbourne; fluent in English, no history of eating disorders, not on a calorie-restricted diet, no dietary restrictions; asked not to eat for at least three hours before each session; paid AUD 50 for both sessions.

### Game model limits

The list of answers gives the three ratings of each image. That a trial asks for only one of them, and that it is marked with the mouse, is only in the procedure and the settings.

### Notes

Not stated: whether a time limit applied, whether the scale showed numbers, and whether the participants were still fasting. The 0-100 range is stated for these ratings only where the paired food choice task uses them; the dataset README says the Session 1 ratings were 0-100. Not in the NEMAR dataset; the paper puts them in the Ratings directory on the Open Science Framework.

## Food go/no-go task

Food photographs appear one at a time. At the start of each block an instruction says which foods are go (for example the participant's most healthy foods) and which are no-go (their least healthy foods); the participant presses a key as fast as possible for a go food and holds back for a no-go food, and sees Correct or Incorrect after each trial.

**In the study:** Session 2, about a week after Session 1; behavioural only, in PsychoPy. The foods are chosen for each participant from their own Session 1 ratings.

**In the dataset:** [on007012](https://nemar.org/dataexplorer/detail?dataset_id=on007012) `gonogo`

### Relation to the catalog

**Variant "Emotional Go/No-Go" of [Go/No-Go Task](../tasks/hedtsk_go_no_go.md).** The Emotional Go/No-Go variant: go and no-go are categories of meaningful stimuli and the assignment is reversed in other blocks. Here the categories are foods at the two ends of the participant's own healthiness or tastiness ratings, and Correct or Incorrect is shown after each trial; these are material and feedback, not a change of the job.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | Respond based on rules | stated | Methods, Food go/no-go task: "Adapted from the standard go/no-go paradigm, the food-specific go/no-go task has been used in previous research to measure food-related inhibitory abilities"<br>Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods."<br>Each food is answered by an instructed rule: press for the go category, withhold for the no-go category. The categories come from the participant's own ratings, but once they are set and confirmed by the participant each response is right or wrong, and the participant is told which. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | none | inferred | No flankers, primes, masks or irrelevant feature calling for another response are described. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | none | inferred | Methods, Food go/no-go task: "At the start of each block, instruction text indicated to the participants which food categories served as the Go and No-go stimuli for the block."<br>The instruction comes once per block, not before each target; a fixation cross between trials only marks time. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | none | inferred | Methods, Food go/no-go task: "Prior to the start of the task, participants were shown all 60 food images and the category each belonged to."<br>The go and no-go foods are the participant's own extremes on healthiness or tastiness, so the food in front of them decides the response; the participant has also seen the category of each food before the task, but nothing is compared with an item held over from an earlier trial. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-withhold-on-some">withhold on some</a> | withhold on some | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods." |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-classify">classify</a> (default) | classify | inferred | Each food is sorted into the go or the no-go category of the block. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods, Food go/no-go task: "At the start of each block, instruction text indicated to the participants which food categories served as the Go and No-go stimuli for the block." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-changes-by-block">changes by block</a> | changes by block | stated | Methods, Food go/no-go task: "In the first block, Most-Healthy foods served as the Go stimuli and the Least-Healthy foods served as the No-go stimuli. In the second block, Most-Tasty foods served as the Go stimuli and the Least-Tasty foods served as the No-go stimuli. The Go and No-go stimuli in the first and second blocks were switched for the third and fourth blocks respectively."<br>Methods, Food go/no-go task: "At the start of each block, instruction text indicated to the participants which food categories served as the Go and No-go stimuli for the block."<br>Both the attribute (healthiness or tastiness) and which end of it is go change between blocks, announced by an instruction before each block. The paper numbers the blocks but also says block order was randomised. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Food go/no-go task: "A fixation cross was presented for 1 s between trials." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | frequent | stated | Methods, Food go/no-go task: "In each block, Go foods were presented in 75% of the trials and No-go foods were presented in 25% of the trials." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods."<br>A press or no press. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods and to withhold the response to the No-go foods."<br>Methods, Food go/no-go task: "At the start of each block, instruction text indicated to the participants which food categories served as the Go and No-go stimuli for the block."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods"<br>The participant is asked to respond as quickly as possible; the Correct or Incorrect message after each trial is feedback, not an outcome to play for. |
| Phases | none | none | inferred | The preview of the food categories before the task is a setup step, not a phase of play. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, Food go/no-go task: "the participants were shown a series of food images" |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-words">words</a>** | faces, words (differs) | stated | Methods, Food go/no-go task: "the participants were shown a series of food images"<br>Fig. 1 caption: "Feedback (‘Correct’ or ‘Incorrect’) was given"<br>Photographs of food; the feedback is a single word, Correct or Incorrect. The block instruction is a general instruction and is left out. |
| Facet: Emotional aspect | **none** | emotional stimuli, explicit emotion task (differs) | - |  |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods"<br>The screen is inferred from the images and the PsychoPy program. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | fixed time trials, deadline trials (differs) | inferred | Fig. 1 caption: "either responded as quickly as possible with a keyboard press for Go foods or withheld any responses (2 s) for the No-go foods."<br>Methods, Food go/no-go task: "Block order was randomised for each participant."<br>A no-go trial ends after 2 s without a response, so the program sets the pace (inferred from the figure caption). Each go/no-go assignment is run in its own block. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Fig. 1 caption: "Feedback (‘Correct’ or ‘Incorrect’) was given"<br>The caption goes on: after each trial. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | not a catalog facet | stated | Methods, Participants: "The sample had a mean age of 26.8 years (SD = 8.50, range 18–57 years)."<br>Ages 18 to 57 with a mean of 26.8: mostly young adults, some adults up to 57. |

### Settings and material

**Material:** 60 of the 120 food photographs, chosen for each participant from their own Session 1 ratings: their 15 most and 15 least healthy foods and, from the rest, their 15 most and 15 least tasty foods.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 400, in four blocks of 100 | trials | stated | Methods, Food go/no-go task: "There were 100 trials in each block." |
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 75% go, 25% no-go | share of trials | stated | Methods, Food go/no-go task: "In each block, Go foods were presented in 75% of the trials and No-go foods were presented in 25% of the trials." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 60 (15 per category; 30 per block) | food images | stated | Methods, Food go/no-go task: "Healthiness and tastiness ratings from Session 1 were used to select 60 food image stimuli across four categories: 15 Most-Healthy foods, 15 Least-Healthy foods, 15 Most-Tasty foods, and 15 Least-Tasty foods." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Before the task the participant sees all 60 foods with the category each belongs to, is told the categories come from their own ratings, and can object; a food they disagree with is replaced by the next most (or least) rated one. | stated | Methods, Food go/no-go task: "Prior to the start of the task, participants were shown all 60 food images and the category each belonged to."<br>Methods, Food go/no-go task: "If the participant disagreed with the categorisation of a food, the food was removed from the category and replaced" |
| 2 | At the start of each block, text says which category is go and which is no-go. | stated | Methods, Food go/no-go task: "At the start of each block, instruction text indicated to the participants which food categories served as the Go and No-go stimuli for the block." |
| 3 | A fixation cross is shown for 1 s between trials. | stated | Methods, Food go/no-go task: "A fixation cross was presented for 1 s between trials." |
| 4 | A food image appears; the participant presses a key as fast as possible for a go food and makes no response for a no-go food (2 s). | stated | Fig. 1 caption: "In each trial, participants were presented with a food image and either responded as quickly as possible with a keyboard press for Go foods or withheld any responses (2 s) for the No-go foods." |
| 5 | Correct or Incorrect is shown after each trial. | stated | Fig. 1 caption: "Feedback (‘Correct’ or ‘Incorrect’) was given" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Go/no-go assignment by block: most healthy go / least healthy no-go; most tasty go / least tasty no-go; and each reversed (block order random) | stated | Methods, Food go/no-go task: "The Go and No-go stimuli in the first and second blocks were switched for the third and fourth blocks respectively."<br>Methods, Food go/no-go task: "Block order was randomised for each participant." |
| Trial type: go (75%), no-go (25%) | stated | Methods, Food go/no-go task: "In each block, Go foods were presented in 75% of the trials and No-go foods were presented in 25% of the trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Responses on go and no-go trials (presses to no-go foods, missed go foods) | inferred | Methods, Food go/no-go task: "the food-specific go/no-go task has been used in previous research to measure food-related inhibitory abilities"<br>The paper names the task's purpose and says the behavioural responses are in the dataset, but does not list the measures; errors of commission and omission are the measures of inhibition in this task. |
| Response time on go trials | inferred | Methods, Food go/no-go task: "were asked to make a response via keyboard press as quickly as possible to the Go foods"<br>Speed is instructed; the paper does not say that response time is analysed. |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Response inhibition](../processes/inhibitory_control_and_conflict_monitoring.md#hed-response-inhibition) | authors | Methods, Food go/no-go task: "the food-specific go/no-go task has been used in previous research to measure food-related inhibitory abilities" |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | catalog |  |
| [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring) | catalog |  |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Each food has to be sorted into the go or the no-go category of the block, by healthiness in some blocks and tastiness in others. |

### Participants and recording

**Participants:** n = 117. 117 adults (84 female, 32 male, one other), mean age 26.8 (SD 8.50, range 18-57), recruited at the University of Melbourne; fluent in English, no history of eating disorders, not on a calorie-restricted diet, no dietary restrictions; asked not to eat for at least three hours before each session; paid AUD 50 for both sessions.

### Notes

Not stated: how long the food image stays on screen on a go trial, whether a go response ends the trial, the response deadline on go trials, and the measures analysed. The paper numbers the blocks (healthy go first, then tasty go, then both reversed) but also says block order was randomised; the model takes the order as random. The behavioural file of this task is task-gonogo_beh.tsv in the dataset (README.md line 33); the label gonogo is not in the dataset summary. Timing: between trials 1 s (fixation cross); response deadline 2 s.

## Paired food choice task

Two food photographs appear side by side and the participant presses the left or right key to choose the one they would prefer to eat; a screen then shows the food they chose. Every pair of 25 foods they had said they were willing to eat is shown once.

**In the study:** Session 2; behavioural only, in PsychoPy. The 25 foods are chosen for each participant from their own Session 1 willingness-to-eat ratings.

**In the dataset:** [on007012](https://nemar.org/dataexplorer/detail?dataset_id=on007012) `pairedchoice`

### Relation to the catalog

**New task.** No catalog task is a report of which of two things the participant prefers. Take Questionnaire is the nearest catalog task of the same game type; the choice tasks with described options (Delay Discounting, Effort-Based Decision Making) state what each option pays, which this task does not. Recoded 2026-12-17 from report_on_self to respond_based_on_rules with rule_asks evaluate; the relation is still new_task. Take Questionnaire, named above, is no longer of the same game type.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-based-on-rules">Respond based on rules</a> | inferred | Methods, Paired food choice task: "To assess people’s preferences across foods that differed in attributes (e.g., healthiness and tastiness), participants selected which food they would prefer to eat more out of pairs of foods they had previously indicated they would be willing to eat."<br>Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>Fig. 1 caption: "followed by a feedback screen showing the food image that they had selected."<br>On every trial the participant is shown two foods and presses a key for the one they would prefer to eat. The pair on the screen is the stimulus and the instructed choice is applied to it on each trial, so the game is Respond based on rules. A preference between two foods is an opinion of the items and no choice is correct, so the rule asks the participant to evaluate (provisional ruling of 2026-12-17: an evaluation may be given by picking the preferred item among those presented). Choose for payoff was rejected because nothing pays: the paper describes no food given or anything won, and the screen after the choice only shows the chosen food again. This rests on the paper's silence; if a chosen food was given to the participant, the task would be Choose for payoff. The earlier choice, report_on_self, has been removed. The Chen 2022 paper model codes its food choice task the same way. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-competitor-none">none</a> (default) | inferred | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>The second food is the alternative to choose from, not something that calls for a different response; no mask, flanker or distractor is described. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-cue-none">none</a> (default) | inferred | Methods, Paired food choice task: "A fixation cross was presented for 1 s between each trial."<br>Only a fixation cross comes between trials; it says nothing about the coming pair. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-reference-none">none</a> (default) | inferred | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>The two foods are compared with each other on the screen; nothing is held in mind. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-response-demand-always-respond">always respond</a> (default) | inferred | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>A key is pressed on every trial; every pair is shown once. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-asks-evaluate">evaluate</a> | inferred | Methods, Paired food choice task: "To assess people’s preferences across foods that differed in attributes (e.g., healthiness and tastiness), participants selected which food they would prefer to eat more out of pairs of foods they had previously indicated they would be willing to eat."<br>Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>The participant gives an opinion of the two foods by picking the one they prefer to eat, for which no answer is correct. Under the ruling of 2026-12-17 (provisional) picking the preferred item among those presented is an evaluation. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-source-instructed">instructed</a> (default) | inferred | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>The participants were told to choose the food they would prefer to eat. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-rule-stability-fixed">fixed</a> (default) | inferred | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>The same choice is asked on every trial. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Paired food choice task: "A fixation cross was presented for 1 s between each trial."<br>Each pair is a trial, with a fixation cross of 1 s between trials. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-based-on-rules-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>Every pair is answered, so every stimulus is a target stimulus. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>One of two foods is picked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press"<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Fig. 1 caption: "Participants were presented with two food images and were asked to choose the food that they would prefer to eat more"<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | assumed | The paper does not say that a chosen food was given to the participant or that anything was won or lost. The AUD 50 for taking part is not a motivator. |
| Phases | none | inferred | One kind of trial throughout. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-food">food</a> | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen."<br>Photographs of food. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press" |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a> | assumed | No time limit for the choice is stated; a choice task without a stated deadline is taken to wait for the key press. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | stated | Fig. 1 caption: "followed by a feedback screen showing the food image that they had selected."<br>The screen shows what the program took the choice to be, which the value covers. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "The sample had a mean age of 26.8 years (SD = 8.50, range 18–57 years)."<br>Ages 18 to 57 with a mean of 26.8: mostly young adults, some adults up to 57. |

### Settings and material

**Material:** 25 food photographs per participant, taken from those they rated over 50 for willingness to eat in Session 1 (topped up with the next highest rated if fewer than 25), shown in all 300 pairs.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 300, in five blocks of 60 | trials | stated | Methods, Paired food choice task: "Participants completed five blocks of the paired food choice task. There were 60 trials in each block." |
| <a href="../tasks/vocabulary.html#setting-number-of-distinct-items">number of distinct items</a> | 25 | food images | stated | Methods, Paired food choice task: "Every possible pairwise combination of the 25 food images was presented once, totalling 300 trials." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A fixation cross is shown for 1 s between trials. | stated | Methods, Paired food choice task: "A fixation cross was presented for 1 s between each trial." |
| 2 | Two food images appear, one on the left and one on the right. | stated | Methods, Paired food choice task: "In each trial, participants were presented with two food images on the left and right side of the screen." |
| 3 | The participant presses z for the left food or m for the right food, whichever they would prefer to eat. | stated | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press" |
| 4 | A screen shows the food they chose. | stated | Fig. 1 caption: "followed by a feedback screen showing the food image that they had selected." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Food pair: every pairing of the participant's 25 foods (300 pairs) | stated | Methods, Paired food choice task: "Every possible pairwise combination of the 25 food images was presented once, totalling 300 trials." |

| Measurement | Basis | Evidence |
|---|---|---|
| Which food of each pair is chosen | stated | Methods, Paired food choice task: "Participants indicated which food they would prefer to eat more with a keyboard press" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | authors | Methods, Paired food choice task: "To assess people’s preferences across foods that differed in attributes (e.g., healthiness and tastiness)" |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | coder | Each food has to be given a value to the participant before the two can be compared. |
| [Choice commitment](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-choice-commitment) | coder | Each trial ends in a choice of one of two options. |

### Participants and recording

**Participants:** n = 117. 117 adults (84 female, 32 male, one other), mean age 26.8 (SD 8.50, range 18-57), recruited at the University of Melbourne; fluent in English, no history of eating disorders, not on a calorie-restricted diet, no dietary restrictions; asked not to eat for at least three hours before each session; paid AUD 50 for both sessions.

### Game model limits

The rule answers do not say that two foods are shown as a pair, that every pairing of the same 25 foods comes once, or that the chosen food is shown again; that is only in the procedure, the manipulations and the settings.

### Notes

Not stated: a time limit for the choice, the order of the pairs, the length of the screen that shows the chosen food, and whether a chosen food was ever given to the participant. The paper does not say which of the two Session 2 tasks came first. The behavioural file is task-pairedchoice_beh.tsv in the dataset (README.md line 33); the label pairedchoice is not in the dataset summary. Timing: between trials 1 s (fixation cross).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Food categorisation task: 1 answers are still `assumed`
- Healthiness, tastiness and willingness to eat ratings: 2 answers are still `assumed`
- Food go/no-go task: 3 differences from hedvar_go_no_go__emotional_go_no_go
- Food go/no-go task:   facet stimulus_type: ['food', 'pictures', 'words'], catalog ['faces', 'words']
- Food go/no-go task:   facet emotional_aspect: [], catalog ['emotional_stimuli', 'explicit_emotion_task']
- Food go/no-go task:   facet trial_structure: ['blocked_trials', 'deadline_trials', 'fixed_time_trials'], catalog ['deadline_trials', 'fixed_time_trials']
- Paired food choice task: 2 answers are still `assumed`
