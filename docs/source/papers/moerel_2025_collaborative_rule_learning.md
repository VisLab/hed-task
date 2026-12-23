# Moerel et al. (2025)

:::{warning}
**Draft model.** Coded 2026-12-04 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Moerel, D., Grootswagers, T., Quek, G. L., Smit, S., &amp; Varlet, M. (2025). Collaborative rule learning promotes interbrain information alignment. PLoS Biology, 23(11), e3003479.

**Paper:** DOI [10.1371/journal.pbio.3003479](https://doi.org/10.1371/journal.pbio.3003479); [full text read](https://doi.org/10.1371/journal.pbio.3003479)

**Datasets:** NEMAR [on006802](https://nemar.org/dataexplorer/detail?dataset_id=on006802); OpenNeuro [ds006802](https://openneuro.org/datasets/ds006802)

**Model file:** `data/paper_models/moerel_2025_collaborative_rule_learning.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-04): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-04): README.md of dataset on006802 (OpenNeuro ds006802), Experiment Details.
- **dataset sidecar** (dataset file; full text, 2026-12-04): task-categorisation_events.json of dataset on006802 (OpenNeuro ds006802): column descriptions, including task_part_number and the responses of both partners.

**Tasks modeled:** Categorization task, Part 1: agree on four groups together, Categorization task, Part 2: categorize by the agreed groups, Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test)

## Session structure

**pair EEG session.** One EEG session of about 2 hours, with both partners recorded at once, sitting back to back: the transfer task as a pre-test, then Part 1 and Part 2 of the categorization task, then the transfer task again as a post-test.

**Order of the parts:** fixed. Introduction: "before and after participants agreed on the categorization rules and performed the categorization task." Methods 4.2, Participants: "The EEG session took approximately 2 hours to complete, and participants received AU$30/ hour for their participation." task_part_number: "part of the experiment: pre-test (1), main categorisation task (2), or post-test (3)" (source: dataset sidecar) The pre-test comes before the pair agrees on the groups and the post-test after the categorization task; Part 1 must precede Part 2. The dataset numbers the parts 1 to 3 in this order. Practice, if any, is not mentioned.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | transfer task, pre-test | modeled below: **Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test)** | Three streams, about 5 min. |
| 2 | categorization task, part 1 | modeled below: **Categorization task, Part 1: agree on four groups together** | Once; duration not stated. |
| 3 | categorization task, part 2 | modeled below: **Categorization task, Part 2: categorize by the agreed groups** | 20 blocks of 32 trials with self-paced breaks, about 30-45 min. |
| 4 | transfer task, post-test | modeled below: **Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test)** | Three streams, about 5 min. |

## Categorization task, Part 1: agree on four groups together

The two partners see the same 16 striped images on their own screens and, talking freely and sharing one cursor, drag the images into four groups of four. To make the groups they must pick two of the four ways the images differ and ignore the other two; both must approve the grouping before going on.

**In the study:** First part of the main categorization task; done once, by the two members of a pair together. The EEG of this part was not analyzed.

**In the dataset:** [on006802](https://nemar.org/dataexplorer/detail?dataset_id=on006802) `categorisation`

### Relation to the catalog

**New task.** No catalog task has two people agree on a grouping together. Wisconsin Card Sorting also sorts cards by one of several dimensions, but there the rule is hidden and learned from feedback by one person.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | none fits (proposed: `agree_with_partner`) | inferred | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Methods 4.3.1, Categorization task: "Participants were allowed to talk to each other during this part. They could both move the stimuli and were able to observe the movements of the other person as their computer screens showed identical displays."<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed."<br>Results 2.1, Commonly agreed-upon rules and behavioral alignment: "This means that the stimulus sorting rules were indeed arbitrary, in that different pairs of individuals derived different sets of rules during the communication phase."<br>The partners jointly make an arbitrary grouping and must agree on it; nothing is paid and no grouping is correct. Play against another player needs a payoff that depends on the other player's move and a partner with a stake in the outcome; here there is no payoff at all, only an agreement to reach. Solve a puzzle needs an answer that has to be worked out, but any two of the four dimensions give a valid grouping, so there is nothing to solve beyond choosing. The other game types do not describe a joint choice. No game type covers two people cooperating to reach an agreement, so the value is left empty; see not_in_vocabulary. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Each image is put in one of four labeled areas of the screen. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 4 | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled" |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | inferred | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed."<br>The images are on the screen while they are sorted. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Each of the 16 images is put in one of four groups; the two partners give one grouping, which both approve. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods 4.2, Participants: "The EEG session took approximately 2 hours to complete, and participants received AU$30/ hour for their participation."<br>Participants were paid by the hour for taking part, which is not a motivator; no reward, points or loss tied to performance is described. |
| Phases | none | inferred | The sorting is a single episode with no phases of its own. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)."<br>Each image is a field of lines, thick or thin, wavy or straight, high or low contrast, inside a circle or a square: gratings, which abstract_patterns covers. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-interaction">social interaction</a> | stated | Methods 4.3.1, Categorization task: "Participants were allowed to talk to each other during this part. They could both move the stimuli and were able to observe the movements of the other person as their computer screens showed identical displays."<br>Results 2.1, Commonly agreed-upon rules and behavioral alignment: "They saw identical screens and shared a cursor, which means they could both drag and drop the stimuli and observe the movements of the other participant. Both participants had to agree on the arbitrary rules before continuing the task."<br>A real partner takes part: the two talk, move the same images and must both approve the result. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods 4.3, Stimuli and experiment procedure: "The two participants in the pair were seated back-to-back, each facing a computer screen showing the same visual input."<br>Results 2.1, Commonly agreed-upon rules and behavioral alignment: "They saw identical screens and shared a cursor, which means they could both drag and drop the stimuli and observe the movements of the other participant. Both participants had to agree on the arbitrary rules before continuing the task."<br>Each partner has a screen. The images are dragged with a shared cursor, but the paper does not say what device moved the cursor, so none is given. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods 4.2, Participants: "Fifty-two participants took part in the EEG experiment (26 pairs). Two pairs of participants were excluded from the analysis due to an issue with the counterbalancing of the trial order, resulting in a final sample of 24 pairs (27 female/25 male, 48 right-handed/4 left-handed, mean age = 23.58, SD = 2.78, age range = 19–31)."<br>Ages 19 to 31, mean 23.6. |

### Settings and material

**Material:** Sixteen grayscale images of lines that vary in four two-level dimensions (line thickness, wavy or straight, high or low contrast, circle or square outline), shown together on the screen with four areas labeled Group 1 to Group 4.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 16 | images to sort | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Both partners see all 16 images on their screens, which show the same display. | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Methods 4.3.1, Categorization task: "Participants were allowed to talk to each other during this part. They could both move the stimuli and were able to observe the movements of the other person as their computer screens showed identical displays." |
| 2 | Talking freely and sharing one cursor, they drag and drop the images into four labeled areas, making four groups of four. | stated | Methods 4.3.1, Categorization task: "First, participants saw all 16 images presented on the screen. They were asked to work together to sort the images into four groups of 4 stimuli, by dragging and dropping them to the parts of the screen labeled"<br>Results 2.1, Commonly agreed-upon rules and behavioral alignment: "They saw identical screens and shared a cursor, which means they could both drag and drop the stimuli and observe the movements of the other participant. Both participants had to agree on the arbitrary rules before continuing the task." |
| 3 | To make the groups they choose two of the four stimulus dimensions and ignore the other two. | stated | Methods 4.3.1, Categorization task: "To do this task, participants had to select two of the stimulus dimensions while ignoring the other two dimensions." |
| 4 | Both partners confirm that they approve the groups before the second part begins. | stated | Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed." |

| Manipulation | Basis | Evidence |
|---|---|---|
| None: the two dimensions used are chosen by each pair, not set by the experimenters; the choices were recorded and analyzed. | inferred | Results 2.1, Commonly agreed-upon rules and behavioral alignment: "This means that the stimulus sorting rules were indeed arbitrary, in that different pairs of individuals derived different sets of rules during the communication phase."<br>Results 2.1, Commonly agreed-upon rules and behavioral alignment: "To determine whether the different pairs came up with different strategies, we analyzed which rules were used by each pair (Fig 1D)."<br>The paper reports which dimensions the pairs chose as an outcome, not as a manipulated variable. |

| Measurement | Basis | Evidence |
|---|---|---|
| Which two stimulus dimensions the pair chose for the grouping | stated | Results 2.1, Commonly agreed-upon rules and behavioral alignment: "To determine whether the different pairs came up with different strategies, we analyzed which rules were used by each pair (Fig 1D)." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Cooperation](../processes/social_cognition_and_strategic_social_choice.md#hed-cooperation) | authors | Title: "Collaborative rule learning promotes interbrain information alignment"<br>Discussion 3.3, Conclusion: "information content aligns between individuals’ brains as they collaborate"<br>The authors frame the whole categorization task as collaboration. |
| [Social decision making](../processes/social_cognition_and_strategic_social_choice.md#hed-social-decision-making) | coder | The pair has to reach one decision together, by discussion. |
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | coder | Methods 4.3.1, Categorization task: "To do this task, participants had to select two of the stimulus dimensions while ignoring the other two dimensions."<br>The images are grouped by two chosen feature dimensions. |
| [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention) | coder | Methods 4.3.1, Categorization task: "To do this task, participants had to select two of the stimulus dimensions while ignoring the other two dimensions."<br>Two dimensions are selected and the other two ignored. |

### Participants and recording

**Participants:** n = 48. Fifty-two participants (26 pairs) were tested; two pairs were excluded for a counterbalancing problem, leaving 24 pairs (48 participants). The demographics reported (27 female/25 male, 48 right-handed/4 left-handed, mean age 23.58, range 19-31) add up to 52, so they appear to describe everyone tested. Same- and different-sex pairs.

**Recorded:** EEG (64 channels, BioSemi, 2048 Hz), recorded from both members of each pair at once (hyperscanning)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| game_type | `agree_with_partner` | Two or more players work together, usually talking, to produce one joint answer, choice or product that all must accept. Nothing is won or lost and no answer is correct; what is measured is what they agree on and how they reach it. Differs from Play against another player, where each player's payoff depends on the other's move. | Methods 4.3.1, Categorization task: "Participants were allowed to talk to each other during this part. They could both move the stimuli and were able to observe the movements of the other person as their computer screens showed identical displays."<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed." |

### Game model limits

The game type is empty, because no game type covers two people who reach an agreement together: nothing is paid and no grouping is correct (proposed value of the game type: agree_with_partner). With no game type there are no rule answers. The list of answers says that the 16 images are put into four groups and that both partners approve the grouping, but not that each group holds four images or that this takes two of the four ways the images differ; that is only in the procedure and the settings.

### Notes

The paper does not say how long the sorting took, what the partners were told beyond the instruction to sort together, what pointing device moved the shared cursor, or whether the partners could see each other (they sat back to back). The EEG of this part was recorded but not analyzed.

## Categorization task, Part 2: categorize by the agreed groups

An image flashes for 100 ms, then the screen is blank for 900 ms while each partner decides which of the four agreed groups it belongs to. A screen then shows which of four keys stands for which group (the mapping changes every trial) and each partner presses a key within 1 s. The fixation mark turns green if both were right, orange if one was, and red if neither was.

**In the study:** Second and main part of the categorization task; both partners do it at the same time, sitting back to back. Its EEG is the main data of the paper.

**In the dataset:** [on006802](https://nemar.org/dataexplorer/detail?dataset_id=on006802) `categorisation`

### Relation to the catalog

**New task.** No catalog task classifies stimuli by categories the participants defined themselves, with a partner and joint feedback. The nearest catalog tasks, Wisconsin Card Sorting and Probabilistic Classification Learning, learn a hidden rule from feedback.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | inferred | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>Each partner applies the grouping rule to the image in front of them and responds; the answer depends only on the image and the rule. The partner does not change which answer is correct and nothing is paid, so it is not Play against another player; the cooperation is recorded in the social_aspect facet and the joint feedback. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | inferred | Methods 4.3.1, Categorization task: "To do this task, participants had to select two of the stimulus dimensions while ignoring the other two dimensions."<br>The two ignored dimensions are features of the same image, but they are not tied to any response, so they do not favour a wrong one. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | inferred | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>The trial starts with the image itself. The response-mapping screen comes after the image and says which key means which group, not anything about the coming target. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-none">none</a> (default) | inferred | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>The image is classified by the agreed rule; it is not compared with an earlier item. |
| Rule: *Must the player ever hold back?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-always-respond">always respond</a> (default) | stated | Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>Both partners respond on every trial; trials with no response before the time-out were dropped from the behavioral measures, but there are no no-go trials. |
| Rule: *What does the rule ask about each stimulus?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-classify">classify</a> (default) | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together" |
| Rule: *Where does the rule come from?* | no value fits | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed."<br>The rule is neither told to the players by the experimenter nor worked out from feedback: the two partners made it up themselves in Part 1 and agreed on it. instructed (the player is told the rule) is the closest value but does not mean this, so the value is left empty; see not_in_vocabulary. |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | inferred | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images."<br>The same four groups apply throughout and are shown again at the start of every block; nothing says the pair could change them. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-discrete-trials">discrete trials</a> (default) | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "If participants did not respond within 1,000 ms, the experiment would automatically continue. After the response time-out was reached, participants received feedback on whether they were correct, which was presented on the screen for 500 ms." |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-frequent">frequent</a> (default) | inferred | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images."<br>Every trial calls for a categorization response. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>One of four groups is given to every image. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 4 | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-each-item">answer each item</a> | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>One answer is asked on every trial. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>The instructions say how to answer. |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods 4.2, Participants: "The EEG session took approximately 2 hours to complete, and participants received AU$30/ hour for their participation."<br>Methods 4.3.1, Categorization task: "The fixation bullseye turned green if both participants were correct, orange if one of the participants was correct and the other incorrect, and red if both participants were incorrect. The same feedback was always presented to both individuals in the pair, which means that in the case of one correct response, it was not specific about which individual made the error."<br>Participants were paid by the hour, which is not a motivator. The colored feedback says only who was right; nothing is won or lost with it, so it is recorded under the feedback facet. |
| Phases | none | inferred | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images."<br>Twenty equivalent blocks; no learning, extinction or test phase is set apart. The rule was formed in Part 1, which is modeled as its own entry. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a> | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)."<br>Each image is a field of lines, thick or thin, wavy or straight, high or low contrast, inside a circle or a square: gratings, which abstract_patterns covers. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-interaction">social interaction</a> | stated | Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>Methods 4.3.1, Categorization task: "The fixation bullseye turned green if both participants were correct, orange if one of the participants was correct and the other incorrect, and red if both participants were incorrect. The same feedback was always presented to both individuals in the pair, which means that in the case of one correct response, it was not specific about which individual made the error."<br>Methods 4.3.1, Categorization task: "As we analyzed the EEG data from this part, participants were asked not to talk during this part, but they were allowed to talk during the breaks."<br>The partner is in the room, does the same trials at the same time, shares the feedback, and talks with the participant in the breaks. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | stated | Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots."<br>Methods 4.3, Stimuli and experiment procedure: "The two participants in the pair were seated back-to-back, each facing a computer screen showing the same visual input." |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-deadline-trials">deadline trials</a> | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "If participants did not respond within 1,000 ms, the experiment would automatically continue. After the response time-out was reached, participants received feedback on whether they were correct, which was presented on the screen for 500 ms."<br>Each trial runs 100 ms image, 900 ms blank, 1000 ms response screen and 500 ms feedback, and moves on automatically. Blocks are not conditions, so blocked_trials is not given. A response counts only within a set time (given in the notes), which is deadline_trials. |
| Facet: Feedback | <a href="../tasks/vocabulary.html#facet-feedback-trial-feedback">trial feedback</a> | stated | Methods 4.3.1, Categorization task: "The fixation bullseye turned green if both participants were correct, orange if one of the participants was correct and the other incorrect, and red if both participants were incorrect. The same feedback was always presented to both individuals in the pair, which means that in the case of one correct response, it was not specific about which individual made the error."<br>Discussion 3.1: "On each trial, participants received feedback at the level of the pair."<br>Feedback follows every trial and is about the pair: three colors for both right, one right, neither right, without saying which partner erred. That the feedback is shared is said by the social facet. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods 4.2, Participants: "Fifty-two participants took part in the EEG experiment (26 pairs). Two pairs of participants were excluded from the analysis due to an issue with the counterbalancing of the trial order, resulting in a final sample of 24 pairs (27 female/25 male, 48 right-handed/4 left-handed, mean age = 23.58, SD = 2.78, age range = 19–31)."<br>Ages 19 to 31, mean 23.6. |

### Settings and material

**Material:** The same 16 grayscale line images as in Part 1, one at a time at fixation behind a bullseye, followed by a screen of four group numbers in a random order that maps them onto four keys.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 16 | unique images | stated | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 32 per block, 20 blocks (640 in all; each image 40 times) | trials | stated | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images."<br>640 is 20 x 32. |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | under 3 | min between breaks | stated | Methods 4.3.1, Categorization task: "There were a total of 19 breaks, spaced every 32 trials, with less than 3 minutes between breaks." |

### Combined games

- hold state, throughout. Fixation on the central bullseye, instructed for the whole experiment (stated; see the first procedure step).

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Throughout, each partner keeps their eyes on the central fixation bullseye, behind which the images appear. | stated | Methods 4.3, Stimuli and experiment procedure: "The stimuli were always presented behind a central fixation bullseye (18 by 18 pixels, approximately 0.46 by 0.46 degrees of visual angle) (Figs 1C and 6A), and participants were instructed to maintain fixation on the bullseye throughout the experiment." |
| 2 | At the start of each block both partners see a reminder of the four groups they made. | stated | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images." |
| 3 | An image is shown for 100 ms at fixation, then a blank screen for 900 ms, during which each partner decides which group it belongs to. Partners do not talk. | stated | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "As we analyzed the EEG data from this part, participants were asked not to talk during this part, but they were allowed to talk during the breaks." |
| 4 | A screen shows the four group numbers in a new random order for 1000 ms; their order gives the key for each group, and each partner presses one of four keys on their own keyboard. | stated | Methods 4.3.1, Categorization task: "The mapping of the response buttons changed on each trial, and was shown on the screen for 1,000 ms, during which the participants could respond."<br>Methods 4.3.1, Categorization task: "The order of the numbers on the response screen corresponded to the order of the buttons."<br>Methods 4.3.1, Categorization task: "Both participants in the pair were asked to respond. Participants used 4 buttons on a QWERTY keyboard to respond, marked with white dots." |
| 5 | After the response window, the fixation bullseye turns green (both right), orange (one right) or red (neither right) for 500 ms; the same feedback goes to both. | stated | Methods 4.3.1, Categorization task: "If participants did not respond within 1,000 ms, the experiment would automatically continue. After the response time-out was reached, participants received feedback on whether they were correct, which was presented on the screen for 500 ms."<br>Methods 4.3.1, Categorization task: "The fixation bullseye turned green if both participants were correct, orange if one of the participants was correct and the other incorrect, and red if both participants were incorrect. The same feedback was always presented to both individuals in the pair, which means that in the case of one correct response, it was not specific about which individual made the error." |
| 6 | Each block has 32 trials, two of each image in random order; after each block the partners may talk and both confirm before the next block. | stated | Methods 4.3.1, Categorization task: "The categorization task consisted of 20 blocks. At the start of each block, participants saw a reminder of the four groups of 4 they had made previously. A single block contained 32 trials, with 2 repeats of the 16 unique images."<br>Methods 4.3.1, Categorization task: "The images were presented in a random order, and all 16 images were presented before any repeated images occurred."<br>Methods 4.3.1, Categorization task: "As we analyzed the EEG data from this part, participants were asked not to talk during this part, but they were allowed to talk during the breaks." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Image: 16 images, the combinations of four two-level dimensions (line thickness, wavy or straight, contrast, circle or square) | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)." |
| Partner: real pair versus pseudo-pairs formed in the analysis (random, or same-rule), not a condition the participants experienced | stated | Methods 4.3.3, Counterbalancing: "There were four unique trial orders, each seen by six pairs of participants."<br>Methods 4.6, Interbrain representational similarity analysis: "we ran an exploratory analysis in which we formed pseudo-pairs based on the categorization rules that each pair picked." |
| Experiment half: first versus second half of the blocks, compared in the analysis | stated | Methods 4.6, Interbrain representational similarity analysis: "We repeated the same analysis described here separately for the first and second half of the experiment" |

| Measurement | Basis | Evidence |
|---|---|---|
| Accuracy of each partner per block, against the pair's agreed groups | stated | Methods 4.5, Behavioral analysis: "First, for each block in the experiment, we calculated the accuracy, separately for both individuals in the pair. Second, we calculated the proportion the same response was given by both individuals, regardless of whether the response was correct or incorrect." |
| Response alignment: proportion of trials on which both partners gave the same response, right or wrong, per block | stated | Methods 4.5, Behavioral analysis: "First, for each block in the experiment, we calculated the accuracy, separately for both individuals in the pair. Second, we calculated the proportion the same response was given by both individuals, regardless of whether the response was correct or incorrect." |
| Interbrain RSA: correlation between the two partners' EEG dissimilarity matrices of the 16 images, over time, channels and channel clusters | stated | Methods 4.6, Interbrain representational similarity analysis: "to assess the degree to which representations were aligned between the two individuals in each pair during the categorization task." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Categorization](../processes/reasoning_and_problem_solving.md#hed-categorization) | authors | Introduction: "performing a 4-way categorization task on visual stimuli" |
| [Cooperation](../processes/social_cognition_and_strategic_social_choice.md#hed-cooperation) | authors | Title: "Collaborative rule learning promotes interbrain information alignment"<br>Discussion 3.3, Conclusion: "information content aligns between individuals’ brains as they collaborate" |
| [Feature-based attention](../processes/selective_and_sustained_attention.md#hed-feature-based-attention) | authors | Discussion 3.1: "reflects attentional enhancement of task-relevant features" |
| [Perceptual decision making](../processes/perceptual_decision_making_evidence_accumulation.md#hed-perceptual-decision-making) | authors | Discussion 3.1: "the later information alignment could represent the 4-way categorization decision that participants are making together"<br>The authors attribute the late alignment in part to the categorization decision about each image. |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | authors | Abstract: "Early alignment (45–180 ms) occurred in both real and randomly matched pseudo-pairs, reflecting shared sensory responses." |
| [Response selection](../processes/motor_preparation_timing_and_execution.md#hed-response-selection) | coder | Methods 4.3.1, Categorization task: "it made the response-button mapping unpredictable, preventing participants from preparing a motor response during the time window used in the analysis."<br>The key for the chosen group must be found anew on each trial from the mapping screen. |

### Participants and recording

**Participants:** n = 48. Fifty-two participants (26 pairs) were tested; two pairs were excluded for a counterbalancing problem, leaving 24 pairs (48 participants). The demographics reported (27 female/25 male, 48 right-handed/4 left-handed, mean age 23.58, range 19-31) add up to 52, so they appear to describe everyone tested. Same- and different-sex pairs.

**Recorded:** EEG (64 channels, BioSemi, 2048 Hz), recorded from both members of each pair at once (hyperscanning)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| rule rule_source | `agreed_with_partner` | The rule was made up by the players themselves, together, before the task, and the task checks responses against it. Neither told by the experimenter nor learned from feedback. | Methods 4.3.1, Categorization task: "In this task, participants saw a stimulus for 100 ms, followed by a blank screen for 900 ms. The task of the participants was to categorize the image based on the four groups the pair previously made together"<br>Methods 4.3.1, Categorization task: "Both participants had to confirm they approved the selected groups before the second part of the categorization task commenced. The EEG data recorded during this first part were not analyzed." |

### Game model limits

The rule is one the two partners made up together in Part 1, which is neither told by the experimenter nor learned from feedback, so the model gives no value for where the rule comes from (proposed value of the rule rule_source: agreed_with_partner). The key for each group changes on every trial, which delays the response, and that has no value in the vocabulary and is only in the procedure. The model also does not say that the feedback is for the pair.

### Notes

Not stated: the instructions on speed or accuracy, any practice trials, and how often responses timed out. The per-trial random key mapping, which delays the motor response until after the analyzed 0-1000 ms window, has no rule in the vocabulary; it is described in the procedure. The intended role of the joint feedback as a reinforcer is not discussed. Timing: stimulus duration 100 ms; onset to onset 1000 ms (image onset to response-mapping screen); response deadline 1000 ms.

## Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test)

The 16 images flash one after another at two per second. Each partner silently counts how many times an image is shown twice in a row, and reports the count at the end of each stream. The groups agreed on in the main task do not matter here.

**In the study:** Transfer task run as a pre-test before the categorization task and again as a post-test after it, with the same stimuli; each partner does it at the same time in the same setup.

**In the dataset:** [on006802](https://nemar.org/dataexplorer/detail?dataset_id=on006802) `categorisation`

### Relation to the catalog

**New variant of [N-Back Task](../tasks/hedtsk_n_back.md).** A 1-back with abstract images in a rapid stream, where targets are counted silently and reported at the end of each stream instead of being answered one by one.

The model differs from the base form on 8 answers; they are marked in the table below.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Catalog form | Basis | Evidence |
|---|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-respond-to-rule">Respond under a rule</a> | Respond under a rule | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>Each image is checked against an instructed rule (is it the same as the one before) and the result is counted; the answer depends on the stimuli and the rule, with nothing studied in advance. |
| Rule: *What competes with the correct response?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-competitor-none">none</a> (default) | none | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>Nothing described favours a wrong answer. |
| Rule: *Does a cue come before the target?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-cue-none">none</a> (default) | none | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>No cue comes before the images. |
| Rule: *Is something held in mind to compare against?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a> | held in mind | stated | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>Each image is compared with the one just before it. |
| Rule: *Must the player ever hold back?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a>** | withhold on some (differs) | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>Methods 4.3.2, Transfer task (pre- and post-test): "To avoid a manual response"<br>There is no response to single images; the repeats are counted and the count is given once at the end of every stream. |
| Rule: *What does the rule ask about each stimulus?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a>** | compare (differs) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>The answer reported is the number of 1-back repeats in the stream. |
| Rule: *Where does the rule come from?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a> (default) | instructed | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets." |
| Rule: *Does the rule change during play?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a> (default) | fixed | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>The same 1-back rule applies throughout. |
| Rule: *How is play laid out in time?* | **<a href="../tasks/vocabulary.html#rule-respond-to-rule-temporal-structure-rapid-stream">rapid stream</a>** | discrete trials (differs) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>Images follow at 2 Hz at one place, with no response to each item. |
| Rule: *How often does the target stimulus, the stimulus that calls for the main response, occur?* | <a href="../tasks/vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a> | rare | inferred | Methods 4.3.2, Transfer task (pre- and post-test): "There were 1–3 possible targets in a stream."<br>Methods 4.3.2, Transfer task (pre- and post-test): "A single stream consisted of 164 to 172 image presentations, depending on the number of targets in the stream."<br>The paper does not call the targets rare; their rarity follows from the counts: one to three repeats in a stream of 164 to 172 images. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | **<a href="../tasks/vocabulary.html#answer-form-number">number</a>** | categories (differs) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>The total of a silent count, with no fixed set of values. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | **<a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a>** | answer each item (differs) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>The count is reported after the stream it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | told in advance | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>The instructions say how to answer. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | A silent count of the images shown twice in a row, reported at the end of each stream. | - | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | instructions only | inferred | Methods 4.2, Participants: "The EEG session took approximately 2 hours to complete, and participants received AU$30/ hour for their participation."<br>Participants were paid by the hour for taking part, which is not a motivator; no reward, points or loss tied to performance is described. |
| Phases | none | none | inferred | Within the task there are no phases; the pre-test and post-test are two runs of the same task placed around the categorization task, recorded under sessions. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | visual | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)." |
| Facet: Stimulus type | **<a href="../tasks/vocabulary.html#facet-stimulus-type-abstract-patterns">abstract patterns</a>** | letters (differs) | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)."<br>Each image is a field of lines, thick or thin, wavy or straight, high or low contrast, inside a circle or a square: gratings, which abstract_patterns covers. |
| Facet: Social aspect | <a href="../tasks/vocabulary.html#facet-social-aspect-social-interaction">social interaction</a> (nearest value) | open (not compared) | inferred | Results 2.5, No evidence for transfer of late information alignment beyond the task: "Participants performed the pre- and post-test in the same experimental setup as the main task."<br>Methods 4.3, Stimuli and experiment procedure: "The two participants in the pair were seated back-to-back, each facing a computer screen showing the same visual input."<br>The partner sits back to back in the same room and sees the same stream, but the paper describes no interaction during this task. social_interaction (a partner takes part) is the nearest value for a partner who is present and doing the same task without interacting; see not_in_vocabulary. |
| Facet: Task I/O device | **<a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>** | keys or buttons, computer screen (differs) | stated | Results 2.5, No evidence for transfer of late information alignment beyond the task: "Participants performed the pre- and post-test in the same experimental setup as the main task."<br>Methods 4.3, Stimuli and experiment procedure: "The two participants in the pair were seated back-to-back, each facing a computer screen showing the same visual input."<br>How the count was reported is not stated, so no response device is given. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a> | fixed time trials | stated | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image."<br>Images come at a fixed 2 Hz pace. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | not a catalog facet | stated | Methods 4.2, Participants: "Fifty-two participants took part in the EEG experiment (26 pairs). Two pairs of participants were excluded from the analysis due to an issue with the counterbalancing of the trial order, resulting in a final sample of 24 pairs (27 female/25 male, 48 right-handed/4 left-handed, mean age = 23.58, SD = 2.78, age range = 19–31)."<br>Ages 19 to 31, mean 23.6. |

### Settings and material

**Material:** The same 16 grayscale line images as in the categorization task, shown one at a time at fixation in streams with one to three immediate repeats.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 2 | images per second | stated | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image." |
| <a href="../tasks/vocabulary.html#setting-number-of-targets">number of targets</a> | 1-3 | 1-back repeats per stream | stated | Methods 4.3.2, Transfer task (pre- and post-test): "There were 1–3 possible targets in a stream." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 164-172 images per stream, 3 streams per test | image presentations | stated | Methods 4.3.2, Transfer task (pre- and post-test): "A single stream consisted of 164 to 172 image presentations, depending on the number of targets in the stream."<br>Methods 4.3.2, Transfer task (pre- and post-test): "There were three streams of images, and participants were offered breaks between each stream. The pre- and post-test took approximately 5 minutes each to complete" |
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | about 5 | min per test (pre-test or post-test) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "There were three streams of images, and participants were offered breaks between each stream. The pre- and post-test took approximately 5 minutes each to complete" |
| <a href="../tasks/vocabulary.html#setting-set-size">set size</a> | 16 | unique images | stated | Methods 4.3, Stimuli and experiment procedure: "consisted of 16 grayscale images varying on 4 dimensions (Fig 1B), with 2 levels per dimension: spatial frequency (thick vs. thin lines), pattern (wavy vs. straight lines), contrast (high vs. low), and general shape (circle vs. square)." |

### Combined games

- hold state, throughout. Fixation on the central bullseye, instructed for the whole experiment (stated; see the first procedure step).

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Throughout, the participant keeps their eyes on the central fixation bullseye, behind which the images appear. | stated | Methods 4.3, Stimuli and experiment procedure: "The stimuli were always presented behind a central fixation bullseye (18 by 18 pixels, approximately 0.46 by 0.46 degrees of visual angle) (Figs 1C and 6A), and participants were instructed to maintain fixation on the bullseye throughout the experiment." |
| 2 | Images appear one at a time at fixation, each for 100 ms followed by 400 ms of blank screen. | stated | Methods 4.3.2, Transfer task (pre- and post-test): "In this task (Fig 6A), participants saw a rapid stream of images, presented at 2 Hz, and looked for a presentation of the exact same image twice in a row. Each image was presented for 100 ms, followed by a blank screen of 400 ms, followed by the next image." |
| 3 | The participant silently counts the times an image is the same as the one just before it, without pressing anything. | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>Methods 4.3.2, Transfer task (pre- and post-test): "To avoid a manual response" |
| 4 | At the end of each stream of 164 to 172 images the participant reports the count. | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets."<br>Methods 4.3.2, Transfer task (pre- and post-test): "A single stream consisted of 164 to 172 image presentations, depending on the number of targets in the stream." |
| 5 | Three streams make one test, with breaks between streams. | stated | Methods 4.3.2, Transfer task (pre- and post-test): "There were three streams of images, and participants were offered breaks between each stream. The pre- and post-test took approximately 5 minutes each to complete" |

| Manipulation | Basis | Evidence |
|---|---|---|
| Test: pre-test (before the categorization task), post-test (after it) | stated | Introduction: "before and after participants agreed on the categorization rules and performed the categorization task."<br>task_part_number: "part of the experiment: pre-test (1), main categorisation task (2), or post-test (3)" (source: dataset sidecar) |
| Image: the 16 images, 10 analyzed presentations of each per stream | stated | Methods 4.3.2, Transfer task (pre- and post-test): "This leaves 160 stimulus presentations that were included in the analysis for each stream, consisting of 10 repetitions of the 16 unique images." |

| Measurement | Basis | Evidence |
|---|---|---|
| Interbrain RSA of the EEG to the images (repeats and padding removed), real pairs versus pseudo-pairs | stated | Methods 4.6, Interbrain representational similarity analysis: "we repeated the analysis described above using the data from the transfer task (pre- and post-test)."<br>Methods 4.3.2, Transfer task (pre- and post-test): "For each target event, the two target (i.e., same) stimuli and two additional consecutive stimuli, that were added as padding, were removed from analysis."<br>Results 2.5, No evidence for transfer of late information alignment beyond the task: "Importantly, there was no difference between real pairs and pseudo-pairs (Fig 6C), suggesting that the alignment was purely driven by visually evoked responses." |
| Reported count of 1-back repeats per stream (collected; no analysis of it is reported) | stated | Methods 4.3.2, Transfer task (pre- and post-test): "participants were asked to count the number of targets (1-back repeats) in the stream. At the end of each stream, they were asked to report the number of targets." |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating) | catalog |  |
| [Working memory](../processes/short_term_and_working_memory.md#hed-working-memory) | catalog |  |
| [Active maintenance](../processes/short_term_and_working_memory.md#hed-active-maintenance) | catalog |  |
| [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception) | authors | Results 2.5, No evidence for transfer of late information alignment beyond the task: "Importantly, there was no difference between real pairs and pseudo-pairs (Fig 6C), suggesting that the alignment was purely driven by visually evoked responses." |

### Participants and recording

**Participants:** n = 48. Fifty-two participants (26 pairs) were tested; two pairs were excluded for a counterbalancing problem, leaving 24 pairs (48 participants). The demographics reported (27 female/25 male, 48 right-handed/4 left-handed, mean age 23.58, range 19-31) add up to 52, so they appear to describe everyone tested. Same- and different-sex pairs.

**Recorded:** EEG (64 channels, BioSemi, 2048 Hz), recorded from both members of each pair at once (hyperscanning)

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| facet social_aspect | `partner_present` | Another participant is in the room and does the same task at the same time, but the two do not interact during it. | Results 2.5, No evidence for transfer of late information alignment beyond the task: "Participants performed the pre- and post-test in the same experimental setup as the main task."<br>Methods 4.3, Stimuli and experiment procedure: "The two participants in the pair were seated back-to-back, each facing a computer screen showing the same visual input." |

### Game model limits

The partner is in the room doing the same task, with no interaction, which the model can only say as social interaction (proposed value of the facet social_aspect: partner_present).

### Notes

The Introduction calls this part passive viewing in a rapid stream, but the Methods describe a 1-back counting task; the Methods are followed here. Not stated: how the count was reported, whether there was feedback, and the accuracy of the counts. Timing: stimulus duration 100 ms; between stimuli 400 ms.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Categorization task, Part 1: agree on four groups together: no game type fits; proposed 'agree_with_partner'
- Categorization task, Part 1: agree on four groups together: 1 answers have no value that fits
- Categorization task, Part 2: categorize by the agreed groups: 1 answers have no value that fits
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test): 1 answers are still `assumed`
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test): 1 answers use the nearest value
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test): 8 differences from the base form of hedtsk_n_back
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   rule response_demand: 'covert_response', catalog 'withhold_on_some'
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   rule rule_asks: 'count', catalog 'compare'
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   rule temporal_structure: 'rapid_stream', catalog 'discrete_trials'
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   game_answer form: 'number', catalog 'categories'
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   game_answer when: 'answer_later', catalog 'answer_each_item'
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   facet stimulus_type: ['abstract_patterns'], catalog ['letters']
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   facet task_io_device: ['computer_screen'], catalog ['computer_screen', 'keys_or_buttons']
- Transfer task: count 1-back repeats in a rapid stream (pre-test and post-test):   combined_with: [('hold_state', 'throughout')], catalog []
