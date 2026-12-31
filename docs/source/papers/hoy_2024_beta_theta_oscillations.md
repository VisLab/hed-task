# Hoy et al. (2024)

:::{warning}
**Draft model.** Coded 2026-12-07 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Hoy, C. W., de Hemptinne, C., Wang, S. S., Harmer, C. J., Apps, M. A. J., Husain, M., Starr, P. A., &amp; Little, S. (2024). Beta and theta oscillations track effort and previous reward in the human basal ganglia and prefrontal cortex during decision making. Proceedings of the National Academy of Sciences, 121(31), e2322869121.

**Paper:** DOI [10.1073/pnas.2322869121](https://doi.org/10.1073/pnas.2322869121); [full text read](https://doi.org/10.1073/pnas.2322869121)

**Datasets:** NEMAR [nm000476](https://nemar.org/dataexplorer/detail?dataset_id=nm000476); OSF [jq6z4](https://doi.org/10.17605/OSF.IO/JQ6Z4)

**Model file:** `data/paper_models/hoy_2024_beta_theta_oscillations.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-07): The published paper; full text extracted from the PDF.
- **supplement** (supplement; not read): SI Appendix of the paper: Table S1 (demographics and recording details), Fig. S1 and S2, Tables S2 and S3, Supplementary Analyses 1-3. Not downloaded.
- **dataset readme** (dataset file; full text, 2026-12-07): README.md of NEMAR dataset nm000476 (a BIDS repackaging of the OSF release jq6z4).
- **dataset participants** (dataset file; full text, 2026-12-07): participants.tsv and participants.json of NEMAR dataset nm000476.
- **dataset description** (dataset file; full text, 2026-12-07): dataset_description.json and .nemar/metadata.json of NEMAR dataset nm000476 (title and description of the dataset).

## Session structure

**task session (all four participants, twice).** Done in the laboratory, with the devices chronically implanted, outside the perioperative period, on the patient's usual medication and clinical DBS. The participant first squeezes the dynamometer as hard as possible three times to set the maximum force, then makes 75 accept-or-reject choices in three blocks of 25, then carries out the squeezes of a random draw of the offers in point-collection trials. Each participant did the task twice, 150 choices in all.

**Order of the parts:** fixed. Methods, Experimental design: "Individualized maximum force was measured at the beginning of each session by asking participants to squeeze the dynamometer as strongly as possible on three trials." Methods, Experimental design: "participants performed actual force squeeze of a dynamometer during "point collection" trials at the end of the decision-making blocks from a random draw of previously completed trials." Methods, Experimental design: "Participants completed three blocks of 25 decision trials per session and performed the task twice, yielding 150 total choice trials per participant." Methods, Experimental design: "These data were collected in the laboratory while patients were on their regular dopaminergic medications and while subcortical DBS was delivered using their clinical settings." Introduction: "people with PD outside the perioperative period" The order of the parts within a session follows from the paper: maximum force at the beginning, choice blocks, point collection at the end. Whether the two runs were on the same day is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | maximum voluntary contraction: three squeezes of the dynamometer as hard as possible | not modeled here | Sets the 100% against which the effort levels are scaled. No catalog task. |
| 2 | effort-based decision task, three blocks of 25 choices | modeled below: **Effort-based decision making task (apple trees, grip-force effort)** | With a rest break between blocks (length not stated). The first trial of each block is left out of the analyses. |
| 3 | point-collection trials: real squeezes for a random draw of the offers | not modeled here | Part of the modeled task as its deferred effort; see combined_with. Number of trials not stated. |

**PFC stimulation sessions (participant PD5 only).** Three more sessions of the same task for one participant, with stimulation of the prefrontal cortex turned on in some blocks and off in others: 4 blocks (100 trials) on and 4 blocks (100 trials) off over the three sessions, in a single-blinded, randomized order counterbalanced across the runs. Pallidal DBS stayed on throughout. No neural recordings were usable from these sessions.

**Order of the parts:** counterbalanced. Methods, Experimental design: "One participant (PD5; GPi) performed an additional three task sessions while receiving stimulation to the PFC." Methods, Experimental design: "PFC stimulation was turned ON (4 blocks, 100 trials; 4 V amplitude, 130 Hz frequency, 70 µs pulse width, most lateral contact; see Fig. 4A) or OFF (4 blocks, 100 trials) across blocks within each session in a single-blinded, randomized, and counterbalanced (across the three task runs) order." Methods, Experimental design: "Neural recordings are not available from these sessions due to stimulation-related artifacts." The paper does not say whether the maximum force measure and the point-collection trials were repeated in these sessions; the same task is described, so they probably were.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | effort-based decision task with PFC stimulation on or off by block | modeled below: **Effort-based decision making task (apple trees, grip-force effort)** | 8 blocks of 25 over three sessions; 4 on, 4 off. |

## Effort-based decision making task (apple trees, grip-force effort)

A picture of an apple tree appears: the number of apples is the points on offer, and a yellow mark on the trunk shows how hard a hand grip must be squeezed to get them. After 1.5 s the screen shows which arrow key means accept and which reject, and the participant presses one. The squeezes themselves are done only at the end of the session, for a random draw of the offers.

**In the study:** The only task of the study, done by four patients with Parkinson's disease who had chronically implanted sensing DBS devices; one of them (PD5) also did it in three sessions with prefrontal stimulation on or off by block.

**In the dataset:** [nm000476](https://nemar.org/dataexplorer/detail?dataset_id=nm000476) `effort`

### Relation to the catalog

**Base form of [Effort-Based Decision-Making Task](../tasks/hedtsk_effort_based_decision_making.md).** Closest to the Grip-Force Effort Task variant: one offer of points for a share of maximum grip force, accepted or rejected (the apple-tree task the paper cites as previously validated). It differs from that variant in that the squeezes are not made after each choice but at the end of the session for a random draw of offers, the reward is points shown as apples rather than money, and the key for accept or reject is shown only 1.5 s after the offer and changes from trial to trial. PD5's prefrontal stimulation blocks are a manipulation applied to the same task.

The model differs from the base form on 5 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-choose-for-payoff">Choose for a payoff</a> | Choose for a payoff | stated | Results: "We utilized a validated decision-making paradigm which explicitly requires accept/reject choices that trade off reward versus effort, with levels of physical effort required to obtain different levels of reward parametrically manipulated across trials (Fig. 1A)."<br>No choice is correct by instruction; the participant decides whether an offer of points is worth its effort. |
| Rule: *Does a cue say which payoffs are in force?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-cue-none">none</a> (default) | none | inferred | The offer itself states the payoff and the effort; no separate cue says which payoffs are in force. |
| Rule: *Does what pays change?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-contingency-stability-fixed">fixed</a> (default) | fixed | inferred | Discussion: "Although the rewards on consecutive trials were independent in our laboratory paradigm"<br>Each offer is described on the screen and pays what it shows; nothing changes in what an option pays over the run. |
| Rule: *What are the options?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-option-set-two-described">two described</a> (nearest value) | two described | inferred | Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand."<br>Fig. 1 caption: "a single trial where an offer is made of a certain number of points (apples) for a particular level of physical effort (yellow marker height) required to obtain this reward."<br>There is one described offer per trial, which the participant accepts or turns down; what rejecting yields is not stated, presumably nothing for no effort. two_described is the closest value but means two options whose payoffs are both stated; the proposed value is in not_in_vocabulary. |
| Rule: *How does the player learn what pays?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-outcome-knowledge-described">described</a> | described | stated | Methods, Experimental design: "presentation of an apple tree stimulus, where the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13). A yellow mark on the trunk of the tree indicated the amount of physical effort required (16, 32, 48, 64, or 80% of maximum force) to receive the reward." |
| Rule: *What is traded against what?* | <a href="../tasks/vocabulary.html#rule-choose-for-payoff-tradeoff-amount-vs-effort">amount vs effort</a> | amount vs effort | stated | Results: "accept/reject choices that trade off reward versus effort" |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | discrete trials | assumed | The default, written when the rule became a rule of every game (2026-12-31); not yet checked against the paper. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | categories | stated | Methods, Experimental design: "participants made binary choices to accept or reject the decision"<br>Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand."<br>The offer is accepted or rejected. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | 2 | stated | Methods, Experimental design: "participants made binary choices to accept or reject the decision"<br>Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | answer each item | stated | Methods, Experimental design: "participants made binary choices to accept or reject the decision"<br>Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | inferred | Methods, Experimental design: "participants made binary choices to accept or reject the decision"<br>Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand."<br>The answer is given on every trial by keys the participant has to be taught, so the participant knew of it. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-outcome">outcome</a> | outcome | stated | Methods, Experimental design: "the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13)."<br>Points are offered and effort is spent. |
| Motivator: *Can the player gain, lose, or both?* | <a href="../tasks/vocabulary.html#motivator-sign-gain">gain</a> | gain | inferred | Points can only be gained; the cost of an offer is effort, recorded under what as effort_cost. No loss of points is described. |
| Motivator: *What earns the outcome, as the task is presented to the player?* | <a href="../tasks/vocabulary.html#motivator-earned-by-choice">choice</a> | choice | inferred | Methods, Experimental design: "participants performed actual force squeeze of a dynamometer during "point collection" trials at the end of the decision-making blocks from a random draw of previously completed trials."<br>What is won and what must be squeezed follow from the offers the participant accepts. Whether points in the collection trials are lost if the required force is not reached is not stated. |
| Motivator: *What is the outcome?* | **<a href="../tasks/vocabulary.html#motivator-what-points">points</a>, <a href="../tasks/vocabulary.html#motivator-what-effort-cost">effort cost</a>** | money, effort cost (differs) | stated | Fig. 1 caption: "an offer is made of a certain number of points (apples) for a particular level of physical effort"<br>The paper speaks only of points; it does not say they were turned into money. |
| Motivator: *Is the outcome real?* | <a href="../tasks/vocabulary.html#motivator-real-paid">paid</a> | paid | inferred | Methods, Experimental design: "participants performed actual force squeeze of a dynamometer during "point collection" trials at the end of the decision-making blocks from a random draw of previously completed trials."<br>The effort of a random draw of offers is really spent and the points collected; the other offers are not carried out. |
| Phases | none | none | inferred | No learning phases. The maximum-force measure at the start and the point collection at the end are recorded under sessions and combined_with, not as phases. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | inferred | Methods, Experimental design: "presentation of an apple tree stimulus"<br>Results, PFC Stimulation Increases Accepted Work Offers: "Stimulation was delivered at an amplitude below a threshold of detectability and without motor effects (Methods)."<br>The offer is a picture. The prefrontal stimulation was below the threshold of detection, so it adds no sense. No sound is described. |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-value-amounts">value amounts</a>, <a href="../tasks/vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a>** | value amounts (differs) | stated | Methods, Experimental design: "presentation of an apple tree stimulus, where the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13). A yellow mark on the trunk of the tree indicated the amount of physical effort required"<br>Methods, Experimental design: "One participant (PD5; GPi) performed an additional three task sessions while receiving stimulation to the PFC."<br>The tree is a picture; its apples count the points on offer (value_amounts), and the effort mark is drawn on the trunk. The cue that says which key is accept is not described. In PD5's extra sessions current is delivered to prefrontal cortex through the implanted strip (neuromodulation). The ongoing clinical DBS of all participants is their treatment, not part of the task, and is not listed. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-grip-force-device">grip force device</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a>** | keys or buttons, computer screen (differs) | stated | Methods, Experimental design: "pressing the left or right arrow keys on a keyboard, with their right hand."<br>Methods, Experimental design: "asking participants to squeeze the dynamometer as strongly as possible on three trials."<br>Methods, Surgery: "This investigational, bidirectional device allows both delivery of therapeutic stimulation and chronic recording of field potentials."<br>The keyboard and the dynamometer are stated; the screen is inferred from the picture offers. The implanted pulse generator and cortical strip deliver the prefrontal stimulation of PD5's sessions (stimulator). |
| Facet: Trial structure | **<a href="../tasks/vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a>** | self paced trials (differs) | inferred | Methods, Experimental design: "Participants were given 6 s to respond. The next offer appeared after an inter-trial interval with a uniform distribution between 1.6 and 1.8 s."<br>Results: "with levels of physical effort required to obtain different levels of reward parametrically manipulated across trials"<br>Methods, Experimental design: "PFC stimulation was turned ON (4 blocks, 100 trials"<br>Methods, Experimental design: "Participants were given 6 s to respond."<br>Methods, Behavioral and electrophysiology preprocessing: "Trials were excluded for invalid or missing responses, RTs longer than 6 s"<br>There is a 6 s limit to respond (a setting). The paper does not say whether the next offer follows the response or the end of the 6 s window, so self_paced_trials is an assumption; fixed_time_trials is equally defensible. Trials with RTs over 6 s were excluded, so the 6 s may not have ended the trial. Reward and effort levels change from trial to trial within a block. In PD5's sessions stimulation on and off are run in separate blocks. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | **none** | trial feedback (differs) | assumed | No feedback after a choice or after a block is described; whether the points collected are shown is not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | not a catalog facet | stated | Methods, Human subjects approval: "the four participants were diagnosed with idiopathic PD and mild to moderate depression and/or anxiety symptoms"<br>Patients with Parkinson's disease and depression or anxiety. Their ages are in SI Appendix Table S1, which was not read, so no age group is listed. |

### Settings and material

**Material:** A picture of an apple tree whose number of apples (1 to 13) gives the points on offer and whose yellow mark on the trunk gives the grip force required (16 to 80% of maximum), followed by a display of which arrow key is accept.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-reward-magnitude">reward magnitude</a> | 1, 4, 7, 10 or 13 | points (apples) | stated | Methods, Experimental design: "the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13)." |
| <a href="../tasks/vocabulary.html#setting-effort-level">effort level</a> | 16, 32, 48, 64 or 80 | % of maximum grip force | stated | Methods, Experimental design: "A yellow mark on the trunk of the tree indicated the amount of physical effort required (16, 32, 48, 64, or 80% of maximum force) to receive the reward." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 3 blocks of 25 per session, two sessions, 150 in all; PD5's stimulation sessions 8 blocks, 100 trials on and 100 off | choice trials | stated | Methods, Experimental design: "Participants completed three blocks of 25 decision trials per session and performed the task twice, yielding 150 total choice trials per participant."<br>Methods, Experimental design: "PFC stimulation was turned ON (4 blocks, 100 trials" |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 4 | V (PFC stimulation, PD5 only) | stated | Methods, Experimental design: "4 V amplitude, 130 Hz frequency, 70 µs pulse width, most lateral contact" |
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 130 | Hz (PFC stimulation, PD5 only) | stated | Methods, Experimental design: "4 V amplitude, 130 Hz frequency, 70 µs pulse width, most lateral contact" |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | most lateral contact of the ECoG strip over right prefrontal cortex (aimed at orbitofrontal cortex) | - | stated | Methods, Surgery: "patients were implanted with a flexible 4-contact electrocorticography (ECoG) lead (Medtronic 5387A) in the subdural space over the right PFC (Fig. 1B)."<br>Methods, Experimental design: "4 V amplitude, 130 Hz frequency, 70 µs pulse width, most lateral contact" |

### Combined games

- produce movement, chained. The grip squeezes of a random draw of the offers are carried out at the end of the session in point-collection trials, not after each choice. chained is the nearest form; see not_in_vocabulary.

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | At the start of the session the participant squeezes the dynamometer as hard as possible three times; the strongest squeeze is the maximum force. | stated | Methods, Experimental design: "Individualized maximum force was measured at the beginning of each session by asking participants to squeeze the dynamometer as strongly as possible on three trials. The maximum force exerted across those three trials was taken as the participant's maximal voluntary contraction." |
| 2 | On each trial an apple tree appears: the number of apples is the points on offer and a yellow mark on the trunk the force required. | stated | Methods, Experimental design: "presentation of an apple tree stimulus, where the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13). A yellow mark on the trunk of the tree indicated the amount of physical effort required (16, 32, 48, 64, or 80% of maximum force) to receive the reward." |
| 3 | 1.5 s after the offer appears, the screen shows which arrow key means accept and which reject; the mapping is random from trial to trial. | stated | Methods, Experimental design: "Motor mappings for the left and right choice were revealed 1.5 s after the initial offer stimulus onset and randomized across trials." |
| 4 | The participant presses the left or right arrow key with the right hand to accept or reject the offer, within 6 s. | stated | Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand."<br>Methods, Experimental design: "Participants were given 6 s to respond." |
| 5 | After 1.6 to 1.8 s the next offer appears; there are three blocks of 25 offers. | stated | Methods, Experimental design: "The next offer appeared after an inter-trial interval with a uniform distribution between 1.6 and 1.8 s." |
| 6 | After the choice blocks, the participant squeezes the dynamometer for a random draw of the offers already made, to collect the points. | stated | Methods, Experimental design: "To avoid fatigue influencing decisions or confounding effects of force grip preparation, participants performed actual force squeeze of a dynamometer during "point collection" trials at the end of the decision-making blocks from a random draw of previously completed trials."<br>The paper does not say whether rejected offers can be drawn or what happens if the force is not reached. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Reward: 1, 4, 7, 10 or 13 points | stated | Methods, Experimental design: "the number of apples corresponded to potential point rewards (1, 4, 7, 10, or 13)." |
| Effort: 16, 32, 48, 64 or 80% of maximum grip force | stated | Methods, Experimental design: "the amount of physical effort required (16, 32, 48, 64, or 80% of maximum force)" |
| Key mapping of accept and reject: left or right, random by trial | stated | Methods, Experimental design: "Motor mappings for the left and right choice were revealed 1.5 s after the initial offer stimulus onset and randomized across trials."<br>A counterbalancing device to keep motor preparation out of the decision window, not a factor of interest. |
| PFC stimulation (PD5 only): on, off, by block | stated | Methods, Experimental design: "PFC stimulation was turned ON (4 blocks, 100 trials; 4 V amplitude, 130 Hz frequency, 70 µs pulse width, most lateral contact; see Fig. 4A) or OFF (4 blocks, 100 trials) across blocks within each session in a single-blinded, randomized, and counterbalanced (across the three task runs) order." |

| Measurement | Basis | Evidence |
|---|---|---|
| Choice: accept or reject, and the percentage of offers accepted by reward and effort level | stated | Fig. 1 caption: "Group-averaged behavior showing the percentage of accepted offers at different levels of reward and effort" |
| Response time of the choice | stated | Results, Behavioral Performance: "Group-level mean reaction times (RTs) were 2.86" |
| Model parameters per participant: effort weight k of the subjective value R - k E^2 and the softmax temperature; subjective value, p(Accept) and decision ease of each offer | stated | Methods, Behavioral analyses: "Acceptance of offers was modeled on a per-participant basis to determine individual SV using a parabolic function"<br>Methods, Behavioral analyses: "decision ease was operationalized as abs(p(Accept) − 0.5)" |
| Single-trial theta (4-7 Hz) and low beta (peak-centered within 12-20 Hz) power of prefrontal and basal ganglia LFP, 0.5 to 1.5 s after the offer | stated | Methods, Time-frequency representations: "Single-trial power was then computed as the average of power values within a priori determined theta (4 to 7 Hz) and low beta ranges (participant and electrode-specific peak) from 0.5 to 1.5 s." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Value-based decision making](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-value-based-decision-making) | authors | Results, Neural Signatures of Effort and Previous Reward: "To investigate how these regions process reward and effort information during value-based decision making" |
| [Valuation](../processes/value_based_decision_making_under_risk_and_uncertainty.md#hed-valuation) | authors | Introduction: "Computational modeling of these choice patterns can quantify how participants weigh and combine reward and effort into subjective value (SV)" |
| [Effort allocation](../processes/reward_anticipation_and_motivation.md#hed-effort-allocation) | catalog |  |
| [Reward anticipation](../processes/reward_anticipation_and_motivation.md#hed-reward-anticipation) | catalog |  |
| [Approach motivation](../processes/reward_anticipation_and_motivation.md#hed-approach-motivation) | catalog |  |

### Participants and recording

**Participants:** n = 4. Four people with idiopathic Parkinson's disease and mild to moderate depression and/or anxiety, implanted for motor symptoms with a unilateral DBS lead (two STN, two GP) and an ECoG strip over right prefrontal cortex on a sensing pulse generator; tested on their usual medication and clinical DBS. Ages and sex are in SI Appendix Table S1 (not read). The dataset lists a fifth subject (PMC10) with raw runs only.

**Recorded:** Bipolar LFP from a subdural ECoG strip over right prefrontal cortex (orbitofrontal or frontopolar), 422 Hz (500 Hz for PD1), Bipolar LFP from the DBS lead in the subthalamic nucleus or globus pallidus, Dynamometer force and stimulus timing on a Biopac system, with surface EMG over the extension wires for synchronization

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule option_set | `one_offer_accept_or_reject` | Each trial presents one option with its payoff and cost stated, and the player accepts it or turns it down for a fixed default that is the same on every trial (usually nothing). It differs from two_described, where two options are both described and compared. Another task in this class: a mixed-gamble task where each 50/50 gamble is accepted or rejected (as in Tom et al. 2007). No candidate in data/vocabulary_candidates.json is the same idea; cand_interact_with_agent__second_mover_options__accept_reject is an accept-or-reject move in a game against another player, a different game type. | Methods, Experimental design: "On each decision trial, participants made binary choices to accept or reject the decision by pressing the left or right arrow keys on a keyboard, with their right hand." |
| combined_with | `deferred_on_sample` | The second game is played after all trials of the main game are over, on a random draw of the main game's trials: the options chosen then are carried out or settled. chained says the outcome of each trial starts the next game at once. Another task in this class: a cognitive effort discounting task in which the n-back level chosen on some randomly drawn trials is done at the end (an example from general knowledge of that literature, not checked against a paper). No candidate in data/vocabulary_candidates.json is the same idea. | Results: "Force exertion was completed at the end of the session to avoid fatigue and movement confounds"<br>Methods, Experimental design: "at the end of the decision-making blocks from a random draw of previously completed trials." |

### Game model limits

Each trial has one offer that the participant accepts or turns down, and the model can only say this as two described options, the nearest value; what turning it down yields is not stated (proposed value of the rule option_set: one_offer_accept_or_reject). The squeezes are not made after each choice but at the end of the session for a random draw of the offers, which the model can only say as a movement chained to the choice (proposed value of combined_with: deferred_on_sample).

### Notes

The brief for this model described the task as done during DBS surgery; the paper says it was done in the laboratory with chronically implanted devices, outside the perioperative period, and the model follows the paper. The SI Appendix was not read: it holds the demographics and recording details (Table S1, so ages and sex are unknown here), RT figures, full model tables and the supplementary analyses; the main text gives the task methods in full. Not stated in the main text: what rejecting an offer yields; whether points were turned into money or any payment; how many point-collection trials there were, whether rejected offers could be drawn, and what happened if the required force was not reached; whether points or any feedback were shown; what the key-mapping display looked like; whether each block held each of the 25 reward-effort pairs once; practice and instructions; whether the two runs were on the same day; whether maximum force and point collection were repeated in PD5's stimulation sessions. Dataset files that disagree with the paper: (1) README.md:3 calls the recordings 'intraoperative DBS recordings'; the paper says they were made in the laboratory with chronic implants, outside the perioperative period. (2) README.md:5 says '5 subjects', and participants.tsv:6 lists a fifth subject sub-PMC10 (raw runs only per participants.json:9); the paper reports four participants (PD1, PD3, PD4, PD5). (3) dataset_description.json:2 names the dataset '... (DBS surgery)'. (4) .nemar/metadata.json:4 has the same '(DBS surgery)' title, .nemar/metadata.json:5 describes 'Intraoperative local field potential recordings ... in five patients undergoing deep brain stimulation surgery', and .nemar/metadata.json:6 says 'Intraoperative bipolar LFP'; the paper gives four patients recorded chronically after surgery. Timing: onset to onset 1.5 s (offer onset to display of the key mapping); response deadline 6 s; between trials 1.6-1.8 s, uniform; stimulus duration 70 microseconds (pulse width of the PFC stimulation, PD5 only).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Effort-based decision making task (apple trees, grip-force effort): 2 answers are still `assumed`
- Effort-based decision making task (apple trees, grip-force effort): 1 answers use the nearest value
- Effort-based decision making task (apple trees, grip-force effort): 5 differences from the base form of hedtsk_effort_based_decision_making
- Effort-based decision making task (apple trees, grip-force effort):   motivator what: ['effort_cost', 'points'], catalog ['effort_cost', 'money']
- Effort-based decision making task (apple trees, grip-force effort):   facet stimulus_type: ['neuromodulation', 'pictures', 'value_amounts'], catalog ['value_amounts']
- Effort-based decision making task (apple trees, grip-force effort):   facet task_io_device: ['computer_screen', 'grip_force_device', 'keys_or_buttons', 'stimulator'], catalog ['computer_screen', 'keys_or_buttons']
- Effort-based decision making task (apple trees, grip-force effort):   facet trial_structure: ['blocked_trials', 'deadline_trials', 'interleaved_trials', 'self_paced_trials'], catalog ['self_paced_trials']
- Effort-based decision making task (apple trees, grip-force effort):   facet feedback: [], catalog ['trial_feedback']
