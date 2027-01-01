# Game vocabulary

The terms in which a task is modeled as a game; [the task model](../task_model.md)
explains them. A model has five parts. The base form of a task is one
**game type**; it states the **game rules** on which it departs from the default,
the **game motivators** (why the player tries), any **game phases** beyond the
game's own structure, and one or more values of each **game facet** that applies.
A model may also name the **settings** a study chooses and other games it is
**combined** with. A variant states only what it changes. Each value below has its
own anchor, which the task pages link to. The source files are
`data/task_game_defs.json` and `data/task_facet_defs.json`.

The task pages show the base form and the variations in the phase form, which is
provisional (2026-12-30) and uses some working names; they are listed at the end, in
[working names of the phase form](#working-names-of-the-phase-form). The column **In use** of every
table gives the number of tasks and of variations whose page shows the term, and one of
them as an example; "one task only" marks a term that the page of a single task shows.

## Game types

| Game type | Name | What the player does | Boundary | In use |
|---|---|---|---|---|
| <span id="game-respond-based-on-rules"></span>`respond_based_on_rules` | Respond based on rules | A stimulus appears; the player applies a rule they were given and responds. | The answer depends only on the stimulus in front of the player and the rule, not on material studied earlier. | 48 tasks, 281 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="game-solve-puzzle"></span>`solve_puzzle` | Solve puzzle | The player works out an answer or a sequence of moves. | The answer has to be worked out; it cannot be read off the stimulus by a rule. | 8 tasks, 28 variations; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |
| <span id="game-answer-questionnaire"></span>`answer_questionnaire` | Answer questionnaire | The player is given a set questionnaire - about themselves, another person, the task or a topic - and answers each item in the fixed format of the questionnaire, with no time pressure and no answer that is correct. | The items belong to a set questionnaire and are answered as one block at the player's own pace; if the items are stimuli presented as trials of the experiment, such as faces rated one by one, the game is Respond based on rules. No item has a correct answer; a test with correct answers is not a questionnaire. A single rating asked during another game is not a questionnaire; that rating is recorded as an extra answer of the other game. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_take_questionnaire.html#variation-on-screen-questionnaire">On-Screen Questionnaire</a> |
| <span id="game-study-then-be-tested"></span>`study_then_be_tested` | Study, then be tested | The player takes material in, holds it over an interval, then shows what they kept. | There is material to keep and a later test of it, even when the interval is a second. | 20 tasks, 109 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="game-recall-from-life"></span>`recall_from_life` | Recall from life | The player is given a cue and asked to remember an event or a fact from their own life; what they recall is described and scored, or held in mind while the recording runs. | The player remembers something from their own life, not something the experimenter gave them to learn. If the experimenter presented the material, even days earlier, the game is Study, then be tested. The answer is about the past; if the player is asked how they are right now, the game is Assess own state. The player is asked to remember, not to imagine; if the player is asked to picture a future event or a fictitious one, the game is Imagine performing action. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-cue-word-autobiographical-memory">Cue-Word Autobiographical Memory</a> |
| <span id="game-choose-for-payoff"></span>`choose_for_payoff` | Choose for payoff | The player picks an option, sees what it pays or whether it was right, and picks again. | No option is correct by instruction; the options differ in what they pay. | 12 tasks, 58 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="game-play-economic-game"></span>`play_economic_game` | Play economic game | Each player makes a move, and the moves set what each player gets. | The other player, real or said to be real, has an outcome of their own at stake; a player who cannot answer the move, as the receiver in the Dictator Game, still has one. What is at stake may be money, points or a bare win. If the players settle one shared result and no player has an outcome of their own, the game is Decide together. What is measured is the move a player chooses. A contest of skill, where the better performance wins, is its ordinary game with its motivators, not this game, even when the opponents act on each other. | 5 tasks, 29 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="game-decide-together"></span>`decide_together` | Decide together | Two or more players settle one answer, choice or product between them by exchanging proposals, in talk or by signals. | No player has an outcome of their own: the result belongs to all of them, and what the result is, is settled in the exchange. If each player's part is fixed beforehand by a score, a beat or a rule and the others only set the timing, the game is Make movement. If the moves set a separate outcome for each player, the game is Play economic game. A person who does not act back is material, not a partner. A task with content of its own that is answered jointly, such as a list a group recalls together, keeps its own game as the main game and has Decide together as a combined game. | not on a task page |
| <span id="game-play-competitive-game"></span>`play_competitive_game` | Play competitive game | The player plays a fast game or sport in which things happen without a break and the player must see, decide and act at once: steering a character while hitting and avoiding things in a video game, or returning the ball in a racket sport. | Several jobs go on together, and the player chooses what to do from moment to moment. What is recorded is the play as a whole or events in it, such as a hit, a kill or a win. The game may be a commercial one or one built for a study. It may be played in a laboratory or where it is ordinarily played, with a wearable recorder; the place does not change the game. If the player keeps one thing on course and that is the measure, the game is Keep control. A game of moves taken in turn, where the choice of move is the measure, is Play economic game. A slow game of thought, such as chess, is not this game. | not on a task page |
| <span id="game-make-movement"></span>`make_movement` | Make movement | The player carries out or learns a movement pattern. | The movement is the point of the task, not a way to express a choice: the movement, or the brain activity that goes with it, is what is measured. | 6 tasks, 23 variations; e.g. <a href="hedtsk_rhythmic_movement.html#variation-self-paced-finger-tapping">Self-Paced Finger Tapping</a> |
| <span id="game-imagine-performing-action"></span>`imagine_performing_action` | Imagine performing action | On a cue, the player imagines performing an action - moving, speaking, or picturing a scene or an event - and makes no movement or sound. | The player imagines the action and makes no movement or sound; if the movement is really made, the game is Make movement. The player imagines and does not work anything out; working out a sum or a count in the head is calculating, not imagining, and the game is Solve puzzle. The player usually imagines on a cue each time. Imagining that is kept up through a whole recording from one instruction, with no cue for each act, such as singing a song silently, is still Imagine performing action; Hold state covers only rest and fixation, where the player is given nothing to imagine or to attend to. If the player is asked to describe or rate what the player imagined, the game is still Imagine performing action, and the description or rating is recorded as an extra answer. | 2 tasks, 8 variations; e.g. <a href="hedtsk_episodic_future_thinking.html#variation-cue-word-future-event">Cue-Word Future Event</a> |
| <span id="game-find-way"></span>`find_way` | Find way | The player moves through a space to reach a goal. | The path through the space is the measure. | 2 tasks, 8 variations; e.g. <a href="hedtsk_virtual_radial_arm_maze.html#variation-eight-arm-baited-maze">Eight-Arm Baited Maze</a> |
| <span id="game-keep-control"></span>`keep_control` | Keep control | The player acts all the time to keep something on course or out of trouble, or to bring it to a target - a vehicle, a cursor, their own balance - as conditions change. | While control lasts the player acts without a break: what the player must do next comes from how things stand now, and the measure is how well control is kept, how the player reacts when it is disturbed, or whether a target is reached. The run may be unbroken or divided into trials. If there is a place to reach and the path is the measure it is Find way; if a set movement is carried out or learned it is Make movement; if each stimulus calls for one response under a rule it is Respond based on rules. The control is exercised by motor action; if something on a screen is driven by imagining, with no movement, it is Imagine performing action. If the player plays a fast game or sport with several jobs going together, the game is Play competitive game. | not on a task page |
| <span id="game-assess-own-state"></span>`assess_own_state` | Assess own state | The player assesses how they are at this moment - what they feel or experience - and reports that state. | The answer is about the player's state now and cannot be checked against a correct value. Recalling one's life, judging when or how long something was, sensing a bodily signal that is recorded, and giving an opinion of an item are other games. | not on a task page |
| <span id="game-regulate-own-state"></span>`regulate_own_state` | Regulate own state | The player is told to change a state of their own - to make a feeling weaker or stronger, or to hide the feeling - by a method the experimenter names, usually while something that causes the feeling is presented; the state that results is rated by the player or measured. | The player is told to change a state of their own; if the player is asked only to look or to listen, the game is Experience passively. Trials on which the player is asked only to look, mixed in for comparison, are part of the same game. The player changes the state and does not only watch the state; if the player is asked to keep attention on their own body or mind, the game is Monitor own state. If the player is asked to rate the state afterwards, the game is still Regulate own state, and the rating is recorded as an extra answer. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |
| <span id="game-monitor-own-state"></span>`monitor_own_state` | Monitor own state | The player keeps their attention on something going on in themselves - the breath, the heartbeat, a feeling, or whatever thoughts arise - and brings attention back whenever the mind wanders. The player may be asked for an answer about what the player sensed, such as a count of heartbeats, or may be asked for nothing. | The player attends to a signal of their own body or mind, not to something the experimenter presents. If the player is asked to attend to tones or pictures and to give no answer, the game is Experience passively; if the player is asked to count or judge tones or pictures, the game is Respond based on rules. An answer about the signal may be asked or not; counting one's own heartbeats and reporting the count is still Monitor own state. The player is told where to keep their attention; if nothing is said about attention, as in rest, the game is Hold state. If the player is asked only to say how the player feels at this moment, with no signal to keep attention on, the game is Assess own state. If the player is asked for a rating after the block, such as how well the player kept their attention, the game is still Monitor own state, and the rating is recorded as an extra answer. | 2 tasks, 11 variations; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-counting-schandry">Heartbeat Counting (Schandry)</a> |
| <span id="game-experience-passively"></span>`experience_passively` | Experience passively | The player takes in what is presented without making a conscious judgment or choice about it; the player's reaction is measured rather than reported by the player. | No conscious judgment or choice about what is presented is asked while it runs, and no answer is scored against a correct one as a main measure. A report that was not announced may follow. When the player is told in advance that a judgment or report will be asked, at the end or on each item, the game is not Experience passively. One case is left out of that rule: a rating asked only after a block or a run, about the block as a whole, with nothing asked item by item (the average pain of the stimuli of a block, how focused the player was), is an extra answer, and the game is still Experience passively. A second job done meanwhile is a combined game. | 3 tasks, 11 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="game-undergo-conditioning"></span>`undergo_conditioning` | Undergo conditioning | The player is given a cue or a setting that is followed, time after time, by a pleasant or unpleasant event such as food or a shock, and comes to react to the cue as a sign that the event is coming; that reaction is measured rather than reported by the player. | The event comes whatever the player does. If the player can act to get the event or to avoid the event, the game is Choose for payoff. There is always a cue or a setting that goes with the event; an event given with no cue is not this game. If the player is also asked for a rating, such as how likely the event is, the game is still Undergo conditioning, and the rating is recorded as an extra answer. | 1 task, 10 variations; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-differential-fear-conditioning">Differential Fear Conditioning</a> |
| <span id="game-hold-state"></span>`hold_state` | Hold state | The player keeps a bodily or mental state as instructed while the recording runs. | Nothing is presented that calls for a response and nothing is reported; holding the instructed state is the whole job (rest, fixation). Nothing is said about where to keep attention; if the player is told to keep attention on the breath, a feeling or their own thoughts, the game is Monitor own state. A state that takes its own course with no instruction, such as sleep, is Be observed. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_rest.html#variation-resting-state-recording">Resting-State Recording</a> |
| <span id="game-be-observed"></span>`be_observed` | Be observed | The player is given nothing to do and nothing is presented; their state takes its own course while the recording runs, and what happened is labelled afterwards by an observer or from the record. | No instruction to keep a state (that is Hold state) and no stimulus delivered (that is Experience passively). Sleep, seizure monitoring, intensive care, anesthesia without stimulation, and recordings of daily life fall here. | not on a task page |

## Game rules

Each game type has its own rules. A rule a task does not state takes its default; a
task states a rule only to give another answer. 1 rule is asked of every game type and listed last, under "Every game type". 4 game types have no rules of their own: Find way, Assess own state, Hold state, Be observed.

### Respond based on rules

Rules of the game type `respond_based_on_rules`.

<span id="rule-respond-based-on-rules-competitor"></span>**What competes with the correct response?** Rule `competitor`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-competitor-none"></span>`none` | Nothing competes with the correct response. | 32 tasks, 168 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-competitor-neighbouring-items"></span>`neighbouring_items` | Items next to the target call for a different response (the flankers of a flanker display). | 7 tasks, 37 variations; e.g. <a href="hedtsk_attention_network.html#variation-arrow-ant">Arrow ANT</a> |
| <span id="rule-respond-based-on-rules-competitor-irrelevant-dimension"></span>`irrelevant_dimension` | Another feature of the same item, which the player must ignore, calls for a different response (the word in Stroop). | 6 tasks, 28 variations; e.g. <a href="hedtsk_navon.html#variation-letter-navon">Letter Navon</a> |
| <span id="rule-respond-based-on-rules-competitor-distractor"></span>`distractor` | Something in or beside the item, which the player must ignore, calls for none of the responses but can draw attention away (the threat word in the emotional Stroop). | 3 tasks, 5 variations; e.g. <a href="hedtsk_oddball.html#variation-cpt-with-emotional-distractors">CPT with Emotional Distractors</a> |
| <span id="rule-respond-based-on-rules-competitor-noise-or-mask"></span>`noise_or_mask` | Noise or a mask degrades the target. | 4 tasks, 14 variations; e.g. <a href="hedtsk_biological_motion_perception.html#variation-detection-in-noise">Detection in Noise</a> |
| <span id="rule-respond-based-on-rules-competitor-preceding-prime"></span>`preceding_prime` | An item shown just before the target favours one response. | 2 tasks, 13 variations; e.g. <a href="hedtsk_priming.html#variation-semantic-priming">Semantic Priming</a> |
| <span id="rule-respond-based-on-rules-competitor-preceding-distractor"></span>`preceding_distractor` | An item shown just before the target, which the player must ignore, calls for none of the responses but can draw attention away (a masked threat word). | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_stroop.html#variation-subliminal-emotional-stroop">Subliminal Emotional Stroop</a> |
| <span id="rule-respond-based-on-rules-competitor-previous-rule"></span>`previous_rule` | The rule that was in force a moment ago still favours its own response. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_task_switching.html#variation-cued-letter-digit-switching">Cued Letter-Digit Switching</a> |
| <span id="rule-respond-based-on-rules-competitor-salient-distractor"></span>`salient_distractor` | An item elsewhere in the display, as conspicuous as the target, calls for a different response (the square of the other colour in a search display with two colour singletons). Items next to the target are `neighbouring_items`; an item that calls for none of the responses is `distractor`. | not on a task page |

<span id="rule-respond-based-on-rules-cue"></span>**Does a cue come before the target?** Rule `cue`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-cue-none"></span>`none` | No cue comes before the target. | 39 tasks, 232 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-cue-location-cue"></span>`location_cue` | An item shown before the target marks a place where the target may appear, whether or not the player is told that the item says anything about the target. In: the box that flashes before the target in a spatial cueing task; the pair of faces before the probe of a dot-probe task. Out: an item that says only that the target is coming, which is `alerting_cue`. | 4 tasks, 13 variations; e.g. <a href="hedtsk_attention_network.html#variation-arrow-ant">Arrow ANT</a> |
| <span id="rule-respond-based-on-rules-cue-incentive-cue"></span>`incentive_cue` | A cue says what can be won or lost on the trial. | 2 tasks, 8 variations; e.g. <a href="hedtsk_go_no_go.html#variation-reward-punishment-go-no-go">Reward/Punishment Go/No-Go</a> |
| <span id="rule-respond-based-on-rules-cue-rule-cue"></span>`rule_cue` | A cue says which rule to apply. | 4 tasks, 9 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-interleaved-pro-anti-saccade">Interleaved Pro/Anti-Saccade</a> |
| <span id="rule-respond-based-on-rules-cue-alerting-cue"></span>`alerting_cue` | A cue says only that the target is about to appear. | 2 tasks, 2 variations; e.g. <a href="hedtsk_posner_spatial_cueing.html#variation-double-cue-paradigm">Double-Cue Paradigm</a> |
| <span id="rule-respond-based-on-rules-cue-demand-probability-cue"></span>`demand_probability_cue` | A cue says how likely it is that the player will have to respond or to hold back. | 2 tasks, 3 variations; e.g. <a href="hedtsk_go_no_go.html#variation-cued-go-no-go">Cued Go/No-Go</a> |
| <span id="rule-respond-based-on-rules-cue-feature-cue"></span>`feature_cue` | A cue gives a feature of the coming target, such as its color or shape. | 4 tasks, 4 variations; e.g. <a href="hedtsk_picture_naming.html#variation-naming-with-phonological-semantic-cues">Naming with Phonological/Semantic Cues</a> |

<span id="rule-respond-based-on-rules-reference"></span>**Is something held in mind to compare against?** Rule `reference`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-reference-none"></span>`none` | The response depends on the present stimulus alone. | 39 tasks, 247 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-reference-held-in-mind"></span>`held_in_mind` | The stimulus is compared with something the player keeps in memory, such as the item n steps back. | 9 tasks, 24 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-memory-guided-anti-saccade">Memory-Guided Anti-Saccade</a> |

<span id="rule-respond-based-on-rules-response-demand"></span>**Must the player ever hold back?** Rule `response_demand`, default `always_respond`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-response-demand-always-respond"></span>`always_respond` | The player responds on every trial. | 39 tasks, 212 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-response-demand-withhold-on-some"></span>`withhold_on_some` | The player responds to some items and makes no response to the others: go and no-go trials, or a press at each target of a stream. | 9 tasks, 45 variations; e.g. <a href="hedtsk_eriksen_flanker.html#variation-combined-flanker-go-no-go">Combined Flanker + Go/No-Go</a> |
| <span id="rule-respond-based-on-rules-response-demand-cancel-on-signal"></span>`cancel_on_signal` | The player stops a response already under way when a signal comes. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_stop_signal.html#variation-staircase-stop-signal">Staircase Stop-Signal</a> |
| <span id="rule-respond-based-on-rules-response-demand-covert-response"></span>`covert_response` | The player makes no overt response to any single item: the items are counted silently or only attended, and a report, if any, comes once after the stream or block. Withholding a press on no-go trials while pressing on go trials is `withhold_on_some`. | 2 tasks, 2 variations; e.g. <a href="hedtsk_oddball.html#variation-active-counting-vs-button-press-response">Active Counting vs. Button-Press Response</a> |
| <span id="rule-respond-based-on-rules-response-demand-respond-opposite"></span>`respond_opposite` | The player responds away from the stimulus, such as looking to the side opposite it. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_anti_saccade.html#variation-dot-anti-saccade">Dot Anti-Saccade</a> |

<span id="rule-respond-based-on-rules-rule-asks"></span>**What does the rule ask about each stimulus?** Rule `rule_asks`, default `classify`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-rule-asks-classify"></span>`classify` | Say which category or feature the stimulus has. | 23 tasks, 124 variations; e.g. <a href="hedtsk_attention_network.html#variation-arrow-ant">Arrow ANT</a> |
| <span id="rule-respond-based-on-rules-rule-asks-detect"></span>`detect` | Say whether a target is there. | 11 tasks, 54 variations; e.g. <a href="hedtsk_biological_motion_perception.html#variation-detection-in-noise">Detection in Noise</a> |
| <span id="rule-respond-based-on-rules-rule-asks-compare"></span>`compare` | Say whether the stimulus matches a reference or an earlier item. | 7 tasks, 20 variations; e.g. <a href="hedtsk_face_processing.html#variation-expression-matching">Expression Matching</a> |
| <span id="rule-respond-based-on-rules-rule-asks-localize"></span>`localize` | Say where the stimulus is. | 6 tasks, 20 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-dot-anti-saccade">Dot Anti-Saccade</a> |
| <span id="rule-respond-based-on-rules-rule-asks-generate"></span>`generate` | Produce an associated item, such as a verb for a noun. | 3 tasks, 14 variations; e.g. <a href="hedtsk_symbol_substitution.html#variation-digit-to-symbol-substitution">Digit-to-Symbol Substitution</a> |
| <span id="rule-respond-based-on-rules-rule-asks-identify"></span>`identify` | Say which one the stimulus is, by name. | 8 tasks, 18 variations; e.g. <a href="hedtsk_biological_motion_perception.html#variation-action-recognition">Action Recognition</a> |
| <span id="rule-respond-based-on-rules-rule-asks-count"></span>`count` | Say how many there are. | 3 tasks, 3 variations; e.g. <a href="hedtsk_oddball.html#variation-active-counting-vs-button-press-response">Active Counting vs. Button-Press Response</a> |
| <span id="rule-respond-based-on-rules-rule-asks-estimate"></span>`estimate` | Say how much, how long or when: judge a magnitude of what was presented, such as a duration, a time, a likelihood or how visible a target was. The answer may be given on a continuous scale, as a number, in ordered steps, or by reproducing the magnitude. | 3 tasks, 16 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-rule-asks-evaluate"></span>`evaluate` | Give an opinion of the item or items, for which no answer is correct: how much an item is liked, how attractive, how acceptable. The opinion may be given on a scale, as yes or no, or by picking or ranking the preferred items among those presented. | 2 tasks, 2 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-pleasantness-of-the-picture">Pleasantness of the Picture</a> |
| <span id="rule-respond-based-on-rules-rule-asks-describe"></span>`describe` | Give an account of what the stimulus shows or what happened in it, with no categories given and no single correct answer; the account is scored for what it contains, such as how often moving shapes are given intentions. Picking which given category fits is classify; naming the item is identify. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_animated_shapes.html#variation-animated-triangles-heider-simmel">Animated Triangles (Heider-Simmel)</a> |

<span id="rule-respond-based-on-rules-rule-source"></span>**Where does the rule come from?** Rule `rule_source`, default `instructed`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-rule-source-instructed"></span>`instructed` | The player is told the rule. | 41 tasks, 261 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-rule-source-hidden-regularity"></span>`hidden_regularity` | A sequence or layout repeats and the player is not told. | 2 tasks, 10 variations; e.g. <a href="hedtsk_contextual_cueing.html#variation-letter-array-contextual-cueing">Letter-Array Contextual Cueing</a> |
| <span id="rule-respond-based-on-rules-rule-source-chosen-by-player"></span>`chosen_by_player` | The player, alone or with partners, makes up the rule. | not on a task page |

<span id="rule-respond-based-on-rules-rule-stability"></span>**Does the rule change during play?** Rule `rule_stability`, default `fixed`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-rule-stability-fixed"></span>`fixed` | The rule stays the same throughout. | 41 tasks, 244 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-rule-stability-changes-by-block"></span>`changes_by_block` | The rule is the same within a block and changes between blocks; an instruction before the block says which rule applies. | 4 tasks, 12 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-blocked-pro-anti-saccade">Blocked Pro/Anti-Saccade</a> |
| <span id="rule-respond-based-on-rules-rule-stability-shifts-unsignalled"></span>`shifts_unsignalled` | The rule changes without warning and the player finds out from feedback. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_go_no_go.html#variation-reversal-go-no-go">Reversal Go/No-Go</a> |
| <span id="rule-respond-based-on-rules-rule-stability-switches-on-cue"></span>`switches_on_cue` | The rule changes from one trial to the next, or within a trial, and the player knows which rule applies: from a cue, from a known order, or by the player's own choice. Out: a rule that is the same for a whole block, which is `changes_by_block`; a change the player must find out from feedback, which is `shifts_unsignalled`. | 6 tasks, 14 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-interleaved-pro-anti-saccade">Interleaved Pro/Anti-Saccade</a> |

<span id="rule-respond-based-on-rules-target-stimulus-rate"></span>**How often does the target stimulus, the stimulus that calls for the main response, occur?** Rule `target_stimulus_rate`, default `frequent`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-respond-based-on-rules-target-stimulus-rate-frequent"></span>`frequent` | The target stimulus occurs on most or all trials, or makes up most of a stream. | 41 tasks, 237 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="rule-respond-based-on-rules-target-stimulus-rate-balanced"></span>`balanced` | The target stimulus occurs on roughly half of the trials or events: neither the usual case nor the exception. | not on a task page |
| <span id="rule-respond-based-on-rules-target-stimulus-rate-rare"></span>`rare` | The target stimulus occurs on a minority of trials, or now and then in a stream (Oddball, Continuous Performance). | 4 tasks, 34 variations; e.g. <a href="hedtsk_face_processing.html#variation-face-localizer">Face Localizer</a> |

### Solve puzzle

Rules of the game type `solve_puzzle`.

<span id="rule-solve-puzzle-what-is-produced"></span>**What does the player produce?** Rule `what_is_produced`, default `one_answer`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-solve-puzzle-what-is-produced-one-answer"></span>`one_answer` | One answer per problem: the word that links three words, the result of a sum, the piece that completes a matrix, where a character will look. The form of the answer - picked from options, a number, the player's own words - is in the list of answers. | 6 tasks, 18 variations; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |
| <span id="rule-solve-puzzle-what-is-produced-many-answers"></span>`many_answers` | As many different answers as possible within a limit (all the words that start with a letter). | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_verbal_fluency.html#variation-letter-fluency">Letter Fluency</a> |
| <span id="rule-solve-puzzle-what-is-produced-move-sequence"></span>`move_sequence` | A series of moves that changes the state of the problem toward a goal (moving discs between pegs). | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_tower.html#variation-tower-of-london">Tower of London</a> |

<span id="rule-solve-puzzle-attempts"></span>**Does the player get feedback on tries before the final answer?** Rule `attempts`, default `single_attempt`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-solve-puzzle-attempts-single-attempt"></span>`single_attempt` | The player works the problem out and answers. | 7 tasks, 27 variations; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |
| <span id="rule-solve-puzzle-attempts-try-and-feedback"></span>`try_and_feedback` | The player proposes an answer or a test, is told whether it fits, and tries again (proposing number triples for a hidden rule). | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_rule_discovery.html#variation-wason-2-4-6">Wason 2-4-6</a> |

<span id="rule-solve-puzzle-problem-in-view"></span>**Does the problem stay in front of the player?** Rule `problem_in_view`, default `stays_in_view`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-solve-puzzle-problem-in-view-stays-in-view"></span>`stays_in_view` | The problem can be looked at while it is worked on. | 8 tasks, 26 variations; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |
| <span id="rule-solve-puzzle-problem-in-view-held-in-mind"></span>`held_in_mind` | The problem, or part of it, is given once and must be kept in mind while it is worked on (a sum read aloud, a running total, clues that are no longer shown). | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_mental_arithmetic.html#variation-serial-subtraction">Serial Subtraction</a> |

<span id="rule-solve-puzzle-what-is-worked-out"></span>**What must the player find?** Rule `what_is_worked_out`, default `hidden_rule`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-solve-puzzle-what-is-worked-out-hidden-rule"></span>`hidden_rule` | A rule that lies behind examples (the rules that change a pattern from cell to cell). | 2 tasks, 4 variations; e.g. <a href="hedtsk_ravens_progressive_matrices.html#variation-standard-progressive-matrices">Standard Progressive Matrices</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-test-of-rule"></span>`test_of_rule` | Which evidence would show a stated rule true or false (which cards must be turned over). | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_wason_selection.html#variation-abstract-selection">Abstract Selection</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-plan-to-goal"></span>`plan_to_goal` | A path from a start state to a goal state under constraints on the moves, usually in as few moves as possible. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_tower.html#variation-tower-of-london">Tower of London</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-result-of-operations"></span>`result_of_operations` | The result of operations the player already knows, such as arithmetic. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_mental_arithmetic.html#variation-visual-mental-arithmetic">Visual Mental Arithmetic</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-linking-item"></span>`linking_item` | One item that connects the items given (a word that goes with three others). | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_remote_associates.html#variation-classic-rat">Classic RAT</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-items-meeting-constraint"></span>`items_meeting_constraint` | Items that fit a given constraint (words that start with a letter, members of a category, designs on a grid). | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_verbal_fluency.html#variation-letter-fluency">Letter Fluency</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-mental-state"></span>`mental_state` | What someone believes, wants or intends. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |
| <span id="rule-solve-puzzle-what-is-worked-out-hidden-item"></span>`hidden_item` | One item among candidates, found by ruling candidates out with clues (Guess Who, Mastermind, twenty questions). | not on a task page |

### Answer questionnaire

Rules of the game type `answer_questionnaire`.

<span id="rule-answer-questionnaire-about"></span>**What is the questionnaire about?** Rule `about`, default `set_by_questionnaire`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-answer-questionnaire-about-set-by-questionnaire"></span>`set_by_questionnaire` | The task does not fix the subject; the questionnaire that is given decides. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_take_questionnaire.html#variation-on-screen-questionnaire">On-Screen Questionnaire</a> |
| <span id="rule-answer-questionnaire-about-self-now"></span>`self_now` | How the player is at the moment of answering. | not on a task page |
| <span id="rule-answer-questionnaire-about-self-in-general"></span>`self_in_general` | How the player usually is, or has been over recent days or weeks. | not on a task page |
| <span id="rule-answer-questionnaire-about-another-person"></span>`another_person` | Another person, such as the player's child. | not on a task page |
| <span id="rule-answer-questionnaire-about-task-or-material"></span>`task_or_material` | The task just done or the material just presented. | not on a task page |
| <span id="rule-answer-questionnaire-about-opinions"></span>`opinions` | The player's opinions on a topic. | not on a task page |

### Study, then be tested

Rules of the game type `study_then_be_tested`.

<span id="rule-study-then-be-tested-cycles"></span>**How many study-test rounds?** Rule `cycles`, default `one`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-cycles-one"></span>`one` | Each set of material is studied once, however many sets there are. It may be tested more than once without being studied again, as in a final recall of all the lists of a session. | 11 tasks, 49 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-sequential-agl">Sequential AGL</a> |
| <span id="rule-study-then-be-tested-cycles-learn-to-criterion"></span>`learn_to_criterion` | Study and test repeat until the player reaches a set level of performance. | 2 tasks, 5 variations; e.g. <a href="hedtsk_memory_span.html#variation-supra-span-lists">Supra-Span Lists</a> |
| <span id="rule-study-then-be-tested-cycles-repeated-lists"></span>`repeated_lists` | The same material is studied and tested again over several rounds. | 2 tasks, 6 variations; e.g. <a href="hedtsk_free_recall.html#variation-ravlt">RAVLT</a> |

<span id="rule-study-then-be-tested-interval-filler"></span>**What fills the interval?** Rule `interval_filler`, default `nothing`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-interval-filler-nothing"></span>`nothing` | The interval between study and test is unfilled. | 18 tasks, 94 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="rule-study-then-be-tested-interval-filler-distraction"></span>`distraction` | An unrelated job fills the interval. | 4 tasks, 8 variations; e.g. <a href="hedtsk_delayed_match_to_sample.html#variation-dmts-with-distraction-during-delay">DMTS with Distraction During Delay</a> |
| <span id="rule-study-then-be-tested-interval-filler-interference-list"></span>`interference_list` | Another list to learn fills the interval. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_sternberg_item_recognition.html#variation-sternberg-with-delay-distractors">Sternberg with Delay Distractors</a> |
| <span id="rule-study-then-be-tested-interval-filler-sleep"></span>`sleep` | The participant sleeps during the interval between study and test. | not on a task page |

<span id="rule-study-then-be-tested-study-and-test"></span>**Are study and test separate?** Rule `study_and_test`, default `separate`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-study-and-test-separate"></span>`separate` | Study comes first and the test follows. | 11 tasks, 55 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-sequential-agl">Sequential AGL</a> |
| <span id="rule-study-then-be-tested-study-and-test-merged"></span>`merged` | Each item is both a test of earlier items and new material to keep (continuous recognition). | not on a task page |

<span id="rule-study-then-be-tested-retention-interval"></span>**How long is it held?** Rule `retention_interval`, default `minutes`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-retention-interval-minutes"></span>`minutes` | The material is held for minutes. | 11 tasks, 57 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="rule-study-then-be-tested-retention-interval-seconds"></span>`seconds` | The material is held for seconds. | 9 tasks, 49 variations; e.g. <a href="hedtsk_change_detection.html#variation-color-square-change-detection">Color Square Change Detection</a> |
| <span id="rule-study-then-be-tested-retention-interval-hours-or-days"></span>`hours_or_days` | The material is held for hours or days. | 3 tasks, 4 variations; e.g. <a href="hedtsk_recognition_memory.html#variation-short-delay-vs-long-delay-mst">Short-Delay vs. Long-Delay MST</a> |

<span id="rule-study-then-be-tested-studied-material"></span>**What is studied?** Rule `studied_material`, default `items`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-studied-material-items"></span>`items` | Single items, such as words or pictures. | shown as <a href="#working-material-batch-single-items">single_items</a> |
| <span id="rule-study-then-be-tested-studied-material-pairs"></span>`pairs` | Pairs of items to be linked. | shown as <a href="#working-material-batch-paired-items">paired_items</a> |
| <span id="rule-study-then-be-tested-studied-material-sequence-order"></span>`sequence_order` | A sequence whose order must be kept. | shown as <a href="#working-material-batch-single-items">single_items</a> |
| <span id="rule-study-then-be-tested-studied-material-items-with-context"></span>`items_with_context` | Items together with where or how each was presented. | 3 tasks, 3 variations; e.g. <a href="hedtsk_memory_span.html#variation-spatial-digit-span">Spatial Digit Span</a> |
| <span id="rule-study-then-be-tested-studied-material-continuous-episode"></span>`continuous_episode` | One continuous story, talk or film, taken in as a whole. Words, pictures or sentences presented one at a time are `items`. | shown as <a href="#working-material-batch-continuous-episode">continuous_episode</a> |
| <span id="rule-study-then-be-tested-studied-material-sample-array"></span>`sample_array` | A display of several items at their places, held as a whole to be compared with a later display. | shown as <a href="#working-material-batch-several-items">several_items</a> |

<span id="rule-study-then-be-tested-study-instruction"></span>**What is the player told to remember?** Rule `study_instruction`, default `remember_all`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-study-instruction-remember-all"></span>`remember_all` | The player is told to remember everything presented. | 19 tasks, 87 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-sequential-agl">Sequential AGL</a> |
| <span id="rule-study-then-be-tested-study-instruction-remember-or-forget-by-cue"></span>`remember_or_forget_by_cue` | A cue after each item or list says whether to remember it or forget it. | 1 task, 7 variations; one task only; e.g. <a href="hedtsk_directed_forgetting.html#variation-item-method-directed-forgetting">Item-Method Directed Forgetting</a> |
| <span id="rule-study-then-be-tested-study-instruction-remember-cued-subset"></span>`remember_cued_subset` | A cue given before or with the material says which part of the material to take in and remember - by place, by a feature or by source - and the rest is to be ignored. A cue after an item that says whether to remember or forget that item is `remember_or_forget_by_cue`. | 2 tasks, 2 variations; e.g. <a href="hedtsk_change_detection.html#variation-change-detection-with-filtering">Change Detection with Filtering</a> |

<span id="rule-study-then-be-tested-study-job"></span>**What does the player do while studying?** Rule `study_job`, default `view`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-study-job-view"></span>`view` | The player studies the material with no other job. | 4 tasks, 5 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-directed-forgetting-of-actions-spt">Directed Forgetting of Actions (SPT)</a> |
| <span id="rule-study-then-be-tested-study-job-incidental-judgment"></span>`incidental_judgment` | The player makes a judgment about each item, not knowing a test is coming. | shown as <a href="#working-study-strategy-judge-item">judge_item</a> |
| <span id="rule-study-then-be-tested-study-job-self-reference-judgment"></span>`self_reference_judgment` | The player judges whether each item describes themselves. | shown as <a href="#working-study-strategy-judge-item">judge_item</a>, <a href="#working-judged-property-item-applies-to-self">item_applies_to_self</a> |

<span id="rule-study-then-be-tested-test-form"></span>**What form does the test take?** Rule `test_form`, default `cued_recall`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-study-then-be-tested-test-form-cued-recall"></span>`cued_recall` | Recall given a cue, such as one member of a studied pair. | 8 tasks, 24 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-sequential-agl">Sequential AGL</a> |
| <span id="rule-study-then-be-tested-test-form-forced-choice"></span>`forced_choice` | Pick the studied item from a set of alternatives. | 4 tasks, 14 variations; e.g. <a href="hedtsk_delayed_match_to_sample.html#variation-picture-dmts">Picture DMTS</a> |
| <span id="rule-study-then-be-tested-test-form-free-recall"></span>`free_recall` | Recall as much as possible, in any order. | 3 tasks, 16 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-item-method-directed-forgetting">Item-Method Directed Forgetting</a> |
| <span id="rule-study-then-be-tested-test-form-serial-recall"></span>`serial_recall` | Recall in the order of presentation. | 2 tasks, 18 variations; e.g. <a href="hedtsk_memory_span.html#variation-spoken-digit-span">Spoken Digit Span</a> |
| <span id="rule-study-then-be-tested-test-form-old-new"></span>`old_new` | Say whether each item was studied. | 5 tasks, 18 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-recognition-vs-recall-test">Recognition vs. Recall Test</a> |
| <span id="rule-study-then-be-tested-test-form-old-new-remember-know"></span>`old_new_remember_know` | Say whether each item was studied and, if so, whether it is remembered or only known. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_remember_know.html#variation-word-remember-know">Word Remember/Know</a> |
| <span id="rule-study-then-be-tested-test-form-same-changed"></span>`same_changed` | Say whether a display is the same as the one studied or has changed. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_change_detection.html#variation-color-square-change-detection">Color Square Change Detection</a> |
| <span id="rule-study-then-be-tested-test-form-source-attribution"></span>`source_attribution` | Say where or how each item was studied. | 3 tasks, 8 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-directed-forgetting-with-source-memory">Directed Forgetting with Source Memory</a> |
| <span id="rule-study-then-be-tested-test-form-content-question"></span>`content_question` | Answer a question about the content of the material: what happened, what was said, who did what. The answer may be open, yes or no, or picked from alternatives. Picking the studied item from a set is `forced_choice`, and saying whether an item was studied is `old_new`. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_language_comprehension.html#variation-garden-path-reading">Garden-Path Reading</a> |
| <span id="rule-study-then-be-tested-test-form-externalized-free-recall"></span>`externalized_free_recall` | Free recall in which the player says every word that comes to mind, including words the player believes to be wrong. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_free_recall.html#variation-externalized-free-recall">Externalized Free Recall</a> |
| <span id="rule-study-then-be-tested-test-form-apply-learning"></span>`apply_learning` | The test asks for a judgment, a rating or a new item that follows from what was learned, not for the studied material itself. | 2 tasks, 6 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |

### Recall from life

Rules of the game type `recall_from_life`.

<span id="rule-recall-from-life-what-is-recalled"></span>**What is the player asked to remember?** Rule `what_is_recalled`, default `event`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-recall-from-life-what-is-recalled-event"></span>`event` | An event of the player's own life. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-cue-word-autobiographical-memory">Cue-Word Autobiographical Memory</a> |
| <span id="rule-recall-from-life-what-is-recalled-fact"></span>`fact` | A fact about the player's own life, such as a name or an address. | not on a task page |
| <span id="rule-recall-from-life-what-is-recalled-event-or-fact"></span>`event_or_fact` | Events and facts are both asked for. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-autobiographical-memory-interview-kopelman">Autobiographical Memory Interview (Kopelman)</a> |

<span id="rule-recall-from-life-specific-event"></span>**Must the memory be of one particular event?** Rule `specific_event`, default `not_required`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-recall-from-life-specific-event-not-required"></span>`not_required` | Any memory the cue brings to mind is accepted. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-cue-word-autobiographical-memory">Cue-Word Autobiographical Memory</a> |
| <span id="rule-recall-from-life-specific-event-required"></span>`required` | The player is told that the memory must be of one event at a particular time and place. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-autobiographical-memory-test-williams-broadbent">Autobiographical Memory Test (Williams &amp; Broadbent)</a> |

### Choose for payoff

Rules of the game type `choose_for_payoff`.

<span id="rule-choose-for-payoff-contingency-cue"></span>**Does a cue say which payoffs are in force?** Rule `contingency_cue`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-choose-for-payoff-contingency-cue-none"></span>`none` | No cue says which payoffs are in force. | 11 tasks, 54 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="rule-choose-for-payoff-contingency-cue-per-trial-cue"></span>`per_trial_cue` | A cue on each trial says which payoffs are in force. | 2 tasks, 2 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-variable-explosion-probability">Variable Explosion Probability</a> |
| <span id="rule-choose-for-payoff-contingency-cue-change-signal"></span>`change_signal` | A signal says that what pays has just changed, but not what it changed to. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_wisconsin_card_sorting.html#variation-modified-wcst-with-explicit-cues">Modified WCST with Explicit Cues</a> |

<span id="rule-choose-for-payoff-contingency-stability"></span>**Does what pays change?** Rule `contingency_stability`, default `fixed`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-choose-for-payoff-contingency-stability-fixed"></span>`fixed` | What each option pays stays the same throughout. | 9 tasks, 41 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="rule-choose-for-payoff-contingency-stability-drifting"></span>`drifting` | What each option pays changes gradually. | 2 tasks, 5 variations; e.g. <a href="hedtsk_multi_armed_bandit.html#variation-restless-volatile-bandit">Restless (Volatile) Bandit</a> |
| <span id="rule-choose-for-payoff-contingency-stability-reversal"></span>`reversal` | What the options pay is swapped at some point, without warning. | 2 tasks, 5 variations; e.g. <a href="hedtsk_multi_armed_bandit.html#variation-four-armed-bandit-with-reversal">Four-Armed Bandit with Reversal</a> |
| <span id="rule-choose-for-payoff-contingency-stability-rule-shift"></span>`rule_shift` | What decides which option is right moves to another feature of the stimulus, without warning. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_wisconsin_card_sorting.html#variation-wisconsin-card-sorting-test">Wisconsin Card Sorting Test</a> |

<span id="rule-choose-for-payoff-option-set"></span>**What are the options?** Rule `option_set`, default `k_hidden_outcome`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-choose-for-payoff-option-set-k-hidden-outcome"></span>`k_hidden_outcome` | Several options whose payoffs are learned by trying them (decks, arms). | 4 tasks, 17 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-reinforcement-schedule-learning">Reinforcement Schedule Learning</a> |
| <span id="rule-choose-for-payoff-option-set-stimulus-pairs"></span>`stimulus_pairs` | Pairs of symbols whose values are learned. | 2 tasks, 7 variations; e.g. <a href="hedtsk_probabilistic_reward_learning.html#variation-symbol-pair-pst">Symbol-Pair PST</a> |
| <span id="rule-choose-for-payoff-option-set-two-described"></span>`two_described` | Two options whose payoffs are stated. | 3 tasks, 11 variations; e.g. <a href="hedtsk_delay_discounting.html#variation-adjusting-amount-discounting">Adjusting-Amount Discounting</a> |
| <span id="rule-choose-for-payoff-option-set-one-option-with-stop"></span>`one_option_with_stop` | One option to keep taking until the player chooses to stop (pumping a balloon). | 2 tasks, 7 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="rule-choose-for-payoff-option-set-two-stage"></span>`two_stage` | A first choice leads, with fixed probabilities, to one of several second-stage choices, and only the second choice pays; the value of the first depends on where it usually leads. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_two_stage_decision.html#variation-drifting-reward-two-stage">Drifting-Reward Two-Stage</a> |
| <span id="rule-choose-for-payoff-option-set-stimulus-dependent"></span>`stimulus_dependent` | Which option is right depends on the stimulus shown on the trial (the card's color, shape or number; the category of the stimulus). | 2 tasks, 11 variations; e.g. <a href="hedtsk_category_learning.html#variation-weather-prediction">Weather Prediction</a> |
| <span id="rule-choose-for-payoff-option-set-equivalent-options"></span>`equivalent_options` | Two or more options whose outcomes are hidden until one is chosen and come from one schedule whichever is chosen, so that no option can be learned to pay more (doors, balloons or cards to guess). Options whose payoffs differ and are learned are `k_hidden_outcome`. | not on a task page |

<span id="rule-choose-for-payoff-outcome-knowledge"></span>**How does the player learn what pays?** Rule `outcome_knowledge`, default `experienced`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-choose-for-payoff-outcome-knowledge-experienced"></span>`experienced` | The player learns what an option pays by choosing it and seeing the outcome. | 10 tasks, 45 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="rule-choose-for-payoff-outcome-knowledge-described"></span>`described` | The player is told what each option pays before choosing. | 4 tasks, 11 variations; e.g. <a href="hedtsk_delay_discounting.html#variation-adjusting-amount-discounting">Adjusting-Amount Discounting</a> |
| <span id="rule-choose-for-payoff-outcome-knowledge-described-and-experienced"></span>`described_and_experienced` | The player is told part of what decides the payoffs (the amounts, or how options lead to outcomes) and learns the rest by choosing. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_two_stage_decision.html#variation-two-stage-with-instructed-knowledge">Two-Stage with Instructed Knowledge</a> |

<span id="rule-choose-for-payoff-tradeoff"></span>**What is traded against what?** Rule `tradeoff`, default `amount_vs_risk`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-risk"></span>`amount_vs_risk` | A bigger reward against a bigger risk of loss. | 3 tasks, 10 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-effort"></span>`amount_vs_effort` | A bigger reward against more effort. | 2 tasks, 13 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-reinforcement-schedule-learning">Reinforcement Schedule Learning</a> |
| <span id="rule-choose-for-payoff-tradeoff-explore-vs-exploit"></span>`explore_vs_exploit` | Trying other options against staying with the best known one, where values must be tracked. | 2 tasks, 10 variations; e.g. <a href="hedtsk_multi_armed_bandit.html#variation-stationary-bandit">Stationary Bandit</a> |
| <span id="rule-choose-for-payoff-tradeoff-probability-learning"></span>`probability_learning` | Learning which option pays most often. | 3 tasks, 9 variations; e.g. <a href="hedtsk_category_learning.html#variation-weather-prediction">Weather Prediction</a> |
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-delay"></span>`amount_vs_delay` | A bigger reward against a longer wait. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_delay_discounting.html#variation-adjusting-amount-discounting">Adjusting-Amount Discounting</a> |
| <span id="rule-choose-for-payoff-tradeoff-rule-learning"></span>`rule_learning` | Finding out from feedback which features of the stimulus decide which option is right. | 2 tasks, 9 variations; e.g. <a href="hedtsk_category_learning.html#variation-information-integration-category-learning">Information-Integration Category Learning</a> |
| <span id="rule-choose-for-payoff-tradeoff-none"></span>`none` | Nothing is traded: the outcome does not depend on which option is chosen, and the design sets the outcome by a schedule (guessing which door hides the prize). | not on a task page |

### Play economic game

Rules of the game type `play_economic_game`.

<span id="rule-play-economic-game-exit-option"></span>**Can a player opt out?** Rule `exit_option`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-exit-option-none"></span>`none` | The player cannot leave the game. | 4 tasks, 26 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-exit-option-available"></span>`available` | The player can leave the game, usually at a cost, without the other player learning of it. | 2 tasks, 2 variations; e.g. <a href="hedtsk_dictator_game.html#variation-exit-option">Exit Option</a> |

<span id="rule-play-economic-game-move-order"></span>**In what order?** Rule `move_order`, default `sequential`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-move-order-sequential"></span>`sequential` | The players move in turn and the second sees the first move. | 4 tasks, 18 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-move-order-simultaneous"></span>`simultaneous` | The players move at the same time, without seeing the other's move. | 3 tasks, 10 variations; e.g. <a href="hedtsk_dictator_game.html#variation-double-dictator">Double Dictator</a> |

<span id="rule-play-economic-game-other-player-move"></span>**What does the other player decide?** Rule `other_player_move`, default `same_choice`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-other-player-move-same-choice"></span>`same_choice` | The other player makes the same kind of move as the first: cooperate or defect, an amount to give or to return, a hand in Rock-Paper-Scissors. | 3 tasks, 15 variations; e.g. <a href="hedtsk_dictator_game.html#variation-double-dictator">Double Dictator</a> |
| <span id="rule-play-economic-game-other-player-move-accept-or-reject"></span>`accept_or_reject` | The other player accepts or rejects the first player's proposal; a rejection leaves both with nothing. | 1 task, 7 variations; one task only; e.g. <a href="hedtsk_ultimatum_game.html#variation-one-shot-ultimatum-game">One-Shot Ultimatum Game</a> |
| <span id="rule-play-economic-game-other-player-move-none"></span>`none` | The other player only receives and makes no move. | 1 task, 7 variations; one task only; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |

<span id="rule-play-economic-game-partner"></span>**Who is the other player?** Rule `partner`, default `human`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-partner-human"></span>`human` | A person, real or said to be real. | 4 tasks, 25 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-partner-computer"></span>`computer` | A computer, known by the player to be one. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_prisoners_dilemma.html#variation-pd-against-computer-opponents">PD against Computer Opponents</a> |
| <span id="rule-play-economic-game-partner-group"></span>`group` | A group of people. | 2 tasks, 2 variations; e.g. <a href="hedtsk_dictator_game.html#variation-n-person-dictator">N-Person Dictator</a> |

<span id="rule-play-economic-game-players-acting"></span>**Who makes a move?** Rule `players_acting`, default `both`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-players-acting-both"></span>`both` | Two players. | 4 tasks, 25 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-players-acting-several"></span>`several` | More than two players. | 2 tasks, 3 variations; e.g. <a href="hedtsk_prisoners_dilemma.html#variation-multiplayer-public-goods-version">Multiplayer/Public Goods Version</a> |

<span id="rule-play-economic-game-repetition"></span>**Is the game played once or repeatedly?** Rule `repetition`, default `one_shot`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-repetition-one-shot"></span>`one_shot` | The game is played once with a given partner. | 4 tasks, 25 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-repetition-iterated"></span>`iterated` | The game is played repeatedly with the same partner. | 3 tasks, 3 variations; e.g. <a href="hedtsk_prisoners_dilemma.html#variation-iterated-pd-repeated-games">Iterated PD (Repeated Games)</a> |

<span id="rule-play-economic-game-transfer-transformation"></span>**Is what is sent changed on the way?** Rule `transfer_transformation`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-economic-game-transfer-transformation-none"></span>`none` | What one player sends is what the other receives. | 3 tasks, 22 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="rule-play-economic-game-transfer-transformation-multiplied"></span>`multiplied` | What one player sends is multiplied before the other receives it. | 2 tasks, 6 variations; e.g. <a href="hedtsk_prisoners_dilemma.html#variation-multiplayer-public-goods-version">Multiplayer/Public Goods Version</a> |

### Decide together

Rules of the game type `decide_together`.

<span id="rule-decide-together-exchange"></span>**How do the players exchange proposals?** Rule `exchange`, default `free_talk`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-decide-together-exchange-free-talk"></span>`free_talk` | The players talk freely. | not on a task page |
| <span id="rule-decide-together-exchange-signals-only"></span>`signals_only` | The players exchange gestures, marks or moves on a shared display, without talking. | not on a task page |

<span id="rule-decide-together-settled-by"></span>**How is the result settled?** Rule `settled_by`, default `all_approve`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-decide-together-settled-by-all-approve"></span>`all_approve` | Every player must accept the result. | not on a task page |
| <span id="rule-decide-together-settled-by-one-decides"></span>`one_decides` | One player gives the result after the exchange. | not on a task page |

<span id="rule-decide-together-correct-result"></span>**Is there a correct result?** Rule `correct_result`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-decide-together-correct-result-none"></span>`none` | Any result the players accept is valid. | not on a task page |
| <span id="rule-decide-together-correct-result-exists"></span>`exists` | The result can be right or wrong, as in a joint judgment of a stimulus or a joint solution of a problem. | not on a task page |

<span id="rule-decide-together-partner"></span>**Who are the other players?** Rule `partner`, default `human`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-decide-together-partner-human"></span>`human` | A person, real or said to be real. | not on a task page |
| <span id="rule-decide-together-partner-computer"></span>`computer` | A computer, known by the player to be one. | not on a task page |
| <span id="rule-decide-together-partner-group"></span>`group` | A group of people. | not on a task page |

### Play competitive game

Rules of the game type `play_competitive_game`.

<span id="rule-play-competitive-game-acts-through"></span>**What does the player act through?** Rule `acts_through`, default `game_character`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-competitive-game-acts-through-game-character"></span>`game_character` | A character or craft in a video game. | not on a task page |
| <span id="rule-play-competitive-game-acts-through-own-body"></span>`own_body` | The player's own body, as in a sport. | not on a task page |

<span id="rule-play-competitive-game-opponent"></span>**Who or what does the player play against?** Rule `opponent`, default `program`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-competitive-game-opponent-program"></span>`program` | Whatever the game or a machine puts in the way: hazards, targets, opponents run by the program, a ball machine. | not on a task page |
| <span id="rule-play-competitive-game-opponent-human"></span>`human` | One or more other people. | not on a task page |

<span id="rule-play-competitive-game-aim"></span>**What is the player trying to do?** Rule `aim`, default `avoid_and_collect`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-play-competitive-game-aim-avoid-and-collect"></span>`avoid_and_collect` | The scene holds things to avoid and things to collect or hit, and the player deals with them as they come. | not on a task page |
| <span id="rule-play-competitive-game-aim-defeat-opponent"></span>`defeat_opponent` | The player tries to beat the other side: to score against the other side or to eliminate it. | not on a task page |
| <span id="rule-play-competitive-game-aim-keep-play-going"></span>`keep_play_going` | The player tries to keep the play going, as in returning each ball. | not on a task page |

### Make movement

Rules of the game type `make_movement`.

<span id="rule-make-movement-movement"></span>**What movement is made?** Rule `movement`, default `repeated_movement`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-make-movement-movement-repeated-movement"></span>`repeated_movement` | The same simple movement made over and over: taps, squeezes, grips, lifts. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_rhythmic_movement.html#variation-self-paced-finger-tapping">Self-Paced Finger Tapping</a> |
| <span id="rule-make-movement-movement-aimed-movement"></span>`aimed_movement` | One movement to a target place: a reach, a point, a look. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_visuomotor_adaptation.html#variation-prism-adaptation-analog">Prism Adaptation Analog</a> |
| <span id="rule-make-movement-movement-gesture-or-posture"></span>`gesture_or_posture` | A movement or a hold defined by its form and taken from a set: a pinch, a swipe, a hand shape, a held limb. | not on a task page |
| <span id="rule-make-movement-movement-sequence"></span>`sequence` | An ordered series of different movements: a series of key presses, a rhythm. | 2 tasks, 5 variations; e.g. <a href="hedtsk_rhythmic_movement.html#variation-sequential-multi-finger">Sequential Multi-Finger</a> |
| <span id="rule-make-movement-movement-traced-path"></span>`traced_path` | A continuous movement along a path or shape: tracing, drawing, handwriting. | 2 tasks, 5 variations; e.g. <a href="hedtsk_visuomotor_adaptation.html#variation-mirror-star-tracing">Mirror Star Tracing</a> |
| <span id="rule-make-movement-movement-speech"></span>`speech` | Speaking, aloud or mouthed. | not on a task page |
| <span id="rule-make-movement-movement-locomotion"></span>`locomotion` | Moving the whole body from place to place or in place: walking, stepping. | not on a task page |
| <span id="rule-make-movement-movement-sustained-force"></span>`sustained_force` | Force held or ramped against something that does not move. | not on a task page |

<span id="rule-make-movement-pacing"></span>**What sets the timing of the movement?** Rule `pacing`, default `self_paced`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-make-movement-pacing-self-paced"></span>`self_paced` | The player decides when to move, with or without a time window in which the movement must start. | 2 tasks, 10 variations; e.g. <a href="hedtsk_rhythmic_movement.html#variation-self-paced-finger-tapping">Self-Paced Finger Tapping</a> |
| <span id="rule-make-movement-pacing-cued-start"></span>`cued_start` | A signal starts each movement or run of movements; the player makes it at their own speed. | not on a task page |
| <span id="rule-make-movement-pacing-externally-paced"></span>`externally_paced` | A beat, a moving belt or a running prompt sets the rate throughout. | 2 tasks, 4 variations; e.g. <a href="hedtsk_rhythmic_movement.html#variation-auditorily-paced-tapping">Auditorily-Paced Tapping</a> |
| <span id="rule-make-movement-pacing-partner-paced"></span>`partner_paced` | A partner who moves at the same time sets the timing: each player fits the movement to the other's. | not on a task page |
| <span id="rule-make-movement-pacing-fastest-possible"></span>`fastest_possible` | As fast as the player can. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_motor_sequence_learning.html#variation-keypress-sequence-learning">Keypress Sequence Learning</a> |

<span id="rule-make-movement-selection"></span>**What decides which movement or target?** Rule `selection`, default `fixed`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-make-movement-selection-fixed"></span>`fixed` | The same movement every time. | 3 tasks, 16 variations; e.g. <a href="hedtsk_rhythmic_movement.html#variation-self-paced-finger-tapping">Self-Paced Finger Tapping</a> |
| <span id="rule-make-movement-selection-cued"></span>`cued` | A cue on each trial names the body part, the gesture, the target or the text. | not on a task page |
| <span id="rule-make-movement-selection-free-choice"></span>`free_choice` | The player chooses. | not on a task page |
| <span id="rule-make-movement-selection-demonstrated"></span>`demonstrated` | The movement itself is shown or played first, and the player then copies it. | not on a task page |

### Imagine performing action

Rules of the game type `imagine_performing_action`.

<span id="rule-imagine-performing-action-imagined-action"></span>**What kind of action does the player imagine?** Rule `imagined_action`, default `moving`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-imagine-performing-action-imagined-action-moving"></span>`moving` | The player imagines making a movement, such as grasping with one hand. | 1 task, 7 variations; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-left-right-hand-imagery">Left-Right Hand Imagery</a> |
| <span id="rule-imagine-performing-action-imagined-action-speaking"></span>`speaking` | The player imagines saying a sound, a word or a sentence. | not on a task page |
| <span id="rule-imagine-performing-action-imagined-action-thinking"></span>`thinking` | The player imagines something other than a movement or speech: a picture, a scene or an event. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_episodic_future_thinking.html#variation-cue-word-future-event">Cue-Word Future Event</a> |

### Keep control

Rules of the game type `keep_control`.

<span id="rule-keep-control-controlled-thing"></span>**What does the player keep under control?** Rule `controlled_thing`, default `vehicle`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-keep-control-controlled-thing-own-body"></span>`own_body` | The player's own posture or gait, as in standing or walking on a narrow beam. | not on a task page |
| <span id="rule-keep-control-controlled-thing-vehicle"></span>`vehicle` | A real or simulated vehicle that the player drives, flies or operates remotely, whether or not the seat moves. | not on a task page |
| <span id="rule-keep-control-controlled-thing-cursor"></span>`cursor` | A cursor or other mark on a display that the player moves with a control. | not on a task page |

<span id="rule-keep-control-controlled-dimensions"></span>**How many things, or quantities of one thing, does the player control at once?** Rule `controlled_dimensions`, default `one`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-keep-control-controlled-dimensions-one"></span>`one` | The player controls one quantity of one thing: the steering of a car whose speed the simulator holds, a cursor that moves along one line, balance on a beam. | not on a task page |
| <span id="rule-keep-control-controlled-dimensions-several"></span>`several` | The player controls several things, or several quantities of one thing, at once: steering and speed, a cursor moved in two directions, several objects kept in the air. | not on a task page |

<span id="rule-keep-control-challenge"></span>**What makes keeping control hard?** Rule `challenge`, default `hold_steady`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-keep-control-challenge-hold-steady"></span>`hold_steady` | The player keeps a set course or value, such as a lane or a speed, with nothing arranged to push it off. | not on a task page |
| <span id="rule-keep-control-challenge-disturbances"></span>`disturbances` | Something pushes the controlled thing off course at times the player cannot predict, and the player corrects. | not on a task page |
| <span id="rule-keep-control-challenge-sustained-disturbance"></span>`sustained_disturbance` | Something pushes the controlled thing off its usual course and stays on for a long period, such as treadmill belts set to different speeds; the player adapts to it, and after-effects show when it is removed. | not on a task page |
| <span id="rule-keep-control-challenge-moving-target"></span>`moving_target` | The player follows something that moves, such as a lead vehicle kept at a fixed distance or a target tracked with a cursor. | not on a task page |
| <span id="rule-keep-control-challenge-reach-target"></span>`reach_target` | The player brings the controlled thing to a target that stays in one place, such as a cursor steered to a mark at the edge of a display. | not on a task page |

### Regulate own state

Rules of the game type `regulate_own_state`.

<span id="rule-regulate-own-state-direction"></span>**Which way is the player told to change the state?** Rule `direction`, default `weaker`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-regulate-own-state-direction-weaker"></span>`weaker` | The player is told to make the state weaker. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |
| <span id="rule-regulate-own-state-direction-stronger"></span>`stronger` | The player is told to make the state stronger. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-up-regulation">Up-Regulation</a> |
| <span id="rule-regulate-own-state-direction-hide"></span>`hide` | The player is told to hide every outward sign of the state. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-expressive-suppression">Expressive Suppression</a> |

<span id="rule-regulate-own-state-method"></span>**By what method is the player told to change the state?** Rule `method`, default `reinterpret`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-regulate-own-state-method-reinterpret"></span>`reinterpret` | Think about what is presented in a different way. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |
| <span id="rule-regulate-own-state-method-distract"></span>`distract` | Draw attention away from what is presented, for example with a second job. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-distraction-attentional-deployment">Distraction/Attentional Deployment</a> |
| <span id="rule-regulate-own-state-method-keep-still"></span>`keep_still` | Keep the face and the body still. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-expressive-suppression">Expressive Suppression</a> |
| <span id="rule-regulate-own-state-method-choose-exposure"></span>`choose_exposure` | Choose what is presented, or end what is presented early. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-situation-selection-modification">Situation Selection/Modification</a> |
| <span id="rule-regulate-own-state-method-not-named"></span>`not_named` | No method is named. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-up-regulation">Up-Regulation</a> |

### Monitor own state

Rules of the game type `monitor_own_state`.

<span id="rule-monitor-own-state-attention-on"></span>**What is the player told to keep attention on?** Rule `attention_on`, default `bodily_signal`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-monitor-own-state-attention-on-bodily-signal"></span>`bodily_signal` | A signal from the player's own body, such as the breath or the heartbeat. | 2 tasks, 6 variations; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-counting-schandry">Heartbeat Counting (Schandry)</a> |
| <span id="rule-monitor-own-state-attention-on-repeated-phrase"></span>`repeated_phrase` | A word or a phrase that the player repeats silently. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_meditation.html#variation-mantra-meditation">Mantra Meditation</a> |
| <span id="rule-monitor-own-state-attention-on-feeling"></span>`feeling` | A feeling that the player brings to mind and keeps, such as goodwill toward other people. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_meditation.html#variation-loving-kindness-meditation">Loving-Kindness Meditation</a> |
| <span id="rule-monitor-own-state-attention-on-whatever-arises"></span>`whatever_arises` | Whatever thoughts, sounds or sensations arise, without following any of them. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_meditation.html#variation-open-monitoring-meditation">Open Monitoring Meditation</a> |
| <span id="rule-monitor-own-state-attention-on-own-practice"></span>`own_practice` | The practice of the player's own tradition, so what is attended to differs between players. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_meditation.html#variation-practitioner-s-own-practice">Practitioner&#x27;s Own Practice</a> |
| <span id="rule-monitor-own-state-attention-on-as-guided"></span>`as_guided` | Whatever recorded spoken instructions direct during the block. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_meditation.html#variation-guided-meditation">Guided Meditation</a> |

<span id="rule-monitor-own-state-answer-asked"></span>**What answer about the signal is the player asked for?** Rule `answer_asked`, default `none`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-monitor-own-state-answer-asked-none"></span>`none` | No answer is asked; the player only keeps attention on the signal. | 2 tasks, 7 variations; e.g. <a href="hedtsk_interoceptive_detection.html#variation-interoceptive-attention-manipulation">Interoceptive Attention Manipulation</a> |
| <span id="rule-monitor-own-state-answer-asked-count"></span>`count` | The player counts occurrences of the signal, such as heartbeats, and reports the count. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-counting-schandry">Heartbeat Counting (Schandry)</a> |
| <span id="rule-monitor-own-state-answer-asked-compare-with-outside-signal"></span>`compare_with_outside_signal` | The player says whether an outside signal, such as a tone, is in time with the signal of their own body. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-discrimination-whitehead">Heartbeat Discrimination (Whitehead)</a> |
| <span id="rule-monitor-own-state-answer-asked-detect-change"></span>`detect_change` | The player says whether a change in the signal took place, such as breathing made harder. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-respiratory-interoception-variant">Respiratory Interoception Variant</a> |

### Experience passively

Rules of the game type `experience_passively`.

<span id="rule-experience-passively-instruction"></span>**What is the player told to do while it runs?** Rule `instruction`, default `attend`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-experience-passively-instruction-attend"></span>`attend` | The player is told to attend to what is presented; covers 'simply view' and 'listen'. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="rule-experience-passively-instruction-attend-one-source"></span>`attend_one_source` | Several sources run at once and the player is told to attend to one of them - a talker, an ear, a place, an item - and to let the rest pass. | not on a task page |
| <span id="rule-experience-passively-instruction-none"></span>`none` | The player is told to ignore what is presented or is given no instruction about it. | 2 tasks, 9 variations; e.g. <a href="hedtsk_mismatch_negativity.html#variation-tone-mmn">Tone MMN</a> |

### Undergo conditioning

Rules of the game type `undergo_conditioning`.

<span id="rule-undergo-conditioning-what-is-paired"></span>**What goes with the event?** Rule `what_is_paired`, default `cue_against_control`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-undergo-conditioning-what-is-paired-one-cue"></span>`one_cue` | One cue is followed by the event. | not on a task page |
| <span id="rule-undergo-conditioning-what-is-paired-cue-against-control"></span>`cue_against_control` | One cue is followed by the event and a second cue never is. | 1 task, 8 variations; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-differential-fear-conditioning">Differential Fear Conditioning</a> |
| <span id="rule-undergo-conditioning-what-is-paired-setting"></span>`setting` | The event comes in one setting, such as a pictured room, and not in another; no single cue predicts the event. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-contextual-conditioning">Contextual Conditioning</a> |
| <span id="rule-undergo-conditioning-what-is-paired-compound"></span>`compound` | Two or more cues are presented together before the event. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-compound-cs-conditioning">Compound CS Conditioning</a> |

<span id="rule-undergo-conditioning-link-told"></span>**Is the player told which cue is followed by the event?** Rule `link_told`, default `not_told`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-undergo-conditioning-link-told-not-told"></span>`not_told` | The player learns the link only by going through the pairings. | 1 task, 9 variations; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-differential-fear-conditioning">Differential Fear Conditioning</a> |
| <span id="rule-undergo-conditioning-link-told-told"></span>`told` | The player is told before the pairings which cue is followed by the event. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-instructed-vs-uninstructed">Instructed vs. Uninstructed</a> |

### Every game type

Rules that every game type has.

<span id="rule-every-game-temporal-structure"></span>**How is play laid out in time?** Rule `temporal_structure`, default `discrete_trials`.

| Value | Definition | In use |
|---|---|---|
| <span id="rule-every-game-temporal-structure-discrete-trials"></span>`discrete_trials` | Play is a series of trials. A trial is one round of play that starts when a cue or a stimulus is given. Most tasks repeat the trial many times. A typical trial has a cue, a stimulus, a response, feedback and a rest, or a subset of these steps. The rest belongs to the trial before the rest. A trial may be long. Twenty seconds of clenching the hand followed by twenty seconds of rest is one trial. A stimulus followed by one long response is one trial, even when the trial is given only once. An example is a letter that is named, after which the player says words beginning with the letter for a minute. The stimulus of a trial may be many items shown in rapid succession. An example is twenty letters shown in two seconds, after which the player reports the two digits among the letters. Trials may follow one another with or without a pause or a rest. | not on a task page |
| <span id="rule-every-game-temporal-structure-continuous"></span>`continuous` | Play runs on, nothing marks the start or the end of a trial, and nothing is given to be answered at a set moment: one rest recording, one film, one drive, a display that never stops in which events come to respond to. A block of steady play that alternates with rest is `discrete_trials`, and so is one stimulus with one long response. | 7 tasks, 18 variations; e.g. <a href="hedtsk_go_no_go.html#variation-gradual-onset-cpt-gradcpt">Gradual-Onset CPT (gradCPT)</a> |
| <span id="rule-every-game-temporal-structure-rapid-stream"></span>`rapid_stream` | Items follow one another rapidly, at one place or several, faster than one response per item. | 1 task, 10 variations; one task only; e.g. <a href="hedtsk_rapid_serial_visual_presentation.html#variation-dual-target-rsvp">Dual-Target RSVP</a> |

## Game motivators

Why the player tries. Every task answers the first question; the others are answered where they apply.

<span id="motivator-incentive"></span>**Is there an incentive or motivating factor beyond being asked?** Key `incentive`. Every task answers it.

| Value | Definition | In use |
|---|---|---|
| <span id="motivator-incentive-instructions-only"></span>`instructions_only` | The player tries because they were asked to; nothing is won or lost. Being told whether a response was right is feedback, not an outcome to play for. | 82 tasks, 449 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="motivator-incentive-outcome"></span>`outcome` | Something is gained, lost or delivered in the game. The other motivator answers say how it is earned, what it is and whether it is real. | 20 tasks, 95 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="motivator-incentive-instructed-emphasis"></span>`instructed_emphasis` | The instruction puts one of speed or accuracy first. The ordinary 'as fast and as accurately as you can' is `instructions_only`. | 5 tasks, 24 variations; e.g. <a href="hedtsk_symbol_substitution.html#variation-digit-to-symbol-substitution">Digit-to-Symbol Substitution</a> |
| <span id="motivator-incentive-nothing-asked"></span>`nothing_asked` | Nothing is asked of the player, so there is nothing to try for: a patient monitored on a ward, a sleeper, a person who receives stimulation with no task. Being told to lie still or to go to sleep does not make it `instructions_only`. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_unexpected_event.html#variation-object-persistence">Object Persistence</a> |

<span id="motivator-sign"></span>**Can the player gain, lose, or both?** Key `sign`.

| Value | Definition | In use |
|---|---|---|
| <span id="motivator-sign-gain"></span>`gain` | The player can only gain. | 14 tasks, 61 variations; e.g. <a href="hedtsk_delay_discounting.html#variation-adjusting-amount-discounting">Adjusting-Amount Discounting</a> |
| <span id="motivator-sign-loss"></span>`loss` | The player can only lose or receive something unpleasant. | 4 tasks, 13 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-bart-with-loss-domain">BART with Loss Domain</a> |
| <span id="motivator-sign-both"></span>`both` | The player can gain and can lose. | 11 tasks, 23 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |

<span id="motivator-earned-by"></span>**What earns the outcome, as the task is presented to the player?** Key `earned_by`.

| Value | Definition | In use |
|---|---|---|
| <span id="motivator-earned-by-choice"></span>`choice` | The option the player chooses. | 11 tasks, 50 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="motivator-earned-by-performance"></span>`performance` | How fast, how accurately or how well the player performs. | 3 tasks, 13 variations; e.g. <a href="hedtsk_go_no_go.html#variation-reward-punishment-go-no-go">Reward/Punishment Go/No-Go</a> |
| <span id="motivator-earned-by-joint-moves"></span>`joint_moves` | The player's move together with another player's move. | 4 tasks, 22 variations; e.g. <a href="hedtsk_false_belief.html#variation-competitive-false-belief-deception">Competitive False Belief (Deception)</a> |
| <span id="motivator-earned-by-nothing"></span>`nothing` | Nothing the player does: the outcome is set by a schedule or by which stimulus appears. A response may be needed before it is shown. | 2 tasks, 11 variations; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-differential-fear-conditioning">Differential Fear Conditioning</a> |

<span id="motivator-outcome-type"></span>**What type of outcome is it?** Key `outcome_type`.

| Value | Definition | In use |
|---|---|---|
| <span id="motivator-outcome-type-money"></span>`money` | Money. | 17 tasks, 74 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="motivator-outcome-type-points"></span>`points` | A tally the game keeps, with no stated value outside it: points, credits, lives, health, ammunition. | 5 tasks, 20 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-reinforcement-schedule-learning">Reinforcement Schedule Learning</a> |
| <span id="motivator-outcome-type-food"></span>`food` | Food or drink. | 3 tasks, 7 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-reinforcement-schedule-learning">Reinforcement Schedule Learning</a> |
| <span id="motivator-outcome-type-social"></span>`social` | Approval, disapproval or another social outcome. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_incentive_delay.html#variation-social-incentive-delay">Social Incentive Delay</a> |
| <span id="motivator-outcome-type-aversive"></span>`aversive` | An unpleasant stimulus, such as a shock or a loud noise. | 2 tasks, 11 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-avoidance-learning">Avoidance Learning</a> |
| <span id="motivator-outcome-type-effort-cost"></span>`effort_cost` | Effort the player must spend. | 2 tasks, 8 variations; e.g. <a href="hedtsk_multi_armed_bandit.html#variation-bandit-with-effort-cost">Bandit with Effort Cost</a> |
| <span id="motivator-outcome-type-win-or-loss"></span>`win_or_loss` | Winning or losing the game itself, with nothing else gained or lost: the game announces who won, and no money, points or other reward goes with it. Being told whether a single response was right is not a win or loss (see `instructions_only`). | not on a task page |

<span id="motivator-real"></span>**Is the outcome real?** Key `real`.

| Value | Definition | In use |
|---|---|---|
| <span id="motivator-real-paid"></span>`paid` | The outcome is delivered or paid. | 17 tasks, 89 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="motivator-real-hypothetical"></span>`hypothetical` | The player is asked to choose as if the outcome were real. | 9 tasks, 49 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |

## Game phases

The task pages write each form of a task as a list of phases, in order. The names and the
definitions are provisional (2026-12-30) and may change. The column "Stored as" gives the
older names under which the stored records hold a phase.

<span id="working-phase"></span>**Which stretch of the session is this? A phase is a stretch of a session that has many trials in it or extends for some time. A short rest between trials is not a phase.** Key `phase`.

| Phase | Stored as | Definition | In use |
|---|---|---|---|
| <span id="working-phase-perform-game"></span>`perform_game` | <a href="#phase-acquisition">`acquisition`</a> | A phase in which the player plays the game of the task, or learns what a later phase calls on: studies material, practices, or is shown how things go together. The goal of the phase says which. The only phase of most tasks. | 102 tasks, 567 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="working-phase-update-expectation"></span>`update_expectation` | <a href="#phase-extinction">`extinction`</a>, <a href="#phase-devaluation">`devaluation`</a> | After a relationship has been learned, something about it is made different, and the player comes to expect something else. | 3 tasks, 11 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-devaluation-paradigm">Devaluation Paradigm</a> |
| <span id="working-phase-hold-in-memory"></span>`hold_in_memory` | - | In any game: the player keeps what was learned in an earlier phase until a later phase asks for it. The stretch may be empty or filled with something else to do, and it need not have trials. | 11 tasks, 55 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="working-phase-take-test"></span>`take_test` | <a href="#phase-test">`test`</a>, <a href="#phase-transfer">`transfer`</a> | What was learned or kept in an earlier phase, or what the player knew before the session, is called on, and nothing new is to be learned: the player answers from it, or the player's reaction to it is recorded. | 20 tasks, 75 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="working-phase-perform-for-calibration"></span>`perform_for_calibration` | <a href="#phase-calibration">`calibration`</a> | A phase played without the system acting on the player's recorded signals; the recording is used to set up a decoder or other system for the phase that follows. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-with-neurofeedback">With Neurofeedback</a> |
| <span id="working-phase-control-by-own-signals"></span>`control_by_own_signals` | <a href="#phase-closed-loop-use">`closed_loop_use`</a> | A phase in which a system acts on the player's recorded signals as they are produced and shows the player the result. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-with-neurofeedback">With Neurofeedback</a> |

### Phase names of the stored records

The stored records and the task models of papers name a phase by an older name: a named
part of a game beyond the structure its game type already has, which a study reports
separately. A task page shows each under the phase named beside it.

| Stored name | Definition | In use |
|---|---|---|
| <span id="phase-acquisition"></span>`acquisition` | The phase in which a relation is first learned. | shown as <a href="#working-phase-perform-game">perform_game</a> |
| <span id="phase-extinction"></span>`extinction` | The learned relation is no longer in force: the cue comes without its outcome. | shown as <a href="#working-phase-update-expectation">update_expectation</a> |
| <span id="phase-transfer"></span>`transfer` | What was learned is tested on new material or under new conditions. | shown as <a href="#working-phase-take-test">take_test</a> |
| <span id="phase-devaluation"></span>`devaluation` | An outcome is made less valuable before responding is tested. | shown as <a href="#working-phase-update-expectation">update_expectation</a> |
| <span id="phase-test"></span>`test` | A later phase that measures what was learned, with no further learning intended. | shown as <a href="#working-phase-take-test">take_test</a> |
| <span id="phase-calibration"></span>`calibration` | A phase played without the system acting on the player's recorded signals; the recording is used to set up a decoder or other system for the phase that follows. | shown as <a href="#working-phase-perform-for-calibration">perform_for_calibration</a> |
| <span id="phase-closed-loop-use"></span>`closed_loop_use` | A phase in which a system acts on the player's recorded signals as they are produced and shows the player the result. | shown as <a href="#working-phase-control-by-own-signals">control_by_own_signals</a> |

## Game facets

How the game is delivered: what the participant sees, uses and is, recorded as values
that are present (there are no 'none' values). There are 12 facets. The HED
tags column gives the tags a value corresponds to.

### Stimulus modality

<span id="facet-stimulus-modality"></span>**Which sense does the stimulus reach?** Facet `stimulus_modality`.

Which sense the stimulus reaches. One value per sense. A task that presents in two senses at once (a sound and a picture) lists both. What the participant feels from their own movement is listed only when the design makes it information to be used, as when turning the body is how a heading is learned; the feel of making a response is not listed. The values are the seven children of the HED Sensory-presentation tag, plus `proprioceptive`, which HED does not have yet.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-stimulus-modality-visual"></span>`visual` | Seen with the eyes. | `Visual-presentation` Exact tag. | 100 tasks, 496 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-stimulus-modality-auditory"></span>`auditory` | Heard with the ears. | `Auditory-presentation` Exact tag. | 41 tasks, 100 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-film-clip-rating">Film Clip Rating</a> |
| <span id="facet-stimulus-modality-tactile"></span>`tactile` | Felt through the skin by touch. | `Tactile-presentation` Exact tag. | 5 tasks, 10 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-stimulus-modality-somatic"></span>`somatic` | Felt through the body's nervous system other than by touch: pain, heat, electrical stimulation, and signals from inside the body such as the heartbeat. | `Somatic-presentation` Exact tag; HED's definition is 'the nervous system is used in the presentation'. | 4 tasks, 16 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-avoidance-learning">Avoidance Learning</a> |
| <span id="facet-stimulus-modality-vestibular"></span>`vestibular` | Felt as balance or body motion (tilting, rotating the participant). | `Vestibular-presentation` Exact tag. | not on a task page |
| <span id="facet-stimulus-modality-proprioceptive"></span>`proprioceptive` | Felt as the position and movement of one's own limbs and body, through muscles and joints: a limb moved by a machine, a pull or push on the body, a surface that moves underfoot. | No standard tag yet; Proprioceptive-presentation is to be proposed for HED under Sensory-presentation. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-imagined-walking-with-an-exoskeleton">Imagined Walking with an Exoskeleton</a> |
| <span id="facet-stimulus-modality-olfactory"></span>`olfactory` | Smelled. | `Olfactory-presentation` Exact tag. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-odor-cued-autobiographical-memory">Odor-Cued Autobiographical Memory</a> |
| <span id="facet-stimulus-modality-gustatory"></span>`gustatory` | Tasted. | `Gustatory-presentation` Exact tag. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-appetitive-conditioning">Appetitive Conditioning</a> |

### Stimulus type

<span id="facet-stimulus-type"></span>**What is the stimulus made of?** Facet `stimulus_type`.

What kind of thing is shown, played or delivered: words, faces, tones, pictures, shapes, and so on. This is about what the stimulus is, not which sense it reaches (that is stimulus_modality), though the two overlap in practice: a tone is always auditory.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-stimulus-type-words"></span>`words` | Real words, printed or spoken. | `Word` Exact tag. | 35 tasks, 122 variations; e.g. <a href="hedtsk_delay_discounting.html#variation-cross-commodity-discounting">Cross-Commodity Discounting</a> |
| <span id="facet-stimulus-type-letters"></span>`letters` | Single letters of an alphabet. | `Character` Nearest tag; HED's Letter means a piece of correspondence. | 21 tasks, 68 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="facet-stimulus-type-numbers"></span>`numbers` | Digits and numbers, written or spoken: a single digit, a number of several digits, a count on a display. | `Character` Nearest tag; HED has no item for a number. | 18 tasks, 53 variations; e.g. <a href="hedtsk_memory_span.html#variation-spoken-digit-span">Spoken Digit Span</a> |
| <span id="facet-stimulus-type-math-expressions"></span>`math_expressions` | Numbers, letters that stand for quantities, and operation signs set out as an expression, an equation or a problem: 47 - 18, (2 x 3) + 1 = 8, 3x + 2 = 11. | No standard tag; catalog only. | 2 tasks, 6 variations; e.g. <a href="hedtsk_operation_span.html#variation-equation-letter-span">Equation-Letter Span</a> |
| <span id="facet-stimulus-type-syllables"></span>`syllables` | Single spoken syllables. | `Syllable` Exact tag. | 3 tasks, 3 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-stimulus-type-pseudowords"></span>`pseudowords` | Made-up pronounceable non-words. | `Pseudoword` Exact tag. | 3 tasks, 11 variations; e.g. <a href="hedtsk_go_no_go.html#variation-lexical-go-no-go">Lexical Go/No-Go</a> |
| <span id="facet-stimulus-type-text"></span>`text` | Language longer than a single word - a phrase, a sentence or a passage of any length, written or spoken; stimulus_modality says which. | `Sentence`, `Textblock` Sentence for one sentence, Textblock for longer text (both exact). | 11 tasks, 24 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-directed-forgetting-of-actions-spt">Directed Forgetting of Actions (SPT)</a> |
| <span id="facet-stimulus-type-asian-characters"></span>`asian_characters` | Chinese, Japanese or Korean characters. | `Character` Nearest tag; no script distinction. | not on a task page |
| <span id="facet-stimulus-type-false-fonts"></span>`false_fonts` | Letter-like shapes that are not letters. | `Glyph` Nearest tag. | not on a task page |
| <span id="facet-stimulus-type-symbols"></span>`symbols` | Signs such as arrows, plus signs, asterisks. | `Glyph`, `Arrow` Glyph in general; Arrow for arrows (exact). | 14 tasks, 46 variations; e.g. <a href="hedtsk_attention_network.html#variation-arrow-ant">Arrow ANT</a> |
| <span id="facet-stimulus-type-shapes"></span>`shapes` | Simple geometric forms, drawn or rendered: circles, squares, triangles, spheres, cylinders. | `2D-shape` Exact tag for a flat shape, and its children name the shapes; a rendered solid is HED's 3D-shape. | 31 tasks, 93 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-dot-anti-saccade">Dot Anti-Saccade</a> |
| <span id="facet-stimulus-type-abstract-patterns"></span>`abstract_patterns` | Patterns with no meaning, simple or complex: gratings, Gabor patches, textures, fractals, kaleidoscope figures, images scrambled so that nothing can be recognized. | `Pattern` Exact tag. | 7 tasks, 13 variations; e.g. <a href="hedtsk_delayed_match_to_sample.html#variation-picture-dmts">Picture DMTS</a> |
| <span id="facet-stimulus-type-pictures"></span>`pictures` | Drawings, paintings, photographs or renderings of things. | `Image` Exact tag; Photograph, Drawing, Painting and Cartoon are its children. | 34 tasks, 75 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-stimulus-type-scenes"></span>`scenes` | Photographs or renderings of a place. | `Photograph` Nearest tag; HED has no scene item. | 11 tasks, 20 variations; e.g. <a href="hedtsk_contextual_cueing.html#variation-semantic-contextual-cueing">Semantic Contextual Cueing</a> |
| <span id="facet-stimulus-type-faces"></span>`faces` | Human faces. | `Face` Exact tag. | 22 tasks, 45 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-emotional-anti-saccade">Emotional Anti-Saccade</a> |
| <span id="facet-stimulus-type-video"></span>`video` | Moving images of any length, recorded, animated or live from a camera: a video clip, a film, an animation. The changing view of a computer-generated world is said by `scenes` or `game_objects` and the environment value `virtual_world`. | `Video-clip`, `Movie`, `Animation` The tag is the one for what was shown. | 8 tasks, 12 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-film-clip-rating">Film Clip Rating</a> |
| <span id="facet-stimulus-type-real-objects"></span>`real_objects` | Real objects given to the participant to hold or handle. | `3D-shape` Nearest tag; HED means a geometric solid. | 4 tasks, 11 variations; e.g. <a href="hedtsk_directed_forgetting.html#variation-directed-forgetting-of-actions-spt">Directed Forgetting of Actions (SPT)</a> |
| <span id="facet-stimulus-type-points-of-light"></span>`points_of_light` | Dots placed on a moving body to show motion without form. | `Point-light-visualization`, `Dots` Point-light-visualization is exact for biological motion; Dots otherwise. | 1 task, 6 variations; one task only; e.g. <a href="hedtsk_biological_motion_perception.html#variation-point-light-walker">Point-Light Walker</a> |
| <span id="facet-stimulus-type-random-dots"></span>`random_dots` | Fields of many dots, often moving. | `Dots` Exact tag. | 3 tasks, 5 variations; e.g. <a href="hedtsk_biological_motion_perception.html#variation-detection-in-noise">Detection in Noise</a> |
| <span id="facet-stimulus-type-flickering-pattern"></span>`flickering_pattern` | A patch, shape or pattern whose brightness or color alternates at a set rate, usually to drive a steady-state response: a flashing checkerboard, a flickering square or light. | `Pattern` Nearest tag. | not on a task page |
| <span id="facet-stimulus-type-lights"></span>`lights` | A light with no form or pattern of its own that comes on, goes off or flashes: a lamp, an LED, a flash of the whole visual field. A light or pattern that flickers at a set rate is `flickering_pattern`. | No standard tag; catalog only. | not on a task page |
| <span id="facet-stimulus-type-game-objects"></span>`game_objects` | Cards, dice, tokens, pegs, blocks, discs or boards used to play a game or puzzle, real or on a screen. Covers Wisconsin Card Sorting, Iowa Gambling, Wason Selection, Weather Prediction cards, Tower of London and Hanoi, Corsi blocks. | `Game-object` Proposed for HED 8.6.0 (agreed 2026-11-06, to be added). | 9 tasks, 36 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="facet-stimulus-type-value-amounts"></span>`value_amounts` | An amount of money, points, tokens or other worth, shown as a number, a score, coins or bills; offered, won or lost. | `Quantity/# dollar`, `Quantity/# euro`, `Quantity/# point` Quantity takes any unit, and the worth units are dollar, euro and point. The role is Reward or Penalty. No new tag needed. | 16 tasks, 73 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-standard-bart">Standard BART</a> |
| <span id="facet-stimulus-type-food"></span>`food` | Something to eat or drink. | `Ingestible-object` Exact tag. | 3 tasks, 7 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-reinforcement-schedule-learning">Reinforcement Schedule Learning</a> |
| <span id="facet-stimulus-type-tones"></span>`tones` | Simple synthesized sounds with no meaning of their own: a pure tone, a complex tone, a beep, a buzz. | `Tone`, `Beep`, `Buzz` The tag is the one for the sound that was used. | 17 tasks, 38 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-stimulus-type-clicks"></span>`clicks` | Brief ticks. | `Click` Exact tag. | 1 task, 3 variations; one task only; e.g. <a href="hedtsk_rhythmic_movement.html#variation-auditorily-paced-tapping">Auditorily-Paced Tapping</a> |
| <span id="facet-stimulus-type-music"></span>`music` | Musical sound of any length: a single note or chord from an instrument, a chord sequence, a melody, a piece. | `Musical-sound` Exact tag. | 2 tasks, 2 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-music-or-sound-rating">Music or Sound Rating</a> |
| <span id="facet-stimulus-type-noise"></span>`noise` | Broadband noise. | `Signal-noise` Exact tag. | 2 tasks, 5 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-avoidance-learning">Avoidance Learning</a> |
| <span id="facet-stimulus-type-nonverbal-vocal-sounds"></span>`nonverbal_vocal_sounds` | Laughs, cries, screams, sighs. | `Vocalized-sound` Exact tag. | not on a task page |
| <span id="facet-stimulus-type-nonvocal-sounds"></span>`nonvocal_sounds` | Sounds of animals, machines, nature. | `Environmental-sound` Exact tag. | 3 tasks, 3 variations; e.g. <a href="hedtsk_oddball.html#variation-three-stimulus-novelty-oddball">Three-Stimulus Novelty Oddball</a> |
| <span id="facet-stimulus-type-reversed-speech"></span>`reversed_speech` | Speech played backwards. | `Vocalized-sound` Nearest tag. | not on a task page |
| <span id="facet-stimulus-type-odor"></span>`odor` | A smell. | No standard tag; catalog only. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_autobiographical_memory.html#variation-odor-cued-autobiographical-memory">Odor-Cued Autobiographical Memory</a> |
| <span id="facet-stimulus-type-braille-dots"></span>`braille_dots` | Braille read by touch. | `Braille` Exact tag. | not on a task page |
| <span id="facet-stimulus-type-thermal"></span>`thermal` | Heat or cold applied to the skin. | `Tactile-temperature` Exact tag, with Hot or Cold as the level. | not on a task page |
| <span id="facet-stimulus-type-vibration"></span>`vibration` | Vibration applied to the skin. | `Tactile-vibration` Exact tag. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_contextual_cueing.html#variation-cross-modal-contextual-cueing">Cross-Modal Contextual Cueing</a> |
| <span id="facet-stimulus-type-pressure"></span>`pressure` | Touch or pressure on the skin, including an air puff. | `Tactile-pressure` Exact tag, with High or Low as the level. | 4 tasks, 10 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-stimulus-type-texture"></span>`texture` | A surface felt for roughness or pattern. | `Tactile-texture` Exact tag. | not on a task page |
| <span id="facet-stimulus-type-electrical"></span>`electrical` | An electric current applied to the skin. | `Tactile-electrical` Proposed for HED 8.6.0 (agreed 2026-11-06, to be added); intensity is High or Low, a painful shock adds Pain. | 2 tasks, 10 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-avoidance-learning">Avoidance Learning</a> |
| <span id="facet-stimulus-type-pain"></span>`pain` | A stimulus delivered to hurt, whatever produces it. | `Pain` Exact tag, under Somatic-attribute. | not on a task page |
| <span id="facet-stimulus-type-imposed-movement"></span>`imposed_movement` | Movement imposed on the participant's body or on the surface that supports it: a push or pull, a tilt or rotation, a belt or platform that moves underfoot, a limb moved by a machine or by another person. What moves it is named by task_io_device. | No standard tag; catalog only. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-imagined-walking-with-an-exoskeleton">Imagined Walking with an Exoskeleton</a> |
| <span id="facet-stimulus-type-neuromodulation"></span>`neuromodulation` | Stimulation applied to the brain or a nerve directly, not through a sense organ: a magnetic pulse, a current through scalp or implanted electrodes, focused ultrasound. It may produce what the participant perceives or does, or disturb a brain region during the task. A current on the skin that is there to be felt is `electrical`. | No standard tag; catalog only. | 2 tasks, 2 variations; e.g. <a href="hedtsk_sensory_masking.html#variation-tms-evoked-phosphene-detection">TMS-Evoked Phosphene Detection</a> |
| <span id="facet-stimulus-type-data-graphics"></span>`data_graphics` | A chart, plot, bar or gauge that shows numbers in graphic form: a pie chart of a share, a bar of accumulated earnings, a plot of the participant's own response force. | `Image` Nearest tag; HED has no item for a chart or a graph. | not on a task page |
| <span id="facet-stimulus-type-bodily-signal"></span>`bodily_signal` | A signal from inside the participant's own body, such as the heartbeat, that the task asks the participant to attend to or to judge. | No standard tag; catalog only. The modality `somatic` says that the signal is felt through the body. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-counting-schandry">Heartbeat Counting (Schandry)</a> |

### Emotional aspect

<span id="facet-emotional-aspect"></span>**How is emotion built into the experiment?** Facet `emotional_aspect`.

How emotion is built into the experiment, if it is. The facet says that an emotional aspect is present and in what form, at the design level. Which emotion is involved is not a value: HED has the tags for that (Agent-emotional-state children, and Threat), and they go on the events.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-emotional-aspect-emotional-stimuli"></span>`emotional_stimuli` | The stimuli themselves carry emotion: faces, words, pictures, film clips chosen for their emotional content. | No standard tag for the design; the emotion goes on the event (Agent-emotional-state child, Threat). Catalog only. | 24 tasks, 62 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-emotional-aspect-emotion-induction"></span>`emotion_induction` | A mood or state is induced before or during the task: a film, music, autobiographical recall, a stress procedure, threat of shock. | No standard tag for the design; the induced state goes on the participant. Catalog only. | 5 tasks, 14 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-film-clip-rating">Film Clip Rating</a> |
| <span id="facet-emotional-aspect-explicit-emotion-task"></span>`explicit_emotion_task` | The participant's job is about the emotion, as against the implicit version where the same emotional stimuli are judged for something else (gender, color). | No standard tag; catalog only. | 11 tasks, 31 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-emotional-aspect-regulation-instruction"></span>`regulation_instruction` | The participant is told to change their emotional response: reappraise, suppress, distance. | No standard tag; catalog only. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |

### Social aspect

<span id="facet-social-aspect"></span>**How are other people built into the experiment?** Facet `social_aspect`.

How other people are built into the experiment, if they are. As with emotion, the facet says the aspect is present and in what form; who the people are and what they do goes on the events.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-social-aspect-social-stimuli"></span>`social_stimuli` | The stimuli depict people as people: faces, bodies, interactions, eyes to read. | No standard tag; catalog only. | 26 tasks, 61 variations; e.g. <a href="hedtsk_attention_network.html#variation-ant-with-emotional-stimuli">ANT with Emotional Stimuli</a> |
| <span id="facet-social-aspect-social-interaction"></span>`social_interaction` | A real or simulated other person takes part: a partner or opponent, a confederate, a computer agent presented as a person. When the participant is not told that the other is simulated or a confederate, the facet `deception` says so. | No standard tag; catalog only. | 9 tasks, 33 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="facet-social-aspect-being-observed"></span>`being_observed` | The participant is watched or judged as part of the design: an audience, an observer, or a recording the participant is told will be evaluated. | No standard tag; catalog only. | 3 tasks, 3 variations; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-social-context-bart">Social Context BART</a> |
| <span id="facet-social-aspect-explicit-social-task"></span>`explicit_social_task` | The participant's job is about the people: judge trustworthiness, infer what someone thinks or feels, rate attractiveness. The implicit version judges the same stimuli for something else (age, gender). | No standard tag; catalog only. | 5 tasks, 15 variations; e.g. <a href="hedtsk_biological_motion_perception.html#variation-gender-identity-discrimination">Gender/Identity Discrimination</a> |

### Deception

<span id="facet-deception"></span>**Is the participant misled about the task?** Facet `deception`.

Whether the design depends on the participant believing something about the task that is not so, and what the false belief is about. A task without deception has no value here. Not telling the participant the hypothesis is not deception; neither is feedback that is right only some of the time when the participant is told so, a perceptual illusion, or a memory test that was not announced. A sham or placebo version of something applied to the participant from outside the game - a drug, a brain stimulation - is blinding, a property of the study and not of the task, and is not a value; a sham version of something inside the game is, as when the feedback shown is not the participant's own.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-deception-result"></span>`result` | What the participant is shown or given as the result of what they do is arranged, and presented as their own: a game rigged to be won or lost, false feedback about performance, a replay of another person's signal shown as neurofeedback. | No standard tag; catalog only. | not on a task page |
| <span id="facet-deception-partner"></span>`partner` | The other party is not who or what the participant is told: a computer or a recording presented as a person, a confederate presented as another participant. | No standard tag; catalog only. | not on a task page |
| <span id="facet-deception-purpose"></span>`purpose` | The participant is given a purpose for the task other than the real one: a cover story, a test presented as something else. | No standard tag; catalog only. | not on a task page |

### Task I/O device

<span id="facet-task-io-device"></span>**What equipment delivers the task and collects the response?** Facet `task_io_device`.

The equipment the task is delivered on and the response is collected through: the screen and keys of a computer task, a touchscreen tablet, a microphone for spoken answers, an eye tracker, a pen and paper. A task lists every device it has been run with. Values come from HED's IO-device tree plus Writing-device.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-task-io-device-keys-or-buttons"></span>`keys_or_buttons` | Keys or buttons pressed with the fingers to respond: a computer keyboard, a keypad, a response box, buttons held in the hand. The buttons of a mouse or a controller belong to those devices, and a foot pedal is `pedal`. | `Keyboard`, `Keypad`, `Push-button` The tag is the one for the device that was used. | 82 tasks, 399 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-task-io-device-mouse"></span>`mouse` | A computer mouse, a trackball or a trackpad: a pointer moved by the hand, and the buttons on the device. It is the value also when the device is used only for its buttons, as when a left or right click is the response. | `Computer-mouse` Exact tag for a mouse; nearest tag for a trackball or a trackpad, for which HED has no tag. | 10 tasks, 21 variations; e.g. <a href="hedtsk_change_detection.html#variation-continuous-report-precision">Continuous Report / Precision</a> |
| <span id="facet-task-io-device-touch-surface"></span>`touch_surface` | A surface or a set of targets that registers where it is touched: a touch-sensitive screen, including phones and tablets, or a panel of touch-sensitive targets set out within reach. A trackpad that moves a pointer is `mouse`. | `Touchscreen` Exact tag for a touchscreen; nearest tag for touch-sensitive targets that are not a screen, for which HED has no tag. | 6 tasks, 6 variations; e.g. <a href="hedtsk_memory_span.html#variation-computerized-ecorsi">Computerized (eCorsi)</a> |
| <span id="facet-task-io-device-joystick"></span>`joystick` | A joystick or similar handle. | `Joystick` Exact tag. | 4 tasks, 9 variations; e.g. <a href="hedtsk_mental_rotation.html#variation-embodied-motor-assisted-rotation">Embodied/Motor-Assisted Rotation</a> |
| <span id="facet-task-io-device-vehicle-controls"></span>`vehicle_controls` | The controls of a driver's or pilot's station in a real or simulated vehicle: a steering wheel and pedals, handlebars, a flight yoke and throttle, a gear lever. The value covers whichever of them the task uses. | No standard tag; catalog only. | not on a task page |
| <span id="facet-task-io-device-pedal"></span>`pedal` | A foot pedal or foot switch used to respond; the pedals of a vehicle are `vehicle_controls`. | `Pedal` Proposed for HED 8.6.0 under Input-device. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_serial_reaction_time.html#variation-arm-reaching-foot-stepping-srtt">Arm-Reaching/Foot-Stepping SRTT</a> |
| <span id="facet-task-io-device-stylus"></span>`stylus` | A pen-like pointer on a tablet or digitizer. | `Stylus` Proposed for HED 8.6.0 under Input-device. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_visuomotor_adaptation.html#variation-computerized-mirror-tracing">Computerized Mirror Tracing</a> |
| <span id="facet-task-io-device-writing-device"></span>`writing_device` | A pen or pencil on paper. | `Writing-device` Exact tag; Pen and Pencil are its children. | 9 tasks, 21 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-string-production">String Production</a> |
| <span id="facet-task-io-device-microphone"></span>`microphone` | Records spoken answers. | `Microphone` Exact tag. | 17 tasks, 43 variations; e.g. <a href="hedtsk_memory_span.html#variation-auditory-vs-visual-presentation">Auditory vs. Visual Presentation</a> |
| <span id="facet-task-io-device-eye-tracker"></span>`eye_tracker` | Records gaze position. | `Eye-tracker` Proposed for HED 8.6.0 under Recording-device. | 6 tasks, 14 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-dot-anti-saccade">Dot Anti-Saccade</a> |
| <span id="facet-task-io-device-motion-capture"></span>`motion_capture` | Records limb or body movement. | `Motion-capture` Exact tag. | 3 tasks, 3 variations; e.g. <a href="hedtsk_virtual_radial_arm_maze.html#variation-virtual-reality-immersive-vr">Virtual Reality (Immersive VR)</a> |
| <span id="facet-task-io-device-computer-screen"></span>`computer_screen` | The computer's flat image, however it reaches the eyes: a monitor, a laptop screen, a projector and screen seen directly or through a mirror, or goggles that show the same flat image and do not follow the head. | `Computer-screen` Exact tag for a monitor; nearest tag for a projected image or for goggles, for which HED has no tag. | 96 tasks, 456 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-task-io-device-immersive-display"></span>`immersive_display` | A display that puts the scene all around the participant, so that turning the head changes what is seen: a virtual-reality headset, a CAVE, a dome, the wrap-around screens of a vehicle simulator. | `Head-mounted-display` Exact tag for a headset; nearest tag for a room or simulator display, for which HED has no tag. | 4 tasks, 5 variations; e.g. <a href="hedtsk_mental_rotation.html#variation-virtual-reality-mental-rotation">Virtual Reality Mental Rotation</a> |
| <span id="facet-task-io-device-headphones"></span>`headphones` | Sound through headphones. | `Headphones` Exact tag. | 29 tasks, 73 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-task-io-device-loudspeaker"></span>`loudspeaker` | Sound through a speaker. | `Loudspeaker` Exact tag. | 5 tasks, 6 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-film-clip-rating">Film Clip Rating</a> |
| <span id="facet-task-io-device-examiner"></span>`examiner` | A person presents the items and records the answers, with no equipment between examiner and participant. | No standard tag; catalog only. | 7 tasks, 23 variations; e.g. <a href="hedtsk_memory_span.html#variation-spoken-digit-span">Spoken Digit Span</a> |
| <span id="facet-task-io-device-handheld-controller"></span>`handheld_controller` | A hand-held controller with sticks or buttons: a gamepad, a virtual-reality controller, the remote of a drone or a model car. | No standard tag; catalog only. | 2 tasks, 2 variations; e.g. <a href="hedtsk_mental_rotation.html#variation-virtual-reality-mental-rotation">Virtual Reality Mental Rotation</a> |
| <span id="facet-task-io-device-stimulator"></span>`stimulator` | A device that applies stimulation directly to the body or the brain: a magnetic coil, electrodes on the scalp or the skin, a thermode, a vibrator, an air puff. What it applies is named by stimulus_type. | No standard tag; catalog only. | 8 tasks, 16 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-cross-modal-agl">Cross-Modal AGL</a> |
| <span id="facet-task-io-device-stereoscopic-display"></span>`stereoscopic_display` | A display that shows each eye its own image, such as a stereoscope or shutter glasses. | No standard tag; catalog only. | 2 tasks, 2 variations; e.g. <a href="hedtsk_multiple_object_tracking.html#variation-3d-mot-neurotracker">3D MOT (NeuroTracker)</a> |
| <span id="facet-task-io-device-grip-force-device"></span>`grip_force_device` | A hand grip that measures how hard the participant squeezes. | No standard tag; catalog only. | 2 tasks, 2 variations; e.g. <a href="hedtsk_incentive_delay.html#variation-mid-with-effort-component">MID with Effort Component</a> |
| <span id="facet-task-io-device-brain-computer-interface"></span>`brain_computer_interface` | The player's recorded brain signal is the input to the task: it is turned into a choice, a movement or a display the player tries to change. | No standard tag; catalog only. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-with-neurofeedback">With Neurofeedback</a> |
| <span id="facet-task-io-device-stationary-movement-device"></span>`stationary_movement_device` | A machine on which the participant walks, runs, climbs, pedals or rows while staying in one place: a treadmill, a stair stepper, an elliptical trainer, a stationary bicycle. It may be driven by a motor or moved by the participant, and it may also record the steps or the effort. | No standard tag for the device; when it is a treadmill, HED's On-treadmill says the participant is on one. | not on a task page |
| <span id="facet-task-io-device-body-moving-device"></span>`body_moving_device` | A machine that moves, pushes or pulls the participant's body or a limb: a powered exoskeleton, a motion platform under the seat, cables or a platform that disturb balance, a robot arm that moves or resists the hand, a rotating chair. A machine on which the participant moves themselves is `stationary_movement_device`. | No standard tag for the class; a motion platform has HED's Motion-platform. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-imagined-walking-with-an-exoskeleton">Imagined Walking with an Exoskeleton</a> |
| <span id="facet-task-io-device-light-source"></span>`light_source` | A lamp, an LED or a flash unit whose light is itself the stimulus or signal, as against an image on a display: a flickering LED, a photic stimulation lamp, a coloured room light, a signal light on a panel. | No standard tag found for a lamp or LED as a device. | not on a task page |
| <span id="facet-task-io-device-physiological-recording"></span>`physiological_recording` | Equipment that records a bodily signal the task depends on while the task runs, such as an electrocardiogram whose beats time the stimuli. A recording that the task does not use while it runs is a measurement and not a device of the task. | No standard tag; catalog only. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-heartbeat-discrimination-whitehead">Heartbeat Discrimination (Whitehead)</a> |

### Trial structure

<span id="facet-trial-structure"></span>**How is the run of trials delivered?** Facet `trial_structure`.

How the run of trials is delivered to the participant: one trial after another at a pace the program sets, or waiting for the participant; whether a response must come within a set time; conditions kept apart in blocks or mixed together; difficulty fixed or tracking performance. A task lists every form the literature reports. Whether play is laid out in trials at all is the rule `temporal_structure`, not this facet.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-trial-structure-fixed-time-trials"></span>`fixed_time_trials` | The program sets the pace: each trial moves on at a set time or at a deadline, whether or not the participant responds. | `Discrete` Nearest tag; Discrete is a temporal attribute. | 71 tasks, 383 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="facet-trial-structure-self-paced-trials"></span>`self_paced_trials` | The run waits for the participant: a trial lasts until the participant responds, and the next starts then or when the participant is ready. | No standard tag; catalog only. | 35 tasks, 131 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="facet-trial-structure-deadline-trials"></span>`deadline_trials` | A response counts only if it comes within a set time; a later response is cut off, lost or marked as too slow. | No standard tag; catalog only. | 9 tasks, 31 variations; e.g. <a href="hedtsk_eriksen_flanker.html#variation-arrow-flanker">Arrow Flanker</a> |
| <span id="facet-trial-structure-blocked-trials"></span>`blocked_trials` | Each condition is run in its own block of trials. | No standard tag; catalog only (Time-block and Condition-variable mark runs in a dataset). | 22 tasks, 56 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-category-specific-selection">Category-Specific Selection</a> |
| <span id="facet-trial-structure-interleaved-trials"></span>`interleaved_trials` | Conditions are mixed trial by trial within a block. | No standard tag; catalog only. | 14 tasks, 48 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-interleaved-pro-anti-saccade">Interleaved Pro/Anti-Saccade</a> |
| <span id="facet-trial-structure-adaptive-trials"></span>`adaptive_trials` | What is presented on a trial is set from the participant's earlier responses: difficulty that follows performance, as in a staircase, or a stimulus adjusted so that two answers stay equally likely. | No standard tag; catalog only. | 13 tasks, 35 variations; e.g. <a href="hedtsk_delay_discounting.html#variation-adjusting-amount-discounting">Adjusting-Amount Discounting</a> |
| <span id="facet-trial-structure-graded-intensity-series"></span>`graded_intensity_series` | The intensity of the stimulus is stepped in one direction through a series, rising or falling, until a set level is reported by the participant or observed by the examiner (the method of limits). When each step depends on the last response, as in a staircase, the value is `adaptive_trials`. | No standard tag; catalog only. | not on a task page |

### Feedback

<span id="facet-feedback"></span>**Does the participant learn how they did, and when?** Facet `feedback`.

Whether the participant finds out how they did, and when. A task that gives no feedback has no value here. Some show after every trial how it came out; some show a score at the end of a block; some show a running display while the participant acts.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-feedback-trial-feedback"></span>`trial_feedback` | After each trial the participant is shown how it came out: right or wrong, what was won or lost, or what the system took their response to be. | `Feedback`, `Correct-action`, `Incorrect-action` Feedback is the exact tag; Correct-action or Incorrect-action is added when the feedback says right or wrong. | 19 tasks, 62 variations; e.g. <a href="hedtsk_attention_network.html#variation-child-ant">Child ANT</a> |
| <span id="facet-feedback-block-feedback"></span>`block_feedback` | A score or summary at the end of a run. | `Feedback` Exact tag; HED has no tag for the timing. | not on a task page |
| <span id="facet-feedback-continuous-feedback"></span>`continuous_feedback` | A display that shows how the participant is doing while they act, updated all the time, such as a cursor or gauge driven by their brain activity or another body signal (neurofeedback, biofeedback) or a running score. | `Feedback` Exact tag; HED has no tag for the timing. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_motor_imagery.html#variation-with-neurofeedback">With Neurofeedback</a> |
| <span id="facet-feedback-limit-warning"></span>`limit_warning` | A signal given only when performance crosses a set limit, and not after each trial: a message after three misses in a row, rumble-strip noise when a simulated vehicle leaves the road. | `Feedback` Feedback in general; HED has no tag for a signal given only at a limit. | not on a task page |

### Experimental environment

<span id="facet-experimental-environment"></span>**Where is the participant while doing the task?** Facet `experimental_environment`.

Where the participant is while doing the task. The ordinary lab setting is the default and gets no value. The values come from HED's Environmental-property list, except `clinical_setting`, which HED does not have yet.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-experimental-environment-virtual-world"></span>`virtual_world` | A computer-generated world the participant moves through or acts in, on a screen, a projection or a headset. | `Virtual-world` Exact tag. | 6 tasks, 12 variations; e.g. <a href="hedtsk_mental_rotation.html#variation-virtual-reality-mental-rotation">Virtual Reality Mental Rotation</a> |
| <span id="facet-experimental-environment-augmented-reality"></span>`augmented_reality` | Digital overlays on the real surroundings. | `Augmented-reality` Exact tag. | not on a task page |
| <span id="facet-experimental-environment-real-world"></span>`real_world` | Carried out in daily life under realistic conditions: an errand, a phone call to make. | `Real-world` Exact tag. | 2 tasks, 2 variations; e.g. <a href="hedtsk_psychomotor_vigilance.html#variation-palm-pvt-mobile-pvt">Palm PVT / Mobile PVT</a> |
| <span id="facet-experimental-environment-outdoors"></span>`outdoors` | Outside a building, as in walking or navigation versions. | `Outdoors` Exact tag. | not on a task page |
| <span id="facet-experimental-environment-clinical-setting"></span>`clinical_setting` | At the bedside on a hospital ward or in an operating room, where the participant is a patient under care. | No standard tag yet; Clinical-setting is to be proposed for HED under Environmental-property (2026-12-07). | not on a task page |

### Participant state

<span id="facet-participant-state"></span>**What state is the participant in while doing the task?** Facet `participant_state`.

The participant's state of consciousness while the task runs. Awake is the default and gets no value. A value is listed when it holds for any part of the task. The value asleep says only that the participant sleeps; a sleep stage is listed beside it when the design places the task, or a part of it, in that stage.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-participant-state-asleep"></span>`asleep` | The participant is asleep while the task, or a part of it, runs. | `Asleep` Exact tag. | not on a task page |
| <span id="facet-participant-state-sleep-stage-n1"></span>`sleep_stage_n1` | The participant is in stage N1 of sleep, the light sleep at the transition from waking, while the task, or a part of it, runs. | `Sleep-stage-N1` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. | not on a task page |
| <span id="facet-participant-state-sleep-stage-n2"></span>`sleep_stage_n2` | The participant is in stage N2 of sleep, the non-REM stage with sleep spindles and K-complexes, while the task, or a part of it, runs. | `Sleep-stage-N2` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. | not on a task page |
| <span id="facet-participant-state-sleep-stage-n3"></span>`sleep_stage_n3` | The participant is in stage N3 of sleep, the deep non-REM stage (slow-wave sleep), while the task, or a part of it, runs. | `Sleep-stage-N3` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. | not on a task page |
| <span id="facet-participant-state-sleep-stage-rem"></span>`sleep_stage_rem` | The participant is in REM (rapid eye movement) sleep, while the task, or a part of it, runs. | `Sleep-stage-REM` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. | not on a task page |

### Designed for

<span id="facet-designed-for"></span>**Which group is the form designed for?** Facet `designed_for`.

The group a form of the task is designed for, when it is designed for one: a form simplified for children, or a form that only makes sense for people who use two languages. An ordinary form carries no value. Who was tested in a study or a dataset is not recorded here. Age ranges are approximate because papers draw the lines differently.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-designed-for-infants"></span>`infants` | A form for infants, under about 2 years, usually measured by looking time. | No standard tag; catalog only. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_unexpected_event.html#variation-object-persistence">Object Persistence</a> |
| <span id="facet-designed-for-children"></span>`children` | A form for children, about 2 to 12 years: simpler instructions, fewer trials, child-friendly stimuli. | No standard tag; catalog only. | 12 tasks, 14 variations; e.g. <a href="hedtsk_attention_network.html#variation-child-ant">Child ANT</a> |
| <span id="facet-designed-for-adolescents"></span>`adolescents` | A form for adolescents, about 13 to 17 years. | No standard tag; catalog only. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_balloon_analog_risk.html#variation-bart-y-youth-version">BART-Y (Youth Version)</a> |
| <span id="facet-designed-for-older-adults"></span>`older_adults` | A form for older adults, about 60 years and over. | No standard tag; catalog only. | 2 tasks, 4 variations; e.g. <a href="hedtsk_ravens_progressive_matrices.html#variation-colored-progressive-matrices-cpm">Colored Progressive Matrices (CPM)</a> |
| <span id="facet-designed-for-patients"></span>`patients` | A form adapted for a clinical group of any age, such as shortened or simplified for patients. | No standard tag; catalog only. | 4 tasks, 4 variations; e.g. <a href="hedtsk_incentive_delay.html#variation-mid-with-drug-cues">MID with Drug Cues</a> |
| <span id="facet-designed-for-bilinguals"></span>`bilinguals` | A form for people who use two languages. | No standard tag; catalog only. | 2 tasks, 2 variations; e.g. <a href="hedtsk_lexical_decision.html#variation-bilingual-ldt">Bilingual LDT</a> |

### Population

<span id="facet-population"></span>**Who was tested?** Facet `population`.

Who was tested in the study that a paper's task model describes. Only the task models of papers carry this facet; no catalog task or variation does. A form designed for a group is recorded under `designed_for`. Age ranges are approximate because papers draw the lines differently.

| Value | Definition | HED tags | In use |
|---|---|---|---|
| <span id="facet-population-infants"></span>`infants` | Infants, under about 2 years. | No standard tag. | not on a task page |
| <span id="facet-population-children"></span>`children` | Children, about 2 to 12 years. | No standard tag. | not on a task page |
| <span id="facet-population-adolescents"></span>`adolescents` | Adolescents, about 13 to 17 years. | No standard tag. | not on a task page |
| <span id="facet-population-young-adults"></span>`young_adults` | Young adults, about 18 to 30 years, typically college-age participants. | No standard tag. | not on a task page |
| <span id="facet-population-adults"></span>`adults` | Adults of about 31 to 59 years. | No standard tag. | not on a task page |
| <span id="facet-population-older-adults"></span>`older_adults` | Older adults, about 60 years and over. | No standard tag. | not on a task page |
| <span id="facet-population-patients"></span>`patients` | A clinical group of any age. | No standard tag. | not on a task page |
| <span id="facet-population-bilinguals"></span>`bilinguals` | People who use two languages. | No standard tag. | not on a task page |

## Settings

Quantities a study chooses when it runs the game. A task model names them; a model of
the task in one paper gives their values.

| Setting | Definition | In use |
|---|---|---|
| <span id="setting-reward-magnitude"></span>`reward_magnitude` | Size of a reward, loss, endowment or stake. | 11 tasks, 4 variations; e.g. <a href="hedtsk_incentive_delay.html#variation-social-incentive-delay">Social Incentive Delay</a> |
| <span id="setting-block-duration"></span>`block_duration` | Length of a block or run. | 9 tasks, 5 variations; e.g. <a href="hedtsk_face_processing.html#variation-face-localizer">Face Localizer</a> |
| <span id="setting-set-size"></span>`set_size` | Number of items in a display, memory set or option set. | 11 tasks, 7 variations; e.g. <a href="hedtsk_recognition_memory.html#variation-cfmt-faces">CFMT-Faces</a> |
| <span id="setting-number-of-actions"></span>`number_of_actions` | Number of different actions the task asks the player to make or to imagine, such as the two hands of a motor imagery task or the gestures of a movement task. For a game with a game answer, the number of options is in the list of answers. | 1 task, 0 variations; one task only; e.g. <a href="hedtsk_motor_imagery.html">Motor Imagery Task</a> |
| <span id="setting-list-length"></span>`list_length` | Number of items in a studied list or sequence. | 6 tasks, 11 variations; e.g. <a href="hedtsk_free_recall.html#variation-ravlt">RAVLT</a> |
| <span id="setting-number-of-trials"></span>`number_of_trials` | Trials per block or in total. | 14 tasks, 9 variations; e.g. <a href="hedtsk_face_processing.html#variation-eye-region-photographs">Eye-Region Photographs</a> |
| <span id="setting-target-probability"></span>`target_probability` | How often the target or rare item appears. | 10 tasks, 14 variations; e.g. <a href="hedtsk_go_no_go.html#variation-digit-sart">Digit SART</a> |
| <span id="setting-stimulus-similarity"></span>`stimulus_similarity` | Target-distractor or lure-target similarity. | 8 tasks, 13 variations; e.g. <a href="hedtsk_recognition_memory.html#variation-object-mst">Object MST</a> |
| <span id="setting-number-of-repetitions"></span>`number_of_repetitions` | How many times a list or sequence is presented. | 6 tasks, 7 variations; e.g. <a href="hedtsk_free_recall.html#variation-ravlt">RAVLT</a> |
| <span id="setting-number-of-targets"></span>`number_of_targets` | Targets per display or stream. | 7 tasks, 7 variations; e.g. <a href="hedtsk_go_no_go.html#variation-digit-sart">Digit SART</a> |
| <span id="setting-reward-probability"></span>`reward_probability` | Chance an option pays off. | 6 tasks, 1 variation; e.g. <a href="hedtsk_intentional_binding.html#variation-outcome-valence-manipulation">Outcome Valence Manipulation</a> |
| <span id="setting-stimulus-intensity"></span>`stimulus_intensity` | Contrast, loudness, coherence, signal-to-noise, noise density. | 7 tasks, 13 variations; e.g. <a href="hedtsk_eriksen_flanker.html#variation-emotion-in-context">Emotion-in-Context</a> |
| <span id="setting-presentation-rate"></span>`presentation_rate` | Items per second in a stream; for recorded speech, its speaking rate or how much it was slowed or sped up. | 6 tasks, 12 variations; e.g. <a href="hedtsk_free_recall.html#variation-ravlt">RAVLT</a> |
| <span id="setting-proportion-congruent"></span>`proportion_congruent` | Share of the trials in a block that are of one type: congruent, valid or related trials (cue validity, relatedness proportion), or another trial type whose share the design sets (the share of cues that can be learned). How often a target or rare item appears is `target_probability`. | 6 tasks, 11 variations; e.g. <a href="hedtsk_eriksen_flanker.html#variation-hybrid-simon-flanker">Hybrid Simon-Flanker</a> |
| <span id="setting-feedback-reliability"></span>`feedback_reliability` | Share of feedback that is correct. | 3 tasks, 5 variations; e.g. <a href="hedtsk_category_learning.html#variation-cause-outcome-prediction">Cause-Outcome Prediction</a> |
| <span id="setting-eccentricity"></span>`eccentricity` | Distance from fixation. | 4 tasks, 1 variation; e.g. <a href="hedtsk_eriksen_flanker.html#variation-hybrid-simon-flanker">Hybrid Simon-Flanker</a> |
| <span id="setting-spatial-separation"></span>`spatial_separation` | Distance between items or sources. | 3 tasks, 6 variations; e.g. <a href="hedtsk_eriksen_flanker.html#variation-hybrid-simon-flanker">Hybrid Simon-Flanker</a> |
| <span id="setting-session-duration"></span>`session_duration` | Length of the whole session, or number of sessions. | 3 tasks, 13 variations; e.g. <a href="hedtsk_go_no_go.html#variation-digit-sart">Digit SART</a> |
| <span id="setting-number-of-distractors"></span>`number_of_distractors` | Distractors per display. | 2 tasks, 0 variations; e.g. <a href="hedtsk_multiple_object_tracking.html">Multiple Object Tracking Task</a> |
| <span id="setting-viewpoint-angle"></span>`viewpoint_angle` | Rotation or viewing angle. | 2 tasks, 0 variations; e.g. <a href="hedtsk_biological_motion_perception.html">Biological Motion Perception Task</a> |
| <span id="setting-number-of-rules"></span>`number_of_rules` | Number of relational rules to integrate. | 2 tasks, 0 variations; e.g. <a href="hedtsk_ravens_progressive_matrices.html">Matrix Reasoning Task</a> |
| <span id="setting-travel-speed"></span>`travel_speed` | Speed of the vehicle, the walker or the surface walked on, set by the program or instructed. | not on a task page |
| <span id="setting-disturbance-interval"></span>`disturbance_interval` | Time between disturbances, or the least time back on course before the next one. | not on a task page |
| <span id="setting-disturbance-size"></span>`disturbance_size` | How large or how sudden a disturbance is: a drift, a pull, a drop in the speed of what is followed, a ratio of belt speeds, the acceleration with which a change comes on. | not on a task page |
| <span id="setting-display-update-interval"></span>`display_update_interval` | How often a display driven by the participant's recorded signal is updated. | not on a task page |
| <span id="setting-stimulus-frequency"></span>`stimulus_frequency` | The frequency of a periodic stimulus: a flicker, a train of pulses, a vibration. | not on a task page |
| <span id="setting-movement-rate"></span>`movement_rate` | The rate of a repeated movement the participant makes, instructed or paced by a signal: taps, clenches, steps. | not on a task page |
| <span id="setting-lag"></span>`lag` | How many items or trials lie between two related events: an item and its repeat, an item and the one it is compared with (the n of n-back), two changes of the option set. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_continuous_recognition.html#variation-continuous-mst">Continuous MST</a> |
| <span id="setting-problem-size"></span>`problem_size` | How large the problem is: the digits of the operands, the step of a serial subtraction, the minimum number of moves of a puzzle. | not on a task page |
| <span id="setting-performance-criterion"></span>`performance_criterion` | A level of performance the design acts on: learning runs until it is reached, a rule shifts after it, a participant is kept only above it. | not on a task page |
| <span id="setting-number-of-changes"></span>`number_of_changes` | How many times something changes during a run: reversals of a contingency, rule shifts, new options brought in. | not on a task page |
| <span id="setting-number-of-distinct-items"></span>`number_of_distinct_items` | How many different items the stimuli are drawn from, as against how many trials or repetitions there are. | not on a task page |
| <span id="setting-effort-level"></span>`effort_level` | How much physical effort the task demands: a force to produce, a slope to walk, the share of the movement a machine does. | not on a task page |
| <span id="setting-stimulation-site"></span>`stimulation_site` | Where on the body or the head a stimulus is applied: a finger, a hand, a site on the scalp. | not on a task page |
| <span id="setting-stimulus-speed"></span>`stimulus_speed` | Speed of a moving stimulus or target. | not on a task page |
| <span id="setting-target-size"></span>`target_size` | The size of the target, or of the zone the player must stay within: a target width, a lane, a beam, a distance to keep. | not on a task page |
| <span id="setting-information-completeness"></span>`information_completeness` | How much of the information the choice depends on the player is given: all of it, or a share (a part of the odds masked, one player not told the size of the pot). | not on a task page |
| <span id="setting-movement-amplitude"></span>`movement_amplitude` | How far the participant is to move: a reach distance, the distance between tap targets, a saccade amplitude, a joint angle, a step length. | not on a task page |
| <span id="setting-stimulus-size"></span>`stimulus_size` | The size of a presented stimulus, as a visual angle or a physical extent. The size of a target to reach or of a zone to stay within is `target_size`. | not on a task page |
| <span id="setting-target-duration"></span>`target_duration` | The length of time the player is asked to produce, to reproduce or to judge other lengths of time against. The timing of the trial is given by the other duration settings. | not on a task page |

## Answers

The answers a task asks of the player, one line for each answer. A line starts with the label of the answer as its key and the form the answer is given in as the value of that key, such as `game_answer`: `categories`. The label says which answer the line is. The other keys say how many categories or scale steps the answer is picked from, when the answer is asked, and whether the player was told beforehand that the answer would be asked. A job that a rule or a combined game already states - the judgment made at study, the answers of a combined game - is not repeated in the list.

<span id="answer-label"></span>**Which answer is this? The label is the key of the line, and the form is its value.**

| Value | Definition | In use |
|---|---|---|
| <span id="answer-label-game-answer"></span>`game_answer` | The game's own answer: the answer that the game type and its rules describe, such as the category in Respond based on rules, the recalled items in Study, then be tested, or the option picked in Choose for payoff. What kind of answer the game answer is, is read from the game type and its rules. Every other label is written only for an answer beyond the game's own. | 89 tasks, 503 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="answer-label-own-state"></span>`own_state` | How the player is right now: mood, pain, craving, sleepiness, how hard the task felt, what the player was thinking. In: a mood rating after each block of pictures. Out: how pleasant a picture is, which is `opinion_of_item`. | 5 tasks, 9 variations; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |
| <span id="answer-label-opinion-of-item"></span>`opinion_of_item` | What the player thinks of an item, with no correct answer: how much a picture is liked, how attractive a face is. In: a liking rating of each tune, asked after a memory test of the tunes. Out: how sad a tune made the player feel, which is `own_state`. | not on a task page |
| <span id="answer-label-expectation"></span>`expectation` | What the player expects to come next: whether a shock will follow the cue, which outcome a choice will bring. In: a rating on each trial of how likely the shock is. Out: how well the player expects to remember a word later, which is `prediction_of_own_memory`. | not on a task page |
| <span id="answer-label-confidence-in-own-answer"></span>`confidence_in_own_answer` | How sure the player is of the answer the player has just given. In: a confidence rating after each count of heartbeats. Out: a rating of how sure the player is that another player's answer was right, which is the game answer of that task. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_interoceptive_detection.html#variation-confidence-accuracy-paradigm">Confidence-Accuracy Paradigm</a> |
| <span id="answer-label-clarity-of-own-perception"></span>`clarity_of_own_perception` | How clearly the player saw, heard or felt the stimulus that the player has just answered about. In: a visibility rating after each masked target has been named. Out: a visibility rating that is the only answer of the trial, which is the game answer of that task. | not on a task page |
| <span id="answer-label-prediction-of-own-memory"></span>`prediction_of_own_memory` | How well the player expects to remember something later: a judgment of learning for each studied pair, a feeling of knowing for each answer that could not be recalled. Out: how sure the player is of an answer already given, which is `confidence_in_own_answer`. | 1 task, 7 variations; one task only; e.g. <a href="hedtsk_metamemory_judgment.html#variation-paired-associate-feeling-of-knowing">Paired-Associate Feeling-of-Knowing</a> |
| <span id="answer-label-content-presented"></span>`content_presented` | What was shown or said: a question about a story, a description of a film. This label is for questions that are not the game's own answer, such as questions the player was not told about. Questions the player was told about are the game answer of Study, then be tested. | not on a task page |

<span id="answer-form"></span>**In what form is the answer given?**

| Value | Definition | In use |
|---|---|---|
| <span id="answer-form-categories"></span>`categories` | The answer is one of a set of allowed answers that the player knows in full, however the answer is given - by key, by voice or by pointing: a key for each colour, a colour name said aloud, yes or no, old or new, one of four pictures, one of three options to bet on. Pressing for a target and not pressing otherwise is two categories; the rule `response_demand` says that one of the two is given by not pressing. A single key pressed to every stimulus, where only the time of the press is measured, is one category. | 77 tasks, 376 variations; e.g. <a href="hedtsk_anti_saccade.html#variation-dot-anti-saccade">Dot Anti-Saccade</a> |
| <span id="answer-form-ordered-scale"></span>`ordered_scale` | The answer is one step on a scale of ordered steps, such as 1 to 9, or five faces from sad to happy. | 6 tasks, 26 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="answer-form-continuous"></span>`continuous` | The answer is a place on a line, a time or an amount with no fixed steps: a slider position, the clock position in Intentional Binding, a key held for as long as an interval is judged to have lasted. | 7 tasks, 11 variations; e.g. <a href="hedtsk_change_detection.html#variation-continuous-report-precision">Continuous Report / Precision</a> |
| <span id="answer-form-number"></span>`number` | The answer is a count or a figure that the player types or says, with no fixed set of allowed values: a count of heartbeats, the result of a sum. A count given by pressing one of four keys marked 1 to 4 is `categories`. | 9 tasks, 30 variations; e.g. <a href="hedtsk_dictator_game.html#variation-anonymous-one-shot-dictator-game">Anonymous One-Shot Dictator Game</a> |
| <span id="answer-form-free-response"></span>`free_response` | The answer is words, a drawing or a movement with no fixed set to pick from: recalled words, the name of a pictured object, a description, a sequence of moves. | 28 tasks, 91 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-string-production">String Production</a> |

<span id="answer-options"></span>**How many categories or scale steps is the answer picked from?** Key `options`. How many categories or scale steps the answer is picked from. A whole number, written only when the form is `categories` or `ordered_scale`, and left out when the form of the task does not fix the number.

<span id="answer-when"></span>**When is the answer asked?** Key `when`. The time is read against the material or the event that the answer is about.

| Value | Definition | In use |
|---|---|---|
| <span id="answer-when-answer-each-item"></span>`answer_each_item` | The answer is asked on each item, as the item is presented or straight after: each trial, each stimulus, each questionnaire statement, each studied pair. An answer about an answer just given, such as a confidence rating, is asked on each item when the rating follows each answer. An item is one presented stimulus, not a whole stream or list: an answer given after a stream or a list has ended is `answer_later`. | 75 tasks, 397 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="answer-when-answer-later"></span>`answer_later` | The answer is asked after the material or the stretch of activity that the answer is about has ended: after a studied list, a rapid stream, a story or a film, or at the end of a block, a run or the session. The test of Study, then be tested is answered later, however short the delay and however many questions the test has. | 12 tasks, 62 variations; e.g. <a href="hedtsk_change_detection.html#variation-color-square-change-detection">Color Square Change Detection</a> |
| <span id="answer-when-answer-when-probed"></span>`answer_when_probed` | The answer is asked at moments during the run that the experimenter chooses, not on every item and not only at the end: a thought probe that stops the stream now and then. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_go_no_go.html#variation-sart-with-thought-probes">SART with Thought Probes</a> |

<span id="answer-told"></span>**Was the player told beforehand that the answer would be asked?** Key `told`.

| Value | Definition | In use |
|---|---|---|
| <span id="answer-told-told-in-advance"></span>`told_in_advance` | The instructions given before the items said that this answer would be asked. An answer given on each item by keys or a scale that the player has to be taught before the first item is `told_in_advance` when the source describes the task, even if the source does not quote the instructions; in a paper model the basis is then `inferred`. | 90 tasks, 491 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="answer-told-not-told-in-advance"></span>`not_told_in_advance` | The answer was asked without the instructions having mentioned the answer beforehand: a surprise memory test, a rating the instructions never mentioned. A rating asked after every block and never mentioned in the instructions is `not_told_in_advance` each time. | 7 tasks, 15 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="answer-told-not-stated"></span>`not_stated` | The source does not say whether the player was told. Written in place of a guess, for an answer asked later or when probed. | 5 tasks, 8 variations; e.g. <a href="hedtsk_false_belief.html#variation-unexpected-transfer-story">Unexpected-Transfer Story</a> |

**Which game types have a game answer?**

- Always: <a href="#game-respond-based-on-rules">Respond based on rules</a>; <a href="#game-study-then-be-tested">Study, then be tested</a>; <a href="#game-choose-for-payoff">Choose for payoff</a>; <a href="#game-play-economic-game">Play economic game</a>; <a href="#game-decide-together">Decide together</a>; <a href="#game-solve-puzzle">Solve puzzle</a>; <a href="#game-answer-questionnaire">Answer questionnaire</a>; <a href="#game-assess-own-state">Assess own state</a>.
- Sometimes: <a href="#game-monitor-own-state">Monitor own state</a> (when the rule `answer_asked` is not `none`); <a href="#game-recall-from-life">Recall from life</a>; <a href="#game-imagine-performing-action">Imagine performing action</a>.
- Never: <a href="#game-experience-passively">Experience passively</a>; <a href="#game-undergo-conditioning">Undergo conditioning</a>; <a href="#game-regulate-own-state">Regulate own state</a>; <a href="#game-hold-state">Hold state</a>; <a href="#game-be-observed">Be observed</a>; <a href="#game-make-movement">Make movement</a>; <a href="#game-keep-control">Keep control</a>; <a href="#game-play-competitive-game">Play competitive game</a>; <a href="#game-find-way">Find way</a>.

## Ways of combining games

How a second game is played alongside the main one.

| Way | Definition | In use |
|---|---|---|
| <span id="how-in-quick-succession"></span>`in_quick_succession` | The second game's stimulus follows the first's so closely that the two responses overlap. | 2 tasks, 5 variations; e.g. <a href="hedtsk_psychological_refractory_period.html#variation-auditory-visual-prp">Auditory-Visual PRP</a> |
| <span id="how-throughout"></span>`throughout` | The second game runs for the whole of the main game (a second target to locate, a concurrent load). | 8 tasks, 14 variations; e.g. <a href="hedtsk_emotion_regulation.html#variation-distraction-attentional-deployment">Distraction/Attentional Deployment</a> |
| <span id="how-interleaved"></span>`interleaved` | Trials of the two games alternate or are mixed. | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_operation_span.html#variation-equation-letter-span">Equation-Letter Span</a> |
| <span id="how-inserted"></span>`inserted` | The second game is placed inside each trial or between the phases of the main game. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_category_learning.html#variation-cause-outcome-prediction">Cause-Outcome Prediction</a> |
| <span id="how-chained"></span>`chained` | The outcome of one game is the starting point of the next. | 3 tasks, 9 variations; e.g. <a href="hedtsk_symbol_substitution.html#variation-paired-associate-variant">Paired-Associate Variant</a> |

## Working names of the phase form

Provisional (2026-12-30): every name and every definition here may change. The task pages
write a form as a list of phases; the phases are in the section [Game phases](#game-phases).
In a phase they name some things that are not stored, and show some
stored terms under a working name; each is listed here beside the stored name it stands
for. The source file is `data/task_phase_defs.json`.

### Lines of a phase in plain words

| Working name | Stands for | What it asks | In use |
|---|---|---|---|
| <span id="working-goal"></span>`goal` | - | What is the player trying to do in this phase? One line in plain words from the player's side, as the player would say it; where the player is misled or not told, it is what the player believes. Every phase has the line. The line is not a word from a list, and the name `goal` is a working word (provisional, 2026-12-30). | 102 tasks, 570 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="working-uses"></span>`uses` | - | What does this phase take from an earlier phase of the same form? Something the player learned, earned, produced or was given in the earlier phase, without which this phase could not be played as written: the sum earned, the targets memorized, the pairs learned. The line says what is taken, in plain words, and names the earlier phase by its number. A phase that takes nothing from an earlier phase has no line. For now the line is written on a phase `perform_game` only; the names of the other phases say what they work on (provisional, 2026-12-31). | 7 tasks, 9 variations; e.g. <a href="hedtsk_dictator_game.html#variation-earned-vs-windfall-endowment">Earned vs. Windfall Endowment</a> |

### Rules of a phase

<span id="working-what-is-changed"></span>**What about the learned relationship is made different?** Key `what_is_changed`, of the phase <a href="#working-phase-update-expectation">`update_expectation`</a>.

| Working name | Stands for | Definition | In use |
|---|---|---|---|
| <span id="working-what-is-changed-outcome-withheld"></span>`outcome_withheld` | - | The outcome no longer follows the cue or the response. | 1 task, 8 variations; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-differential-fear-conditioning">Differential Fear Conditioning</a> |
| <span id="working-what-is-changed-outcome-worth-less"></span>`outcome_worth_less` | - | The outcome still follows, but it has been made worth less to the player. | 2 tasks, 2 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-devaluation-paradigm">Devaluation Paradigm</a> |
| <span id="working-what-is-changed-outcome-given-freely"></span>`outcome_given_freely` | - | The outcome comes when the cue or the response has not occurred, whether or not the outcome still follows the cue or the response. | 2 tasks, 2 variations; e.g. <a href="hedtsk_instrumental_conditioning.html#variation-contingency-degradation">Contingency Degradation</a> |

<span id="working-tested-on"></span>**Does the test use what the earlier phase used, or new material or new conditions? The line is written only where the stored phase is `transfer`; a test without the line is not said to use the same material (provisional, 2026-12-30).** Key `tested_on`, of the phase <a href="#working-phase-take-test">`take_test`</a>.

| Working name | Stands for | Definition | In use |
|---|---|---|---|
| <span id="working-tested-on-same-material"></span>`same_material` | - | The test uses what was studied or trained, under the conditions of the earlier phase. | not on a task page |
| <span id="working-tested-on-new-material-or-conditions"></span>`new_material_or_conditions` | - | The test uses material that the earlier phase did not use, or the same material under conditions that the earlier phase did not have: new pairings of the trained items, changed displays, the other hand. | 6 tasks, 7 variations; e.g. <a href="hedtsk_contextual_cueing.html#variation-transfer-of-contextual-cueing">Transfer of Contextual Cueing</a> |

| Working name | Stands for | What it asks | In use |
|---|---|---|---|
| <span id="working-retention-interval"></span>`retention_interval` | <a href="#rule-study-then-be-tested-retention-interval">`retention_interval`</a> | How long is it held? A rule of the phase `hold_in_memory` in any game, with the stored answers of the game Study, then be tested (provisional, 2026-12-30). | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_pavlovian_conditioning.html#variation-extinction-recall">Extinction Recall</a> |
| <span id="working-interval-filler"></span>`interval_filler` | <a href="#rule-study-then-be-tested-interval-filler">`interval_filler`</a> | What fills the interval? A rule of the phase `hold_in_memory` in any game, with the stored answers of the game Study, then be tested (provisional, 2026-12-30). | not on a task page |

### Rules under a working name

<span id="working-study-strategy"></span>**What does the player do while studying?** Key `study_strategy`, of the game type <a href="#game-study-then-be-tested">`study_then_be_tested`</a>. It stands for the stored `study_job` (<a href="#rule-study-then-be-tested-study-job">`study_job`</a>).

| Working name | Stands for | Definition | In use |
|---|---|---|---|
| <span id="working-study-strategy-attend-to-item"></span>`attend_to_item` | <a href="#rule-study-then-be-tested-study-job-view">`view`</a> | The player studies the material with no other job. | 18 tasks, 92 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="working-study-strategy-judge-item"></span>`judge_item` | <a href="#rule-study-then-be-tested-study-job-incidental-judgment">`incidental_judgment`</a>, <a href="#rule-study-then-be-tested-study-job-self-reference-judgment">`self_reference_judgment`</a> | The player makes a judgment about each item. | 4 tasks, 11 variations; e.g. <a href="hedtsk_recognition_memory.html#variation-object-mst">Object MST</a> |
| <span id="working-study-strategy-carry-out-item"></span>`carry_out_item` | - | The player acts each item out. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_directed_forgetting.html#variation-directed-forgetting-of-actions-spt">Directed Forgetting of Actions (SPT)</a> |
| <span id="working-study-strategy-generate-item"></span>`generate_item` | - | The player produces each item instead of being given it, as by completing a word from a stem. | 2 tasks, 3 variations; e.g. <a href="hedtsk_operation_span.html#variation-counting-span">Counting Span</a> |

<span id="working-judged-property"></span>**What about the item does the player judge?** Key `judged_property`, of the game type <a href="#game-study-then-be-tested">`study_then_be_tested`</a>.

| Working name | Stands for | Definition | In use |
|---|---|---|---|
| <span id="working-judged-property-item-category"></span>`item_category` | - | Which of two or more given kinds the item belongs to, by what the item means: indoor or outdoor; positive, negative or neutral. | 2 tasks, 2 variations; e.g. <a href="hedtsk_source_memory.html#variation-encoding-task-source-monitoring">Encoding Task Source Monitoring</a> |
| <span id="working-judged-property-item-sensory-feature"></span>`item_sensory_feature` | - | A feature of the item that the senses take in, whatever the item means: how the item looks, sounds or feels. | 2 tasks, 2 variations; e.g. <a href="hedtsk_source_memory.html#variation-encoding-task-source-monitoring">Encoding Task Source Monitoring</a> |
| <span id="working-judged-property-item-applies-to-self"></span>`item_applies_to_self` | <a href="#rule-study-then-be-tested-study-job-self-reference-judgment">`self_reference_judgment`</a> | Whether the item is true of the player. | 1 task, 4 variations; one task only; e.g. <a href="hedtsk_self_referential_encoding.html#variation-trait-adjective-self-reference">Trait-Adjective Self-Reference</a> |
| <span id="working-judged-property-item-applies-to-others"></span>`item_applies_to_others` | - | Whether the item is true of another person or of other people named in the question. | 1 task, 2 variations; one task only; e.g. <a href="hedtsk_self_referential_encoding.html#variation-trait-adjective-self-reference">Trait-Adjective Self-Reference</a> |
| <span id="working-judged-property-relation-between-items"></span>`relation_between_items` | - | How the items presented together relate to each other. | 1 task, 1 variation; one task only; e.g. <a href="hedtsk_paired_associates_learning.html#variation-incidental-vs-intentional-encoding">Incidental vs. Intentional Encoding</a> |

| Working name | Stands for | What it asks | In use |
|---|---|---|---|
| <span id="working-asks"></span>`asks` | <a href="#rule-respond-based-on-rules-rule-asks">`rule_asks`</a> | What does the rule ask about each stimulus? The label `asks` is a working word and is not settled (provisional, 2026-12-30). | 43 tasks, 271 variations; e.g. <a href="hedtsk_affective_stimulus_rating.html#variation-iaps-picture-rating-sam">IAPS Picture Rating (SAM)</a> |
| <span id="working-regulation-strategy"></span>`regulation_strategy` | <a href="#rule-regulate-own-state-method">`method`</a> | By what method is the player told to change the state? | 1 task, 5 variations; one task only; e.g. <a href="hedtsk_emotion_regulation.html#variation-cognitive-reappraisal">Cognitive Reappraisal</a> |

### Facets under a working name

<span id="working-material-batch"></span>**How much of the material comes to the player in one presentation?** Key `material_batch`, of the game type <a href="#game-study-then-be-tested">`study_then_be_tested`</a>. It stands for the stored `studied_material` (<a href="#rule-study-then-be-tested-studied-material">`studied_material`</a>).

| Working name | Stands for | Definition | In use |
|---|---|---|---|
| <span id="working-material-batch-single-items"></span>`single_items` | <a href="#rule-study-then-be-tested-studied-material-items">`items`</a>, <a href="#rule-study-then-be-tested-studied-material-sequence-order">`sequence_order`</a>, <a href="#rule-study-then-be-tested-studied-material-items-with-context">`items_with_context`</a> | One item. | 14 tasks, 76 variations; e.g. <a href="hedtsk_artificial_grammar_learning.html#variation-letter-string-agl">Letter-String AGL</a> |
| <span id="working-material-batch-paired-items"></span>`paired_items` | <a href="#rule-study-then-be-tested-studied-material-pairs">`pairs`</a> | Two items that come together and are presented as a pair. | 6 tasks, 22 variations; e.g. <a href="hedtsk_recognition_memory.html#variation-associative-recognition">Associative Recognition</a> |
| <span id="working-material-batch-several-items"></span>`several_items` | <a href="#rule-study-then-be-tested-studied-material-sample-array">`sample_array`</a> | Multiple items in any layout. | 3 tasks, 10 variations; e.g. <a href="hedtsk_change_detection.html#variation-color-square-change-detection">Color Square Change Detection</a> |
| <span id="working-material-batch-continuous-episode"></span>`continuous_episode` | <a href="#rule-study-then-be-tested-studied-material-continuous-episode">`continuous_episode`</a> | A whole story, talk or film. | not on a task page |

| Working name | Stands for | What it asks | In use |
|---|---|---|---|
| <span id="working-sensory-presentation"></span>`sensory_presentation` | <a href="#facet-stimulus-modality">`stimulus_modality`</a> | Which sense does the stimulus reach? Each answer is the stored value with `_presentation` added. | 102 tasks, 559 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="working-presented-material"></span>`presented_material` | <a href="#facet-stimulus-type">`stimulus_type`</a> | What is the stimulus made of? | 101 tasks, 555 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
| <span id="working-io-device"></span>`io_device` | <a href="#facet-task-io-device">`task_io_device`</a> | What equipment delivers the task and collects the response? | 102 tasks, 546 variations; e.g. <a href="hedtsk_affective_picture_viewing.html#variation-iaps-picture-viewing">IAPS Picture Viewing</a> |
