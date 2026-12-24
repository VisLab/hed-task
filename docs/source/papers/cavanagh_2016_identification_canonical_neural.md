# Cavanagh and Castellanos (2016)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Cavanagh, J. F., &amp; Castellanos, J. (2016). Identification of canonical neural events during continuous gameplay of an 8-bit style video game. NeuroImage, 133, 1-13.

**Paper:** DOI [10.1016/j.neuroimage.2016.02.075](https://doi.org/10.1016/j.neuroimage.2016.02.075); PMID [26952196](https://pubmed.ncbi.nlm.nih.gov/26952196/); [full text read](https://doi.org/10.1016/j.neuroimage.2016.02.075)

**Datasets:** NEMAR [on003517](https://nemar.org/dataexplorer/detail?dataset_id=on003517); OpenNeuro [ds003517](https://openneuro.org/datasets/ds003517)

**Model file:** `data/paper_models/cavanagh_2016_identification_canonical_neural.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on003517 (OpenNeuro ds003517): a short description of the tasks and log files by the first author.
- **dataset description** (dataset file; full text, 2026-12-04): dataset_description.json of dataset on003517, which gives the PMID of the paper.

**Tasks modeled:** Oddball task (exemplar task), Doors gambling task (exemplar task), Escape from Asteroid Axon video game

## Session structure

**recording session.** One EEG session: the oddball task (about 7 min), then the doors gambling task (about 3 min), then 30 minutes of the video game. The participants also filled in the BIS/BAS scales; when is not stated.

**Order of the parts:** fixed. Materials and methods, Exemplar tasks: "Participants first completed two small tasks developed in Java with custom C code that sent triggers to the Brain Vision amplifier: an oddball task and a gambling task." Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." Results, Exemplar classification: "This offset bias was expected, as the exemplar tasks occurred prior to the video game in separate short suites which were characterized by a different brain state than the 30-min action gameplay." Materials and methods, Participants: "Participants also completed the Behavioral Inhibition/Activation System scales (BIS/BAS: Carver and White, 1994)." README: "in addition to the video game, participants first completed a 2-stim visual oddball and a 2-doors gambling task." (source: dataset readme) The paper says the participants first did the oddball task, then the gambling task, and that both came before the video game. Where the BIS/BAS questionnaire fell, and whether the tasks were in one sitting, is inferred from the description, not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | visual oddball with silent counting | modeled below: **Oddball task (exemplar task)** | About 7 min; 200 pictures. |
| 2 | doors gambling task | modeled below: **Doors gambling task (exemplar task)** | About 3 min; 80 choices. |
| 3 | video game | modeled below: **Escape from Asteroid Axon video game** | 30 min (45 for one participant), in rounds that restart when health reaches zero; median 5 rounds. |
| 4 | BIS/BAS scales questionnaire | not modeled here; catalog task [Take Questionnaire Task](../tasks/hedtsk_take_questionnaire.md) | Position in the session not stated. |

## Oddball task (exemplar task)

Pictures of two spaceships from the video game appear one at a time in the center of the screen: the player's own ship often, an enemy ship rarely. The participant silently counts the enemy ships and makes no response.

**In the study:** The first of two short exemplar tasks run before the video game; its EEG trained classifiers whose weights were applied to the game EEG.

**In the dataset:** [on003517](https://nemar.org/dataexplorer/detail?dataset_id=on003517) `ContinuousVideoGamePlay`

### Relation to the catalog

**Variant "Active Counting vs. Button-Press Response" of [Oddball Task](../tasks/hedtsk_oddball.md).** The silent count of the variant hedvar_oddball__active_counting_vs_button_press_response, in the version hedvar_oddball__visual_oddball; the pictures are video-game spaceships rather than shapes or letters, and there is no response device.

The model differs from that variant on 3 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)."<br>Each picture is judged against an instructed rule (is it the oddball?), and the answer depends only on the picture shown, so this is a game of responding under a rule. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Nothing in the picture calls for a different response. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Materials and methods, Exemplar tasks: "Images were centrally displayed for 500 ms with a 1000–2000 ms random inter-trial-interval marked by a fixation cross."<br>Only a fixation cross fills the interval; nothing says what or where the next picture will be. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | none | inferred | Whether a picture is the oddball can be read off the picture itself. The running count is kept in mind, but it is not a reference the picture is compared with. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a> | covert response | inferred | Materials and methods, Exemplar tasks: "There were no other instructions and no response requirements."<br>Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>The rare pictures are counted silently and nothing is done to the standards; there is no overt response on any trial. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a> | count | stated | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images" |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images" |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Materials and methods, Exemplar tasks: "The oddball task used images of the video game's Delton-class Starfighter as a standard and the enemy Glion Patroller as an oddball."<br>One standard and one oddball picture throughout; no change of rule is described. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and methods, Exemplar tasks: "Images were centrally displayed for 500 ms with a 1000–2000 ms random inter-trial-interval marked by a fixation cross."<br>Each picture is shown for 500 ms and followed by a fixation interval. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | stated | Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-number">number</a> | number | stated | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Materials and methods, Exemplar tasks: "There were no other instructions and no response requirements."<br>The total of a silent count, with no fixed set of values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | answer later | inferred | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Materials and methods, Exemplar tasks: "There were no other instructions and no response requirements."<br>No single picture is answered, so the count can only be complete at the end. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | A silent count of the enemy ships; the paper does not say whether the count was reported. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Materials and methods, Exemplar tasks: "determine if their neuro-perceptual processing is adequate for piloting a starfighter"<br>The cover story ties the count to a check of fitness to pilot the game's starfighter, but nothing is won or lost. Course credit is payment for taking part and is not a motivator. |
| Phases | none | none | inferred | A single run of 200 pictures; no learning or test phase. |
| Facet: Stimulus modality | **<a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a>** | auditory (differs) | stated | Materials and methods, Exemplar tasks: "The oddball task used images of the video game's Delton-class Starfighter as a standard and the enemy Glion Patroller as an oddball." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>** | tones (differs) | inferred | Materials and methods, Exemplar tasks: "The oddball task used images of the video game's Delton-class Starfighter as a standard and the enemy Glion Patroller as an oddball."<br>Drawings of two spaceships from the video game (Fig. 1A shows them as pixel-art sprites). |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | headphones (differs) | stated | Materials and methods, Participants: "All experiments were run on a Dell Optiplex 9010 PC (Intel i7-3770 processor) running Windows 7, with an AMD Radeon HD 7570 video card and a Dell P2213 LCD display"<br>No response device is used during the task. How the count was reported at the end is not stated. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | stated | Materials and methods, Exemplar tasks: "Images were centrally displayed for 500 ms with a 1000–2000 ms random inter-trial-interval marked by a fixation cross."<br>The pace is set by the program, with a random interval. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Materials and methods, Participants: "Participants were N = 17 undergraduates (11 male) from the UNM who received course credit for participation. The average age was 20.94 years old (SD = 5.02)."<br>Undergraduates with a mean age of about 21. |

### Settings and material

**Material:** Two pixel-art spaceship pictures from the video game shown at the center of the screen: the player's Delton-class Starfighter as the standard and the enemy Glion Patroller as the oddball.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-target-probability">target probability</a> | 20 | % | stated | Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 200 (40 oddballs, 160 standards) | trials | stated | Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)." |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 6.68 (SD 0.08), mean | min | stated | Results, Performance: "The oddball task took an average of 6.68 min (SD = .08) and the gambling task took an average of 2.86 min (SD = 1.24)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to count the enemy-ship pictures, as a check of whether they are fit to pilot a starfighter; there are no other instructions and no button to press. | stated | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Materials and methods, Exemplar tasks: "determine if their neuro-perceptual processing is adequate for piloting a starfighter"<br>Materials and methods, Exemplar tasks: "There were no other instructions and no response requirements." |
| 2 | A fixation cross is shown for 1000 to 2000 ms, at random. | stated | Materials and methods, Exemplar tasks: "Images were centrally displayed for 500 ms with a 1000–2000 ms random inter-trial-interval marked by a fixation cross." |
| 3 | A spaceship picture appears at the center for 500 ms: the player's ship (standard) or, on 20% of trials, the enemy ship (oddball), with 3 to 9 standards between oddballs. | stated | Materials and methods, Exemplar tasks: "Images were centrally displayed for 500 ms with a 1000–2000 ms random inter-trial-interval marked by a fixation cross."<br>Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)."<br>'At least 3 but before 10 standards' is read as 3 to 9. |
| 4 | The participant silently adds one to the count when the enemy ship appears. | inferred | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Counting is the instruction; when and how the total was reported is not stated. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Picture: standard (own starfighter, 80%), oddball (enemy ship, 20%) | stated | Materials and methods, Exemplar tasks: "The oddball task used images of the video game's Delton-class Starfighter as a standard and the enemy Glion Patroller as an oddball."<br>Materials and methods, Exemplar tasks: "Oddballs occurred with 20% probability, after at least 3 but before 10 standards (there were 40 oddballs and 160 standards)." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERP to oddballs and standards (P3 at Pz) and time-frequency power and phase consistency | stated | Results, Exemplar EEG: "The oddball task was characterized by a P3 component to targets."<br>Materials and methods, EEG processing: "Time–frequency measures were computed by multiplying the fast Fourier transformed (FFT) power spectrum of single trial EEG data with the FFT power spectrum of a set of complex Morlet wavelets" |
| Single-trial classifier (LASSO) accuracy for oddball vs. standard and vs. null game epochs, and the weights used for transfer to game events | stated | Materials and methods, Statistical analyses and classification: "Single trial classification was performed on each participant separately using previously published techniques"<br>Materials and methods, Statistical analyses and classification: "The penalized regression weights from these classifiers were then applied to the same relative time points in the single trial EEG events triggered from the video game" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Materials and methods, Statistical analyses and classification: "Transfer bias tests of exemplar events included salience detection (targets), reward (wins), and punishment (losses)."<br>The authors call what the targets index salience detection; mapping that to attentional capture is the coder's. |
| [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention) | catalog |  |
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | catalog | Linked to the visual oddball variant. |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | coder | Materials and methods, Exemplar tasks: "Participants were instructed to count the number of oddball images"<br>Keeping a running count of oddballs needs it held in mind. |

### Participants and recording

**Participants:** n = 17. 17 undergraduates (11 male), mean age 20.94 (SD 5.02), all right-handed, for course credit.

**Recorded:** EEG (64 channels, Brain Vision), VEOG and HEOG

### Notes

Not stated: how and when the count was reported, whether it was checked, whether there was practice, and the picture size. The paper says only that there was no response requirement; the dataset README calls the task a 2-stim visual oddball. Timing: stimulus duration 500 ms; between trials 1000-2000 ms, random.

## Doors gambling task (exemplar task)

Two doors appear and the participant picks one with the left or right trigger of a gamepad. The door then shows a win of 75 credits or a loss of 60 credits; the outcome is drawn at random, whatever door is picked.

**In the study:** The second short exemplar task, run after the oddball task and before the video game; its EEG trained classifiers whose weights were applied to the game EEG.

**In the dataset:** [on003517](https://nemar.org/dataexplorer/detail?dataset_id=on003517) `ContinuousVideoGamePlay`

### Relation to the catalog

**New task.** A doors guessing task: two doors, outcome random and independent of the choice, used to elicit reward and loss feedback EEG. The catalog has no such task. Nearest by game type is hedtsk_multi_armed_bandit (choose among options with hidden stochastic payoffs), but its inclusion test requires options with different payoff distributions to explore and exploit; here both doors pay the same. hedtsk_iowa_gambling and hedtsk_probabilistic_reward_learning likewise need options that differ.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for a payoff</a> | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>The participant picks one of two doors and sees what it pays; no door is correct by instruction. The game type is answered as the task is presented to the player: one door wins on a trial and the other does not, so the options differ in what they pay and the game is choosing for a payoff. Both doors draw from one random sequence. Nothing can be learned about the doors, which makes the choice a pure guess; the rules option_set and tradeoff say that (see not_in_vocabulary), and it does not change the game type. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | inferred | Materials and methods, Exemplar tasks: "Doors were presented for 4000 ms or until a response was made."<br>Only the two doors are shown; no cue says which payoffs are in force. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Both doors draw from the same fixed set of 40 wins and 40 losses for the whole task, so what a door pays does not change. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a> (default) (nearest value) | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Materials and methods, Exemplar tasks: "Outsmart the artificial intelligence ... to win money to purchase their starfighter"<br>Two doors whose outcomes are hidden until chosen. The participant is told to outsmart the computer, as if the doors could be learned, but both doors pay the same random draws, so there is nothing to learn. See not_in_vocabulary. |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> (default) | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>The outcome is seen only after the door is chosen; no payoffs are described beforehand. |
| Rule: *What is traded against what?* | no value fits | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>The outcome is drawn at random without regard to the door, so nothing is traded against anything; none of the values applies. See not_in_vocabulary. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>One of two doors is picked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | stated | Materials and methods, Exemplar tasks: "Outsmart the artificial intelligence ... to win money to purchase their starfighter"<br>Winning credits is what the game is about. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-both">both</a> | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-choice">choice</a> | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>The outcome follows the chosen door as far as the participant can tell, though it is drawn at random. |
| Motivator: *What is the outcome?* | <a href="../tasks/vocabulary.html#motivator-what-points">points</a> | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Materials and methods, Exemplar tasks: "Outsmart the artificial intelligence ... to win money to purchase their starfighter"<br>Credits; the instruction calls them money for buying a starfighter, which is part of the game's story, and no conversion to real money is stated. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | inferred | Materials and methods, Exemplar tasks: "outcomes (see Fig. 2A) were presented for 500 ms and were immediately followed by a 1000 ms inter-trial-interval with a fixation cross."<br>The credits are shown as won or lost at once; the participant is not asked to choose as if they were real. Nothing says they were exchanged for anything. |
| Phases | none | inferred | A single run of 80 choices. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Materials and methods, Exemplar tasks: "Doors were presented for 4000 ms or until a response was made."<br>Doors and outcomes are shown on the screen; no sound is described. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a> | inferred | Materials and methods, Exemplar tasks: "Doors were presented for 4000 ms or until a response was made."<br>Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Pictures of doors; the outcome is an amount of credits (Fig. 2A shows the outcome screens). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Materials and methods, Participants: "All experiments were run on a Dell Optiplex 9010 PC (Intel i7-3770 processor) running Windows 7, with an AMD Radeon HD 7570 video card and a Dell P2213 LCD display"<br>Gamepad triggers. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | inferred | Materials and methods, Exemplar tasks: "Doors were presented for 4000 ms or until a response was made."<br>Materials and methods, Exemplar tasks: "outcomes (see Fig. 2A) were presented for 500 ms and were immediately followed by a 1000 ms inter-trial-interval with a fixation cross."<br>The program sets the pace: the doors end at the response or after 4000 ms, then the outcome and a fixed 1000 ms interval follow. The participant does not start trials. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | stated | Materials and methods, Exemplar tasks: "outcomes (see Fig. 2A) were presented for 500 ms and were immediately followed by a 1000 ms inter-trial-interval with a fixation cross."<br>The win or loss after each choice. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Materials and methods, Participants: "Participants were N = 17 undergraduates (11 male) from the UNM who received course credit for participation. The average age was 20.94 years old (SD = 5.02)."<br>Undergraduates with a mean age of about 21. |

### Settings and material

**Material:** Two doors on the screen and an outcome screen showing a win of 75 credits or a loss of 60 credits.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 (40 wins, 40 losses) | trials | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | +75 (win), -60 (loss) | credits | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | 0.5 | - | inferred | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>40 wins and 40 losses drawn without replacement, whichever door is chosen. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 2.86 (SD 1.24), mean | min | stated | Results, Performance: "The oddball task took an average of 6.68 min (SD = .08) and the gambling task took an average of 2.86 min (SD = 1.24)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told to outsmart the computer and win money to buy their starfighter. | stated | Materials and methods, Exemplar tasks: "Outsmart the artificial intelligence ... to win money to purchase their starfighter" |
| 2 | Two doors appear for up to 4000 ms; the participant picks one with the left or right index-finger trigger of a gamepad. | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Materials and methods, Exemplar tasks: "Doors were presented for 4000 ms or until a response was made." |
| 3 | Right after the choice, the outcome is shown for 500 ms: a win of 75 credits or a loss of 60 credits, drawn at random without replacement from 40 wins and 40 losses. | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)."<br>Materials and methods, Exemplar tasks: "outcomes (see Fig. 2A) were presented for 500 ms and were immediately followed by a 1000 ms inter-trial-interval with a fixation cross." |
| 4 | A fixation cross is shown for 1000 ms before the next pair of doors. | stated | Materials and methods, Exemplar tasks: "outcomes (see Fig. 2A) were presented for 500 ms and were immediately followed by a 1000 ms inter-trial-interval with a fixation cross." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Outcome: win (+75 credits), loss (-60 credits), 40 of each in random order | stated | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |

| Measurement | Basis | Evidence |
|---|---|---|
| ERP to wins and losses at Cz (Feedback-Related Negativity, Reward Positivity) and time-frequency power and phase consistency | stated | Results, Exemplar EEG: "In the gambling task, losses had a Feedback-Related Negativity ~ 250 ms whereas rewards had a Reward Positivity at this same time." |
| Single-trial classifier (LASSO) accuracy for wins vs. losses and vs. null game epochs, and the weights used for transfer to game events | stated | Materials and methods, Statistical analyses and classification: "Single trial classification was performed on each participant separately using previously published techniques"<br>Materials and methods, Statistical analyses and classification: "The penalized regression weights from these classifiers were then applied to the same relative time points in the single trial EEG events triggered from the video game" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reward consumption](../processes/reward_anticipation_and_motivation.md#hed-reward-consumption) | authors | Materials and methods, Statistical analyses and classification: "Transfer bias tests of exemplar events included salience detection (targets), reward (wins), and punishment (losses)."<br>The authors take wins as exemplars of reward and losses of punishment; mapping reward outcomes to reward consumption is the coder's. |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | coder | Results, Exemplar EEG: "In the gambling task, losses had a Feedback-Related Negativity ~ 250 ms whereas rewards had a Reward Positivity at this same time."<br>The Feedback-Related Negativity and Reward Positivity are usually read as prediction-error signals; the paper does not use the term. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | A door must be chosen on each trial. |

### Participants and recording

**Participants:** n = 17. 17 undergraduates (11 male), mean age 20.94 (SD 5.02), all right-handed; triggers failed for three, so the gambling analyses use 14.

**Recorded:** EEG (64 channels, Brain Vision), VEOG and HEOG

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule option_set | `two_equivalent_options` | Two options whose outcomes are hidden and drawn from one random sequence whatever is chosen, so no option can be learned to be better (doors or card guessing tasks). k_hidden_outcome assumes the options' payoffs differ and are learned. | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |
| rule tradeoff | `none_outcome_random` | Nothing is traded: the outcome does not depend on the choice. Used to elicit win and loss feedback rather than to study a decision. | Materials and methods, Exemplar tasks: "Participants then completed a simple two alternative forced choice gambling task where they chose one of two doors using left or right index finger triggers on a gamepad to receive a gambling outcome (random selections without replacement from a set of 40 wins of 75 credits and 40 losses of 60 credits)." |

### Game model limits

Both doors draw their wins and losses from one random sequence, so nothing about them can be learned, although the participant is told to outsmart the computer. The model can only say that two doors have hidden outcomes (a proposed value, two_equivalent_options), and that nothing is traded against anything because the outcome does not depend on the choice (a proposed value, none_outcome_random).

### Notes

Not stated: what the door and outcome screens look like beyond Fig. 2A, what happened when no door was chosen within 4000 ms, whether a running total of credits was shown, whether the credits had any real value, and whether there was practice. The participant was told to outsmart the computer, so may have believed the doors could be learned; the paper does not say whether participants were debriefed. Timing: response deadline 4000 ms; stimulus duration 500 ms (outcome); between trials 1000 ms (fixation after the outcome).

## Escape from Asteroid Axon video game

The participant flies a spaceship through a continuous 8-bit style space environment with a gamepad: steering with the left thumb stick, firing missiles with a right index-finger button, picking up stars (health) and ammo boxes (missiles), and avoiding walls and three kinds of enemy ships that cost health. When health runs out the round ends and the participant presses the fire button to start a new one; play goes on for 30 minutes with no trials.

**In the study:** The main task, played for 30 minutes after the two exemplar tasks. Game events (crashes, missile hits, collecting stars and ammo boxes) are compared with the oddball and gambling EEG by transfer of classifier weights.

**In the dataset:** [on003517](https://nemar.org/dataexplorer/detail?dataset_id=on003517) `ContinuousVideoGamePlay`

### Relation to the catalog

**New task.** The catalog has no video game or continuous goal-directed play task, and no task of the game type play_action_game. hedtsk_virtual_morris_water_maze and hedtsk_virtual_radial_arm_maze are navigate tasks with a goal location; hedtsk_multiple_object_tracking tracks moving objects but is a memory test; hedtsk_oddball and hedtsk_psychomotor_vigilance have discrete stimuli. The paper names the Space Fortress game as a predecessor; it is not in the catalog.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-play-action-game">Play an action game or sport</a> | inferred | Abstract: "we created a novel 8-bit style continuous space shooter video game that elicits a multitude of goal-oriented events, such as crashing into a wall or blowing up an enemy with a missile."<br>Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades."<br>Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>The player flies a ship through a scrolling scene without a break, steering clear of walls and enemies, shooting enemies and picking up stars and ammunition. Several jobs go on together - steering, shooting, avoiding and collecting - and the player chooses from moment to moment what to do; there are no trials. What is recorded is events of the play (crashes, missile hits, pick-ups) and the play as a whole (rounds, kills-to-crashes ratio). That is Play an action game or sport, a game built for the study. It is not Keep control, because no one thing is kept on course as the measure; not Respond under a rule (no stimulus with one response); and not Find the way (there is no place to reach and the path is not the measure). |
| Rule: *What does the player act through?* | <a href="../tasks/vocabulary.html#rule-play-action-game-acts-through-game-character">game character</a> (default) | stated | Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades."<br>The player acts through a ship in a video game, steered with a thumb stick. |
| Rule: *Who or what does the player play against?* | <a href="../tasks/vocabulary.html#rule-play-action-game-opponent-program">program</a> (default) | inferred | Fig. 1 caption: "Drones were most probable and flew a straight trajectory. Interceptors followed the Starfighter trying to cause a crash. Patrollers navigated a sin wave (with varied frequencies and amplitudes)."<br>The walls and the three kinds of enemy ship are put in the way by the game, and the enemies move by set patterns; no other person plays. |
| Rule: *What is the player trying to do?* | <a href="../tasks/vocabulary.html#rule-play-action-game-aim-avoid-and-collect">avoid and collect</a> (default) | stated | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>The scene holds walls and enemies to avoid or shoot and stars and ammo boxes to collect, and the player deals with them as they come. There is no other side to beat and no score against it, so defeat_opponent does not fit. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | inferred | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Materials and methods, Escape from Asteroid Axon: "If the participant's health bar reached zero, the round ended, and they had to press the missile launch button to begin a new round."<br>Introduction: "it is fun for the participant."<br>The player keeps a health bar and an ammunition count that rise and fall with how they steer and shoot, and a round ends when health reaches zero. These are outcomes to play for, though nothing outside the game is won or lost; what they are is said by the answer to what. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-both">both</a> | stated | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Stars and ammo boxes add health and missiles; crashes take health away. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-performance">performance</a> | inferred | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Gains and losses follow from how the player steers and shoots. |
| Motivator: *What is the outcome?* | <a href="../tasks/vocabulary.html#motivator-what-points">points</a> | inferred | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Fig. 1 caption: "6) Missile hits on an enemy cause it to explode with a unique visual splash effect."<br>The outcomes are tallies the game keeps - health and missiles - and with them the survival of the round; points covers a tally with no stated value outside the game. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | inferred | Materials and methods, Escape from Asteroid Axon: "If the participant's health bar reached zero, the round ended, and they had to press the missile launch button to begin a new round."<br>The gains and losses take effect in the game at once (a round ends when health reaches zero); nothing is hypothetical. |
| Phases | none | inferred | Materials and methods, Escape from Asteroid Axon: "If the participant's health bar reached zero, the round ended, and they had to press the missile launch button to begin a new round."<br>Rounds restart after each loss of all health, but they are repeats of the same play, not phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Discussion, Future directions: "Longer-term goals include the use of multiple modalities (i.e. adding sounds)"<br>Adding sounds is named as a future goal, so the game had no sound. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-game-objects">game objects</a> | inferred | Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades."<br>Fig. 1 caption: "Drones were most probable and flew a straight trajectory. Interceptors followed the Starfighter trying to cause a crash. Patrollers navigated a sin wave (with varied frequencies and amplitudes)."<br>Animated sprites in a scrolling space scene (a ship, enemy ships, walls, stars, ammo boxes, explosion effects), plus a health bar and an ammo magazine: game_objects. That they move in a computer-generated world is said by virtual_world under experimental_environment. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-handheld-controller">handheld controller</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Materials and methods, Escape from Asteroid Axon: "Participants used a Logitech F310 gamepad, with a left thumb omni-directional controller and a right index finger button for missile launches."<br>Materials and methods, Participants: "All experiments were run on a Dell Optiplex 9010 PC (Intel i7-3770 processor) running Windows 7, with an AMD Radeon HD 7570 video card and a Dell P2213 LCD display" |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-continuous-recording">continuous recording</a> | stated | Materials and methods, Escape from Asteroid Axon: "The video game was played for 30 consecutive minutes based on an external timer (one participant played for 45 min)."<br>Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades." |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-continuous-feedback">continuous feedback</a> | inferred | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Fig. 1 caption: "6) Missile hits on an enemy cause it to explode with a unique visual splash effect."<br>The health bar, ammo magazine and splash effects tell the player at every moment how they are doing; this is neither trial feedback nor a score at the end of a run. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-virtual-world">virtual world</a> | inferred | Materials and methods, Participants: "All experiments were run on a Dell Optiplex 9010 PC (Intel i7-3770 processor) running Windows 7, with an AMD Radeon HD 7570 video card and a Dell P2213 LCD display"<br>Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades."<br>A two-dimensional game on an ordinary monitor: a computer-generated space scene that scrolls as the participant steers a ship through it. virtual_world is any rendered world the participant moves through or acts in, on a screen as well as in a headset. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Materials and methods, Participants: "Participants were N = 17 undergraduates (11 male) from the UNM who received course credit for participation. The average age was 20.94 years old (SD = 5.02)."<br>Undergraduates with a mean age of about 21. |

### Settings and material

**Material:** An 8-bit style scrolling space shooter written in Java: the player's starfighter, walls, three kinds of enemy ships (drones, interceptors, patrollers), stars, ammo boxes, a health bar and an ammo magazine.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 30 (45 for one participant); mean 31 (SD 4) | min | stated | Materials and methods, Escape from Asteroid Axon: "The video game was played for 30 consecutive minutes based on an external timer (one participant played for 45 min)."<br>Results, Performance: "Participants played the video game for an average of 31 min (SD = 4)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant is told how the controls work, where the health bar and ammo magazine are, that stars add health and ammo boxes refill missiles, and that crashing into walls or enemies costs health. | stated | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar." |
| 2 | The participant steers the starfighter through a continuous environment with the left thumb stick of a gamepad and fires missiles with a right index-finger button. | stated | Materials and methods, Escape from Asteroid Axon: "Participants used a Logitech F310 gamepad, with a left thumb omni-directional controller and a right index finger button for missile launches."<br>Fig. 1 caption: "The participant navigates a Delton-class Starfighter through a continuous environment with hostile enemies and performance upgrades." |
| 3 | Enemy ships move in straight lines (drones), chase the player (interceptors) or follow a sine wave (patrollers); a missile that hits an enemy makes it explode. | stated | Fig. 1 caption: "Drones were most probable and flew a straight trajectory. Interceptors followed the Starfighter trying to cause a crash. Patrollers navigated a sin wave (with varied frequencies and amplitudes)."<br>Fig. 1 caption: "6) Missile hits on an enemy cause it to explode with a unique visual splash effect." |
| 4 | Collecting a star raises health; collecting an ammo box refills the missiles; crashing into a wall or an enemy lowers health. | stated | Materials and methods, Escape from Asteroid Axon: "Participants were given brief instructions about the nature of controls, the location of the health bar and ammo magazine, how stars increased health and ammo boxes refilled the magazine, and how enemy crashes and wall crashes diminished the health bar."<br>Fig. 1 caption: "2) Collection of a star to increase the player's health bar. 3) Collection of an ammo box to refill the missile supply." |
| 5 | When health reaches zero the round ends and the participant presses the fire button to start a new round. | stated | Materials and methods, Escape from Asteroid Axon: "If the participant's health bar reached zero, the round ended, and they had to press the missile launch button to begin a new round." |
| 6 | Play continues for 30 minutes, timed externally. | stated | Materials and methods, Escape from Asteroid Axon: "The video game was played for 30 consecutive minutes based on an external timer (one participant played for 45 min)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None planned. Game events occur during play and are compared: missile launch, collect star, collect ammo box, crash into wall, crash into enemy, missile hit on enemy | inferred | Materials and methods, Escape from Asteroid Axon: "Event triggers were sent for a variety of relevant game events: 1) missile launch button press, 2) collect star, 3) collect ammo box, 4) crash into wall, 5) crash into enemy, and 6) missile hit enemy."<br>Materials and methods, Statistical analyses and classification: "EEG events from the video game were statistically compared to a trialcount matched random sample of EEG activity during the video game using t-tests (hereafter termed null epochs)."<br>The events are what the player brings about, not conditions set by the experimenter; each is compared with random null epochs from the same play. |

| Measurement | Basis | Evidence |
|---|---|---|
| ERP at Cz and Pz and time-frequency power and phase consistency, time-locked to each of the six game events, against null epochs | stated | Materials and methods, Statistical analyses and classification: "EEG events from the video game were statistically compared to a trialcount matched random sample of EEG activity during the video game using t-tests (hereafter termed null epochs)." |
| Transfer bias: accuracy of oddball and gambling classifier weights applied to game-event EEG | stated | Materials and methods, Statistical analyses and classification: "The penalized regression weights from these classifiers were then applied to the same relative time points in the single trial EEG events triggered from the video game" |
| Missile-to-target latency | stated | Results, Performance: "the median duration between a missile button push and the missile hitting the enemy was 90 ms with a large positive skew." |
| Number of rounds (deaths) and kills-to-crashes ratio, related to BAS Drive | stated | Results, Performance: "Missile accuracy was closely related to better overall performance, as defined by a shorter missile to target latency"<br>Results, Performance: "number of rounds (after the health bar hit zero) was 5, with a minimum of 1 and a maximum of 13."<br>Results, Performance: "BAS Drive, a measure of intrinsic motivation, correlated with improved missile accuracy (rho = .53, p = .04) as well as a lower number of game rounds (rho = −.58, p = .02)." |
| Missile accuracy, related to BAS Drive | stated | Results, Performance: "Missile accuracy was closely related to better overall performance, as defined by a shorter missile to target latency (rho = −.74, p = .001), a lower number of game rounds (fewer deaths: rho = −.46, p = .06), and a larger kills-to-crashes ratio (rho = .52, p = .04)."<br>Results, Performance: "BAS Drive, a measure of intrinsic motivation, correlated with improved missile accuracy (rho = .53, p = .04) as well as a lower number of game rounds (rho = −.58, p = .02)." |
| Continuous game log (about 100 Hz) of positions and actions, recorded but not analyzed in the paper | stated | Materials and methods, Escape from Asteroid Axon: "A wealth of continuous data was also recorded in comma separated values log files at about 100 Hz during video game play; however we do not further discuss the use of this log in this report." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture) | authors | Abstract: "All major goal-oriented events (crashes into the wall, crashes into an enemy, missile hit on an enemy) had a significant between-task transfer bias towards oddball target weights in the time range of the canonical P3, indicating the presence of similar salience detection processes."<br>The authors find salience detection, like a P3, for the crashes and missile hits; mapping salience detection to attentional capture is the coder's. |
| [Reward consumption](../processes/reward_anticipation_and_motivation.md#hed-reward-consumption) | authors | Abstract: "Missile hits on an enemy were specifically identified as gambling wins, confirming the hypothesis that this goal-oriented event was appetitive."<br>Missile hits were classified like gambling wins and called appetitive. |
| [Goal-directed behavior](../processes/associative_learning_and_reinforcement.md#hed-goal-directed-behavior) | authors | Abstract: "we created a novel 8-bit style continuous space shooter video game that elicits a multitude of goal-oriented events, such as crashing into a wall or blowing up an enemy with a missile."<br>The authors describe the game events as goal-oriented. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | authors | Results, Video game EEG: "Missile button pushes yielded a frontocentral voltage negativity in the delta band range, an effect commonly observed to simple action selection" |
| [Fine motor control](../processes/motor_preparation_timing_and_execution.md#hed-fine-motor-control) | coder | Materials and methods, Escape from Asteroid Axon: "Participants used a Logitech F310 gamepad, with a left thumb omni-directional controller and a right index finger button for missile launches."<br>Steering with a thumb stick to avoid walls and enemies. |
| [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention) | coder | Materials and methods, Escape from Asteroid Axon: "The video game was played for 30 consecutive minutes based on an external timer (one participant played for 45 min)."<br>Thirty minutes of continuous play. |

### Participants and recording

**Participants:** n = 17. 17 undergraduates (11 male), mean age 20.94 (SD 5.02), all right-handed, for course credit.

**Recorded:** EEG (64 channels, Brain Vision), VEOG and HEOG, Game log in CSV at about 100 Hz

### Game model limits

The rule answers say that a character is played against the program among things to avoid and to collect, but not which events the game holds: crashing into walls, being hit by three kinds of enemy ship, firing missiles, and picking up stars and ammunition. These events, which the study analyses and which arise from the participant's own play, are only in the procedure.

### Notes

Continuous play did not fit the vocabulary in three places when it was first coded. Two were the motivators, settled on 2026-12-07 by the incentive value outcome and by points as any tally the game keeps; the third, the facet stimulus_type, was settled the same day: the sprites are game_objects and the moving scene is said by virtual_world. The game events are not manipulated: their number and timing depend on the player (Table 1), and crashes into walls and star collections came in streaks, so only the first in 500 ms was analyzed. Not stated: whether there was practice, whether a score was shown, how difficulty or enemy rate was set or whether it changed over time, what the walls are, and the size of the display area. The footnote says the game can also be played with a keyboard; here a gamepad was used. The dataset README says the game was written in Java and logs movement, positions and pick-ups to a CSV file. Re-coded on 2026-12-04 when the game type Keep control was added: the game type was respond_to_rule as the nearest value, and its rule answers and the gap rows for the game type and for those rules were removed. Re-coded on 2026-12-23 when the game type Play an action game or sport was added (provisional, 2026-12-23): the game type was keep_control, with controlled_thing game_character, controlled_dimensions several and challenge hazards_and_goals; those rule answers left with the old game type.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Oddball task (exemplar task): 1 answers are still `assumed`
- Oddball task (exemplar task): 3 differences from hedvar_oddball__active_counting_vs_button_press_response
- Oddball task (exemplar task):   facet stimulus_modality: ['visual'], catalog ['auditory']
- Oddball task (exemplar task):   facet stimulus_type: ['pictures'], catalog ['tones']
- Oddball task (exemplar task):   facet task_io_device: ['computer_screen'], catalog ['headphones']
- Doors gambling task (exemplar task): 1 answers use the nearest value
- Doors gambling task (exemplar task): 1 answers have no value that fits
