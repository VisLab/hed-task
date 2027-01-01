# Moerel et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Moerel, D., Grootswagers, T., Chin, J. L. L., Ciardo, F., Nijhuis, P., Quek, G. L., Smit, S., &amp; Varlet, M. (2025). Neural decoding of competitive decision-making in Rock-Paper-Scissors. Social Cognitive and Affective Neuroscience, 20(1), nsaf101.

**Paper:** DOI [10.1093/scan/nsaf101](https://doi.org/10.1093/scan/nsaf101); [full text read](https://doi.org/10.1093/scan/nsaf101)

**Datasets:** NEMAR [on006761](https://nemar.org/dataexplorer/detail?dataset_id=on006761); OpenNeuro [ds006761](https://openneuro.org/datasets/ds006761)

**Model file:** `data/paper_models/moerel_2025_neural_decoding_competitive.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF. It refers to no supplement; analysis code is on OSF (not read).
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on006761 (OpenNeuro ds006761): a two-sentence description of the experiment and its length. The mirror holds no events sidecar.

## Session structure

**EEG hyperscanning session.** Two participants, in separate rooms and each wearing a 64-channel EEG cap, play 480 games of Rock-Paper-Scissors against each other in 12 blocks of 40 games. The game takes about 45 minutes of a session of about 2 hours.

**Order of the parts:** fixed. Methods, Stimuli and experiment: "The experiment consisted of 480 games of Rock–Paper–Scissors, divided into 12 blocks of 40 games, and took approximately 45 minutes to complete." Methods, Participants: "The EEG session took approximately 2 hours in total to complete" Experiment Details: "Experiment length: 1 hour" (source: dataset readme) There is one task, so there is no order of parts to set. The rest of the 2-hour session (cap preparation, instructions, any practice) is not described. The dataset README gives the experiment length as 1 hour against the paper's 45 minutes.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | Rock-Paper-Scissors against the other participant | modeled below: **Rock-Paper-Scissors game** | 480 games in 12 blocks of 40, about 45 minutes. |

## Rock-Paper-Scissors game

Two people in separate rooms play Rock-Paper-Scissors against each other on computers. In each game the player first thinks about which move to make, then picks Rock, Paper or Scissors with one of three buttons, and then sees both players' moves and who won.

**In the study:** The only task of the study; both players of a pair are recorded with EEG at the same time (hyperscanning).

**In the dataset:** [on006761](https://nemar.org/dataexplorer/detail?dataset_id=on006761) `RPS`

### Relation to the catalog

**New task.** No catalog task is Rock-Paper-Scissors or another zero-sum competitive game. The nearest is hedtsk_prisoners_dilemma (play_economic_game, simultaneous moves; its variant hedvar_prisoners_dilemma__iterated_pd_repeated_games has the same partner over many rounds with trial feedback), but its inclusion test requires a cooperate-or-defect choice under a payoff matrix in which mutual cooperation beats mutual defection, and its payoffs are money (paid or hypothetical). Here there are three moves in a cycle, one player's win is the other's loss, nothing can be gained by cooperating, and nothing is paid. The other play_economic_game tasks (dictator, ultimatum, trust games, false belief) divide or transfer an amount. Proposed new task: Rock-Paper-Scissors (repeated zero-sum competitive game).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-play-economic-game">Play economic game</a> | stated | Methods, Stimuli and experiment: "During the experiment, the two participants in each pair played a computerised version of the competitive Rock–Paper–Scissors game."<br>Methods, Stimuli and experiment: "The outcome of the game is determined by three rules (Fig. 1b): Rock beats Scissors, Scissors beat Paper, and Paper beats Rock. If both players choose the same response, the game is a tie."<br>Whether a move wins, loses or draws depends on the other player's move, and the other player, a real person, has a stake in the same outcome. |
| Rule: *Can a player opt out?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-exit-option-none">none</a> (default) | inferred | Methods, Stimuli and experiment: "If one of the participants did not respond, the other participant won the game."<br>No way to leave the game is described; not responding is not an exit, because it loses the game. |
| Rule: *In what order?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-move-order-simultaneous">simultaneous</a> | inferred | Methods, Stimuli and experiment: "The Response screen automatically timed out after 2 s, even if no response was given by one or both of the participants. The Response phase was followed by the Feedback phase, where the outcome of the game was displayed for 1 s. Participants saw the response of player 1 on the left of the screen, and the response of player 2 on the right of the screen."<br>Both players respond in the same 2-s Response window and see the other's move only on the Feedback screen that follows, so neither sees the other's move before making their own. |
| Rule: *What does the other player decide?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-other-player-move-same-choice">same choice</a> (default) | stated | Methods, Stimuli and experiment: "In each game, both players choose between Rock, Paper, or Scissors."<br>Both players make the same kind of move, a hand in Rock-Paper-Scissors. |
| Rule: *Who is the other player?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-partner-human">human</a> (default) | stated | Methods, Stimuli and experiment: "During the experiment, the two participants in each pair played a computerised version of the competitive Rock–Paper–Scissors game. Participants were seated behind a computer screen in separate rooms."<br>The opponent is the other participant of the pair, a real person in another room. |
| Rule: *Who makes a move?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-players-acting-both">both</a> (default) | stated | Methods, Stimuli and experiment: "In each game, both players choose between Rock, Paper, or Scissors." |
| Rule: *Is the game played once or repeatedly?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-repetition-iterated">iterated</a> | stated | Methods, Stimuli and experiment: "The experiment consisted of 480 games of Rock–Paper–Scissors, divided into 12 blocks of 40 games"<br>The same two participants play all 480 games against each other. |
| Rule: *Is what is sent changed on the way?* | <a href="../tasks/vocabulary.html#rule-play-economic-game-transfer-transformation-none">none</a> (default) | inferred | Nothing is sent from one player to the other; the outcome follows from the two moves alone. As in the catalog's Prisoner's Dilemma, which also sends nothing, the default none is taken. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods, Stimuli and experiment: "Each game consisted of three phases: Decision (2s), Response (2s) and Feedback (1s)"<br>Each game is one trial of 5 s, from the decision to its feedback. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Stimuli and experiment: "In each game, both players choose between Rock, Paper, or Scissors."<br>The player picks one of three moves. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 3 | stated | Methods, Stimuli and experiment: "In each game, both players choose between Rock, Paper, or Scissors." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods, Stimuli and experiment: "In each game, both players choose between Rock, Paper, or Scissors."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | inferred | Fig. 1 caption: "The rules of the game as shown to the participants. Rock beats Scissors, Scissors beat Paper, and Paper beats Rock. The three options are displayed as a cartoon of the hand shapes associated with the game."<br>Methods, Stimuli and experiment: "During the Response phase, participants saw a prompt to “Select your response,” and the three options were displayed as a cartoon of the hand shapes associated with the game (Fig. 1a)"<br>The rules of the game are shown to the players, and every game asks for a move. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | inferred | Methods, Stimuli and experiment: "The outcome was displayed above the response images, as “Player 1 wins,” “Player 2 wins,” or “Draw.”"<br>Winning the game is what the game is about. The paper does not say what the players were told to aim for; that each tried to win is inferred from the game being presented as a competition with a win, loss or draw shown after every game. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-both">both</a> | stated | Methods, Stimuli and experiment: "For each player, wins, losses, or draws therefore have equal probability."<br>Each game can be won or lost (or drawn). |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-joint-moves">joint moves</a> | stated | Methods, Stimuli and experiment: "Rock beats Scissors, Scissors beat Paper, and Paper beats Rock. If both players choose the same response, the game is a tie." |
| Motivator: *What type of outcome is it?* | <a href="../tasks/vocabulary.html#motivator-outcome-type-win-or-loss">win or loss</a> | inferred | Methods, Participants: "The EEG session took approximately 2 hours in total to complete, and participants received a payment of $60 AUD."<br>The only payment mentioned is the fixed payment for taking part, which is not a motivator. No money, points or bonus for winning is mentioned, so the outcome of a game is the win, loss or draw shown on the screen with nothing behind it. |
| Phases | none | inferred | All 480 games are played in the same way. The Decision, Response and Feedback phases the paper names are stages within each game, not phases of the experiment in the sense of the vocabulary. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Stimuli and experiment: "The experiment was displayed on a mid-grey background using a VIEWPixx monitor at 120 Hz, using custom C++ code."<br>Everything is shown on the screen; no sound is mentioned. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimuli and experiment: "During the Response phase, participants saw a prompt to “Select your response,” and the three options were displayed as a cartoon of the hand shapes associated with the game (Fig. 1a); Rock was displayed as a fist, Paper as an open hand, and Scissors as a fist with the index and middle fingers extended, forming a V."<br>Methods, Stimuli and experiment: "The outcome was displayed above the response images, as “Player 1 wins,” “Player 2 wins,” or “Draw.”"<br>The moves are cartoon pictures of hand shapes; the prompts and the outcome are short phrases. The fixation cross on the Decision screen is not listed. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-interaction">social interaction</a> | stated | Methods, Stimuli and experiment: "During the experiment, the two participants in each pair played a computerised version of the competitive Rock–Paper–Scissors game."<br>The opponent is a real person playing at the same time. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods, Stimuli and experiment: "During this phase, participants used a 3-button box to select their response."<br>Methods, Stimuli and experiment: "Participants were seated behind a computer screen in separate rooms." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | stated | Methods, Stimuli and experiment: "Each game consisted of three phases: Decision (2s), Response (2s) and Feedback (1s)"<br>Methods, Stimuli and experiment: "The Response screen automatically timed out after 2 s, even if no response was given by one or both of the participants."<br>Every game runs on fixed timing whatever the players do. The 12 blocks differ only in the button mapping, which is counterbalancing rather than a condition, so blocked_trials is not given. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | stated | Methods, Stimuli and experiment: "Participants saw the response of player 1 on the left of the screen, and the response of player 2 on the right of the screen. If no response was given, “No Response” was displayed. The outcome was displayed above the response images, as “Player 1 wins,” “Player 2 wins,” or “Draw.”"<br>After every game the player learns how it came out: the screen shows both players' moves and who won. There is no right or wrong move. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a> | stated | Methods, Participants: "Participants in this sample were 38 females/22 males/2 non-binary, 55 right-handed/6 left-handed/1 ambidextrous, mean age 27.85 years, SD = 6.73 years, range 18–47 years."<br>Mean age 27.85, range 18 to 47, so both young adults and adults took part. |

### Settings and material

**Material:** Cartoon pictures of a fist (Rock), an open hand (Paper) and a V of two fingers (Scissors), about 8.2 degrees wide, on a mid-grey screen, with short text prompts and a feedback screen showing both players' moves and the outcome.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 480 in 12 blocks of 40 | games | stated | Methods, Stimuli and experiment: "The experiment consisted of 480 games of Rock–Paper–Scissors, divided into 12 blocks of 40 games" |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | about 45 (game); about 120 (whole EEG session) | min | stated | Methods, Stimuli and experiment: "divided into 12 blocks of 40 games, and took approximately 45 minutes to complete."<br>Methods, Participants: "The EEG session took approximately 2 hours in total to complete"<br>The dataset README gives 1 hour for the experiment. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The rules of the game (Rock beats Scissors, Scissors beat Paper, Paper beats Rock) are shown to the participants with pictures of the hand shapes. | stated | Fig. 1 caption: "The rules of the game as shown to the participants. Rock beats Scissors, Scissors beat Paper, and Paper beats Rock. The three options are displayed as a cartoon of the hand shapes associated with the game."<br>The caption says the rules panel is what the participants were shown; when and for how long it was shown is not stated. |
| 2 | A fixation cross and the prompt "Make a decision" are shown for 2 s; the player decides which move to make. | stated | Methods, Stimuli and experiment: "The Decision screen consisted of a central fixation cross and a prompt to “Make a decision.” During this phase, the participants could decide which response to select." |
| 3 | The prompt "Select your response" appears with pictures of the three hand shapes side by side; the player presses the one of three buttons whose position matches the chosen picture. The screen ends after 2 s whether or not the player has responded. | stated | Methods, Stimuli and experiment: "During the Response phase, participants saw a prompt to “Select your response,” and the three options were displayed as a cartoon of the hand shapes associated with the game (Fig. 1a)"<br>Methods, Stimuli and experiment: "The order of the three stimuli on the screen indicated the mapping between the buttons and responses, and the response mapping therefore changed between blocks."<br>Methods, Stimuli and experiment: "The Response screen automatically timed out after 2 s, even if no response was given by one or both of the participants." |
| 4 | For 1 s the screen shows player 1's move on the left, player 2's on the right (or "No Response"), and above them "Player 1 wins", "Player 2 wins" or "Draw". A player who did not respond loses the game. | stated | Methods, Stimuli and experiment: "The Response phase was followed by the Feedback phase, where the outcome of the game was displayed for 1 s. Participants saw the response of player 1 on the left of the screen, and the response of player 2 on the right of the screen. If no response was given, “No Response” was displayed. The outcome was displayed above the response images, as “Player 1 wins,” “Player 2 wins,” or “Draw.” If one of the participants did not respond, the other participant won the game." |
| 5 | The next game follows; 40 games make a block and 12 blocks make the experiment. | stated | Methods, Stimuli and experiment: "The experiment consisted of 480 games of Rock–Paper–Scissors, divided into 12 blocks of 40 games"<br>The paper does not say whether there is any interval between games or a pause between blocks. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Button mapping: the left-to-right order of the three pictures, and so which button means which move, drawn at random for each player and each block (counterbalancing, not a condition of interest) | stated | Methods, Stimuli and experiment: "The order of the Rock, Paper, and Scissors images was chosen at random for each participant and each block but stayed the same for all games within a block."<br>Methods, Decoding analysis: "In addition, the mapping between the responses and buttons differed between the participants in the dyad" |
| Own move and opponent's move, in the current and in the previous game: Rock, Paper, Scissors (chosen by the players, not set by the experimenters; the classes decoded from the EEG) | stated | Methods, Decoding analysis: "classifier to determine if there was information about (i) the response made by the player, (ii) the response made by the other player, (iii) the player’s response in the prior trial, and (iv) the response of the other player in the prior trial." |
| Outcome of the previous game: win, loss, draw (arises from play; used to split response changes) | stated | Methods, Behavioural analysis: "Additionally, we assessed the distribution of response changes between consecutive responses, split by the outcome of the previous game." |
| Overall match result: winner, loser of the 480 games (a grouping made after play) | stated | Results, Behavioural strategies and biases: "The overall match winner is defined as the person with the greatest number of wins out of the full 480 games." |

| Measurement | Basis | Evidence |
|---|---|---|
| Distribution of game outcomes per pair: wins of the overall winner, wins of the overall loser, draws | stated | Methods, Behavioural analysis: "we obtained the distribution of game outcomes across pairs, categorising results as wins for the overall match winner, wins for the overall match loser, or ties." |
| Response bias: how often the most, middle and least chosen moves are played, and which moves they are | stated | Methods, Behavioural analysis: "We examined the response bias by analysing how frequently the most, mid, and least chosen responses were played." |
| Rate of changing move from one game to the next, by the outcome of the previous game | stated | Methods, Behavioural analysis: "Additionally, we assessed the distribution of response changes between consecutive responses, split by the outcome of the previous game." |
| Predictability of each player's moves: accuracy of a Markov chain model using 5 to 100 previous games | stated | Methods, Behavioural analysis: "Finally, we used a Markov chain model (Norris 1998) with varying window sizes (5 to 100 previous games, in steps of 1) to predict each player’s most likely response." |
| EEG decoding accuracy, per 250-ms time bin across the Decision, Response and Feedback screens, of the player's own move, the opponent's move, and both players' moves in the previous game; with channel-searchlight topographies, and split by overall winners and losers | stated | Methods, Decoding analysis: "classifier to determine if there was information about (i) the response made by the player, (ii) the response made by the other player, (iii) the player’s response in the prior trial, and (iv) the response of the other player in the prior trial."<br>Methods, EEG acquisition and pre-processing: "We then averaged the resulting data into 250 ms time bins, resulting in a total of 20 time bins for the 0 to 5000 ms time-course." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Competition](../processes/social_cognition_and_strategic_social_choice.md#hed-competition) | authors | Abstract: "a classic paradigm for studying competitive decision-making" |
| [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making) | authors | Introduction: "this game can serve as a useful model to investigate the neural processes underlying strategic decision-making in a competitive context that requires randomness." |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | authors | Abstract: "we found information about decisions made by participants during gameplay, revealing certain strategies." |
| [Self-other distinction](../processes/social_cognition_and_strategic_social_choice.md#hed-self-other-distinction) | authors | Discussion: "In this study, we investigated how the brain encodes self-other decision-related information during the competitive Rock–Paper–Scissors game."<br>The authors frame the study as the encoding of self-other information and decode self-related and other-related information separately. |
| [Perspective taking](../processes/social_cognition_and_strategic_social_choice.md#hed-perspective-taking) | coder | Introduction: "(ii) the prediction about the likely response of the opponent"<br>Predicting the opponent's next move calls for taking the opponent's point of view; the paper found no neural evidence of such a prediction at the group level. |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Each game ends in choosing one of three moves and mapping it to a button whose meaning changes between blocks. |

### Participants and recording

**Participants:** n = 62. 62 participants in 31 pairs (68 in 34 pairs were tested; three pairs' data were excluded): 38 female, 22 male, 2 non-binary; 55 right-handed, 6 left-handed, 1 ambidextrous; mean age 27.85 years (SD 6.73, range 18-47); normal or corrected-to-normal vision.

**Recorded:** EEG (64 channels, BioSemi Active-Two, 2048 Hz), both players of a pair recorded at once (hyperscanning)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule payoff_structure | `zero_sum` | A rule question for play_economic_game on how the players' payoffs are related. Here one player's win is the other's loss (a pure competition, with three moves in a cycle), as against the mixed motives of the Prisoner's Dilemma or the shared payoff of a cooperative game. The present rules (exit, move order, partner, players, repetition, transfer) cannot tell Rock-Paper-Scissors from an iterated simultaneous Prisoner's Dilemma. | Methods, Stimuli and experiment: "Rock beats Scissors, Scissors beat Paper, and Paper beats Rock. If both players choose the same response, the game is a tie. For each player, wins, losses, or draws therefore have equal probability." |

### Game model limits

The rule answers do not say that one player's win is the other's loss, with three moves in a cycle, so the model cannot tell this game from an iterated Prisoner's Dilemma with simultaneous moves (proposed value of the rule payoff_structure: zero_sum). The model also does not say that the participant first thinks about the move and only then presses the button, which is only in the procedure and the phases.

### Notes

Not stated in the paper: the instructions beyond the rules display and the on-screen prompts (in particular whether players were told to try to win or to be unpredictable), whether winning earned anything beyond the fixed $60 payment, practice games, whether the players met or knew who their opponent was, whether a running score was shown, the interval between games and any pause between blocks, and how player 1 and player 2 were assigned. The figure references in the Methods are off by one panel (the rules are in Fig. 1a, the trial overview in Fig. 1b). The dataset README gives the experiment length as 1 hour against the paper's 45 minutes; the local mirror holds no events sidecar, so the dataset adds nothing on the task. The paper names no supplement; the OSF repository with the code was not read. Timing: stimulus duration 2 s (Decision screen); 1 (Feedback screen); response deadline 2 s.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Rock-Paper-Scissors game: not_in_vocabulary name 'payoff_structure' is not a rule of play_economic_game
