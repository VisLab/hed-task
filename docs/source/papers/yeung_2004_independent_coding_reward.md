# Yeung and Sanfey (2004)

:::{warning}
**Draft model.** Coded 2026-12-08 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Yeung, N., &amp; Sanfey, A. G. (2004). Independent coding of reward magnitude and valence in the human brain. The Journal of Neuroscience, 24(28), 6258-6264.

**Paper:** DOI [10.1523/JNEUROSCI.4537-03.2004](https://doi.org/10.1523/JNEUROSCI.4537-03.2004); [full text read](https://doi.org/10.1523/JNEUROSCI.4537-03.2004)

**Model file:** `data/paper_models/yeung_2004_independent_coding_reward.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-08): The published paper; full text extracted from the PDF. There is no supplement.

## Session structure

**recording session.** One EEG session holding only the card gambling game: 480 trials in 15 equal blocks of 32, with the cumulative winnings shown at the end of each block. Practice, rest and instructions are not described.

**Order of the parts:** fixed. Materials and Methods, Procedure: "They were informed about their current cumulative winnings at the end of each block. There were 480 trials total, divided into 15 equal blocks." There is one task, so there is no order of parts to set. The paper describes no practice block, questionnaire or rest period.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | card gambling game | modeled below: **Gambling game with two colored cards (chosen and alternative outcomes)** | 15 blocks of 32 trials. |

## Gambling game with two colored cards (chosen and alternative outcomes)

On each trial two colored cards appear, one left and one right of fixation, and the participant picks one with a left or right button press. A number on the chosen card says how much money was won or lost; then the participant is shown what the other card would have paid. Two of the four card colors always pay large amounts and two pay small amounts, but whether a card wins or loses is random.

**In the study:** The only experiment and the only task of the paper.

### Relation to the catalog

**New variant of [Deck Gambling Task](../tasks/hedtsk_iowa_gambling.md).** Four decks, two paying large and two paying small wins and losses, chosen for real money, as in the Iowa Gambling Task. It differs in that the decks have equal expected value (none is advantageous), only two of the four are offered on a trial, every draw is a win or a loss set pseudorandomly, and the unchosen card's outcome is shown; no catalog variant has these.

The model differs from the base form on 4 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for payoff</a> | Choose for payoff | stated | Abstract: "a simple gambling game that required participants to choose between cards that were unpredictably associated with monetary gains and losses of variable magnitude."<br>The participant picks a card, sees what it pays and picks again; no card is correct by instruction, and the card colors differ in the size of what they pay. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | Materials and Methods, Procedure: "Two of the colors were always associated with large outcomes"<br>The color of a card is a property of the option itself, not a cue that says which payoffs are in force; the payoffs never change, so no cue is needed or given. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | fixed | stated | Materials and Methods, Procedure: "Two of the colors were always associated with large outcomes, which were wins or losses of 32"<br>Materials and Methods, Procedure: "and two were always associated with small outcomes"<br>Each color keeps its outcome magnitude for the whole session. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-k-hidden-outcome">k hidden outcome</a> (default) | k hidden outcome | inferred | Materials and Methods, Procedure: "were asked to imagine that these rectangles were cards dealt from a randomly shuffled deck containing cards of four colors."<br>Materials and Methods, Procedure: "The participants were not told about these experimental contingencies"<br>There are four decks (colors) whose payoffs the participant is not told and can learn only by choosing. On each trial two of them, drawn at random (the same color may appear twice), are offered; the value does not say whether all options are offered on every trial, so it still fits. |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-experienced">experienced</a> (default) (nearest value) | experienced | stated | Materials and Methods, Procedure: "After an additional interval of 500 msec, the participants were shown what they would have won or lost had they selected the other card. We called this the alternative outcome."<br>Materials and Methods, Procedure: "The participants were not told about these experimental contingencies"<br>Nothing is described before choosing, so the payoffs are learned from outcomes. But the participant sees on every trial not only what the chosen card paid but also what the unchosen card would have paid, which experienced (learned by choosing and seeing the outcome) does not say. The proposed value is in not_in_vocabulary. |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-risk">amount vs risk</a> (default) | amount vs risk | inferred | Results, ERPs and behavioral adjustments: "participants are more likely to choose large (or risky) gambles after such losses."<br>Materials and Methods, Procedure: "Within these ranges, the frequency of possible outcomes was weighted such that the mean expected value of each trial was"<br>A large card can win more but can lose more; the authors call the large decks risky. Expected value is the same for both kinds of deck, so the choice is between a bigger possible win and a bigger possible loss, as for the Iowa decks. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | stated | Materials and Methods, Procedure: "Again, this information remained on the screen for 1000 msec and was followed by an intertrial interval of 500 msec."<br>Each choice between two cards is one trial that ends with the outcomes of both. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Fig. 1 caption: "Participants were presented on each trial with a choice of two colored cards, one of which they selected with a left- or right-hand keypress."<br>One of the two cards is picked. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | **2** | 4 (differs) | stated | Fig. 1 caption: "Participants were presented on each trial with a choice of two colored cards, one of which they selected with a left- or right-hand keypress." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Fig. 1 caption: "Participants were presented on each trial with a choice of two colored cards, one of which they selected with a left- or right-hand keypress."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Fig. 1 caption: "Participants were presented on each trial with a choice of two colored cards, one of which they selected with a left- or right-hand keypress."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | outcome | stated | Materials and Methods, Procedure: "a number (either positive or negative) appeared on the card for 1000 msec to indicate how much money they won or lost on the trial" |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-both">both</a> | both | stated | Materials and Methods, Procedure: "a number (either positive or negative) appeared on the card for 1000 msec to indicate how much money they won or lost on the trial" |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-choice">choice</a> | choice | inferred | Materials and Methods, Procedure: "were asked to imagine that these rectangles were cards dealt from a randomly shuffled deck containing cards of four colors."<br>Materials and Methods, Procedure: "The outcome of each trial was determined pseudorandomly with the constraint that each participant experienced equal numbers of small wins"<br>As presented, the card chosen decides what is won or lost. In fact only the magnitude follows from the choice (the color); whether it is a win or a loss is set pseudorandomly. |
| Motivator: *What type of outcome is it?* | <a href="../tasks/vocabulary.html#motivator-outcome-type-money">money</a> | money | stated | Materials and Methods, Procedure: "Two of the colors were always associated with large outcomes, which were wins or losses of 32"<br>Outcomes are in cents. The instruction quoted in the paper speaks of a points total, but the paper says the numbers show money won or lost and that the winnings were paid. |
| Motivator: *Is the outcome real?* | **<a href="../tasks/vocabulary.html#motivator-real-paid">paid</a>** | paid, hypothetical (differs) | stated | Materials and Methods, Procedure: "They were (truthfully) told that they would keep whatever money they won playing the game, in addition to their course" |
| Phases | none | none | inferred | The same game runs for all 15 blocks; no learning, test or other phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Materials and Methods, Procedure: "they were presented with two colored rectangles displayed on either side of a fixation point" |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-game-objects">game objects</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a> | value amounts, game objects | stated | Materials and Methods, Procedure: "were asked to imagine that these rectangles were cards dealt from a randomly shuffled deck containing cards of four colors."<br>Materials and Methods, Procedure: "a number (either positive or negative) appeared on the card for 1000 msec to indicate how much money they won or lost on the trial"<br>The colored rectangles are presented as cards; the outcomes are amounts of money shown as numbers. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | keys or buttons, computer screen | stated | Materials and Methods, Procedure: "in front of a computer screen in an electromagnetically shielded room."<br>Materials and Methods, Procedure: "This pair of cards remained on the screen until the participant selected one of them by pressing a button with either their left or right index finger, corresponding to the location of the chosen card."<br>The Fig. 1 caption calls the response a keypress; whether the buttons were on a keyboard or a response box is not said, and keys_or_buttons covers both. |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>** | self paced trials (differs) | stated | Materials and Methods, Procedure: "This pair of cards remained on the screen until the participant selected one of them"<br>Materials and Methods, Procedure: "The colors presented on any given trial were randomized with the constraint that each possible pairing occurred with equal frequency."<br>Materials and Methods, Procedure: "After their response, the chosen card was highlighted with a thick white border for 500 msec, after which time a number (either positive or negative) appeared on the card"<br>Materials and Methods, Procedure: "appeared on the card for 1000 msec"<br>Materials and Methods, Procedure: "Again, this information remained on the screen for 1000 msec and was followed by an intertrial interval of 500 msec."<br>Materials and Methods, Procedure: "After an additional interval of 500 msec, the participants were shown what they would have won or lost had they selected the other card."<br>The trial waits for the choice; the card pairings, and with them the outcome magnitudes and valences, are mixed within blocks. |
| Facet: Feedback | **<a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a>, <a href="../tasks/vocabulary.html#facet-feedback-block-feedback">block feedback</a>** | trial feedback (differs) | stated | Materials and Methods, Procedure: "a number (either positive or negative) appeared on the card for 1000 msec to indicate how much money they won or lost on the trial"<br>Materials and Methods, Procedure: "They were informed about their current cumulative winnings at the end of each block."<br>The outcome of the unchosen card is recorded at the rule outcome_knowledge. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Materials and Methods, Participants: "Sixteen right-handed participants (eight females and eight males, 18 –22 years of age), all undergraduates at Princeton University" |

### Settings and material

**Material:** Colored rectangles presented as playing cards in four colors (red, green, blue, purple), two per trial, with a positive or negative number of cents shown on a card as its outcome.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | 6-11 (small decks); 32-40 (large decks); each a win or a loss | cents | stated | Materials and Methods, Procedure: "because small outcomes varied between 6 and 11¢ and large outcomes varied between 32 and 40¢." |
| `expected_value` | +1 for both small and large decks | cents per trial | stated | Materials and Methods, Procedure: "Within these ranges, the frequency of possible outcomes was weighted such that the mean expected value of each trial was"<br>Materials and Methods, Procedure: "Thus, participants won $4.80 on average."<br>The value +1 cent is in the extracted text with a garbled plus sign; 480 trials at +1 cent gives the stated average of $4.80. No setting of the vocabulary says it; see not_in_vocabulary. |
| <a href="../tasks/vocabulary.html#setting-reward-probability">reward probability</a> | 0.5 (equal numbers of wins and losses for each magnitude) | proportion of trials won | inferred | Materials and Methods, Procedure: "The outcome of each trial was determined pseudorandomly with the constraint that each participant experienced equal numbers of small wins"<br>Materials and Methods, Procedure: "and small losses and equal numbers of large wins and large losses."<br>Equal numbers of wins and losses within each magnitude means each chosen card won on half of the trials of its kind. |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 4 | decks (card colors) | stated | Materials and Methods, Procedure: "Four colors of cards were used: red, green, blue, and purple." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 0.5 of trials offer one large and one small card; 0.5 offer two small or two large cards | proportion of trials | stated | Materials and Methods, Procedure: "Thus, on half of all trials, participants chose between one large card and one small card. The other half of trials involved selecting between two small cards or between two large cards."<br>The share of trials of one type (a mixed large-small pair) is set by the design through equal frequencies of every color pairing. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 480 in 15 equal blocks (32 per block) | trials | stated | Materials and Methods, Procedure: "There were 480 trials total, divided into 15 equal blocks."<br>32 per block is 480 divided by 15. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits about 1 m from a computer screen in a shielded room and is told to imagine that the rectangles on the screen are cards dealt from a shuffled deck of four colors, and to use any strategy to maximize the total. | stated | Materials and Methods, Procedure: "were asked to imagine that these rectangles were cards dealt from a randomly shuffled deck containing cards of four colors."<br>Materials and Methods, Procedure: "use any strategy you want to help you maximize your points total." |
| 2 | Two colored cards appear, one on each side of a fixation point, and stay until the participant picks one by pressing the left or right button with the index finger of that hand. | stated | Materials and Methods, Procedure: "This pair of cards remained on the screen until the participant selected one of them by pressing a button with either their left or right index finger, corresponding to the location of the chosen card." |
| 3 | The chosen card gets a thick white border for 500 ms. | stated | Materials and Methods, Procedure: "After their response, the chosen card was highlighted with a thick white border for 500 msec" |
| 4 | A positive or negative number appears on the chosen card for 1000 ms: the cents won or lost (the chosen outcome). | stated | Materials and Methods, Procedure: "a number (either positive or negative) appeared on the card for 1000 msec to indicate how much money they won or lost on the trial; this was the chosen outcome." |
| 5 | After 500 ms more, the participant is shown for 1000 ms what the other card would have won or lost (the alternative outcome). | stated | Materials and Methods, Procedure: "After an additional interval of 500 msec, the participants were shown what they would have won or lost had they selected the other card. We called this the alternative outcome." |
| 6 | After a 500-ms intertrial interval the next pair of cards appears. | stated | Materials and Methods, Procedure: "followed by an intertrial interval of 500 msec." |
| 7 | At the end of each block of 32 trials the participant is told the cumulative winnings, and is paid them at the end in addition to course credit. | stated | Materials and Methods, Procedure: "They were informed about their current cumulative winnings at the end of each block."<br>Materials and Methods, Procedure: "They were (truthfully) told that they would keep whatever money they won playing the game, in addition to their course" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Reward magnitude of the chosen outcome: small (6-11 cents), large (32-40 cents); set by the color of the card the participant chooses | stated | Materials and Methods, Procedure: "Two of the colors were always associated with large outcomes, which were wins or losses of 32" |
| Reward valence of the chosen outcome: win, loss; set pseudorandomly with equal numbers for each magnitude | stated | Materials and Methods, Procedure: "The outcome of each trial was determined pseudorandomly with the constraint that each participant experienced equal numbers of small wins" |
| Card pair offered: one large and one small, two small, two large (every color pairing equally often, identical colors allowed) | stated | Materials and Methods, Procedure: "The colors presented on any given trial were randomized with the constraint that each possible pairing occurred with equal frequency. Pairings of identical colored cards were allowed." |
| Alternative outcome: small or large, win or loss, and better or worse than the chosen outcome | stated | Fig. 4 caption: "Results are shown separately as a function of the objective reward magnitude and valence of these outcomes ( a) and the value of these outcomes relative to the chosen outcome on the trial ( b)."<br>These are analysis categories of the alternative outcome; how its value was generated is not described. |
| Assignment of the four colors to large and small decks: varied across participants | stated | Materials and Methods, Procedure: "The assignment of colors to reward magnitudes was varied across participants." |

| Measurement | Basis | Evidence |
|---|---|---|
| Proportion of large-deck choices, and its stability between the two halves of the session | stated | Results, Behavioral results: "The proportion of large decks selected by participants varied between 0.38 and 0.66" |
| Choice of a large card after a win or a loss on the previous trial, and choice of a deck after the alternative outcome of the previous trial | stated | Results, Behavioral results: "Participants were more likely to select a large card if they had lost money on the previous trial than if they had won money"<br>Results, Behavioral results: "They were more likely to choose decks that on the previous trial had been associated with positive alternative outcomes" |
| Response time to choose a small or a large card | stated | Results, Behavioral results: "the greater the proportion of small (or large) choices made by a participant, the faster they were to select a small (or large) card" |
| P300 amplitude to chosen and alternative outcomes: most positive peak at Pz 200-600 ms after the outcome, on single trials | stated | Materials and Methods, EEG methods and analysis: "We measured P300 amplitude on individual trials as the most positive peak in the waveform at electrode location Pz in the period 200 – 600 msec after feedback onset, after 2 Hz low-pass filtering." |
| Feedback negativity to chosen and alternative outcomes: base-to-peak amplitude of the most negative peak 200-400 ms after the outcome in averaged waveforms, maximal at FCz | stated | Materials and Methods, EEG methods and analysis: "We quantified the feedback negativity in the averaged ERP waveforms for each participant as the base-to-peak difference in voltage between the most negative peak 200 – 400 msec after stimulus onset and the average voltage of the immediately preceding and following positive peaks." |
| Scalp distribution of both components over 15 electrodes (anteroposterior by lateral location) | stated | Materials and Methods, EEG methods and analysis: "component amplitudes were calculated across 15 electrode locations that were chosen to cover scalp areas known from previous studies to be the focus of the feedback negativity and P300." |
| Feedback negativity and P300 effects compared between participants split by the size of their behavioral adjustment after losses and after missed large wins | stated | Results, ERPs and behavioral adjustments: "we divided the participants into two groups on the basis of the size of their behavioral adjustment after losses of money on the chosen outcome."<br>Results, ERPs and behavioral adjustments: "we divided the participants into two groups on the basis of the size of their behavioral adjustment after trials in which they failed to select a card associated with a large win." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reward consumption](../processes/reward_anticipation_and_motivation.md#hed-reward-consumption) | authors | Abstract: "suggesting that these two fundamental features of rewarding stimuli are evaluated rapidly and separately in the human brain."<br>The paper is about the brain's response to received gains and losses. |
| [Risk processing](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-risk-processing) | authors | Abstract: "individual differences in the amplitude of the feedback negativity correlated with individual differences in risk-taking behavior observed after monetary losses" |
| [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use) | authors | Discussion: "Instead, the result provides evidence of higher-level strategic adjustments." |
| [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning) | authors | Discussion: "Interestingly, evidence of associative learning effects were apparent in participants' responses to alternative outcomes."<br>The authors test the reinforcement-learning account of the feedback negativity and find learning effects only for alternative outcomes. |
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | catalog |  |
| [Reward prediction error](../processes/associative_learning_and_reinforcement.md#hed-reward-prediction-error) | catalog |  |

### Participants and recording

**Participants:** n = 16. Sixteen right-handed undergraduates at Princeton University (eight females, eight males), 18-22 years of age, who received course credit and a monetary bonus that depended on the game.

**Recorded:** EEG (31 scalp channels, Ag-AgCl electrodes in a fabric cap, left-mastoid reference re-referenced to linked mastoids, 250 Hz), EOG (above and below the right eye, outer canthi)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule outcome_knowledge | `experienced_with_foregone_outcome` | The player learns what pays by choosing, and after each choice is also shown what the unchosen option or options would have paid (full or counterfactual feedback). Defined by the foregone outcome being shown after the chosen one; a full-feedback bandit or a regret task with two wheels of fortune would fall in it. No candidate in data/vocabulary_candidates.json is the same idea. | Materials and Methods, Procedure: "After an additional interval of 500 msec, the participants were shown what they would have won or lost had they selected the other card. We called this the alternative outcome." |
| setting expected_value | `expected_value` | The mean payoff per choice of an option or per trial that the design fixes, as against the size of a single outcome (reward_magnitude) or its chance (reward_probability). Here both kinds of deck have the same expected value; the net loss per ten cards of the Iowa disadvantageous decks would also fall in it. Related to the candidate cand_census__choose_for_a_payoff__payoff_structure, which names payoff structures but not this quantity. | Materials and Methods, Procedure: "Within these ranges, the frequency of possible outcomes was weighted such that the mean expected value of each trial was" |

### Game model limits

After each choice the participant is also shown what the other card would have paid, which the model can only say as learning from the outcome of the choice (proposed value of the rule outcome_knowledge: experienced_with_foregone_outcome). That the card colors have the same expected value, none being the better choice, is only in the settings (proposed setting expected_value).

### Notes

Not stated in the paper: any practice, the full instructions (only one quoted sentence is given), what the screen showed during the 500-ms interval between outcomes, where the alternative outcome was shown (presumably on the unchosen card), how the alternative outcome's value was generated, the size of the cards or the viewing angle, the response device beyond 'a button' and 'keypress', and whether there was any time limit for the choice (the cards stay until a choice). The quoted instruction speaks of a points total although the outcomes are money. The start of the Procedure paragraph on outcome ranges (the text before 'because small outcomes varied') is missing from the extracted text, and the plus and cent signs of the expected value are garbled. The outcome of a trial depends on the choice only through its magnitude; the participants were not told that valence was random or that colors carried magnitude. Timing: delay to outcome 500 ms; stimulus duration 1000 ms (chosen outcome); 1000 (alternative outcome); between stimuli 500 ms; between trials 500 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Gambling game with two colored cards (chosen and alternative outcomes): not_in_vocabulary name 'expected_value' is not a name the vocabulary has for the part setting
- Gambling game with two colored cards (chosen and alternative outcomes): 1 answers use the nearest value
- Gambling game with two colored cards (chosen and alternative outcomes): 4 differences from the base form of hedtsk_iowa_gambling
- Gambling game with two colored cards (chosen and alternative outcomes):   game_answer options: '2', catalog '4'
- Gambling game with two colored cards (chosen and alternative outcomes):   motivator real: ['paid'], catalog ['hypothetical', 'paid']
- Gambling game with two colored cards (chosen and alternative outcomes):   facet trial_structure: ['interleaved_trials', 'self_paced_trials'], catalog ['self_paced_trials']
- Gambling game with two colored cards (chosen and alternative outcomes):   facet feedback: ['block_feedback', 'trial_feedback'], catalog ['trial_feedback']
- Gambling game with two colored cards (chosen and alternative outcomes): relation is `new_variant` but no coded part of the job differs; keep it only for a change of job the vocabulary cannot code, said in the note
