# Sterpenich et al. (2021)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Sterpenich, V., van Schie, M. K. M., Catsiyannis, M., Ramyead, A., Perrig, S., Yang, H.-D., Van De Ville, D., &amp; Schwartz, S. (2021). Reward biases spontaneous neural reactivation during sleep. Nature Communications, 12, 4162.

**Paper:** DOI [10.1038/s41467-021-24357-5](https://doi.org/10.1038/s41467-021-24357-5); [full text read](https://doi.org/10.1038/s41467-021-24357-5)

**Datasets:** NEMAR [on003574](https://nemar.org/dataexplorer/detail?dataset_id=on003574); OpenNeuro [ds003574](https://openneuro.org/datasets/ds003574/versions/1.0.2)

**Model file:** `data/paper_models/sterpenich_2021_reward_biases_spontaneous.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary Information: classifier and region-of-interest details, Supplementary Fig. 2 with the memory-test displays, sleep tables. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on003574 (OpenNeuro ds003574): overview of the game, sleep and memory sessions.
- **dataset sidecar** (dataset file; full text, 2026-12-04): task-game_run-1_events.json and task-game_run-2_events.json of dataset on003574: trial_type levels of the game session.
- **dataset participants** (dataset file; full text, 2026-12-04): participants.tsv and participants.json of dataset on003574: won game, whether N3 was reached, age, sex, memory scores.

**Tasks modeled:** Face game, Maze game, Face location memory test, Maze start-point memory test, Sleep session in the scanner (dataset label rest)

## Session structure

**visit 1: habituation.** A structural MRI scan in the scanner, then at least 5 days at home with an actimeter and a sleep diary, keeping a regular sleep schedule.

**Order of the parts:** fixed. Methods, Experimental design: "During the first visit or habituation phase, participants were placed inside the MRI scanner and one structural volume was acquired" Methods, Experimental design: "asked to fill out a sleep diary including an assessment of subjective sleep quality, during at least 5 days prior to the second visit" The paper gives the steps in this order.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | structural MRI scan (habituation to the scanner) | not modeled here | No task. |
| 2 | sleep diary and actimetry at home | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | At least 5 days before visit 2. |

**visit 2: scanning (evening).** Arrival at 6 pm, sleep questionnaire, meal, EEG cap; at 8.15 pm a short training on both games, then in the scanner rating scales and the 40-min game session (two runs of 20 min). Then a break of about 15 min outside the scanner with a snack, and at 10 pm the sleep session in the scanner with EEG-fMRI (51 min to 2 h 40 min). Afterwards a shower and rating scales about the game and sleep sessions; the participant goes home to sleep and keeps the sleep diary.

**Order of the parts:** mixed. Methods, Experimental design: "participants arrived at 6.00 pm at the laboratory and were asked to fill out the St. Mary" Methods, Experimental design: "At 8.15 pm, participants underwent a short training of the tasks and were then installed in the scanner." Methods, Experimental design: "Vigilance, attention, and anxiety states were assessed using 10-points visual analog scales" Methods, Timing and delivery of the tasks: "During the main scanning experiment, participants performed 8 blocks of face game and 8 blocks of maze game organized in a pseudo-random order (i.e., no more than 2 repetitions of the same game in an immediate succession)." Methods, Experimental design: "Once the games were over, participants were taken out of the scanner and allowed to relax, walk in the lab, and eat a small snack (one piece of cake). At 10.00 pm, they were placed back inside the scanner for the sleep session." Methods, Experimental design: "were then instructed to try to fall asleep." Methods, Experimental design: "The sleep session lasted between 51 min and 2 h 40 min (mean: 1 h 43 min)." Methods, Experimental design: "Finally, participants answered a series of questions presented as VAS about their thoughts and feelings during the game and sleep sessions (sleepiness, anxiety, physical comfort, game-related thoughts)." Results, Brain decoding approach to revealing reactivation in sleep: "After a short debriefing on sleep quality and mentation during the sleep session, all participants left the lab to complete their night of sleep at home." The parts follow a fixed order; within the game session the face and maze blocks come in pseudorandom order, each followed by rest.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | St. Mary's Hospital sleep questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | On arrival at 6 pm. |
| 2 | practice of both games | not modeled here | Short versions: face game with 6 faces and 3 clues, maze with a simpler map and no arrows; 3 blocks each, before scanning. |
| 3 | rating scales of vigilance (Karolinska Sleepiness Scale), attention and anxiety | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | In the scanner, before the games. |
| 4 | face game | modeled below: **Face game** | 8 blocks of 60 s, mixed with the maze blocks (no more than 2 of one game in a row); each preceded by a 3-s screen naming the game. |
| 5 | maze game | modeled below: **Maze game** | 8 blocks of 60 s, mixed with the face blocks. |
| 6 | rest after each game block | not modeled here; catalog task [Rest Task](../tasks/hedtsk_rest.md) | 90 s, eyes closed, letting thoughts wander; a short sound ends it. 16 blocks. |
| 7 | break outside the scanner | not modeled here | About 15 min; relax, walk, a piece of cake. |
| 8 | rating scales of vigilance, attention and anxiety | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Back in the scanner at 10 pm. |
| 9 | sleep session in the scanner | not modeled here | Told to try to fall asleep, with a 4-button box to signal discomfort; EEG-fMRI throughout, 51 min to 2 h 40 min (mean 1 h 43 min); 13 participants reached sustained N3, none REM. No task entry: nothing is presented or asked. hedtsk_rest is not used because rest is wakeful. |
| 10 | debriefing on sleep quality and mentation, and rating scales about the game and sleep sessions (including satisfaction with each game) | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | After the sleep session and a shower. |

**visit 3: memory tests.** Two days after the scanning visit, after one full recovery night at home, the participant comes back at 12.00 (the paper writes '12.00 am', most likely noon) and is tested on memory for both games.

**Order of the parts:** not stated. Methods, Experimental design: "For the third visit or Memory test phase, all participants came at 12.00 am to perform tests assessing their memory for elements of the face and maze games." Methods, Experimental design: "Before leaving the laboratory, all participants were reminded to wear the actimeter and to fill out the sleep diary until the third visit, which was scheduled two days later (thus allowing for one full recovery night)." README.md, line 3: "Finally, a memory test was performed the next day on the 2 tasks (face and maze)." (source: dataset readme) The paper does not say in which order the two tests were given. The dataset README says the test was the next day, which disagrees with the paper's two days.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | face location memory test | modeled below: **Face location memory test** | - |
| 2 | maze start-point memory test | modeled below: **Maze start-point memory test** | - |

## Face game

The participant tries to identify a target face from clues, like the game Guess Who, exploring 18 hidden faces. In each 60-s block a presenter gives one written clue; the participant moves a torch with a trackball to see the faces, then clicks on one, and a message says whether it is the right face. The game is rigged: only the last two clues lead to the answer, which is the presenter's own face rather than one of the 18, and only if the maze game has not already been won.

**In the study:** Game session of the second visit, in the scanner, 8 blocks interleaved in pseudorandom order with 8 blocks of the maze game, each game block followed by 90 s of rest.

**In the dataset:** [on003574](https://nemar.org/dataexplorer/detail?dataset_id=on003574) `game`

### Relation to the catalog

**New task.** No catalog task finds a target by deduction from feature clues (Guess Who). Of the solve_puzzle tasks, none has hidden items explored with a pointer. The rigging and the win are what the study manipulates.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-solve-puzzle">Solve puzzle</a> | inferred | Methods, Face game: "In the face game, participants had to find one target face based on clues given, one by one, by a female presenter"<br>Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>The participant must work out which face is the target from clues that each describe one feature, so the answer cannot be read off a stimulus by a rule. It is not find_way (the faces do not form a space to move through; the torch only reveals them) and not respond_based_on_rules (there is one answer per block, worked out across blocks). |
| Rule: *What does the player produce?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-what-is-produced-one-answer">one answer</a> (default) | stated | Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>One face is picked in each block. |
| Rule: *Does the player get feedback on tries before the final answer?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-attempts-try-and-feedback">try and feedback</a> | stated | Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s"<br>In each of the 8 blocks the participant clicks on a face and a message says whether it is the right one, then a new clue comes and they try again. |
| Rule: *Does the problem stay in front of the player?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-problem-in-view-held-in-mind">held in mind</a> | inferred | Methods, Face game: "The game was split into 8 blocks (60 s each), each starting with a different clue, with both the presenter and the current clue remaining visible throughout the block."<br>Only the current clue stays on the screen; the earlier clues, which are needed to rule faces out, must be kept in mind. The faces themselves are on the screen, hidden until the torch reveals them. |
| Rule: *What must the player find?* | <a href="../tasks/vocabulary.html#rule-solve-puzzle-what-is-worked-out-hidden-item">hidden item</a> | stated | Methods, Face game: "In the face game, participants had to find one target face based on clues given, one by one, by a female presenter"<br>One face among the 18 candidates, found by ruling faces out with clues that each describe a feature. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s"<br>Each 60-s block is one trial, with a new clue, a search and one choice of a face. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Face game: "In the face game, participants had to find one target face based on clues given, one by one, by a female presenter"<br>Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>The face picked is the game's own answer. The answer is a click on one of the faces. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 18 | inferred | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a"<br>The participant clicks on one of the 18 faces on the screen. The paper does not say whether the presenter's face, which is the right one, is a nineteenth that can be clicked. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>One face is picked in each block, after its clue. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Methods, Timing and delivery of the tasks: "Before the main scanning session, participants underwent a brief training on both tasks"<br>Both games were practised before the scan, so the participant knew that a face has to be picked. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | inferred | Results, Brain decoding approach to revealing reactivation in sleep: "To investigate effects of reward on neural reactivation, we manipulated the games so that, at the very end of the session, each participant randomly won either the face or the maze game."<br>Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>The reward studied is winning the game itself: a congratulation message after the last block. Nothing outside the game is won (the financial compensation is payment for taking part). The win is an outcome to play for; that nothing stands behind it is said by the answer to what, win_or_loss. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a> | inferred | The player can win or fail to win; nothing is taken away. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-performance">performance</a> | stated | Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "As soon as the participant found the solution for one game (i.e., discovering the target face or the exit of the maze), the remaining blocks of the other game were rigged to make it unsolvable."<br>As the game is presented to the player, the win comes from their own performance, and the study needed them to believe so; earned_by is answered as the task is presented. That the experimenters arranged which game could still be won is a different kind of fact, the player being misled, and it is recorded under the facet deception. |
| Motivator: *What type of outcome is it?* | <a href="../tasks/vocabulary.html#motivator-outcome-type-win-or-loss">win or loss</a> | inferred | The outcome is a win message; no money, points or other reward is mentioned. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | inferred | The win message is actually delivered at the end of the last block. |
| Phases | none | inferred | The blocks are all of one kind; the three training blocks before scanning are practice, placed in sessions. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Face game: "Each clue was shown as a written sentence in a cartoon bubble, as if uttered by the female presenter whose face was displayed on the lower left corner of the screen"<br>Faces, clues and feedback are shown on the screen. The sound at the end of each rest period belongs to the rest, not to the game. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Face game: "They were clearly distinguishable, including men and women, of various ages and ethnic origins, smiling or not, and some exhibiting specific characteristics like a tattoo or a scar."<br>Methods, Face game: "Each clue was shown as a written sentence in a cartoon bubble, as if uttered by the female presenter whose face was displayed on the lower left corner of the screen"<br>Computer-generated human faces (FaceGen), and each clue as a written sentence; the feedback is also a written message. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | inferred | Methods, Face game: "They were clearly distinguishable, including men and women, of various ages and ethnic origins, smiling or not, and some exhibiting specific characteristics like a tattoo or a scar."<br>Methods, Face game: "Each clue was shown as a written sentence in a cartoon bubble, as if uttered by the female presenter whose face was displayed on the lower left corner of the screen"<br>The stimuli are faces of people, and the clues come from a pictured female presenter. The presenter has no stake in the outcome, so this is not social_interaction. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a> | stated | Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "As soon as the participant found the solution for one game (i.e., discovering the target face or the exit of the maze), the remaining blocks of the other game were rigged to make it unsolvable."<br>The player is led to believe that the win comes from their own ability, while the experimenters arrange which game can still be won: misled about the result of what they do. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, MRI data acquisition: "Participants responses were recorded via an MRIcompatible trackball (HH-TRK-1, Current Designs Inc., USA) during the game session"<br>Methods, MRI data acquisition: "Visual stimuli were presented on a back projection screen inside the scanner bore using an LCD projector (CP-SX1350, Hitachi, Japan), which the participant could comfortably see through a mirror mounted on the head coil."<br>The response device is a trackball, which mouse covers. The display is a back-projection screen seen in a mirror, which computer_screen covers. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | stated | Methods, Face game: "The game was split into 8 blocks (60 s each), each starting with a different clue, with both the presenter and the current clue remaining visible throughout the block."<br>Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s"<br>Each block is one trial of fixed timing: 40 s of exploration, up to 15 s to choose a face, 5 s of feedback. The blocks of the two games are mixed in pseudorandom order, which is between games, not within this one. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | stated | Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s"<br>A message after each block says whether the chosen face is the correct one. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Population: "Twenty-six right-handed healthy participants (18 women, 8 men, mean age ... 22.0 ... 2.3 years) participated in this study."<br>Mean age 22.0 years; the dataset participants.tsv gives ages 18 to 26 for the 18 analysed participants. No clinical adaptation. |

### Settings and material

**Material:** Eighteen computer-generated faces (men and women, various ages and ethnic origins, some smiling, some with a tattoo or a scar) hidden in the top half of the screen, revealed by a torch the size of one face; written clues in a cartoon bubble from a female presenter shown at the lower left.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 18 | faces | stated | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a" |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 8 | blocks | stated | Methods, Face game: "The game was split into 8 blocks (60 s each), each starting with a different clue, with both the presenter and the current clue remaining visible throughout the block." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 60 | s | stated | Methods, Face game: "The game was split into 8 blocks (60 s each), each starting with a different clue, with both the presenter and the current clue remaining visible throughout the block." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A screen shows for 3 s which game is about to start. | stated | Methods, Timing and delivery of the tasks: "Before each game, a screen indicated during 3 s which game was about to start"<br>task-game_run-1_events.json, trial_type: "prepa_face" (source: dataset sidecar) |
| 2 | A new written clue about the target face appears, said by a pictured presenter; the clue and the presenter stay on screen for the whole 60-s block. | stated | Methods, Face game: "The game was split into 8 blocks (60 s each), each starting with a different clue, with both the presenter and the current clue remaining visible throughout the block." |
| 3 | For 40 s the participant moves a torch with a trackball over the 18 hidden faces; a green bar shows the time. | stated | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a"<br>Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces." |
| 4 | The bar turns orange and the participant has 15 s to click on one face. | stated | Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s" |
| 5 | A message for 5 s says the face is not the correct one, or, in the last block if the participant wins, that it is. | stated | Methods, Face game: "Participants had 15 s to do so before a feedback message was shown during 5 s" |
| 6 | The block is followed by 90 s of rest with eyes closed; a short sound ends the rest. | stated | Methods, Timing and delivery of the tasks: "Each game block (60 s) was followed by a resting state period of 90 s, during which participants were instructed to close their eyes and let their thoughts wander."<br>Methods, Timing and delivery of the tasks: "A short sound was played at the end of the rest period, indicating that participants could open their eyes and get ready for the next game block." |
| 7 | Only the last two clues point to the answer, which is the presenter's own face; if the maze game was won first, the last two clues fit several faces and the face game cannot be won. | stated | Methods, Face game: "As mentioned above, the game was rigged. After a series of poorly informative clues, the two last clues were more likely to guide participants towards the correct face, which was the presenter"<br>Methods, Face game: "For those participants who first won the maze game, the two last clues of the face game did not point to one single correct answer" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Outcome of the game: won (the target face found in the last blocks), not won (made unsolvable once the maze game was won); set by the rigging, so that a participant can win at most one of the two games (2 of 26 won neither and were excluded) | stated | Methods, Tasks: "we manipulated the games so that, at the very end of the session, each participant would randomly win either the face or the maze game."<br>Results, Brain decoding approach to revealing reactivation in sleep: "As soon as the participant found the solution for one game (i.e., discovering the target face or the exit of the maze), the remaining blocks of the other game were rigged to make it unsolvable." |
| Clue informativeness: poorly informative clues in the first six blocks, informative clues in the last two (only if the maze game has not been won) | stated | Methods, Face game: "As mentioned above, the game was rigged. After a series of poorly informative clues, the two last clues were more likely to guide participants towards the correct face, which was the presenter"<br>Methods, Face game: "For those participants who first won the maze game, the two last clues of the face game did not point to one single correct answer" |
| Game: face game, maze game (blocks mixed in pseudorandom order); used to train the classifier to tell the two games apart | stated | Methods, Timing and delivery of the tasks: "During the main scanning experiment, participants performed 8 blocks of face game and 8 blocks of maze game organized in a pseudo-random order (i.e., no more than 2 repetitions of the same game in an immediate succession)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "A pattern classifier was trained on the fMRI data collected during game playing, and then applied to the sleep data." |

| Measurement | Basis | Evidence |
|---|---|---|
| Whether the participant found the target face (8 of the 18 analysed did) | stated | Results, Brain decoding approach to revealing reactivation in sleep: "Eight participants found the correct face and 10 participants reached the exit of the maze." |
| BOLD fMRI during the game blocks, the 3-s pre-game screens and the rest blocks, used to define regions of interest and to train a classifier later applied to the sleep data | stated | Results, Brain decoding approach to revealing reactivation in sleep: "A pattern classifier was trained on the fMRI data collected during game playing, and then applied to the sleep data."<br>Methods, MRI data analysis: "For the game session, 13 conditions were modeled"<br>Results, Brain decoding approach to revealing reactivation in sleep: "we used a neural decoding approach (see Supplementary Information)." |
| Satisfaction with one's own performance in each game, rated after the sleep session on a 0-10 scale | stated | Methods, Tasks: "participants were more satisfied by their performance on the rewarded (or successful) game" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Face perception](../processes/face_and_object_perception.md#hed-face-perception) | authors | Methods, Tasks: "The games were designed to recruit distinct and well-characterized brain networks specialized in the processing of face information (face game) and in spatial navigation (maze game)."<br>The authors designed the game to engage face-processing networks (FFA, OFA). |
| [Deductive reasoning](../processes/reasoning_and_problem_solving.md#hed-deductive-reasoning) | coder | Methods, Face game: "In the face game, participants had to find one target face based on clues given, one by one, by a female presenter"<br>Each clue rules faces in or out; the target follows from combining the clues. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | coder | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a"<br>The torch reveals one face at a time, so the participant chooses where to look. |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | coder | Methods, Delayed memory tests: "Memory for the face game was tested by asking participants to place each individual face at their original location on the screen."<br>The faces and their places are taken in during the game and tested two days later. |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | authors | Results: "Task-related neural reactivation in sleep boosts consolidation."<br>The paper's question is whether the game is replayed and consolidated in the sleep that follows. |

### Participants and recording

**Participants:** n = 26. Twenty-six right-handed healthy participants (18 women, 8 men; mean age 22.0, SD 2.3 years), non-smokers, not regular video game players. Eight were excluded (4 technical problems, 2 won no game, 2 did not sleep), leaving 18 for the game session and classifier training (12 women, mean age 22.1); 13 who reached sustained N3 sleep were used for the sleep analysis (9 women, mean age 22.0).

**Recorded:** fMRI (3 T Siemens Tim Trio, 12-channel head coil, gradient-echo EPI, TR 2100 ms), two runs of 20 min, EEG (64-channel MRI-compatible cap, BrainAmp MR plus, 5000 Hz) with ECG, EOG and chin EMG, recorded simultaneously with fMRI

### Game model limits

The rules of Solve puzzle say that a hidden item is worked out by trying with feedback, but not that the clues come one in each 60-s block, that the faces are hidden and are revealed one at a time with a torch moved by a trackball, or that the target is the presenter's own face and cannot be reached if the maze was won first; that is only in the procedure and the notes. The rigging is recorded only in the facet deception (result).

### Notes

Not stated: the exact instructions, how the face chosen in a block is scored beyond the message, and what the participants were told about winning. The game is a cover for the reward manipulation: which game is won is effectively assigned (8 face winners and 10 maze winners among the 18 analysed). Supplementary Information holds the classifier details and Supplementary Fig. 2 the memory-test displays; it was not read. The dataset sidecar (task-game_run-1_events.json) has 11 trial_type levels (prepa_face, face_1, face_2, three rest_face parts, and the same for maze) and no level for the winning block, which the paper models as WIN-block and WIN-rest; the run-2 sidecar adds only that the win came at the end of run 2. The paper disagrees with itself on the target: the Results say it is one of the 18 faces, the Methods say it is the presenter's face and that the instructions never said it was one of the 18; the model follows the Methods. Timing: response deadline 15 s (after 40 s of exploration during which no face can be chosen); stimulus duration 5 s (feedback message).

## Maze game

The participant steers with a trackball through a virtual maze (built on the game Duke Nukem 3D) to find the exit. Every 60-s block starts at the same place, with one more arrow pointing the way. The game is rigged: the exit can be reached only from block 7 on, and not at all if the face game was won first.

**In the study:** Game session of the second visit, in the scanner, 8 blocks interleaved in pseudorandom order with 8 blocks of the face game, each game block followed by 90 s of rest.

**In the dataset:** [on003574](https://nemar.org/dataexplorer/detail?dataset_id=on003574) `game`

### Relation to the catalog

**Base form of [Place Navigation Task](../tasks/hedtsk_virtual_morris_water_maze.md).** Finding a fixed goal from the same start over repeated trials in a virtual environment; the catalog lists maze layouts and large-scale environments as manipulations of this task. Here it is a corridor maze with arrows added each block, the goal is reachable only at the end, and the outcome is rigged. No path measure is reported.

The model differs from the base form on 8 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-find-way">Find way</a> | Find way | stated | Methods, Maze game: "In the maze game, participants had to find the exit of a maze, which was indicated by an"<br>Methods, Maze game: "Participants used the MRI-compatible trackball to navigate the virtual maze during blocks of 60 s."<br>The participant moves through a virtual space to reach a goal, the exit. It is not keep_control: there is no course to hold and no disturbance; the goal is a place. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s"<br>Methods, Maze game: "On each block, participants were placed at the same starting point and one additional arrow guiding them towards the exit was made visible in the maze"<br>Each 60-s block is one trial, which starts from the same point in the maze and ends with a message; within it the steering runs without a break. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | **<a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a>** | instructions only (differs) | inferred | Results, Brain decoding approach to revealing reactivation in sleep: "To investigate effects of reward on neural reactivation, we manipulated the games so that, at the very end of the session, each participant randomly won either the face or the maze game."<br>Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>The reward studied is winning the game itself: a congratulation message after the last block. Nothing outside the game is won (the financial compensation is payment for taking part). The win is an outcome to play for; that nothing stands behind it is said by the answer to what, win_or_loss. |
| Motivator: *Can the player gain, lose, or both?* | **<a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a>** | none (differs) | inferred | The player can win or fail to win; nothing is taken away. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | **<a href="../tasks/vocabulary.html#motivator-earned-by-performance">performance</a>** | none (differs) | stated | Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "As soon as the participant found the solution for one game (i.e., discovering the target face or the exit of the maze), the remaining blocks of the other game were rigged to make it unsolvable."<br>As the game is presented to the player, the win comes from their own performance, and the study needed them to believe so; earned_by is answered as the task is presented. That the experimenters arranged which game could still be won is a different kind of fact, the player being misled, and it is recorded under the facet deception. |
| Motivator: *What type of outcome is it?* | **<a href="../tasks/vocabulary.html#motivator-outcome-type-win-or-loss">win or loss</a>** | none (differs) | inferred | The outcome is a win message; no money, points or other reward is mentioned. |
| Motivator: *Is the outcome real?* | **<a href="../tasks/vocabulary.html#motivator-real-paid">paid</a>** | none (differs) | inferred | The win message is actually delivered at the end of the last block. |
| Phases | none | none | inferred | The blocks are all of one kind; the three training blocks with a simpler map are practice, placed in sessions. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods, MRI data acquisition: "Visual stimuli were presented on a back projection screen inside the scanner bore using an LCD projector (CP-SX1350, Hitachi, Japan), which the participant could comfortably see through a mirror mounted on the head coil."<br>The maze, the arrows and the feedback are shown on the screen. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-symbols">symbols</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a>** | scenes (differs) | stated | Methods, Maze game: "The maze game also integrated portions of the commercial game Duke Nukem 3D (3D Realms Entertainment, Inc. Garland, Texas, US), with a homemade map."<br>Methods, Maze game: "On each block, participants were placed at the same starting point and one additional arrow guiding them towards the exit was made visible in the maze"<br>Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s"<br>A rendered 3-D maze, arrows placed in it, and written feedback messages; the exit is marked by an Exit sign. |
| Facet: Deception | <a href="../tasks/vocabulary.html#facet-deception-result">result</a> | open (not compared) | stated | Methods, Tasks: "participants had to believe that they won one of the games thanks to their own ability, without suspecting that the games had been rigged (which actually was the case)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "As soon as the participant found the solution for one game (i.e., discovering the target face or the exit of the maze), the remaining blocks of the other game were rigged to make it unsolvable."<br>The player is led to believe that the win comes from their own ability, while the experimenters arrange which game can still be won: misled about the result of what they do. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-mouse">mouse</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | joystick, keys or buttons, computer screen (differs) | stated | Methods, MRI data acquisition: "Participants responses were recorded via an MRIcompatible trackball (HH-TRK-1, Current Designs Inc., USA) during the game session"<br>Methods, MRI data acquisition: "Visual stimuli were presented on a back projection screen inside the scanner bore using an LCD projector (CP-SX1350, Hitachi, Japan), which the participant could comfortably see through a mirror mounted on the head coil."<br>The response device is a trackball, which mouse covers. The display is a back-projection screen seen in a mirror, which computer_screen covers. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>** | self paced trials (differs) | stated | Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s"<br>Each block is one trial of 55 s of play and 5 s of feedback, starting from the same point. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | open (not compared) | stated | Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s"<br>A message after each block says whether the exit was reached. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | virtual world | inferred | Methods, Maze game: "Participants used the MRI-compatible trackball to navigate the virtual maze during blocks of 60 s."<br>Methods, MRI data acquisition: "Visual stimuli were presented on a back projection screen inside the scanner bore using an LCD projector (CP-SX1350, Hitachi, Japan), which the participant could comfortably see through a mirror mounted on the head coil."<br>A computer-generated maze moved through with a first-person game engine, on a projection screen. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Population: "Twenty-six right-handed healthy participants (18 women, 8 men, mean age ... 22.0 ... 2.3 years) participated in this study."<br>Mean age 22.0 years; the dataset participants.tsv gives ages 18 to 26 for the 18 analysed participants. No clinical adaptation. |

### Settings and material

**Material:** A homemade map in the Duke Nukem 3D engine (Eduke32 port, high-resolution textures), with an Exit sign, a hallway to the exit hidden by an optical illusion, and arrows added one per block.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 8 | blocks | stated | Methods, Timing and delivery of the tasks: "During the main scanning experiment, participants performed 8 blocks of face game and 8 blocks of maze game organized in a pseudo-random order (i.e., no more than 2 repetitions of the same game in an immediate succession)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 60 (55 of play, 5 of feedback) | s | stated | Methods, Maze game: "Participants used the MRI-compatible trackball to navigate the virtual maze during blocks of 60 s."<br>Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | A screen shows for 3 s which game is about to start. | stated | Methods, Timing and delivery of the tasks: "Before each game, a screen indicated during 3 s which game was about to start"<br>task-game_run-1_events.json, trial_type: "prepa_maze" (source: dataset sidecar) |
| 2 | The participant starts at the same point in the maze as in every block; one more arrow towards the exit is now visible. | stated | Methods, Maze game: "On each block, participants were placed at the same starting point and one additional arrow guiding them towards the exit was made visible in the maze" |
| 3 | For 55 s the participant steers through the maze with the trackball, looking for the Exit sign. | stated | Methods, Maze game: "Participants used the MRI-compatible trackball to navigate the virtual maze during blocks of 60 s."<br>Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s" |
| 4 | A message for 5 s says the exit was not reached, or, in the last block if the participant wins, that it was found. | stated | Methods, Maze game: "On each block, participants played during 55 s and then a feedback message was shown during 5 s" |
| 5 | The block is followed by 90 s of rest with eyes closed; a short sound ends the rest. | stated | Methods, Timing and delivery of the tasks: "Each game block (60 s) was followed by a resting state period of 90 s, during which participants were instructed to close their eyes and let their thoughts wander."<br>Methods, Timing and delivery of the tasks: "A short sound was played at the end of the rest period, indicating that participants could open their eyes and get ready for the next game block." |
| 6 | The exit cannot be reached before block 7, and is blocked if the face game was won first. | stated | Methods, Maze game: "However none of the participants would reach the exit until block number 7."<br>Results, Brain decoding approach to revealing reactivation in sleep: "Mirroring the structure of the face game, the exit was only accessible at the very end of the maze game."<br>Methods, Maze game: "Whenever participants would first win the face game on the last blocks, the exit of the maze was blocked." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Outcome of the game: won (exit reached in the last blocks), not won (exit blocked once the face game was won); set by the rigging, so that a participant can win at most one of the two games (2 of 26 won neither and were excluded) | stated | Methods, Tasks: "we manipulated the games so that, at the very end of the session, each participant would randomly win either the face or the maze game."<br>Methods, Maze game: "Whenever participants would first win the face game on the last blocks, the exit of the maze was blocked." |
| Guidance: number of arrows visible, one more in each block (1 to 8) | stated | Methods, Maze game: "On each block, participants were placed at the same starting point and one additional arrow guiding them towards the exit was made visible in the maze" |
| Game: maze game, face game (blocks mixed in pseudorandom order); used to train the classifier to tell the two games apart | stated | Methods, Timing and delivery of the tasks: "During the main scanning experiment, participants performed 8 blocks of face game and 8 blocks of maze game organized in a pseudo-random order (i.e., no more than 2 repetitions of the same game in an immediate succession)."<br>Results, Brain decoding approach to revealing reactivation in sleep: "A pattern classifier was trained on the fMRI data collected during game playing, and then applied to the sleep data." |

| Measurement | Basis | Evidence |
|---|---|---|
| Whether the participant reached the exit (10 of the 18 analysed did) | stated | Results, Brain decoding approach to revealing reactivation in sleep: "Eight participants found the correct face and 10 participants reached the exit of the maze." |
| BOLD fMRI during the game blocks, the 3-s pre-game screens and the rest blocks, used to define regions of interest and to train a classifier later applied to the sleep data | stated | Results, Brain decoding approach to revealing reactivation in sleep: "A pattern classifier was trained on the fMRI data collected during game playing, and then applied to the sleep data." |
| Satisfaction with one's own performance in each game, rated after the sleep session on a 0-10 scale | stated | Methods, Tasks: "participants were more satisfied by their performance on the rewarded (or successful) game" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | catalog |  |
| [Encoding](../processes/long_term_memory.md#hed-encoding) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory) | catalog |  |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | authors | Results: "Task-related neural reactivation in sleep boosts consolidation."<br>The paper's question is whether the game is replayed and consolidated in the sleep that follows. |

### Participants and recording

**Participants:** n = 26. Twenty-six right-handed healthy participants (18 women, 8 men; mean age 22.0, SD 2.3 years), non-smokers, not regular video game players. Eight were excluded (4 technical problems, 2 won no game, 2 did not sleep), leaving 18 for the game session and classifier training (12 women, mean age 22.1); 13 who reached sustained N3 sleep were used for the sleep analysis (9 women, mean age 22.0).

**Recorded:** fMRI (3 T Siemens Tim Trio, 12-channel head coil, gradient-echo EPI, TR 2100 ms), two runs of 20 min, EEG (64-channel MRI-compatible cap, BrainAmp MR plus, 5000 Hz) with ECG, EOG and chin EMG, recorded simultaneously with fMRI

### Game model limits

The game type Navigate has no rule answers, so the model does not say that every 60-s block starts at the same place with one more arrow pointing the way, or that the exit can be reached only from the seventh block and not at all if the face game was won first; that is only in the procedure and the notes. The rigging is recorded only in the facet deception (result).

### Notes

The authors say the game recruits spatial navigation networks (PPA, hippocampus); the vocabulary has no navigation process, so spatial memory is taken from the catalog task. Not stated: any path or time measure during the game, and the instructions' wording. The size of the maze is described only as relatively large for the time allowed. Timing: stimulus duration 5 s (feedback message).

## Face location memory test

The participant sees a grid of 18 empty rectangles where the faces of the face game had been. The faces appear one at a time in random order at the bottom of the screen, and the participant drags each one to the place where they think it was.

**In the study:** Third visit, two days after the scanning visit (one recovery night at home in between); tests memory for the face game.

### Relation to the catalog

**New variant of [Source Memory Task](../tasks/hedtsk_source_memory.md).** Closest to the variant hedvar_source_memory__spatial_source_monitoring (report where each item was studied), but the study was a game played two days earlier, with no stated instruction to learn the places, the interval holds sleep, and placement is reconstructed on a grid with partial credit.

The model differs from the base form on 10 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | Study, then be tested | inferred | Methods, Delayed memory tests: "Memory for the face game was tested by asking participants to place each individual face at their original location on the screen."<br>The material (the faces at their places) was taken in during the face game and is tested two days later; the study phase is the face game itself. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | one | inferred | The faces were seen during one game and are tested once. |
| Rule: *What fills the interval?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-sleep">sleep</a>** | nothing (differs) | stated | Results, Brain decoding approach to revealing reactivation in sleep: "After the game session and a short pause outside the scanner, the participants were invited to sleep in the scanner, while continuous EEG-fMRI data was recorded"<br>Results, Brain decoding approach to revealing reactivation in sleep: "After a short debriefing on sleep quality and mentation during the sleep session, all participants left the lab to complete their night of sleep at home."<br>Methods, Experimental design: "Before leaving the laboratory, all participants were reminded to wear the actimeter and to fill out the sleep diary until the third visit, which was scheduled two days later (thus allowing for one full recovery night)."<br>The interval holds a 15-min break, about 1 h 43 min of sleep in the scanner, the rest of that night asleep at home, a day awake, and a full recovery night. Sleep is what the study is about. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | separate | stated | Methods, Delayed memory tests: "We assessed memory for elements from both games two days after the scanning phase, i.e., after one full recovery night." |
| Rule: *How long is it held?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-hours-or-days">hours or days</a>** | minutes (differs) | stated | Methods, Delayed memory tests: "We assessed memory for elements from both games two days after the scanning phase, i.e., after one full recovery night."<br>Two days. |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items-with-context">items with context</a> | items with context | inferred | Methods, Delayed memory tests: "Memory for the face game was tested by asking participants to place each individual face at their original location on the screen."<br>The faces together with where each was on the screen; only the place is tested. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | remember all | assumed | The paper does not say whether participants were told during the game that the faces or their places would be tested; the default is taken. |
| Rule: *What does the player do while studying?* | **<a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-incidental-judgment">incidental judgment</a> (nearest value)** | view (differs) | inferred | Methods, Face game: "In the face game, participants had to find one target face based on clues given, one by one, by a female presenter"<br>Methods, Face game: "At the beginning of each block, a new clue was presented and participants had 40 s to explore the faces with the torch before they could click on one of the faces."<br>During study the participant was playing the face game, judging faces against clues to find the target, not studying the layout. incidental_judgment is the nearest value; it is defined as a judgment about each item without knowing a test is coming, and whether a test was announced is not stated. See not_in_vocabulary. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-source-attribution">source attribution</a> | source attribution | inferred | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>The participant says where each face was, by dragging it to one of the 18 places. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>Each face is one trial with its own place to find on the grid. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-categories">categories</a>** | not asked (differs) | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>The place given to each face is the answer of the test. Each face is dragged to one of the empty rectangles. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 18 | not compared | stated | Methods, Delayed memory tests: "Three points were attributed for the correct location (out of 18 possible locations), 1 point was given for a correct column (out of 6 possible columns), and 0.5 point for a correct row (out of 3 possible rows"<br>18 places, in 6 columns by 3 rows. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | not compared | stated | Methods, Delayed memory tests: "We assessed memory for elements from both games two days after the scanning phase, i.e., after one full recovery night."<br>The test comes two days after the game. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a> | not compared | inferred | The paper does not say whether participants knew that memory for the faces' places would be tested. |
| Answer: game answer, categories, 2, answer later, told in advance | **not asked** | asked (differs) | - |  |
| Answer: game answer, categories, 2, answer later, told in advance | **not asked** | asked (differs) | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | No reward for the memory tests is mentioned. |
| Phases | none | none | inferred | The study_then_be_tested game type already holds the study (the face game) and the test; no other phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | visual, auditory (differs) | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-faces">faces</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-shapes">shapes</a>** | words (differs) | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>The faces of the game and a grid of empty rectangles. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a> | open (not compared) | inferred | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>The items are faces; the job is about their places, not the people. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones, keys or buttons, computer screen (differs) | inferred | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location."<br>Faces are dragged on a screen; the pointing device is not named (it may be a mouse or the trackball of the games). |
| Facet: Trial structure | **none** | fixed time trials (differs) | inferred | The pacing of the placements is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Population: "Twenty-six right-handed healthy participants (18 women, 8 men, mean age ... 22.0 ... 2.3 years) participated in this study."<br>Mean age 22.0 years; the dataset participants.tsv gives ages 18 to 26 for the 18 analysed participants. No clinical adaptation. |

### Settings and material

**Material:** The 18 faces of the face game and a 6-by-3 grid of empty rectangles at their original places.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 18 | faces | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Study: during the face game, two days earlier, the participant explored the 18 faces at fixed places on the screen. | inferred | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a"<br>Methods, Delayed memory tests: "We assessed memory for elements from both games two days after the scanning phase, i.e., after one full recovery night."<br>The places are those of the game, so the game is the study phase. |
| 2 | A grid of 18 empty rectangles is shown where the faces had been. | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location." |
| 3 | The faces appear one at a time, in random order, at the bottom of the screen. | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location." |
| 4 | The participant drags each face to the rectangle where they think it was. | stated | Methods, Delayed memory tests: "Participants were presented with a grid of 18 empty rectangles corresponding to the locations of the faces during the game. Each face was then shown at the bottom of the screen in a random order. Participants had to drag each face to the empty rectangle that they thought was its correct location." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Outcome of the studied game: face game won, face game not won (between participants) | stated | Methods, Delayed memory tests: "A repeated-measures ANOVA on these values with Memory task (face, maze) as within-subjects factor and Won game (participants who won at the face game and those who won at the maze game) as between-subjects factor" |

| Measurement | Basis | Evidence |
|---|---|---|
| Placement score: 3 points for the right place, 1 for the right column, 0.5 for the right row | stated | Methods, Delayed memory tests: "Three points were attributed for the correct location (out of 18 possible locations), 1 point was given for a correct column (out of 6 possible columns), and 0.5 point for a correct row (out of 3 possible rows"<br>participants.tsv, column memory_face_game: "memory for the FACE game, performance for the placement of face according to the original location" (source: dataset participants) |
| Z-scored placement score, compared with the maze memory test and correlated with the reactivation of the face network during N3 sleep | stated | Methods, Delayed memory tests: "We computed z-scores from the face and maze memory tests to be able to compare performance on both memory tasks within the same ANOVA"<br>Methods, Delayed memory tests: "We then performed Spearman correlations to test for a link between task-specific neural reactivation during sleep and delayed memory performance for each game." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Source memory](../processes/long_term_memory.md#hed-source-memory) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | coder | Methods, Delayed memory tests: "Memory for the face game was tested by asking participants to place each individual face at their original location on the screen."<br>What is tested is where each face was. |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | authors | Results: "Task-related neural reactivation in sleep boosts consolidation."<br>The test measures what survived the sleep after the game. |
| [Declarative memory](../processes/long_term_memory.md#hed-declarative-memory) | authors | Results, Task-related neural reactivation in sleep boosts consolidation: "These findings also suggest that early post-learning NREM sleep might be critical for the consolidation of declarative memory." |

### Participants and recording

**Participants:** n = 26. All participants came back for the memory tests; the correlations with reactivation use the 13 participants who reached N3 sleep. Twenty-six right-handed healthy participants were recruited (18 women, 8 men; mean age 22.0, SD 2.3 years); 18 were analysed. The dataset participants.tsv gives memory scores for all 18.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule study_job | `play_game` | The material is taken in while playing a game with its own goal (here searching the faces for a target), and the test is about features of the game that were never set as material to learn (here where each face was). | Methods, Face game: "participants were instructed to explore the 18 different faces hidden on the top half of the screen using an MRI-compatible trackball (HH-TRK-1, Current Designs Inc., USA) to move a"<br>Methods, Delayed memory tests: "Memory for the face game was tested by asking participants to place each individual face at their original location on the screen." |

### Game model limits

What is studied is a game played two days earlier, in which the participant was looking for a target and not learning where the faces were, and the model can only say this as a judgment about each item, the nearest value (proposed value of the rule study_job: play_game). That the participant drags each face to its place on a grid, with credit for near places, is only in the procedure.

### Notes

How the vocabulary handles the sleep: the sleep period can be modeled as what fills the retention interval of this waking memory test, with no separate task for the sleeper, but only with a new interval_filler value (proposed: sleep); the existing values nothing, distraction and interference_list do not cover it, and retention_interval hours_or_days gives only the length. The interval is not pure sleep: it also holds a break, a day awake and a second night. The recorded sleep session itself is a part of the visit-2 session with no task entry, because nothing is presented or asked; the paper's main measure (classifier output on the sleep fMRI) belongs to that part, so the vocabulary has no place to say that the face and maze games are replayed there except through these memory tests and the sessions list. Not stated: whether participants knew their memory would be tested, the device used to drag the faces, time limits, and how many participants were tested (the analyses use 13; the dataset participants.tsv has scores for 18). The dataset README says the memory test was performed the next day; the paper says two days after the scanning visit, after one recovery night. Supplementary Fig. 2 shows the test displays; the supplement was not read. Timing: study to test 2 days.

## Maze start-point memory test

The participant is put at a new place in the maze of the maze game and asked to get back to the starting point used in the game as fast as possible. After 30 s the remaining map distance to the starting point is measured.

**In the study:** Third visit, two days after the scanning visit; tests memory for the maze game.

### Relation to the catalog

**New variant of [Place Navigation Task](../tasks/hedtsk_virtual_morris_water_maze.md).** Like a probe of a learned goal location from a new start, but in a corridor maze, two days after learning, with the goal being the old start point and a single 30-s distance measure.

The model differs from the base form on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-find-way">Find way</a> | Find way | stated | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>Methods, Delayed memory tests: "Performance was measured as the shortest map distance from the participant ... current location after 30 s to the starting (here goal) point"<br>The participant moves through the maze to reach a goal, and the measure is how far along the path the participant got. study_then_be_tested was considered, because the layout was learned two days earlier, but none of its test forms is a way-finding test, and the catalog places way-finding memory tests (the probe of the virtual water maze) under find_way. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | inferred | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>Methods, Delayed memory tests: "Performance was measured as the shortest map distance from the participant ... current location after 30 s to the starting (here goal) point"<br>The search for the starting point is one trial, with a set place to start from and a measure taken after 30 s. |
| Answers | no answer is asked |  | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | assumed | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>Asked to be as fast as possible; the paper mentions no reward or loss for this test, so that nothing is at stake is taken from its silence. |
| Phases | **<a href="../tasks/vocabulary.html#phase-test">test</a>** | none (differs) | inferred | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>A later phase that measures what was learned of the maze during the maze game, with no further learning intended. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>The virtual maze is seen. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-scenes">scenes</a> | scenes | inferred | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>The rendered maze. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | joystick, keys or buttons, computer screen (differs) | assumed | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>The maze must be shown on a display; the display and the steering device at the third visit are not named. |
| Facet: Trial structure | **none** | self paced trials (differs) | inferred | The number of trials is not stated; performance is measured once, after 30 s. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | virtual world | inferred | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible."<br>The virtual maze of the game; the display is not named. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods, Population: "Twenty-six right-handed healthy participants (18 women, 8 men, mean age ... 22.0 ... 2.3 years) participated in this study."<br>Mean age 22.0 years; the dataset participants.tsv gives ages 18 to 26 for the 18 analysed participants. No clinical adaptation. |

### Settings and material

**Material:** The maze of the maze game, entered at a place other than the game's starting point.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 30 | s | stated | Methods, Delayed memory tests: "Performance was measured as the shortest map distance from the participant ... current location after 30 s to the starting (here goal) point"<br>The time after which the distance to the goal is measured. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Study: during the maze game, two days earlier, every block started from the same point in the maze. | inferred | Methods, Maze game: "On each block, participants were placed at the same starting point and one additional arrow guiding them towards the exit was made visible in the maze"<br>Methods, Delayed memory tests: "We assessed memory for elements from both games two days after the scanning phase, i.e., after one full recovery night."<br>The goal of the test is the game's starting point, so the game is the study phase. |
| 2 | The participant is placed at one specific place in the maze. | stated | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible." |
| 3 | The participant tries to reach the game's starting point as fast as possible. | stated | Methods, Delayed memory tests: "Memory for the maze game was assessed by placing participants at one specific location in the maze and asking them to find the starting point that was used during the game session as rapidly as possible." |
| 4 | After 30 s the shortest map distance from the participant's position to the starting point is taken. | stated | Methods, Delayed memory tests: "Performance was measured as the shortest map distance from the participant ... current location after 30 s to the starting (here goal) point" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Outcome of the studied game: maze game won, maze game not won (between participants) | stated | Methods, Delayed memory tests: "A repeated-measures ANOVA on these values with Memory task (face, maze) as within-subjects factor and Won game (participants who won at the face game and those who won at the maze game) as between-subjects factor" |

| Measurement | Basis | Evidence |
|---|---|---|
| Shortest map distance to the starting point after 30 s | stated | Methods, Delayed memory tests: "Performance was measured as the shortest map distance from the participant ... current location after 30 s to the starting (here goal) point" |
| Z-scored distance (sign inverted so that higher is better), compared with the face memory test and correlated with the reactivation of the maze network during N3 sleep | stated | Methods, Delayed memory tests: "We computed z-scores from the face and maze memory tests to be able to compare performance on both memory tasks within the same ANOVA"<br>Methods, Delayed memory tests: "We then performed Spearman correlations to test for a link between task-specific neural reactivation during sleep and delayed memory performance for each game." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory) | catalog |  |
| [Retrieval](../processes/long_term_memory.md#hed-retrieval) | catalog |  |
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | authors | Results: "Task-related neural reactivation in sleep boosts consolidation."<br>The test measures what survived the sleep after the game. |
| [Declarative memory](../processes/long_term_memory.md#hed-declarative-memory) | authors | Results, Task-related neural reactivation in sleep boosts consolidation: "These findings also suggest that early post-learning NREM sleep might be critical for the consolidation of declarative memory." |

### Participants and recording

**Participants:** n = 26. All participants came back for the memory tests; the correlations with reactivation use the 13 participants who reached N3 sleep. Twenty-six right-handed healthy participants were recruited (18 women, 8 men; mean age 22.0, SD 2.3 years); 18 were analysed. The dataset participants.tsv gives memory scores for all 18.

### Game model limits

The game type Navigate has no rule answers, so the model does not say that the participant is put at a new place and must go back to the starting point of the maze game, that the layout was learned two days earlier, or that only the distance left to the start after 30 s is measured; that is only in the procedure and the notes.

### Notes

Navigate has no rule questions, so the two-day interval and the sleep in it are given only in the timing below and the test phase; the face location test, modeled as study_then_be_tested, carries the sleep in its interval_filler rule instead. Not stated: whether participants knew they would be tested, the devices used, the number of trials, and what the participant saw at the new start. The dataset README says the test was the next day; the paper says two days later. Timing: study to test 2 days.

## Sleep session in the scanner (dataset label rest)

The participant lies in the scanner and is told to try to fall asleep; EEG and fMRI are recorded for about 50 minutes to 2 hours 40 minutes, and the sleep stages are scored afterwards from the EEG.

**In the study:** Visit 2, from 10 pm, after the game session and a 15-min break; EEG-fMRI throughout.

**In the dataset:** [on003574](https://nemar.org/dataexplorer/detail?dataset_id=on003574) `rest`

### Relation to the catalog

**New task.** No catalog task has the game type Be observed. The nearest is hedtsk_rest, which is wakeful; here the participant is told to fall asleep and sleeps for up to 2 h 40 min.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-be-observed">Be observed</a> | inferred | Methods, Experimental design: "were then instructed to try to fall asleep."<br>Methods, EEG data analysis: "Two experts sleep scorers performed sleep staging on the artifact-free data from the sleep session according to AASM criteria"<br>The only instruction is to try to fall asleep; nothing is presented and nothing is reported, and what happened (wake and sleep stages) is labelled afterwards by scorers from the record. The definition of Hold state puts sleep, a state that takes its own course, under Be observed, and the definition of nothing_asked says that being told to go to sleep does not make the task an instructed one. The session also holds wakefulness before sleep onset, but no instructed rest separate from the sleep instruction, so there is one entry. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | Methods, Experimental design: "All participants performed this session in one block except two participants, who needed a small break in the middle of the sleep session to readjust their position in the scanner."<br>The participant lies in the scanner and sleeps or tries to sleep, and nothing marks a trial. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, Experimental design: "were then instructed to try to fall asleep."<br>Nothing is won or lost and nothing is to be done well; being told to try to fall asleep is, by the definition of the value, nothing_asked. |
| Phases | none | inferred | Methods, Experimental design: "All participants performed this session in one block except two participants, who needed a small break in the middle of the sleep session to readjust their position in the scanner."<br>The session is one continuous recording (with a short break for two participants); no phase of the vocabulary applies. |
| Facet: Participant state | <a href="../tasks/vocabulary.html#facet-participant-state-asleep">asleep</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n1">sleep stage n1</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n2">sleep stage n2</a>, <a href="../tasks/vocabulary.html#facet-participant-state-sleep-stage-n3">sleep stage n3</a> | stated | Methods, EEG data analysis: "Two experts sleep scorers performed sleep staging on the artifact-free data from the sleep session according to AASM criteria"<br>Methods, EEG data analysis: "Thirteen participants reached sustained N3 sleep stage. No REM sleep was obtained in the MRI."<br>Results: "Sleep stage (Wake, N1, N2, N3)"<br>The session was scored for wake and the stages N1, N2 and N3; thirteen participants reached N3 and nobody reached REM, so REM is not listed. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Population: "Twenty-six right-handed healthy participants (18 women, 8 men, mean age ... 22.0 ... 2.3 years) participated in this study."<br>Mean age 22.0 years; the dataset participants.tsv gives ages 18 to 26 for the 18 analysed participants. No clinical adaptation. |

### Settings and material

**Material:** None; the participant lies in the scanner with a button box for signalling discomfort.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 51 to 160 (mean 103) | min | stated | Methods, Experimental design: "The sleep session lasted between 51 min and 2 h 40 min (mean: 1 h 43 min)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | At 10 pm, after the games and a short break, the participant is placed back in the scanner, rates vigilance, attention and anxiety, and is given a button box to signal discomfort. | stated | Methods, Experimental design: "At 10.00 pm, they were placed back inside the scanner for the sleep session."<br>Methods, Experimental design: "which they could use to communicate with the experimenters, by pressing different buttons to tell whenever they felt too cold or too hot or uncomfortable, or whether they wanted to go out of the scanner." |
| 2 | The participant is told to try to fall asleep and is recorded with EEG and fMRI for 51 minutes to 2 hours 40 minutes. | stated | Methods, Experimental design: "were then instructed to try to fall asleep."<br>Methods, Experimental design: "The sleep session lasted between 51 min and 2 h 40 min (mean: 1 h 43 min)." |
| 3 | Afterwards two scorers stage the EEG in 20-s windows as wake, N1, N2 or N3. | stated | Methods, EEG data analysis: "Two experts sleep scorers performed sleep staging on the artifact-free data from the sleep session according to AASM criteria" |

| Measurement | Basis | Evidence |
|---|---|---|
| Sleep stages scored from EEG in 20-s windows | stated | Methods, EEG data analysis: "Two experts sleep scorers performed sleep staging on the artifact-free data from the sleep session according to AASM criteria" |
| Likelihood of each game-related brain state in each fMRI volume, from a classifier trained on the game session | stated | Results: "We then applied this classifier to the data from the sleep session, which provided, for each acquired fMRI brain volume, the likelihood of each brain state to be present (from 0 to 1)." |
| EEG power by frequency band (low delta of main interest) over the session | stated | Methods, EEG data analysis: "We also conducted a power spectrum analysis of the EEG from the sleep session" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Consolidation](../processes/long_term_memory.md#hed-consolidation) | coder | The study looks for reactivation of the patterns of a recent rewarded game during sleep, and relates it to later memory, which is memory consolidation. |

### Participants and recording

**Participants:** n = 26. Twenty-six young healthy participants were recruited; 2 were excluded because they did not sleep in the scanner, and 13 who reached sustained N3 were used for the sleep analysis.

**Recorded:** fMRI (3 T Siemens Tim Trio, TR 2100 ms), one run of on average 2789 volumes, EEG (64-channel MRI-compatible cap) with ECG, EOG and chin EMG, recorded simultaneously with fMRI

### Game model limits

Be observed has no rule questions, so the model does not say what sets this recording apart: that it follows a learning session, that the participant was told to try to sleep, and that sleep in the scanner was short and reached no REM.

### Notes

The brief for this entry asked for a choice between hold_state (told to rest or to sleep) and be_observed (nothing asked). The vocabulary decides it: the definition of hold_state puts sleep under be_observed, and nothing_asked covers being told to go to sleep. If an instruction to sleep is read as an instructed state, the game type becomes hold_state and the incentive instructions_only. Recording detail from the paper (MRI data acquisition): the run of sleep session, for the data used in the analyses reported in the main text, comprised on average 2789 scans (between 1459 and 3589 scans). Not stated: whether the lights were off, and how long participants were awake before sleep onset. The dataset README (line 8) calls the recording resting including wake and sleep.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Maze game: 8 differences from the base form of hedtsk_virtual_morris_water_maze
- Maze game:   motivator incentive: ['outcome'], catalog ['instructions_only']
- Maze game:   motivator sign: ['gain'], catalog []
- Maze game:   motivator earned_by: ['performance'], catalog []
- Maze game:   motivator outcome_type: ['win_or_loss'], catalog []
- Maze game:   motivator real: ['paid'], catalog []
- Maze game:   facet stimulus_type: ['scenes', 'symbols', 'text'], catalog ['scenes']
- Maze game:   facet task_io_device: ['computer_screen', 'mouse'], catalog ['computer_screen', 'joystick', 'keys_or_buttons']
- Maze game:   facet trial_structure: ['fixed_time_trials'], catalog ['self_paced_trials']
- Face location memory test: 3 answers are still `assumed`
- Face location memory test: 1 answers use the nearest value
- Face location memory test: 10 differences from the base form of hedtsk_source_memory
- Face location memory test:   rule interval_filler: 'sleep', catalog 'nothing'
- Face location memory test:   rule retention_interval: 'hours_or_days', catalog 'minutes'
- Face location memory test:   rule study_job: 'incidental_judgment', catalog 'view'
- Face location memory test:   game_answer categories(18, answer_later, not_stated): asked, catalog 'not asked'
- Face location memory test:   game_answer categories(2, answer_later, told_in_advance): not asked, catalog 'asked'
- Face location memory test:   game_answer categories(2, answer_later, told_in_advance): not asked, catalog 'asked'
- Face location memory test:   facet stimulus_modality: ['visual'], catalog ['auditory', 'visual']
- Face location memory test:   facet stimulus_type: ['faces', 'shapes'], catalog ['words']
- Face location memory test:   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'headphones', 'keys_or_buttons']
- Face location memory test:   facet trial_structure: [], catalog ['fixed_time_trials']
- Maze start-point memory test: 3 answers are still `assumed`
- Maze start-point memory test: 3 differences from the base form of hedtsk_virtual_morris_water_maze
- Maze start-point memory test:   phases: ['test'], catalog []
- Maze start-point memory test:   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'joystick', 'keys_or_buttons']
- Maze start-point memory test:   facet trial_structure: [], catalog ['self_paced_trials']
- Sleep session in the scanner (dataset label rest): no session places this task
