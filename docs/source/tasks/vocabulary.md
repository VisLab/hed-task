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

## Game types

| Game type | Name | What the player does | Boundary |
|---|---|---|---|
| <span id="game-respond-to-rule"></span>`respond_to_rule` | Respond under a rule | A stimulus appears; the player applies a rule they were given and responds. | The answer depends only on the stimulus in front of the player and the rule, not on material studied earlier. |
| <span id="game-study-then-test"></span>`study_then_test` | Study, then be tested | The player takes material in, holds it over an interval, then shows what they kept. | There is material to keep and a later test of it, even when the interval is a second. |
| <span id="game-recall-from-life"></span>`recall_from_life` | Recall from life | The player is given a cue and asked to remember an event or a fact from their own life; what they recall is described and scored, or held in mind while the recording runs. | The player remembers something from their own life, not something the experimenter gave them to learn. If the experimenter presented the material, even days earlier, the game is Study, then be tested. The answer is about the past; if the player is asked how they are right now, the game is Assess your own state. The player is asked to remember, not to imagine; if the player is asked to picture a future event or a fictitious one, the game is Imagine performing an action. |
| <span id="game-choose-for-payoff"></span>`choose_for_payoff` | Choose for a payoff | The player picks an option, sees what it pays or whether it was right, and picks again. | No option is correct by instruction; the options differ in what they pay. |
| <span id="game-play-economic-game"></span>`play_economic_game` | Play an economic game | Each player makes a move, and the moves set what each player gets. | The other player, real or said to be real, has an outcome of their own at stake; a player who cannot answer the move, as the receiver in the Dictator Game, still has one. What is at stake may be money, points or a bare win. If the players settle one shared result and no player has an outcome of their own, the game is Decide together. What is measured is the move a player chooses. A contest of skill, where the better performance wins, is its ordinary game with its motivators, not this game, even when the opponents act on each other. |
| <span id="game-decide-together"></span>`decide_together` | Decide together | Two or more players settle one answer, choice or product between them by exchanging proposals, in talk or by signals. | No player has an outcome of their own: the result belongs to all of them, and what the result is, is settled in the exchange. If each player's part is fixed beforehand by a score, a beat or a rule and the others only set the timing, the game is Make a movement. If the moves set a separate outcome for each player, the game is Play an economic game. A person who does not act back is material, not a partner. A task with content of its own that is answered jointly, such as a list a group recalls together, keeps its own game as the main game and has Decide together as a combined game. |
| <span id="game-solve-problem"></span>`solve_problem` | Solve a puzzle | The player works out an answer or a sequence of moves. | The answer has to be worked out; it cannot be read off the stimulus by a rule. |
| <span id="game-produce-movement"></span>`produce_movement` | Make a movement | The player carries out or learns a movement pattern. | The movement is the point of the task, not a way to express a choice: the movement, or the brain activity that goes with it, is what is measured. |
| <span id="game-imagine-action"></span>`imagine_action` | Imagine performing an action | On a cue, the player imagines performing an action - moving, speaking, or picturing a scene or an event - and makes no movement or sound. | The player imagines the action and makes no movement or sound; if the movement is really made, the game is Make a movement. The player imagines and does not work anything out; working out a sum or a count in the head is calculating, not imagining, and the game is Solve a puzzle. The player usually imagines on a cue each time. Imagining that is kept up through a whole recording from one instruction, with no cue for each act, such as singing a song silently, is still Imagine performing an action; Hold a state covers only rest and fixation, where the player is given nothing to imagine or to attend to. If the player is asked to describe or rate what the player imagined, the game is still Imagine performing an action, and the description or rating is recorded as an extra answer. |
| <span id="game-experience-passively"></span>`experience_passively` | Experience passively | The player takes in what is presented without making a conscious judgment or choice about it; the player's reaction is measured rather than reported by the player. | No conscious judgment or choice about what is presented is asked while it runs, and no answer is scored against a correct one as a main measure. A report that was not announced may follow. When the player is told in advance that a judgment or report will be asked, at the end or on each item, the game is not Experience passively. One case is left out of that rule: a rating asked only after a block or a run, about the block as a whole, with nothing asked item by item (the average pain of the stimuli of a block, how focused the player was), is an extra answer, and the game is still Experience passively. A second job done meanwhile is a combined game. |
| <span id="game-undergo-conditioning"></span>`undergo_conditioning` | Undergo conditioning | The player is given a cue or a setting that is followed, time after time, by a pleasant or unpleasant event such as food or a shock, and comes to react to the cue as a sign that the event is coming; that reaction is measured rather than reported by the player. | The event comes whatever the player does. If the player can act to get the event or to avoid the event, the game is Choose for a payoff. There is always a cue or a setting that goes with the event; an event given with no cue is not this game. If the player is also asked for a rating, such as how likely the event is, the game is still Undergo conditioning, and the rating is recorded as an extra answer. |
| <span id="game-navigate"></span>`navigate` | Find the way | The player moves through a space to reach a goal. | The path through the space is the measure. |
| <span id="game-keep-control"></span>`keep_control` | Keep control | The player acts all the time to keep something on course or out of trouble, or to bring it to a target - a vehicle, a cursor, their own balance - as conditions change. | While control lasts the player acts without a break: what the player must do next comes from how things stand now, and the measure is how well control is kept, how the player reacts when it is disturbed, or whether a target is reached. The run may be unbroken or divided into trials. If there is a place to reach and the path is the measure it is Find the way; if a set movement is carried out or learned it is Make a movement; if each stimulus calls for one response under a rule it is Respond under a rule. The control is exercised by motor action; if something on a screen is driven by imagining, with no movement, it is Imagine performing an action. If the player plays a fast game or sport with several jobs going together, the game is Play an action game or sport. |
| <span id="game-play-action-game"></span>`play_action_game` | Play an action game or sport | The player plays a fast game or sport in which things happen without a break and the player must see, decide and act at once: steering a character while hitting and avoiding things in a video game, or returning the ball in a racket sport. | Several jobs go on together, and the player chooses what to do from moment to moment. What is recorded is the play as a whole or events in it, such as a hit, a kill or a win. The game may be a commercial one or one built for a study. It may be played in a laboratory or where it is ordinarily played, with a wearable recorder; the place does not change the game. If the player keeps one thing on course and that is the measure, the game is Keep control. A game of moves taken in turn, where the choice of move is the measure, is Play an economic game. A slow game of thought, such as chess, is not this game. |
| <span id="game-assess-own-state"></span>`assess_own_state` | Assess your own state | The player assesses how they are at this moment - what they feel or experience - and reports that state. | The answer is about the player's state now and cannot be checked against a correct value. Recalling one's life, judging when or how long something was, sensing a bodily signal that is recorded, and giving an opinion of an item are other games. |
| <span id="game-regulate-own-state"></span>`regulate_own_state` | Regulate your own state | The player is told to change a state of their own - to make a feeling weaker or stronger, or to hide the feeling - by a method the experimenter names, usually while something that causes the feeling is presented; the state that results is rated by the player or measured. | The player is told to change a state of their own; if the player is asked only to look or to listen, the game is Experience passively. Trials on which the player is asked only to look, mixed in for comparison, are part of the same game. The player changes the state and does not only watch the state; if the player is asked to keep attention on their own body or mind, the game is Monitor yourself. If the player is asked to rate the state afterwards, the game is still Regulate your own state, and the rating is recorded as an extra answer. |
| <span id="game-answer-questionnaire"></span>`answer_questionnaire` | Answer a questionnaire | The player is given a set questionnaire - about themselves, another person, the task or a topic - and answers each item in the fixed format of the questionnaire, with no time pressure and no answer that is correct. | The items belong to a set questionnaire and are answered as one block at the player's own pace; if the items are stimuli presented as trials of the experiment, such as faces rated one by one, the game is Respond under a rule. No item has a correct answer; a test with correct answers is not a questionnaire. A single rating asked during another game is not a questionnaire; that rating is recorded as an extra answer of the other game. |
| <span id="game-hold-state"></span>`hold_state` | Hold a state | The player keeps a bodily or mental state as instructed while the recording runs. | Nothing is presented that calls for a response and nothing is reported; holding the instructed state is the whole job (rest, fixation). Nothing is said about where to keep attention; if the player is told to keep attention on the breath, a feeling or their own thoughts, the game is Monitor yourself. A state that takes its own course with no instruction, such as sleep, is Be observed. |
| <span id="game-monitor-self"></span>`monitor_self` | Monitor yourself | The player keeps their attention on something going on in themselves - the breath, the heartbeat, a feeling, or whatever thoughts arise - and brings attention back whenever the mind wanders. The player may be asked for an answer about what the player sensed, such as a count of heartbeats, or may be asked for nothing. | The player attends to a signal of their own body or mind, not to something the experimenter presents. If the player is asked to attend to tones or pictures and to give no answer, the game is Experience passively; if the player is asked to count or judge tones or pictures, the game is Respond under a rule. An answer about the signal may be asked or not; counting one's own heartbeats and reporting the count is still Monitor yourself. The player is told where to keep their attention; if nothing is said about attention, as in rest, the game is Hold a state. If the player is asked only to say how the player feels at this moment, with no signal to keep attention on, the game is Assess your own state. If the player is asked for a rating after the block, such as how well the player kept their attention, the game is still Monitor yourself, and the rating is recorded as an extra answer. |
| <span id="game-be-observed"></span>`be_observed` | Be observed | The player is given nothing to do and nothing is presented; their state takes its own course while the recording runs, and what happened is labelled afterwards by an observer or from the record. | No instruction to keep a state (that is Hold a state) and no stimulus delivered (that is Experience passively). Sleep, seizure monitoring, intensive care, anesthesia without stimulation, and recordings of daily life fall here. |

## Game rules

Each game type has its own rules. A rule a task does not state takes its default; a
task states a rule only to give another answer. 4 game types have no rules: Find the way, Assess your own state, Hold a state, Be observed.

### Respond under a rule

Rules of the game type `respond_to_rule`.

<span id="rule-respond-to-rule-competitor"></span>**What competes with the correct response?** Rule `competitor`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-competitor-none"></span>`none` | Nothing competes with the correct response. |
| <span id="rule-respond-to-rule-competitor-neighbouring-items"></span>`neighbouring_items` | Items next to the target call for a different response (the flankers of a flanker display). |
| <span id="rule-respond-to-rule-competitor-irrelevant-dimension"></span>`irrelevant_dimension` | Another feature of the same item, which the player must ignore, calls for a different response (the word in Stroop). |
| <span id="rule-respond-to-rule-competitor-distractor"></span>`distractor` | Something in or beside the item, which the player must ignore, calls for none of the responses but can draw attention away (the threat word in the emotional Stroop). |
| <span id="rule-respond-to-rule-competitor-noise-or-mask"></span>`noise_or_mask` | Noise or a mask degrades the target. |
| <span id="rule-respond-to-rule-competitor-preceding-prime"></span>`preceding_prime` | An item shown just before the target favours one response. |
| <span id="rule-respond-to-rule-competitor-preceding-distractor"></span>`preceding_distractor` | An item shown just before the target, which the player must ignore, calls for none of the responses but can draw attention away (a masked threat word). |
| <span id="rule-respond-to-rule-competitor-previous-rule"></span>`previous_rule` | The rule that was in force a moment ago still favours its own response. |
| <span id="rule-respond-to-rule-competitor-salient-distractor"></span>`salient_distractor` | An item elsewhere in the display, as conspicuous as the target, calls for a different response (the square of the other colour in a search display with two colour singletons). Items next to the target are `neighbouring_items`; an item that calls for none of the responses is `distractor`. |

<span id="rule-respond-to-rule-cue"></span>**Does a cue come before the target?** Rule `cue`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-cue-none"></span>`none` | No cue comes before the target. |
| <span id="rule-respond-to-rule-cue-location-cue"></span>`location_cue` | A cue says where the target will appear. |
| <span id="rule-respond-to-rule-cue-incentive-cue"></span>`incentive_cue` | A cue says what can be won or lost on the trial. |
| <span id="rule-respond-to-rule-cue-rule-cue"></span>`rule_cue` | A cue says which rule to apply. |
| <span id="rule-respond-to-rule-cue-alerting-cue"></span>`alerting_cue` | A cue says only that the target is about to appear. |
| <span id="rule-respond-to-rule-cue-demand-probability-cue"></span>`demand_probability_cue` | A cue says how likely it is that the player will have to respond or to hold back. |
| <span id="rule-respond-to-rule-cue-feature-cue"></span>`feature_cue` | A cue gives a feature of the coming target, such as its color or shape. |

<span id="rule-respond-to-rule-reference"></span>**Is something held in mind to compare against?** Rule `reference`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-reference-none"></span>`none` | The response depends on the present stimulus alone. |
| <span id="rule-respond-to-rule-reference-held-in-mind"></span>`held_in_mind` | The stimulus is compared with something the player keeps in memory, such as the item n steps back. |

<span id="rule-respond-to-rule-response-demand"></span>**Must the player ever hold back?** Rule `response_demand`, default `always_respond`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-response-demand-always-respond"></span>`always_respond` | The player responds on every trial. |
| <span id="rule-respond-to-rule-response-demand-withhold-on-some"></span>`withhold_on_some` | The player makes no response on some trials (no-go trials). |
| <span id="rule-respond-to-rule-response-demand-cancel-on-signal"></span>`cancel_on_signal` | The player stops a response already under way when a signal comes. |
| <span id="rule-respond-to-rule-response-demand-covert-response"></span>`covert_response` | The player makes no overt response to any single item: the items are counted silently or only attended, and a report, if any, comes once after the stream or block. Withholding a press on no-go trials while pressing on go trials is `withhold_on_some`. |
| <span id="rule-respond-to-rule-response-demand-respond-opposite"></span>`respond_opposite` | The player responds away from the stimulus, such as looking to the side opposite it. |

<span id="rule-respond-to-rule-rule-asks"></span>**What does the rule ask about each stimulus?** Rule `rule_asks`, default `classify`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-rule-asks-classify"></span>`classify` | Say which category or feature the stimulus has. |
| <span id="rule-respond-to-rule-rule-asks-detect"></span>`detect` | Say whether a target is there. |
| <span id="rule-respond-to-rule-rule-asks-compare"></span>`compare` | Say whether the stimulus matches a reference or an earlier item. |
| <span id="rule-respond-to-rule-rule-asks-localize"></span>`localize` | Say where the stimulus is. |
| <span id="rule-respond-to-rule-rule-asks-generate"></span>`generate` | Produce an associated item, such as a verb for a noun. |
| <span id="rule-respond-to-rule-rule-asks-identify"></span>`identify` | Say which one the stimulus is, by name. |
| <span id="rule-respond-to-rule-rule-asks-count"></span>`count` | Say how many there are. |
| <span id="rule-respond-to-rule-rule-asks-estimate"></span>`estimate` | Say how much, how long or when: judge a magnitude of what was presented, such as a duration, a time, a likelihood or how visible a target was. The answer may be given on a continuous scale, as a number, in ordered steps, or by reproducing the magnitude. |
| <span id="rule-respond-to-rule-rule-asks-evaluate"></span>`evaluate` | Give an opinion of the item or items, for which no answer is correct: how much an item is liked, how attractive, how acceptable. The opinion may be given on a scale, as yes or no, or by picking or ranking the preferred items among those presented. |
| <span id="rule-respond-to-rule-rule-asks-describe"></span>`describe` | Give an account of what the stimulus shows or what happened in it, with no categories given and no single correct answer; the account is scored for what it contains, such as how often moving shapes are given intentions. Picking which given category fits is classify; naming the item is identify. |

<span id="rule-respond-to-rule-rule-source"></span>**Where does the rule come from?** Rule `rule_source`, default `instructed`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-rule-source-instructed"></span>`instructed` | The player is told the rule. |
| <span id="rule-respond-to-rule-rule-source-hidden-regularity"></span>`hidden_regularity` | A sequence or layout repeats and the player is not told. |
| <span id="rule-respond-to-rule-rule-source-chosen-by-player"></span>`chosen_by_player` | The player, alone or with partners, makes up the rule. |

<span id="rule-respond-to-rule-rule-stability"></span>**Does the rule change during play?** Rule `rule_stability`, default `fixed`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-rule-stability-fixed"></span>`fixed` | The rule stays the same throughout. |
| <span id="rule-respond-to-rule-rule-stability-changes-by-block"></span>`changes_by_block` | The rule is the same within a block and changes between blocks; an instruction before the block says which rule applies. |
| <span id="rule-respond-to-rule-rule-stability-shifts-unsignalled"></span>`shifts_unsignalled` | The rule changes without warning and the player finds out from feedback. |
| <span id="rule-respond-to-rule-rule-stability-switches-on-cue"></span>`switches_on_cue` | The rule changes and a cue says which rule applies. |

<span id="rule-respond-to-rule-temporal-structure"></span>**How is play laid out in time?** Rule `temporal_structure`, default `discrete_trials`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-temporal-structure-discrete-trials"></span>`discrete_trials` | One trial at a time, each with its own start and end, whether or not there is a pause between them. |
| <span id="rule-respond-to-rule-temporal-structure-continuous"></span>`continuous` | The stimulus runs continuously with no trial boundaries (tracking, drawing through a display). |
| <span id="rule-respond-to-rule-temporal-structure-rapid-stream"></span>`rapid_stream` | Items follow one another rapidly, at one place or several, faster than one response per item. |

<span id="rule-respond-to-rule-target-stimulus-rate"></span>**How often does the target stimulus, the stimulus that calls for the main response, occur?** Rule `target_stimulus_rate`, default `frequent`.

| Value | Definition |
|---|---|
| <span id="rule-respond-to-rule-target-stimulus-rate-frequent"></span>`frequent` | The target stimulus occurs on most or all trials, or makes up most of a stream. |
| <span id="rule-respond-to-rule-target-stimulus-rate-balanced"></span>`balanced` | The target stimulus occurs on roughly half of the trials or events: neither the usual case nor the exception. |
| <span id="rule-respond-to-rule-target-stimulus-rate-rare"></span>`rare` | The target stimulus occurs on a minority of trials, or now and then in a stream (Oddball, Continuous Performance). |

### Study, then be tested

Rules of the game type `study_then_test`.

<span id="rule-study-then-test-cycles"></span>**How many study-test rounds?** Rule `cycles`, default `one`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-cycles-one"></span>`one` | Each set of material is studied once, however many sets there are. It may be tested more than once without being studied again, as in a final recall of all the lists of a session. |
| <span id="rule-study-then-test-cycles-learn-to-criterion"></span>`learn_to_criterion` | Study and test repeat until the player reaches a set level of performance. |
| <span id="rule-study-then-test-cycles-repeated-lists"></span>`repeated_lists` | The same material is studied and tested again over several rounds. |

<span id="rule-study-then-test-interval-filler"></span>**What fills the interval?** Rule `interval_filler`, default `nothing`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-interval-filler-nothing"></span>`nothing` | The interval between study and test is unfilled. |
| <span id="rule-study-then-test-interval-filler-distraction"></span>`distraction` | An unrelated job fills the interval. |
| <span id="rule-study-then-test-interval-filler-interference-list"></span>`interference_list` | Another list to learn fills the interval. |
| <span id="rule-study-then-test-interval-filler-sleep"></span>`sleep` | The participant sleeps during the interval between study and test. |

<span id="rule-study-then-test-study-and-test"></span>**Are study and test separate?** Rule `study_and_test`, default `separate`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-study-and-test-separate"></span>`separate` | Study comes first and the test follows. |
| <span id="rule-study-then-test-study-and-test-merged"></span>`merged` | Each item is both a test of earlier items and new material to keep (continuous recognition). |

<span id="rule-study-then-test-retention-interval"></span>**How long is it held?** Rule `retention_interval`, default `minutes`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-retention-interval-minutes"></span>`minutes` | The material is held for minutes. |
| <span id="rule-study-then-test-retention-interval-seconds"></span>`seconds` | The material is held for seconds. |
| <span id="rule-study-then-test-retention-interval-hours-or-days"></span>`hours_or_days` | The material is held for hours or days. |

<span id="rule-study-then-test-studied-material"></span>**What is studied?** Rule `studied_material`, default `items`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-studied-material-items"></span>`items` | Single items, such as words or pictures. |
| <span id="rule-study-then-test-studied-material-pairs"></span>`pairs` | Pairs of items to be linked. |
| <span id="rule-study-then-test-studied-material-sequence-order"></span>`sequence_order` | A sequence whose order must be kept. |
| <span id="rule-study-then-test-studied-material-items-with-context"></span>`items_with_context` | Items together with where or how each was presented. |
| <span id="rule-study-then-test-studied-material-continuous-episode"></span>`continuous_episode` | One continuous story, talk or film, taken in as a whole. Words, pictures or sentences presented one at a time are `items`. |
| <span id="rule-study-then-test-studied-material-sample-array"></span>`sample_array` | A display of several items at their places, held as a whole to be compared with a later display. |

<span id="rule-study-then-test-study-instruction"></span>**What is the player told to remember?** Rule `study_instruction`, default `remember_all`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-study-instruction-remember-all"></span>`remember_all` | The player is told to remember everything presented. |
| <span id="rule-study-then-test-study-instruction-remember-or-forget-by-cue"></span>`remember_or_forget_by_cue` | A cue after each item or list says whether to remember it or forget it. |
| <span id="rule-study-then-test-study-instruction-remember-cued-subset"></span>`remember_cued_subset` | A cue given before or with the material says which part of the material to take in and remember - by place, by a feature or by source - and the rest is to be ignored. A cue after an item that says whether to remember or forget that item is `remember_or_forget_by_cue`. |

<span id="rule-study-then-test-study-job"></span>**What does the player do while studying?** Rule `study_job`, default `view`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-study-job-view"></span>`view` | The player studies the material with no other job. |
| <span id="rule-study-then-test-study-job-incidental-judgment"></span>`incidental_judgment` | The player makes a judgment about each item, not knowing a test is coming. |
| <span id="rule-study-then-test-study-job-self-reference-judgment"></span>`self_reference_judgment` | The player judges whether each item describes themselves. |

<span id="rule-study-then-test-test-form"></span>**What form does the test take?** Rule `test_form`, default `cued_recall`.

| Value | Definition |
|---|---|
| <span id="rule-study-then-test-test-form-cued-recall"></span>`cued_recall` | Recall given a cue, such as one member of a studied pair. |
| <span id="rule-study-then-test-test-form-forced-choice"></span>`forced_choice` | Pick the studied item from a set of alternatives. |
| <span id="rule-study-then-test-test-form-free-recall"></span>`free_recall` | Recall as much as possible, in any order. |
| <span id="rule-study-then-test-test-form-serial-recall"></span>`serial_recall` | Recall in the order of presentation. |
| <span id="rule-study-then-test-test-form-old-new"></span>`old_new` | Say whether each item was studied. |
| <span id="rule-study-then-test-test-form-old-new-remember-know"></span>`old_new_remember_know` | Say whether each item was studied and, if so, whether it is remembered or only known. |
| <span id="rule-study-then-test-test-form-same-changed"></span>`same_changed` | Say whether a display is the same as the one studied or has changed. |
| <span id="rule-study-then-test-test-form-source-attribution"></span>`source_attribution` | Say where or how each item was studied. |
| <span id="rule-study-then-test-test-form-content-question"></span>`content_question` | Answer a question about the content of the material: what happened, what was said, who did what. The answer may be open, yes or no, or picked from alternatives. Picking the studied item from a set is `forced_choice`, and saying whether an item was studied is `old_new`. |
| <span id="rule-study-then-test-test-form-externalized-free-recall"></span>`externalized_free_recall` | Free recall in which the player says every word that comes to mind, including words the player believes to be wrong. |

### Recall from life

Rules of the game type `recall_from_life`.

<span id="rule-recall-from-life-what-is-recalled"></span>**What is the player asked to remember?** Rule `what_is_recalled`, default `event`.

| Value | Definition |
|---|---|
| <span id="rule-recall-from-life-what-is-recalled-event"></span>`event` | An event of the player's own life. |
| <span id="rule-recall-from-life-what-is-recalled-fact"></span>`fact` | A fact about the player's own life, such as a name or an address. |
| <span id="rule-recall-from-life-what-is-recalled-event-or-fact"></span>`event_or_fact` | Events and facts are both asked for. |

<span id="rule-recall-from-life-specific-event"></span>**Must the memory be of one particular event?** Rule `specific_event`, default `not_required`.

| Value | Definition |
|---|---|
| <span id="rule-recall-from-life-specific-event-not-required"></span>`not_required` | Any memory the cue brings to mind is accepted. |
| <span id="rule-recall-from-life-specific-event-required"></span>`required` | The player is told that the memory must be of one event at a particular time and place. |

### Choose for a payoff

Rules of the game type `choose_for_payoff`.

<span id="rule-choose-for-payoff-contingency-cue"></span>**Does a cue say which payoffs are in force?** Rule `contingency_cue`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-choose-for-payoff-contingency-cue-none"></span>`none` | No cue says which payoffs are in force. |
| <span id="rule-choose-for-payoff-contingency-cue-per-trial-cue"></span>`per_trial_cue` | A cue on each trial says which payoffs are in force. |
| <span id="rule-choose-for-payoff-contingency-cue-change-signal"></span>`change_signal` | A signal says that what pays has just changed, but not what it changed to. |

<span id="rule-choose-for-payoff-contingency-stability"></span>**Does what pays change?** Rule `contingency_stability`, default `fixed`.

| Value | Definition |
|---|---|
| <span id="rule-choose-for-payoff-contingency-stability-fixed"></span>`fixed` | What each option pays stays the same throughout. |
| <span id="rule-choose-for-payoff-contingency-stability-drifting"></span>`drifting` | What each option pays changes gradually. |
| <span id="rule-choose-for-payoff-contingency-stability-reversal"></span>`reversal` | What the options pay is swapped at some point, without warning. |
| <span id="rule-choose-for-payoff-contingency-stability-rule-shift"></span>`rule_shift` | What decides which option is right moves to another feature of the stimulus, without warning. |

<span id="rule-choose-for-payoff-option-set"></span>**What are the options?** Rule `option_set`, default `k_hidden_outcome`.

| Value | Definition |
|---|---|
| <span id="rule-choose-for-payoff-option-set-k-hidden-outcome"></span>`k_hidden_outcome` | Several options whose payoffs are learned by trying them (decks, arms). |
| <span id="rule-choose-for-payoff-option-set-stimulus-pairs"></span>`stimulus_pairs` | Pairs of symbols whose values are learned. |
| <span id="rule-choose-for-payoff-option-set-two-described"></span>`two_described` | Two options whose payoffs are stated. |
| <span id="rule-choose-for-payoff-option-set-one-option-with-stop"></span>`one_option_with_stop` | One option to keep taking until the player chooses to stop (pumping a balloon). |
| <span id="rule-choose-for-payoff-option-set-two-stage"></span>`two_stage` | A first choice leads, with fixed probabilities, to one of several second-stage choices, and only the second choice pays; the value of the first depends on where it usually leads. |
| <span id="rule-choose-for-payoff-option-set-stimulus-dependent"></span>`stimulus_dependent` | Which option is right depends on the stimulus shown on the trial (the card's color, shape or number; the category of the stimulus). |
| <span id="rule-choose-for-payoff-option-set-equivalent-options"></span>`equivalent_options` | Two or more options whose outcomes are hidden until one is chosen and come from one schedule whichever is chosen, so that no option can be learned to pay more (doors, balloons or cards to guess). Options whose payoffs differ and are learned are `k_hidden_outcome`. |

<span id="rule-choose-for-payoff-outcome-knowledge"></span>**How does the player learn what pays?** Rule `outcome_knowledge`, default `experienced`.

| Value | Definition |
|---|---|
| <span id="rule-choose-for-payoff-outcome-knowledge-experienced"></span>`experienced` | The player learns what an option pays by choosing it and seeing the outcome. |
| <span id="rule-choose-for-payoff-outcome-knowledge-described"></span>`described` | The player is told what each option pays before choosing. |
| <span id="rule-choose-for-payoff-outcome-knowledge-described-and-experienced"></span>`described_and_experienced` | The player is told part of what decides the payoffs (the amounts, or how options lead to outcomes) and learns the rest by choosing. |

<span id="rule-choose-for-payoff-tradeoff"></span>**What is traded against what?** Rule `tradeoff`, default `amount_vs_risk`.

| Value | Definition |
|---|---|
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-risk"></span>`amount_vs_risk` | A bigger reward against a bigger risk of loss. |
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-effort"></span>`amount_vs_effort` | A bigger reward against more effort. |
| <span id="rule-choose-for-payoff-tradeoff-explore-vs-exploit"></span>`explore_vs_exploit` | Trying other options against staying with the best known one, where values must be tracked. |
| <span id="rule-choose-for-payoff-tradeoff-probability-learning"></span>`probability_learning` | Learning which option pays most often. |
| <span id="rule-choose-for-payoff-tradeoff-amount-vs-delay"></span>`amount_vs_delay` | A bigger reward against a longer wait. |
| <span id="rule-choose-for-payoff-tradeoff-rule-learning"></span>`rule_learning` | Finding out from feedback which features of the stimulus decide which option is right. |
| <span id="rule-choose-for-payoff-tradeoff-none"></span>`none` | Nothing is traded: the outcome does not depend on which option is chosen, and the design sets the outcome by a schedule (guessing which door hides the prize). |

### Play an economic game

Rules of the game type `play_economic_game`.

<span id="rule-play-economic-game-exit-option"></span>**Can a player opt out?** Rule `exit_option`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-exit-option-none"></span>`none` | The player cannot leave the game. |
| <span id="rule-play-economic-game-exit-option-available"></span>`available` | The player can leave the game, usually at a cost, without the other player learning of it. |

<span id="rule-play-economic-game-move-order"></span>**In what order?** Rule `move_order`, default `sequential`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-move-order-sequential"></span>`sequential` | The players move in turn and the second sees the first move. |
| <span id="rule-play-economic-game-move-order-simultaneous"></span>`simultaneous` | The players move at the same time, without seeing the other's move. |

<span id="rule-play-economic-game-other-player-move"></span>**What does the other player decide?** Rule `other_player_move`, default `same_choice`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-other-player-move-same-choice"></span>`same_choice` | The other player makes the same kind of move as the first: cooperate or defect, an amount to give or to return, a hand in Rock-Paper-Scissors. |
| <span id="rule-play-economic-game-other-player-move-accept-or-reject"></span>`accept_or_reject` | The other player accepts or rejects the first player's proposal; a rejection leaves both with nothing. |
| <span id="rule-play-economic-game-other-player-move-none"></span>`none` | The other player only receives and makes no move. |

<span id="rule-play-economic-game-partner"></span>**Who is the other player?** Rule `partner`, default `human`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-partner-human"></span>`human` | A person, real or said to be real. |
| <span id="rule-play-economic-game-partner-computer"></span>`computer` | A computer, known by the player to be one. |
| <span id="rule-play-economic-game-partner-group"></span>`group` | A group of people. |

<span id="rule-play-economic-game-players-acting"></span>**Who makes a move?** Rule `players_acting`, default `both`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-players-acting-both"></span>`both` | Two players. |
| <span id="rule-play-economic-game-players-acting-several"></span>`several` | More than two players. |

<span id="rule-play-economic-game-repetition"></span>**Is the game played once or repeatedly?** Rule `repetition`, default `one_shot`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-repetition-one-shot"></span>`one_shot` | The game is played once with a given partner. |
| <span id="rule-play-economic-game-repetition-iterated"></span>`iterated` | The game is played repeatedly with the same partner. |

<span id="rule-play-economic-game-transfer-transformation"></span>**Is what is sent changed on the way?** Rule `transfer_transformation`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-play-economic-game-transfer-transformation-none"></span>`none` | What one player sends is what the other receives. |
| <span id="rule-play-economic-game-transfer-transformation-multiplied"></span>`multiplied` | What one player sends is multiplied before the other receives it. |

### Decide together

Rules of the game type `decide_together`.

<span id="rule-decide-together-exchange"></span>**How do the players exchange proposals?** Rule `exchange`, default `free_talk`.

| Value | Definition |
|---|---|
| <span id="rule-decide-together-exchange-free-talk"></span>`free_talk` | The players talk freely. |
| <span id="rule-decide-together-exchange-signals-only"></span>`signals_only` | The players exchange gestures, marks or moves on a shared display, without talking. |

<span id="rule-decide-together-settled-by"></span>**How is the result settled?** Rule `settled_by`, default `all_approve`.

| Value | Definition |
|---|---|
| <span id="rule-decide-together-settled-by-all-approve"></span>`all_approve` | Every player must accept the result. |
| <span id="rule-decide-together-settled-by-one-decides"></span>`one_decides` | One player gives the result after the exchange. |

<span id="rule-decide-together-correct-result"></span>**Is there a correct result?** Rule `correct_result`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-decide-together-correct-result-none"></span>`none` | Any result the players accept is valid. |
| <span id="rule-decide-together-correct-result-exists"></span>`exists` | The result can be right or wrong, as in a joint judgment of a stimulus or a joint solution of a problem. |

<span id="rule-decide-together-partner"></span>**Who are the other players?** Rule `partner`, default `human`.

| Value | Definition |
|---|---|
| <span id="rule-decide-together-partner-human"></span>`human` | A person, real or said to be real. |
| <span id="rule-decide-together-partner-computer"></span>`computer` | A computer, known by the player to be one. |
| <span id="rule-decide-together-partner-group"></span>`group` | A group of people. |

### Solve a puzzle

Rules of the game type `solve_problem`.

<span id="rule-solve-problem-what-is-produced"></span>**What does the player produce?** Rule `what_is_produced`, default `one_answer`.

| Value | Definition |
|---|---|
| <span id="rule-solve-problem-what-is-produced-one-answer"></span>`one_answer` | One answer per problem: the word that links three words, the result of a sum, the piece that completes a matrix, where a character will look. The form of the answer - picked from options, a number, the player's own words - is in the list of answers. |
| <span id="rule-solve-problem-what-is-produced-many-answers"></span>`many_answers` | As many different answers as possible within a limit (all the words that start with a letter). |
| <span id="rule-solve-problem-what-is-produced-move-sequence"></span>`move_sequence` | A series of moves that changes the state of the problem toward a goal (moving discs between pegs). |

<span id="rule-solve-problem-attempts"></span>**Does the player get feedback on tries before the final answer?** Rule `attempts`, default `single_attempt`.

| Value | Definition |
|---|---|
| <span id="rule-solve-problem-attempts-single-attempt"></span>`single_attempt` | The player works the problem out and answers. |
| <span id="rule-solve-problem-attempts-try-and-feedback"></span>`try_and_feedback` | The player proposes an answer or a test, is told whether it fits, and tries again (proposing number triples for a hidden rule). |

<span id="rule-solve-problem-problem-in-view"></span>**Does the problem stay in front of the player?** Rule `problem_in_view`, default `stays_in_view`.

| Value | Definition |
|---|---|
| <span id="rule-solve-problem-problem-in-view-stays-in-view"></span>`stays_in_view` | The problem can be looked at while it is worked on. |
| <span id="rule-solve-problem-problem-in-view-held-in-mind"></span>`held_in_mind` | The problem, or part of it, is given once and must be kept in mind while it is worked on (a sum read aloud, a running total, clues that are no longer shown). |

<span id="rule-solve-problem-what-is-worked-out"></span>**What must the player find?** Rule `what_is_worked_out`, default `hidden_rule`.

| Value | Definition |
|---|---|
| <span id="rule-solve-problem-what-is-worked-out-hidden-rule"></span>`hidden_rule` | A rule that lies behind examples (the rules that change a pattern from cell to cell). |
| <span id="rule-solve-problem-what-is-worked-out-test-of-rule"></span>`test_of_rule` | Which evidence would show a stated rule true or false (which cards must be turned over). |
| <span id="rule-solve-problem-what-is-worked-out-plan-to-goal"></span>`plan_to_goal` | A path from a start state to a goal state under constraints on the moves, usually in as few moves as possible. |
| <span id="rule-solve-problem-what-is-worked-out-result-of-operations"></span>`result_of_operations` | The result of operations the player already knows, such as arithmetic. |
| <span id="rule-solve-problem-what-is-worked-out-linking-item"></span>`linking_item` | One item that connects the items given (a word that goes with three others). |
| <span id="rule-solve-problem-what-is-worked-out-items-meeting-constraint"></span>`items_meeting_constraint` | Items that fit a given constraint (words that start with a letter, members of a category, designs on a grid). |
| <span id="rule-solve-problem-what-is-worked-out-mental-state"></span>`mental_state` | What someone believes, wants or intends. |
| <span id="rule-solve-problem-what-is-worked-out-hidden-item"></span>`hidden_item` | One item among candidates, found by ruling candidates out with clues (Guess Who, Mastermind, twenty questions). |

### Make a movement

Rules of the game type `produce_movement`.

<span id="rule-produce-movement-movement"></span>**What movement is made?** Rule `movement`, default `repeated_movement`.

| Value | Definition |
|---|---|
| <span id="rule-produce-movement-movement-repeated-movement"></span>`repeated_movement` | The same simple movement made over and over: taps, squeezes, grips, lifts. |
| <span id="rule-produce-movement-movement-aimed-movement"></span>`aimed_movement` | One movement to a target place: a reach, a point, a look. |
| <span id="rule-produce-movement-movement-gesture-or-posture"></span>`gesture_or_posture` | A movement or a hold defined by its form and taken from a set: a pinch, a swipe, a hand shape, a held limb. |
| <span id="rule-produce-movement-movement-sequence"></span>`sequence` | An ordered series of different movements: a series of key presses, a rhythm. |
| <span id="rule-produce-movement-movement-traced-path"></span>`traced_path` | A continuous movement along a path or shape: tracing, drawing, handwriting. |
| <span id="rule-produce-movement-movement-speech"></span>`speech` | Speaking, aloud or mouthed. |
| <span id="rule-produce-movement-movement-locomotion"></span>`locomotion` | Moving the whole body from place to place or in place: walking, stepping. |
| <span id="rule-produce-movement-movement-sustained-force"></span>`sustained_force` | Force held or ramped against something that does not move. |

<span id="rule-produce-movement-pacing"></span>**What sets the timing of the movement?** Rule `pacing`, default `self_paced`.

| Value | Definition |
|---|---|
| <span id="rule-produce-movement-pacing-self-paced"></span>`self_paced` | The player decides when to move, with or without a time window in which the movement must start. |
| <span id="rule-produce-movement-pacing-cued-start"></span>`cued_start` | A signal starts each movement or run of movements; the player makes it at their own speed. |
| <span id="rule-produce-movement-pacing-externally-paced"></span>`externally_paced` | A beat, a moving belt or a running prompt sets the rate throughout. |
| <span id="rule-produce-movement-pacing-partner-paced"></span>`partner_paced` | A partner who moves at the same time sets the timing: each player fits the movement to the other's. |
| <span id="rule-produce-movement-pacing-fastest-possible"></span>`fastest_possible` | As fast as the player can. |

<span id="rule-produce-movement-selection"></span>**What decides which movement or target?** Rule `selection`, default `fixed`.

| Value | Definition |
|---|---|
| <span id="rule-produce-movement-selection-fixed"></span>`fixed` | The same movement every time. |
| <span id="rule-produce-movement-selection-cued"></span>`cued` | A cue on each trial names the body part, the gesture, the target or the text. |
| <span id="rule-produce-movement-selection-free-choice"></span>`free_choice` | The player chooses. |
| <span id="rule-produce-movement-selection-demonstrated"></span>`demonstrated` | The movement itself is shown or played first, and the player then copies it. |

### Imagine performing an action

Rules of the game type `imagine_action`.

<span id="rule-imagine-action-imagined-action"></span>**What kind of action does the player imagine?** Rule `imagined_action`, default `moving`.

| Value | Definition |
|---|---|
| <span id="rule-imagine-action-imagined-action-moving"></span>`moving` | The player imagines making a movement, such as grasping with one hand. |
| <span id="rule-imagine-action-imagined-action-speaking"></span>`speaking` | The player imagines saying a sound, a word or a sentence. |
| <span id="rule-imagine-action-imagined-action-thinking"></span>`thinking` | The player imagines something other than a movement or speech: a picture, a scene or an event. |

### Experience passively

Rules of the game type `experience_passively`.

<span id="rule-experience-passively-instruction"></span>**What is the player told to do while it runs?** Rule `instruction`, default `attend`.

| Value | Definition |
|---|---|
| <span id="rule-experience-passively-instruction-attend"></span>`attend` | The player is told to attend to what is presented; covers 'simply view' and 'listen'. |
| <span id="rule-experience-passively-instruction-attend-one-source"></span>`attend_one_source` | Several sources run at once and the player is told to attend to one of them - a talker, an ear, a place, an item - and to let the rest pass. |
| <span id="rule-experience-passively-instruction-none"></span>`none` | The player is told to ignore what is presented or is given no instruction about it. |

### Undergo conditioning

Rules of the game type `undergo_conditioning`.

<span id="rule-undergo-conditioning-what-is-paired"></span>**What goes with the event?** Rule `what_is_paired`, default `cue_against_control`.

| Value | Definition |
|---|---|
| <span id="rule-undergo-conditioning-what-is-paired-one-cue"></span>`one_cue` | One cue is followed by the event. |
| <span id="rule-undergo-conditioning-what-is-paired-cue-against-control"></span>`cue_against_control` | One cue is followed by the event and a second cue never is. |
| <span id="rule-undergo-conditioning-what-is-paired-setting"></span>`setting` | The event comes in one setting, such as a pictured room, and not in another; no single cue predicts the event. |
| <span id="rule-undergo-conditioning-what-is-paired-compound"></span>`compound` | Two or more cues are presented together before the event. |

<span id="rule-undergo-conditioning-link-told"></span>**Is the player told which cue is followed by the event?** Rule `link_told`, default `not_told`.

| Value | Definition |
|---|---|
| <span id="rule-undergo-conditioning-link-told-not-told"></span>`not_told` | The player learns the link only by going through the pairings. |
| <span id="rule-undergo-conditioning-link-told-told"></span>`told` | The player is told before the pairings which cue is followed by the event. |

### Keep control

Rules of the game type `keep_control`.

<span id="rule-keep-control-controlled-thing"></span>**What does the player keep under control?** Rule `controlled_thing`, default `vehicle`.

| Value | Definition |
|---|---|
| <span id="rule-keep-control-controlled-thing-own-body"></span>`own_body` | The player's own posture or gait, as in standing or walking on a narrow beam. |
| <span id="rule-keep-control-controlled-thing-vehicle"></span>`vehicle` | A real or simulated vehicle that the player drives, flies or operates remotely, whether or not the seat moves. |
| <span id="rule-keep-control-controlled-thing-cursor"></span>`cursor` | A cursor or other mark on a display that the player moves with a control. |

<span id="rule-keep-control-controlled-dimensions"></span>**How many things, or quantities of one thing, does the player control at once?** Rule `controlled_dimensions`, default `one`.

| Value | Definition |
|---|---|
| <span id="rule-keep-control-controlled-dimensions-one"></span>`one` | The player controls one quantity of one thing: the steering of a car whose speed the simulator holds, a cursor that moves along one line, balance on a beam. |
| <span id="rule-keep-control-controlled-dimensions-several"></span>`several` | The player controls several things, or several quantities of one thing, at once: steering and speed, a cursor moved in two directions, several objects kept in the air. |

<span id="rule-keep-control-challenge"></span>**What makes keeping control hard?** Rule `challenge`, default `hold_steady`.

| Value | Definition |
|---|---|
| <span id="rule-keep-control-challenge-hold-steady"></span>`hold_steady` | The player keeps a set course or value, such as a lane or a speed, with nothing arranged to push it off. |
| <span id="rule-keep-control-challenge-disturbances"></span>`disturbances` | Something pushes the controlled thing off course at times the player cannot predict, and the player corrects. |
| <span id="rule-keep-control-challenge-sustained-disturbance"></span>`sustained_disturbance` | Something pushes the controlled thing off its usual course and stays on for a long period, such as treadmill belts set to different speeds; the player adapts to it, and after-effects show when it is removed. |
| <span id="rule-keep-control-challenge-moving-target"></span>`moving_target` | The player follows something that moves, such as a lead vehicle kept at a fixed distance or a target tracked with a cursor. |
| <span id="rule-keep-control-challenge-reach-target"></span>`reach_target` | The player brings the controlled thing to a target that stays in one place, such as a cursor steered to a mark at the edge of a display. |

### Play an action game or sport

Rules of the game type `play_action_game`.

<span id="rule-play-action-game-acts-through"></span>**What does the player act through?** Rule `acts_through`, default `game_character`.

| Value | Definition |
|---|---|
| <span id="rule-play-action-game-acts-through-game-character"></span>`game_character` | A character or craft in a video game. |
| <span id="rule-play-action-game-acts-through-own-body"></span>`own_body` | The player's own body, as in a sport. |

<span id="rule-play-action-game-opponent"></span>**Who or what does the player play against?** Rule `opponent`, default `program`.

| Value | Definition |
|---|---|
| <span id="rule-play-action-game-opponent-program"></span>`program` | Whatever the game or a machine puts in the way: hazards, targets, opponents run by the program, a ball machine. |
| <span id="rule-play-action-game-opponent-human"></span>`human` | One or more other people. |

<span id="rule-play-action-game-aim"></span>**What is the player trying to do?** Rule `aim`, default `avoid_and_collect`.

| Value | Definition |
|---|---|
| <span id="rule-play-action-game-aim-avoid-and-collect"></span>`avoid_and_collect` | The scene holds things to avoid and things to collect or hit, and the player deals with them as they come. |
| <span id="rule-play-action-game-aim-defeat-opponent"></span>`defeat_opponent` | The player tries to beat the other side: to score against the other side or to eliminate it. |
| <span id="rule-play-action-game-aim-keep-play-going"></span>`keep_play_going` | The player tries to keep the play going, as in returning each ball. |

### Regulate your own state

Rules of the game type `regulate_own_state`.

<span id="rule-regulate-own-state-direction"></span>**Which way is the player told to change the state?** Rule `direction`, default `weaker`.

| Value | Definition |
|---|---|
| <span id="rule-regulate-own-state-direction-weaker"></span>`weaker` | The player is told to make the state weaker. |
| <span id="rule-regulate-own-state-direction-stronger"></span>`stronger` | The player is told to make the state stronger. |
| <span id="rule-regulate-own-state-direction-hide"></span>`hide` | The player is told to hide every outward sign of the state. |

<span id="rule-regulate-own-state-method"></span>**By what method is the player told to change the state?** Rule `method`, default `reinterpret`.

| Value | Definition |
|---|---|
| <span id="rule-regulate-own-state-method-reinterpret"></span>`reinterpret` | Think about what is presented in a different way. |
| <span id="rule-regulate-own-state-method-distract"></span>`distract` | Draw attention away from what is presented, for example with a second job. |
| <span id="rule-regulate-own-state-method-keep-still"></span>`keep_still` | Keep the face and the body still. |
| <span id="rule-regulate-own-state-method-choose-exposure"></span>`choose_exposure` | Choose what is presented, or end what is presented early. |
| <span id="rule-regulate-own-state-method-not-named"></span>`not_named` | No method is named. |

### Answer a questionnaire

Rules of the game type `answer_questionnaire`.

<span id="rule-answer-questionnaire-about"></span>**What is the questionnaire about?** Rule `about`, default `set_by_questionnaire`.

| Value | Definition |
|---|---|
| <span id="rule-answer-questionnaire-about-set-by-questionnaire"></span>`set_by_questionnaire` | The task does not fix the subject; the questionnaire that is given decides. |
| <span id="rule-answer-questionnaire-about-self-now"></span>`self_now` | How the player is at the moment of answering. |
| <span id="rule-answer-questionnaire-about-self-in-general"></span>`self_in_general` | How the player usually is, or has been over recent days or weeks. |
| <span id="rule-answer-questionnaire-about-another-person"></span>`another_person` | Another person, such as the player's child. |
| <span id="rule-answer-questionnaire-about-task-or-material"></span>`task_or_material` | The task just done or the material just presented. |
| <span id="rule-answer-questionnaire-about-opinions"></span>`opinions` | The player's opinions on a topic. |

### Monitor yourself

Rules of the game type `monitor_self`.

<span id="rule-monitor-self-attention-on"></span>**What is the player told to keep attention on?** Rule `attention_on`, default `bodily_signal`.

| Value | Definition |
|---|---|
| <span id="rule-monitor-self-attention-on-bodily-signal"></span>`bodily_signal` | A signal from the player's own body, such as the breath or the heartbeat. |
| <span id="rule-monitor-self-attention-on-repeated-phrase"></span>`repeated_phrase` | A word or a phrase that the player repeats silently. |
| <span id="rule-monitor-self-attention-on-feeling"></span>`feeling` | A feeling that the player brings to mind and keeps, such as goodwill toward other people. |
| <span id="rule-monitor-self-attention-on-whatever-arises"></span>`whatever_arises` | Whatever thoughts, sounds or sensations arise, without following any of them. |
| <span id="rule-monitor-self-attention-on-own-practice"></span>`own_practice` | The practice of the player's own tradition, so what is attended to differs between players. |
| <span id="rule-monitor-self-attention-on-as-guided"></span>`as_guided` | Whatever recorded spoken instructions direct during the block. |

<span id="rule-monitor-self-answer-asked"></span>**What answer about the signal is the player asked for?** Rule `answer_asked`, default `none`.

| Value | Definition |
|---|---|
| <span id="rule-monitor-self-answer-asked-none"></span>`none` | No answer is asked; the player only keeps attention on the signal. |
| <span id="rule-monitor-self-answer-asked-count"></span>`count` | The player counts occurrences of the signal, such as heartbeats, and reports the count. |
| <span id="rule-monitor-self-answer-asked-compare-with-outside-signal"></span>`compare_with_outside_signal` | The player says whether an outside signal, such as a tone, is in time with the signal of their own body. |
| <span id="rule-monitor-self-answer-asked-detect-change"></span>`detect_change` | The player says whether a change in the signal took place, such as breathing made harder. |

## Game motivators

Why the player tries. Every task answers the first question; the others are answered where they apply.

<span id="motivator-incentive"></span>**Is there an incentive or motivating factor beyond being asked?** Key `incentive`. Every task answers it.

| Value | Definition |
|---|---|
| <span id="motivator-incentive-instructions-only"></span>`instructions_only` | The player tries because they were asked to; nothing is won or lost. Being told whether a response was right is feedback, not an outcome to play for. |
| <span id="motivator-incentive-outcome"></span>`outcome` | Something is gained, lost or delivered in the game. The other motivator answers say how it is earned, what it is and whether it is real. |
| <span id="motivator-incentive-instructed-emphasis"></span>`instructed_emphasis` | The instruction puts one of speed or accuracy first. The ordinary 'as fast and as accurately as you can' is `instructions_only`. |
| <span id="motivator-incentive-nothing-asked"></span>`nothing_asked` | Nothing is asked of the player, so there is nothing to try for: a patient monitored on a ward, a sleeper, a person who receives stimulation with no task. Being told to lie still or to go to sleep does not make it `instructions_only`. |

<span id="motivator-sign"></span>**Can the player gain, lose, or both?** Key `sign`.

| Value | Definition |
|---|---|
| <span id="motivator-sign-gain"></span>`gain` | The player can only gain. |
| <span id="motivator-sign-loss"></span>`loss` | The player can only lose or receive something unpleasant. |
| <span id="motivator-sign-both"></span>`both` | The player can gain and can lose. |

<span id="motivator-earned-by"></span>**What earns the outcome, as the task is presented to the player?** Key `earned_by`.

| Value | Definition |
|---|---|
| <span id="motivator-earned-by-choice"></span>`choice` | The option the player chooses. |
| <span id="motivator-earned-by-performance"></span>`performance` | How fast, how accurately or how well the player performs. |
| <span id="motivator-earned-by-joint-moves"></span>`joint_moves` | The player's move together with another player's move. |
| <span id="motivator-earned-by-nothing"></span>`nothing` | Nothing the player does: the outcome is set by a schedule or by which stimulus appears. A response may be needed before it is shown. |

<span id="motivator-what"></span>**What is the outcome?** Key `what`.

| Value | Definition |
|---|---|
| <span id="motivator-what-money"></span>`money` | Money. |
| <span id="motivator-what-points"></span>`points` | A tally the game keeps, with no stated value outside it: points, credits, lives, health, ammunition. |
| <span id="motivator-what-food"></span>`food` | Food or drink. |
| <span id="motivator-what-social"></span>`social` | Approval, disapproval or another social outcome. |
| <span id="motivator-what-aversive"></span>`aversive` | An unpleasant stimulus, such as a shock or a loud noise. |
| <span id="motivator-what-effort-cost"></span>`effort_cost` | Effort the player must spend. |
| <span id="motivator-what-win-or-loss"></span>`win_or_loss` | Winning or losing the game itself, with nothing else gained or lost: the game announces who won, and no money, points or other reward goes with it. Being told whether a single response was right is not a win or loss (see `instructions_only`). |

<span id="motivator-real"></span>**Is the outcome real?** Key `real`.

| Value | Definition |
|---|---|
| <span id="motivator-real-paid"></span>`paid` | The outcome is delivered or paid. |
| <span id="motivator-real-hypothetical"></span>`hypothetical` | The player is asked to choose as if the outcome were real. |

## Game phases

Named parts of a game beyond the structure its game type already has, which a study
reports separately. A task with no such part names no phase.

| Phase | Definition |
|---|---|
| <span id="phase-acquisition"></span>`acquisition` | The phase in which a relation is first learned. |
| <span id="phase-extinction"></span>`extinction` | The learned relation is no longer in force: the cue comes without its outcome. |
| <span id="phase-transfer"></span>`transfer` | What was learned is tested on new material or under new conditions. |
| <span id="phase-devaluation"></span>`devaluation` | An outcome is made less valuable before responding is tested. |
| <span id="phase-test"></span>`test` | A later phase that measures what was learned, with no further learning intended. |
| <span id="phase-calibration"></span>`calibration` | A phase played without the system acting on the player's recorded signals; the recording is used to set up a decoder or other system for the phase that follows. |
| <span id="phase-closed-loop-use"></span>`closed_loop_use` | A phase in which a system acts on the player's recorded signals as they are produced and shows the player the result. |

## Game facets

How the game is delivered: what the participant sees, uses and is, recorded as values
that are present (there are no 'none' values). There are 12 facets. The HED
tags column gives the tags a value corresponds to.

### Stimulus modality

<span id="facet-stimulus-modality"></span>**Which sense does the stimulus reach?** Facet `stimulus_modality`.

Which sense the stimulus reaches. One value per sense. A task that presents in two senses at once (a sound and a picture) lists both. What the participant feels from their own movement is listed only when the design makes it information to be used, as when turning the body is how a heading is learned; the feel of making a response is not listed. The values are the seven children of the HED Sensory-presentation tag, plus `proprioceptive`, which HED does not have yet.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-stimulus-modality-visual"></span>`visual` | Seen with the eyes. | `Visual-presentation` Exact tag. |
| <span id="facet-stimulus-modality-auditory"></span>`auditory` | Heard with the ears. | `Auditory-presentation` Exact tag. |
| <span id="facet-stimulus-modality-tactile"></span>`tactile` | Felt through the skin by touch. | `Tactile-presentation` Exact tag. |
| <span id="facet-stimulus-modality-somatic"></span>`somatic` | Felt through the body's nervous system other than by touch: pain, heat, electrical stimulation, and signals from inside the body such as the heartbeat. | `Somatic-presentation` Exact tag; HED's definition is 'the nervous system is used in the presentation'. |
| <span id="facet-stimulus-modality-vestibular"></span>`vestibular` | Felt as balance or body motion (tilting, rotating the participant). | `Vestibular-presentation` Exact tag. |
| <span id="facet-stimulus-modality-proprioceptive"></span>`proprioceptive` | Felt as the position and movement of one's own limbs and body, through muscles and joints: a limb moved by a machine, a pull or push on the body, a surface that moves underfoot. | No standard tag yet; Proprioceptive-presentation is to be proposed for HED under Sensory-presentation. |
| <span id="facet-stimulus-modality-olfactory"></span>`olfactory` | Smelled. | `Olfactory-presentation` Exact tag. |
| <span id="facet-stimulus-modality-gustatory"></span>`gustatory` | Tasted. | `Gustatory-presentation` Exact tag. |

### Stimulus type

<span id="facet-stimulus-type"></span>**What is the stimulus made of?** Facet `stimulus_type`.

What kind of thing is shown, played or delivered: words, faces, tones, pictures, shapes, and so on. This is about what the stimulus is, not which sense it reaches (that is stimulus_modality), though the two overlap in practice: a tone is always auditory.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-stimulus-type-words"></span>`words` | Real words, printed or spoken. | `Word` Exact tag. |
| <span id="facet-stimulus-type-letters"></span>`letters` | Single letters of an alphabet. | `Character` Nearest tag; HED's Letter means a piece of correspondence. |
| <span id="facet-stimulus-type-numbers"></span>`numbers` | Digits and numbers, written or spoken: a single digit, a number of several digits, a count on a display. | `Character` Nearest tag; HED has no item for a number. |
| <span id="facet-stimulus-type-math-expressions"></span>`math_expressions` | Numbers, letters that stand for quantities, and operation signs set out as an expression, an equation or a problem: 47 - 18, (2 x 3) + 1 = 8, 3x + 2 = 11. | No standard tag; catalog only. |
| <span id="facet-stimulus-type-syllables"></span>`syllables` | Single spoken syllables. | `Syllable` Exact tag. |
| <span id="facet-stimulus-type-pseudowords"></span>`pseudowords` | Made-up pronounceable non-words. | `Pseudoword` Exact tag. |
| <span id="facet-stimulus-type-text"></span>`text` | Language longer than a single word - a phrase, a sentence or a passage of any length, written or spoken; stimulus_modality says which. | `Sentence`, `Textblock` Sentence for one sentence, Textblock for longer text (both exact). |
| <span id="facet-stimulus-type-asian-characters"></span>`asian_characters` | Chinese, Japanese or Korean characters. | `Character` Nearest tag; no script distinction. |
| <span id="facet-stimulus-type-false-fonts"></span>`false_fonts` | Letter-like shapes that are not letters. | `Glyph` Nearest tag. |
| <span id="facet-stimulus-type-symbols"></span>`symbols` | Signs such as arrows, plus signs, asterisks. | `Glyph`, `Arrow` Glyph in general; Arrow for arrows (exact). |
| <span id="facet-stimulus-type-shapes"></span>`shapes` | Simple geometric forms, drawn or rendered: circles, squares, triangles, spheres, cylinders. | `2D-shape` Exact tag for a flat shape, and its children name the shapes; a rendered solid is HED's 3D-shape. |
| <span id="facet-stimulus-type-abstract-patterns"></span>`abstract_patterns` | Patterns with no meaning, simple or complex: gratings, Gabor patches, textures, fractals, kaleidoscope figures, images scrambled so that nothing can be recognized. | `Pattern` Exact tag. |
| <span id="facet-stimulus-type-pictures"></span>`pictures` | Drawings, paintings, photographs or renderings of things. | `Image` Exact tag; Photograph, Drawing, Painting and Cartoon are its children. |
| <span id="facet-stimulus-type-scenes"></span>`scenes` | Photographs or renderings of a place. | `Photograph` Nearest tag; HED has no scene item. |
| <span id="facet-stimulus-type-faces"></span>`faces` | Human faces. | `Face` Exact tag. |
| <span id="facet-stimulus-type-video"></span>`video` | Moving images of any length, recorded, animated or live from a camera: a video clip, a film, an animation. The changing view of a computer-generated world is said by `scenes` or `game_objects` and the environment value `virtual_world`. | `Video-clip`, `Movie`, `Animation` The tag is the one for what was shown. |
| <span id="facet-stimulus-type-real-objects"></span>`real_objects` | Real objects given to the participant to hold or handle. | `3D-shape` Nearest tag; HED means a geometric solid. |
| <span id="facet-stimulus-type-points-of-light"></span>`points_of_light` | Dots placed on a moving body to show motion without form. | `Point-light-visualization`, `Dots` Point-light-visualization is exact for biological motion; Dots otherwise. |
| <span id="facet-stimulus-type-random-dots"></span>`random_dots` | Fields of many dots, often moving. | `Dots` Exact tag. |
| <span id="facet-stimulus-type-flickering-pattern"></span>`flickering_pattern` | A patch, shape or pattern whose brightness or color alternates at a set rate, usually to drive a steady-state response: a flashing checkerboard, a flickering square or light. | `Pattern` Nearest tag. |
| <span id="facet-stimulus-type-lights"></span>`lights` | A light with no form or pattern of its own that comes on, goes off or flashes: a lamp, an LED, a flash of the whole visual field. A light or pattern that flickers at a set rate is `flickering_pattern`. | No standard tag; catalog only. |
| <span id="facet-stimulus-type-game-objects"></span>`game_objects` | Cards, dice, tokens, pegs, blocks, discs or boards used to play a game or puzzle, real or on a screen. Covers Wisconsin Card Sorting, Iowa Gambling, Wason Selection, Weather Prediction cards, Tower of London and Hanoi, Corsi blocks. | `Game-object` Proposed for HED 8.6.0 (agreed 2026-11-06, to be added). |
| <span id="facet-stimulus-type-value-amounts"></span>`value_amounts` | An amount of money, points, tokens or other worth, shown as a number, a score, coins or bills; offered, won or lost. | `Quantity/# dollar`, `Quantity/# euro`, `Quantity/# point` Quantity takes any unit, and the worth units are dollar, euro and point. The role is Reward or Penalty. No new tag needed. |
| <span id="facet-stimulus-type-food"></span>`food` | Something to eat or drink. | `Ingestible-object` Exact tag. |
| <span id="facet-stimulus-type-tones"></span>`tones` | Simple synthesized sounds with no meaning of their own: a pure tone, a complex tone, a beep, a buzz. | `Tone`, `Beep`, `Buzz` The tag is the one for the sound that was used. |
| <span id="facet-stimulus-type-clicks"></span>`clicks` | Brief ticks. | `Click` Exact tag. |
| <span id="facet-stimulus-type-music"></span>`music` | Musical sound of any length: a single note or chord from an instrument, a chord sequence, a melody, a piece. | `Musical-sound` Exact tag. |
| <span id="facet-stimulus-type-noise"></span>`noise` | Broadband noise. | `Signal-noise` Exact tag. |
| <span id="facet-stimulus-type-nonverbal-vocal-sounds"></span>`nonverbal_vocal_sounds` | Laughs, cries, screams, sighs. | `Vocalized-sound` Exact tag. |
| <span id="facet-stimulus-type-nonvocal-sounds"></span>`nonvocal_sounds` | Sounds of animals, machines, nature. | `Environmental-sound` Exact tag. |
| <span id="facet-stimulus-type-reversed-speech"></span>`reversed_speech` | Speech played backwards. | `Vocalized-sound` Nearest tag. |
| <span id="facet-stimulus-type-odor"></span>`odor` | A smell. | No standard tag; catalog only. |
| <span id="facet-stimulus-type-braille-dots"></span>`braille_dots` | Braille read by touch. | `Braille` Exact tag. |
| <span id="facet-stimulus-type-thermal"></span>`thermal` | Heat or cold applied to the skin. | `Tactile-temperature` Exact tag, with Hot or Cold as the level. |
| <span id="facet-stimulus-type-vibration"></span>`vibration` | Vibration applied to the skin. | `Tactile-vibration` Exact tag. |
| <span id="facet-stimulus-type-pressure"></span>`pressure` | Touch or pressure on the skin, including an air puff. | `Tactile-pressure` Exact tag, with High or Low as the level. |
| <span id="facet-stimulus-type-texture"></span>`texture` | A surface felt for roughness or pattern. | `Tactile-texture` Exact tag. |
| <span id="facet-stimulus-type-electrical"></span>`electrical` | An electric current applied to the skin. | `Tactile-electrical` Proposed for HED 8.6.0 (agreed 2026-11-06, to be added); intensity is High or Low, a painful shock adds Pain. |
| <span id="facet-stimulus-type-pain"></span>`pain` | A stimulus delivered to hurt, whatever produces it. | `Pain` Exact tag, under Somatic-attribute. |
| <span id="facet-stimulus-type-imposed-movement"></span>`imposed_movement` | Movement imposed on the participant's body or on the surface that supports it: a push or pull, a tilt or rotation, a belt or platform that moves underfoot, a limb moved by a machine or by another person. What moves it is named by task_io_device. | No standard tag; catalog only. |
| <span id="facet-stimulus-type-neuromodulation"></span>`neuromodulation` | Stimulation applied to the brain or a nerve directly, not through a sense organ: a magnetic pulse, a current through scalp or implanted electrodes, focused ultrasound. It may produce what the participant perceives or does, or disturb a brain region during the task. A current on the skin that is there to be felt is `electrical`. | No standard tag; catalog only. |
| <span id="facet-stimulus-type-data-graphics"></span>`data_graphics` | A chart, plot, bar or gauge that shows numbers in graphic form: a pie chart of a share, a bar of accumulated earnings, a plot of the participant's own response force. | `Image` Nearest tag; HED has no item for a chart or a graph. |
| <span id="facet-stimulus-type-bodily-signal"></span>`bodily_signal` | A signal from inside the participant's own body, such as the heartbeat, that the task asks the participant to attend to or to judge. | No standard tag; catalog only. The modality `somatic` says that the signal is felt through the body. |

### Emotional aspect

<span id="facet-emotional-aspect"></span>**How is emotion built into the experiment?** Facet `emotional_aspect`.

How emotion is built into the experiment, if it is. The facet says that an emotional aspect is present and in what form, at the design level. Which emotion is involved is not a value: HED has the tags for that (Agent-emotional-state children, and Threat), and they go on the events.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-emotional-aspect-emotional-stimuli"></span>`emotional_stimuli` | The stimuli themselves carry emotion: faces, words, pictures, film clips chosen for their emotional content. | No standard tag for the design; the emotion goes on the event (Agent-emotional-state child, Threat). Catalog only. |
| <span id="facet-emotional-aspect-emotion-induction"></span>`emotion_induction` | A mood or state is induced before or during the task: a film, music, autobiographical recall, a stress procedure, threat of shock. | No standard tag for the design; the induced state goes on the participant. Catalog only. |
| <span id="facet-emotional-aspect-explicit-emotion-task"></span>`explicit_emotion_task` | The participant's job is about the emotion, as against the implicit version where the same emotional stimuli are judged for something else (gender, color). | No standard tag; catalog only. |
| <span id="facet-emotional-aspect-regulation-instruction"></span>`regulation_instruction` | The participant is told to change their emotional response: reappraise, suppress, distance. | No standard tag; catalog only. |

### Social aspect

<span id="facet-social-aspect"></span>**How are other people built into the experiment?** Facet `social_aspect`.

How other people are built into the experiment, if they are. As with emotion, the facet says the aspect is present and in what form; who the people are and what they do goes on the events.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-social-aspect-social-stimuli"></span>`social_stimuli` | The stimuli depict people as people: faces, bodies, interactions, eyes to read. | No standard tag; catalog only. |
| <span id="facet-social-aspect-social-interaction"></span>`social_interaction` | A real or simulated other person takes part: a partner or opponent, a confederate, a computer agent presented as a person. When the participant is not told that the other is simulated or a confederate, the facet `deception` says so. | No standard tag; catalog only. |
| <span id="facet-social-aspect-being-observed"></span>`being_observed` | The participant is watched or judged as part of the design: an audience, an observer, or a recording the participant is told will be evaluated. | No standard tag; catalog only. |
| <span id="facet-social-aspect-explicit-social-task"></span>`explicit_social_task` | The participant's job is about the people: judge trustworthiness, infer what someone thinks or feels, rate attractiveness. The implicit version judges the same stimuli for something else (age, gender). | No standard tag; catalog only. |

### Deception

<span id="facet-deception"></span>**Is the participant misled about the task?** Facet `deception`.

Whether the design depends on the participant believing something about the task that is not so, and what the false belief is about. A task without deception has no value here. Not telling the participant the hypothesis is not deception; neither is feedback that is right only some of the time when the participant is told so, a perceptual illusion, or a memory test that was not announced. A sham or placebo version of something applied to the participant from outside the game - a drug, a brain stimulation - is blinding, a property of the study and not of the task, and is not a value; a sham version of something inside the game is, as when the feedback shown is not the participant's own.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-deception-result"></span>`result` | What the participant is shown or given as the result of what they do is arranged, and presented as their own: a game rigged to be won or lost, false feedback about performance, a replay of another person's signal shown as neurofeedback. | No standard tag; catalog only. |
| <span id="facet-deception-partner"></span>`partner` | The other party is not who or what the participant is told: a computer or a recording presented as a person, a confederate presented as another participant. | No standard tag; catalog only. |
| <span id="facet-deception-purpose"></span>`purpose` | The participant is given a purpose for the task other than the real one: a cover story, a test presented as something else. | No standard tag; catalog only. |

### Task I/O device

<span id="facet-task-io-device"></span>**What equipment delivers the task and collects the response?** Facet `task_io_device`.

The equipment the task is delivered on and the response is collected through: the screen and keys of a computer task, a touchscreen tablet, a microphone for spoken answers, an eye tracker, a pen and paper. A task lists every device it has been run with. Values come from HED's IO-device tree plus Writing-device.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-task-io-device-keys-or-buttons"></span>`keys_or_buttons` | Keys or buttons pressed with the fingers to respond: a computer keyboard, a keypad, a response box, buttons held in the hand. The buttons of a mouse or a controller belong to those devices, and a foot pedal is `pedal`. | `Keyboard`, `Keypad`, `Push-button` The tag is the one for the device that was used. |
| <span id="facet-task-io-device-mouse"></span>`mouse` | A computer mouse, a trackball or a trackpad: a pointer moved by the hand, and the buttons on the device. It is the value also when the device is used only for its buttons, as when a left or right click is the response. | `Computer-mouse` Exact tag for a mouse; nearest tag for a trackball or a trackpad, for which HED has no tag. |
| <span id="facet-task-io-device-touch-surface"></span>`touch_surface` | A surface or a set of targets that registers where it is touched: a touch-sensitive screen, including phones and tablets, or a panel of touch-sensitive targets set out within reach. A trackpad that moves a pointer is `mouse`. | `Touchscreen` Exact tag for a touchscreen; nearest tag for touch-sensitive targets that are not a screen, for which HED has no tag. |
| <span id="facet-task-io-device-joystick"></span>`joystick` | A joystick or similar handle. | `Joystick` Exact tag. |
| <span id="facet-task-io-device-vehicle-controls"></span>`vehicle_controls` | The controls of a driver's or pilot's station in a real or simulated vehicle: a steering wheel and pedals, handlebars, a flight yoke and throttle, a gear lever. The value covers whichever of them the task uses. | No standard tag; catalog only. |
| <span id="facet-task-io-device-pedal"></span>`pedal` | A foot pedal or foot switch used to respond; the pedals of a vehicle are `vehicle_controls`. | `Pedal` Proposed for HED 8.6.0 under Input-device. |
| <span id="facet-task-io-device-stylus"></span>`stylus` | A pen-like pointer on a tablet or digitizer. | `Stylus` Proposed for HED 8.6.0 under Input-device. |
| <span id="facet-task-io-device-writing-device"></span>`writing_device` | A pen or pencil on paper. | `Writing-device` Exact tag; Pen and Pencil are its children. |
| <span id="facet-task-io-device-microphone"></span>`microphone` | Records spoken answers. | `Microphone` Exact tag. |
| <span id="facet-task-io-device-eye-tracker"></span>`eye_tracker` | Records gaze position. | `Eye-tracker` Proposed for HED 8.6.0 under Recording-device. |
| <span id="facet-task-io-device-motion-capture"></span>`motion_capture` | Records limb or body movement. | `Motion-capture` Exact tag. |
| <span id="facet-task-io-device-computer-screen"></span>`computer_screen` | The computer's flat image, however it reaches the eyes: a monitor, a laptop screen, a projector and screen seen directly or through a mirror, or goggles that show the same flat image and do not follow the head. | `Computer-screen` Exact tag for a monitor; nearest tag for a projected image or for goggles, for which HED has no tag. |
| <span id="facet-task-io-device-immersive-display"></span>`immersive_display` | A display that puts the scene all around the participant, so that turning the head changes what is seen: a virtual-reality headset, a CAVE, a dome, the wrap-around screens of a vehicle simulator. | `Head-mounted-display` Exact tag for a headset; nearest tag for a room or simulator display, for which HED has no tag. |
| <span id="facet-task-io-device-headphones"></span>`headphones` | Sound through headphones. | `Headphones` Exact tag. |
| <span id="facet-task-io-device-loudspeaker"></span>`loudspeaker` | Sound through a speaker. | `Loudspeaker` Exact tag. |
| <span id="facet-task-io-device-examiner"></span>`examiner` | A person presents the items and records the answers, with no equipment between examiner and participant. | No standard tag; catalog only. |
| <span id="facet-task-io-device-handheld-controller"></span>`handheld_controller` | A hand-held controller with sticks or buttons: a gamepad, a virtual-reality controller, the remote of a drone or a model car. | No standard tag; catalog only. |
| <span id="facet-task-io-device-stimulator"></span>`stimulator` | A device that applies stimulation directly to the body or the brain: a magnetic coil, electrodes on the scalp or the skin, a thermode, a vibrator, an air puff. What it applies is named by stimulus_type. | No standard tag; catalog only. |
| <span id="facet-task-io-device-stereoscopic-display"></span>`stereoscopic_display` | A display that shows each eye its own image, such as a stereoscope or shutter glasses. | No standard tag; catalog only. |
| <span id="facet-task-io-device-grip-force-device"></span>`grip_force_device` | A hand grip that measures how hard the participant squeezes. | No standard tag; catalog only. |
| <span id="facet-task-io-device-brain-computer-interface"></span>`brain_computer_interface` | The player's recorded brain signal is the input to the task: it is turned into a choice, a movement or a display the player tries to change. | No standard tag; catalog only. |
| <span id="facet-task-io-device-stationary-movement-device"></span>`stationary_movement_device` | A machine on which the participant walks, runs, climbs, pedals or rows while staying in one place: a treadmill, a stair stepper, an elliptical trainer, a stationary bicycle. It may be driven by a motor or moved by the participant, and it may also record the steps or the effort. | No standard tag for the device; when it is a treadmill, HED's On-treadmill says the participant is on one. |
| <span id="facet-task-io-device-body-moving-device"></span>`body_moving_device` | A machine that moves, pushes or pulls the participant's body or a limb: a powered exoskeleton, a motion platform under the seat, cables or a platform that disturb balance, a robot arm that moves or resists the hand, a rotating chair. A machine on which the participant moves themselves is `stationary_movement_device`. | No standard tag for the class; a motion platform has HED's Motion-platform. |
| <span id="facet-task-io-device-light-source"></span>`light_source` | A lamp, an LED or a flash unit whose light is itself the stimulus or signal, as against an image on a display: a flickering LED, a photic stimulation lamp, a coloured room light, a signal light on a panel. | No standard tag found for a lamp or LED as a device. |
| <span id="facet-task-io-device-physiological-recording"></span>`physiological_recording` | Equipment that records a bodily signal the task depends on while the task runs, such as an electrocardiogram whose beats time the stimuli. A recording that the task does not use while it runs is a measurement and not a device of the task. | No standard tag; catalog only. |

### Trial structure

<span id="facet-trial-structure"></span>**How is the run of trials delivered?** Facet `trial_structure`.

How the run of trials is delivered to the participant: one trial after another at a pace the program sets, or waiting for the participant, or as an unbroken stream; whether a response must come within a set time; conditions kept apart in blocks or mixed together; difficulty fixed or tracking performance. A task lists every form the literature reports.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-trial-structure-continuous-recording"></span>`continuous_recording` | No trial boundaries: a stream of stimuli or a continuous task, with responses recorded throughout. | `Continuous` Temporal attribute. |
| <span id="facet-trial-structure-fixed-time-trials"></span>`fixed_time_trials` | The program sets the pace: each trial moves on at a set time or at a deadline, whether or not the participant responds. | `Discrete` Nearest tag; Discrete is a temporal attribute. |
| <span id="facet-trial-structure-self-paced-trials"></span>`self_paced_trials` | The run waits for the participant: a trial lasts until the participant responds, and the next starts then or when the participant is ready. | No standard tag; catalog only. |
| <span id="facet-trial-structure-deadline-trials"></span>`deadline_trials` | A response counts only if it comes within a set time; a later response is cut off, lost or marked as too slow. | No standard tag; catalog only. |
| <span id="facet-trial-structure-blocked-trials"></span>`blocked_trials` | Each condition is run in its own block of trials. | No standard tag; catalog only (Time-block and Condition-variable mark runs in a dataset). |
| <span id="facet-trial-structure-interleaved-trials"></span>`interleaved_trials` | Conditions are mixed trial by trial within a block. | No standard tag; catalog only. |
| <span id="facet-trial-structure-adaptive-trials"></span>`adaptive_trials` | What is presented on a trial is set from the participant's earlier responses: difficulty that follows performance, as in a staircase, or a stimulus adjusted so that two answers stay equally likely. | No standard tag; catalog only. |
| <span id="facet-trial-structure-graded-intensity-series"></span>`graded_intensity_series` | The intensity of the stimulus is stepped in one direction through a series, rising or falling, until a set level is reported by the participant or observed by the examiner (the method of limits). When each step depends on the last response, as in a staircase, the value is `adaptive_trials`. | No standard tag; catalog only. |

### Feedback

<span id="facet-feedback"></span>**Does the participant learn how they did, and when?** Facet `feedback`.

Whether the participant finds out how they did, and when. A task that gives no feedback has no value here. Some show after every trial how it came out; some show a score at the end of a block; some show a running display while the participant acts.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-feedback-trial-feedback"></span>`trial_feedback` | After each trial the participant is shown how it came out: right or wrong, what was won or lost, or what the system took their response to be. | `Feedback`, `Correct-action`, `Incorrect-action` Feedback is the exact tag; Correct-action or Incorrect-action is added when the feedback says right or wrong. |
| <span id="facet-feedback-block-feedback"></span>`block_feedback` | A score or summary at the end of a run. | `Feedback` Exact tag; HED has no tag for the timing. |
| <span id="facet-feedback-continuous-feedback"></span>`continuous_feedback` | A display that shows how the participant is doing while they act, updated all the time, such as a cursor or gauge driven by their brain activity or another body signal (neurofeedback, biofeedback) or a running score. | `Feedback` Exact tag; HED has no tag for the timing. |
| <span id="facet-feedback-limit-warning"></span>`limit_warning` | A signal given only when performance crosses a set limit, and not after each trial: a message after three misses in a row, rumble-strip noise when a simulated vehicle leaves the road. | `Feedback` Feedback in general; HED has no tag for a signal given only at a limit. |

### Experimental environment

<span id="facet-experimental-environment"></span>**Where is the participant while doing the task?** Facet `experimental_environment`.

Where the participant is while doing the task. The ordinary lab setting is the default and gets no value. The values come from HED's Environmental-property list, except `clinical_setting`, which HED does not have yet.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-experimental-environment-virtual-world"></span>`virtual_world` | A computer-generated world the participant moves through or acts in, on a screen, a projection or a headset. | `Virtual-world` Exact tag. |
| <span id="facet-experimental-environment-augmented-reality"></span>`augmented_reality` | Digital overlays on the real surroundings. | `Augmented-reality` Exact tag. |
| <span id="facet-experimental-environment-real-world"></span>`real_world` | Carried out in daily life under realistic conditions: an errand, a phone call to make. | `Real-world` Exact tag. |
| <span id="facet-experimental-environment-outdoors"></span>`outdoors` | Outside a building, as in walking or navigation versions. | `Outdoors` Exact tag. |
| <span id="facet-experimental-environment-clinical-setting"></span>`clinical_setting` | At the bedside on a hospital ward or in an operating room, where the participant is a patient under care. | No standard tag yet; Clinical-setting is to be proposed for HED under Environmental-property (2026-12-07). |

### Participant state

<span id="facet-participant-state"></span>**What state is the participant in while doing the task?** Facet `participant_state`.

The participant's state of consciousness while the task runs. Awake is the default and gets no value. A value is listed when it holds for any part of the task. The value asleep says only that the participant sleeps; a sleep stage is listed beside it when the design places the task, or a part of it, in that stage.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-participant-state-asleep"></span>`asleep` | The participant is asleep while the task, or a part of it, runs. | `Asleep` Exact tag. |
| <span id="facet-participant-state-sleep-stage-n1"></span>`sleep_stage_n1` | The participant is in stage N1 of sleep, the light sleep at the transition from waking, while the task, or a part of it, runs. | `Sleep-stage-N1` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. |
| <span id="facet-participant-state-sleep-stage-n2"></span>`sleep_stage_n2` | The participant is in stage N2 of sleep, the non-REM stage with sleep spindles and K-complexes, while the task, or a part of it, runs. | `Sleep-stage-N2` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. |
| <span id="facet-participant-state-sleep-stage-n3"></span>`sleep_stage_n3` | The participant is in stage N3 of sleep, the deep non-REM stage (slow-wave sleep), while the task, or a part of it, runs. | `Sleep-stage-N3` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. |
| <span id="facet-participant-state-sleep-stage-rem"></span>`sleep_stage_rem` | The participant is in REM (rapid eye movement) sleep, while the task, or a part of it, runs. | `Sleep-stage-REM` Exact tag, from the HED SCORE library schema (score 2.2.0), not the standard schema. |

### Designed for

<span id="facet-designed-for"></span>**Which group is the form designed for?** Facet `designed_for`.

The group a form of the task is designed for, when it is designed for one: a form simplified for children, or a form that only makes sense for people who use two languages. An ordinary form carries no value. Who was tested in a study or a dataset is not recorded here. Age ranges are approximate because papers draw the lines differently.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-designed-for-infants"></span>`infants` | A form for infants, under about 2 years, usually measured by looking time. | No standard tag; catalog only. |
| <span id="facet-designed-for-children"></span>`children` | A form for children, about 2 to 12 years: simpler instructions, fewer trials, child-friendly stimuli. | No standard tag; catalog only. |
| <span id="facet-designed-for-adolescents"></span>`adolescents` | A form for adolescents, about 13 to 17 years. | No standard tag; catalog only. |
| <span id="facet-designed-for-older-adults"></span>`older_adults` | A form for older adults, about 60 years and over. | No standard tag; catalog only. |
| <span id="facet-designed-for-patients"></span>`patients` | A form adapted for a clinical group of any age, such as shortened or simplified for patients. | No standard tag; catalog only. |
| <span id="facet-designed-for-bilinguals"></span>`bilinguals` | A form for people who use two languages. | No standard tag; catalog only. |

### Population

<span id="facet-population"></span>**Who was tested?** Facet `population`.

Who was tested in the study that a paper's task model describes. Only the task models of papers carry this facet; no catalog task or variation does. A form designed for a group is recorded under `designed_for`. Age ranges are approximate because papers draw the lines differently.

| Value | Definition | HED tags |
|---|---|---|
| <span id="facet-population-infants"></span>`infants` | Infants, under about 2 years. | No standard tag. |
| <span id="facet-population-children"></span>`children` | Children, about 2 to 12 years. | No standard tag. |
| <span id="facet-population-adolescents"></span>`adolescents` | Adolescents, about 13 to 17 years. | No standard tag. |
| <span id="facet-population-young-adults"></span>`young_adults` | Young adults, about 18 to 30 years, typically college-age participants. | No standard tag. |
| <span id="facet-population-adults"></span>`adults` | Adults of about 31 to 59 years. | No standard tag. |
| <span id="facet-population-older-adults"></span>`older_adults` | Older adults, about 60 years and over. | No standard tag. |
| <span id="facet-population-patients"></span>`patients` | A clinical group of any age. | No standard tag. |
| <span id="facet-population-bilinguals"></span>`bilinguals` | People who use two languages. | No standard tag. |

## Settings

Quantities a study chooses when it runs the game. A task model names them; a model of
the task in one paper gives their values.

| Setting | Definition |
|---|---|
| <span id="setting-reward-magnitude"></span>`reward_magnitude` | Size of a reward, loss, endowment or stake. |
| <span id="setting-block-duration"></span>`block_duration` | Length of a block or run. |
| <span id="setting-set-size"></span>`set_size` | Number of items in a display, memory set or option set. |
| <span id="setting-number-of-actions"></span>`number_of_actions` | Number of different actions the task asks the player to make or to imagine, such as the two hands of a motor imagery task or the gestures of a movement task. For a game with a game answer, the number of options is in the list of answers. |
| <span id="setting-list-length"></span>`list_length` | Number of items in a studied list or sequence. |
| <span id="setting-number-of-trials"></span>`number_of_trials` | Trials per block or in total. |
| <span id="setting-target-probability"></span>`target_probability` | How often the target or rare item appears. |
| <span id="setting-stimulus-similarity"></span>`stimulus_similarity` | Target-distractor or lure-target similarity. |
| <span id="setting-number-of-repetitions"></span>`number_of_repetitions` | How many times a list or sequence is presented. |
| <span id="setting-number-of-targets"></span>`number_of_targets` | Targets per display or stream. |
| <span id="setting-reward-probability"></span>`reward_probability` | Chance an option pays off. |
| <span id="setting-stimulus-intensity"></span>`stimulus_intensity` | Contrast, loudness, coherence, signal-to-noise, noise density. |
| <span id="setting-presentation-rate"></span>`presentation_rate` | Items per second in a stream; for recorded speech, its speaking rate or how much it was slowed or sped up. |
| <span id="setting-proportion-congruent"></span>`proportion_congruent` | Share of the trials in a block that are of one type: congruent, valid or related trials (cue validity, relatedness proportion), or another trial type whose share the design sets (the share of cues that can be learned). How often a target or rare item appears is `target_probability`. |
| <span id="setting-feedback-reliability"></span>`feedback_reliability` | Share of feedback that is correct. |
| <span id="setting-eccentricity"></span>`eccentricity` | Distance from fixation. |
| <span id="setting-spatial-separation"></span>`spatial_separation` | Distance between items or sources. |
| <span id="setting-session-duration"></span>`session_duration` | Length of the whole session, or number of sessions. |
| <span id="setting-number-of-distractors"></span>`number_of_distractors` | Distractors per display. |
| <span id="setting-viewpoint-angle"></span>`viewpoint_angle` | Rotation or viewing angle. |
| <span id="setting-number-of-rules"></span>`number_of_rules` | Number of relational rules to integrate. |
| <span id="setting-travel-speed"></span>`travel_speed` | Speed of the vehicle, the walker or the surface walked on, set by the program or instructed. |
| <span id="setting-disturbance-interval"></span>`disturbance_interval` | Time between disturbances, or the least time back on course before the next one. |
| <span id="setting-disturbance-size"></span>`disturbance_size` | How large or how sudden a disturbance is: a drift, a pull, a drop in the speed of what is followed, a ratio of belt speeds, the acceleration with which a change comes on. |
| <span id="setting-display-update-interval"></span>`display_update_interval` | How often a display driven by the participant's recorded signal is updated. |
| <span id="setting-stimulus-frequency"></span>`stimulus_frequency` | The frequency of a periodic stimulus: a flicker, a train of pulses, a vibration. |
| <span id="setting-movement-rate"></span>`movement_rate` | The rate of a repeated movement the participant makes, instructed or paced by a signal: taps, clenches, steps. |
| <span id="setting-lag"></span>`lag` | How many items or trials lie between two related events: an item and its repeat, an item and the one it is compared with (the n of n-back), two changes of the option set. |
| <span id="setting-problem-size"></span>`problem_size` | How large the problem is: the digits of the operands, the step of a serial subtraction, the minimum number of moves of a puzzle. |
| <span id="setting-performance-criterion"></span>`performance_criterion` | A level of performance the design acts on: learning runs until it is reached, a rule shifts after it, a participant is kept only above it. |
| <span id="setting-number-of-changes"></span>`number_of_changes` | How many times something changes during a run: reversals of a contingency, rule shifts, new options brought in. |
| <span id="setting-number-of-distinct-items"></span>`number_of_distinct_items` | How many different items the stimuli are drawn from, as against how many trials or repetitions there are. |
| <span id="setting-effort-level"></span>`effort_level` | How much physical effort the task demands: a force to produce, a slope to walk, the share of the movement a machine does. |
| <span id="setting-stimulation-site"></span>`stimulation_site` | Where on the body or the head a stimulus is applied: a finger, a hand, a site on the scalp. |
| <span id="setting-stimulus-speed"></span>`stimulus_speed` | Speed of a moving stimulus or target. |
| <span id="setting-target-size"></span>`target_size` | The size of the target, or of the zone the player must stay within: a target width, a lane, a beam, a distance to keep. |
| <span id="setting-information-completeness"></span>`information_completeness` | How much of the information the choice depends on the player is given: all of it, or a share (a part of the odds masked, one player not told the size of the pot). |
| <span id="setting-movement-amplitude"></span>`movement_amplitude` | How far the participant is to move: a reach distance, the distance between tap targets, a saccade amplitude, a joint angle, a step length. |
| <span id="setting-stimulus-size"></span>`stimulus_size` | The size of a presented stimulus, as a visual angle or a physical extent. The size of a target to reach or of a zone to stay within is `target_size`. |
| <span id="setting-target-duration"></span>`target_duration` | The length of time the player is asked to produce, to reproduce or to judge other lengths of time against. The timing of the trial is given by the other duration settings. |

## Answers

The answers a task asks of the player, one line for each answer. A line starts with the label of the answer as its key and the form the answer is given in as the value of that key, such as `game_answer`: `categories`. The label says which answer the line is. The other keys say how many categories or scale steps the answer is picked from, when the answer is asked, and whether the player was told beforehand that the answer would be asked. A job that a rule or a combined game already states - the judgment made at study, the answers of a combined game - is not repeated in the list.

<span id="answer-label"></span>**Which answer is this? The label is the key of the line, and the form is its value.**

| Value | Definition |
|---|---|
| <span id="answer-label-game-answer"></span>`game_answer` | The game's own answer: the answer that the game type and its rules describe, such as the category in Respond under a rule, the recalled items in Study, then be tested, or the option picked in Choose for a payoff. What kind of answer the game answer is, is read from the game type and its rules. Every other label is written only for an answer beyond the game's own. |
| <span id="answer-label-own-state"></span>`own_state` | How the player is right now: mood, pain, craving, sleepiness, how hard the task felt, what the player was thinking. In: a mood rating after each block of pictures. Out: how pleasant a picture is, which is `opinion_of_item`. |
| <span id="answer-label-opinion-of-item"></span>`opinion_of_item` | What the player thinks of an item, with no correct answer: how much a picture is liked, how attractive a face is. In: a liking rating of each tune, asked after a memory test of the tunes. Out: how sad a tune made the player feel, which is `own_state`. |
| <span id="answer-label-expectation"></span>`expectation` | What the player expects to come next: whether a shock will follow the cue, which outcome a choice will bring. In: a rating on each trial of how likely the shock is. Out: how well the player expects to remember a word later, which is `prediction_of_own_memory`. |
| <span id="answer-label-confidence-in-own-answer"></span>`confidence_in_own_answer` | How sure the player is of the answer the player has just given. In: a confidence rating after each count of heartbeats. Out: a rating of how sure the player is that another player's answer was right, which is the game answer of that task. |
| <span id="answer-label-clarity-of-own-perception"></span>`clarity_of_own_perception` | How clearly the player saw, heard or felt the stimulus that the player has just answered about. In: a visibility rating after each masked target has been named. Out: a visibility rating that is the only answer of the trial, which is the game answer of that task. |
| <span id="answer-label-prediction-of-own-memory"></span>`prediction_of_own_memory` | How well the player expects to remember something later: a judgment of learning for each studied pair, a feeling of knowing for each answer that could not be recalled. Out: how sure the player is of an answer already given, which is `confidence_in_own_answer`. |
| <span id="answer-label-content-presented"></span>`content_presented` | What was shown or said: a question about a story, a description of a film. This label is for questions that are not the game's own answer, such as questions the player was not told about. Questions the player was told about are the game answer of Study, then be tested. |

<span id="answer-form"></span>**In what form is the answer given?**

| Value | Definition |
|---|---|
| <span id="answer-form-categories"></span>`categories` | The answer is one of a set of allowed answers that the player knows in full, however the answer is given - by key, by voice or by pointing: a key for each colour, a colour name said aloud, yes or no, old or new, one of four pictures, one of three options to bet on. Pressing for a target and not pressing otherwise is two categories; the rule `response_demand` says that one of the two is given by not pressing. A single key pressed to every stimulus, where only the time of the press is measured, is one category. |
| <span id="answer-form-ordered-scale"></span>`ordered_scale` | The answer is one step on a scale of ordered steps, such as 1 to 9, or five faces from sad to happy. |
| <span id="answer-form-continuous"></span>`continuous` | The answer is a place on a line, a time or an amount with no fixed steps: a slider position, the clock position in Intentional Binding, a key held for as long as an interval is judged to have lasted. |
| <span id="answer-form-number"></span>`number` | The answer is a count or a figure that the player types or says, with no fixed set of allowed values: a count of heartbeats, the result of a sum. A count given by pressing one of four keys marked 1 to 4 is `categories`. |
| <span id="answer-form-free-response"></span>`free_response` | The answer is words, a drawing or a movement with no fixed set to pick from: recalled words, the name of a pictured object, a description, a sequence of moves. |

<span id="answer-options"></span>**How many categories or scale steps is the answer picked from?** Key `options`. How many categories or scale steps the answer is picked from. A whole number, written only when the form is `categories` or `ordered_scale`, and left out when the form of the task does not fix the number.

<span id="answer-when"></span>**When is the answer asked?** Key `when`. The time is read against the material or the event that the answer is about.

| Value | Definition |
|---|---|
| <span id="answer-when-answer-each-item"></span>`answer_each_item` | The answer is asked on each item, as the item is presented or straight after: each trial, each stimulus, each questionnaire statement, each studied pair. An answer about an answer just given, such as a confidence rating, is asked on each item when the rating follows each answer. |
| <span id="answer-when-answer-later"></span>`answer_later` | The answer is asked after the material or the stretch of activity that the answer is about has ended: after a studied list, a story or a film, or at the end of a block, a run or the session. The test of Study, then be tested is answered later, however short the delay and however many questions the test has. |
| <span id="answer-when-answer-when-probed"></span>`answer_when_probed` | The answer is asked at moments during the run that the experimenter chooses, not on every item and not only at the end: a thought probe that stops the stream now and then. |

<span id="answer-told"></span>**Was the player told beforehand that the answer would be asked?** Key `told`.

| Value | Definition |
|---|---|
| <span id="answer-told-told-in-advance"></span>`told_in_advance` | The instructions given before the items said that this answer would be asked. An answer given on each item by keys or a scale that the player has to be taught before the first item is `told_in_advance` when the source describes the task, even if the source does not quote the instructions; in a paper model the basis is then `inferred`. |
| <span id="answer-told-not-told-in-advance"></span>`not_told_in_advance` | The answer was asked without the instructions having mentioned the answer beforehand: a surprise memory test, a rating the instructions never mentioned. A rating asked after every block and never mentioned in the instructions is `not_told_in_advance` each time. |
| <span id="answer-told-not-stated"></span>`not_stated` | The source does not say whether the player was told. Written in place of a guess, for an answer asked later or when probed. |

**Which game types have a game answer?**

- Always: <a href="#game-respond-to-rule">Respond under a rule</a>; <a href="#game-study-then-test">Study, then be tested</a>; <a href="#game-choose-for-payoff">Choose for a payoff</a>; <a href="#game-play-economic-game">Play an economic game</a>; <a href="#game-decide-together">Decide together</a>; <a href="#game-solve-problem">Solve a puzzle</a>; <a href="#game-answer-questionnaire">Answer a questionnaire</a>; <a href="#game-assess-own-state">Assess your own state</a>.
- Sometimes: <a href="#game-monitor-self">Monitor yourself</a> (when the rule `answer_asked` is not `none`); <a href="#game-recall-from-life">Recall from life</a>; <a href="#game-imagine-action">Imagine performing an action</a>.
- Never: <a href="#game-experience-passively">Experience passively</a>; <a href="#game-undergo-conditioning">Undergo conditioning</a>; <a href="#game-regulate-own-state">Regulate your own state</a>; <a href="#game-hold-state">Hold a state</a>; <a href="#game-be-observed">Be observed</a>; <a href="#game-produce-movement">Make a movement</a>; <a href="#game-keep-control">Keep control</a>; <a href="#game-play-action-game">Play an action game or sport</a>; <a href="#game-navigate">Find the way</a>.

## Ways of combining games

How a second game is played alongside the main one.

| Way | Definition |
|---|---|
| <span id="how-in-quick-succession"></span>`in_quick_succession` | The second game's stimulus follows the first's so closely that the two responses overlap. |
| <span id="how-throughout"></span>`throughout` | The second game runs for the whole of the main game (a second target to locate, a concurrent load). |
| <span id="how-interleaved"></span>`interleaved` | Trials of the two games alternate or are mixed. |
| <span id="how-inserted"></span>`inserted` | The second game is placed inside each trial or between the phases of the main game. |
| <span id="how-chained"></span>`chained` | The outcome of one game is the starting point of the next. |
