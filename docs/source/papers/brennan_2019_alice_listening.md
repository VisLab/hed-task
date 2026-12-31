# Brennan and Hale (2019)

:::{warning}
**Draft model.** Coded 2026-12-02 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Brennan, J. R., &amp; Hale, J. T. (2019). Hierarchical structure guides rapid linguistic predictions during naturalistic listening. PLoS ONE, 14(1), e0207741.

**Paper:** DOI [10.1371/journal.pone.0207741](https://doi.org/10.1371/journal.pone.0207741); [full text read](https://journals.plos.org/plosone/article?id=10.1371/journal.pone.0207741)

**Datasets:** NEMAR [nm000180](https://nemar.org/dataexplorer/detail?dataset_id=nm000180)

**Model file:** `data/paper_models/brennan_2019_alice_listening.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-03): The published paper; full text extracted from the PDF.
- **dataset readme** (dataset file; full text, 2026-12-02): Dataset nm000180, README.md (whole file).
- **dataset events** (dataset file; full text, 2026-12-02): Dataset nm000180, task-alicelistening_events.json (whole file; word events only, no HED).
- **dataset metadata** (dataset file; fragments, 2026-12-02): Dataset nm000180, .nemar/metadata.json (first 3000 characters: title, description, methods description, keywords, related identifiers).

## Session structure

**recording session.** One session of 1 to 1.5 hours: briefing and consent, fitting of the EEG cap and a hearing-threshold test, then the 12.4-minute story, then eight multiple-choice questions about it.

**Order of the parts:** fixed. Methods, Procedure: "After being briefed on the study procedure and providing informed consent" Methods, Procedure: "participants were fitted with an elastic cap" Methods, Procedure: "Prior to hearing the audiobook, a hearing threshold was determined per participant and per ear ..." Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire" Methods, Procedure: "The entire experimental session lasted 1–1.5 h." The paper describes the cap fitting first and the hearing test after it, but does not state that order outright.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | briefing, consent and EEG cap fitting | not modeled here | Not a task. |
| 2 | hearing threshold per ear with 1 kHz tones | not modeled here | Sets the playback level (45 dB above threshold); not modeled. No catalog task for audiometry was checked. |
| 3 | listening to chapter one of Alice's Adventures in Wonderland, then eight comprehension questions | modeled below: **Story listening with comprehension questions (dataset label alicelistening)** | The questions are in the list of answers of this task (content_presented), not a separate questionnaire. |

## Story listening with comprehension questions (dataset label alicelistening)

The participant sits in a booth and listens through earphones to a recording of the first chapter of Alice's Adventures in Wonderland, slowed down a little, for about 12 minutes, with nothing else to do. Afterwards they answer eight multiple-choice questions about what happened in the story.

**In the study:** The only task of the study.

**In the dataset:** [nm000180](https://nemar.org/dataexplorer/detail?dataset_id=nm000180) `alicelistening`

### Relation to the catalog

**New task.** Nearest is hedtsk_language_comprehension (study_then_test, with an announced question about each sentence), but its inclusion test requires sentences with a temporary syntactic ambiguity read word by word, and its facets are visual, keys_or_buttons and self-paced trials. Here a continuous natural story is heard with no manipulated sentences. None of the other experience_passively tasks in the catalog (affective picture viewing, emotion regulation, face processing, mismatch negativity, Pavlovian fear conditioning, causal learning, body ownership illusion) is naturalistic listening or viewing, and no catalog task mentions naturalistic, audiobook, story or movie material. Proposed new task: naturalistic story listening.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | stated | Introduction: "asking participants to simply listen passively to a 12 minute audiobook story"<br>Abstract: "recorded from human participants who listen passively to an audiobook story"<br>The participant listens to the story with nothing else to do; no judgment is made and nothing is chosen while it plays, and the EEG response to the words is the measure. That is Experience passively. The questions come only after the story, and the paper does not say that the participant knew of them; they are in the list of answers as content_presented. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | stated | Introduction: "asking participants to simply listen passively to a 12 minute audiobook story"<br>The rule note puts 'listen' under attend. The paper does not give the wording of the instruction given to participants. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-continuous">continuous</a> | inferred | README: "was divided into 12 segments; a digital trigger was sent at the onset of each segment" (source: dataset readme)<br>Moved from the facet value `continuous_recording`, which said the same (2026-12-31). One unbroken 12.4-minute story with no trials. The dataset README says the audio was divided into 12 segments with a trigger at the onset of each; whether there were pauses between segments is not stated. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-content-presented">content presented</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire"<br>Methods, Procedure: "Each question had four possible answers."<br>Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire asking about events in the story."<br>The questions ask about events in the story. The paper does not say that the participant knew of them, so they are an answer beyond a game of listening and not the game's own. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-content-presented">content presented</a>: *How many categories or scale steps is the answer picked from?* | 4 | stated | Methods, Procedure: "Each question had four possible answers." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-content-presented">content presented</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire asking about events in the story."<br>The questions come after the whole story. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-content-presented">content presented</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-not-stated">not stated</a> | inferred | Introduction: "asking participants to simply listen passively to a 12 minute audiobook story"<br>Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire asking about events in the story."<br>The paper says only that the participants listened and that the questions followed. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-content-presented">content presented</a>: note | Eight questions after the story. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participants: "$15/h for their participation"<br>Nothing is won or lost for listening or for the answers. The payment is for taking part, which is not a motivator. |
| Phases | none | inferred | One continuous story followed by the questions; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-auditory">auditory</a> | stated | Methods, Procedure: "Participants listened to the stimulus with insert earphones (EA-2, Etymotic Inc.) in an isolated booth."<br>The paper does not say how the questions were presented (paper or screen). |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Stimulus: "The stimulus chapter comprises 2,129 words in 84 sentences ..."<br>A spoken passage is `text` with modality auditory, by the facet definition ('written or spoken'). |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-headphones">headphones</a> | stated | Methods, Procedure: "Participants listened to the stimulus with insert earphones (EA-2, Etymotic Inc.) in an isolated booth."<br>Insert earphones are counted as headphones. The device used to answer the questions was not stated. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Participants: "52 adult volunteers, 44 women and 8 men, aged 18–28 (Median = 20), participated in the story-listening sessions." |

### Settings and material

**Material:** An audiobook reading of chapter one of Alice's Adventures in Wonderland by Kristen McQuillan from librivox.org (2,129 words in 84 sentences), slowed by 20% with pitch preserved and normalized to 70 dB SPL, and eight four-choice questions about events in the story.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-block-duration">block duration</a> | 12.4 | min (the whole story) | stated | Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire"<br>Methods, Stimulus: "The stimulus lasted 12.4 minutes." |
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | about 2.9 (computed by the coder: 2,129 words in 12.4 min); the recording was slowed by 20% | words/s | inferred | Methods, Stimulus: "The stimulus chapter comprises 2,129 words in 84 sentences ..."<br>Methods, Stimulus: "The audio was slowed by 20%"<br>The rate is computed by the coder from the word count and the duration (2,129 words in 12.4 minutes); the paper does not give it. |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 45 above each ear's threshold; audio normalized to 70 dB SPL | dB | stated | Methods, Procedure: "The audiobook story was played at 45 dB above this threshold."<br>Methods, Procedure: "a hearing threshold was determined per participant and per ear using 1 kHz tones"<br>Methods, Stimulus: "preserving PSOLA algorithm to improve comprehensibility and was normalized to 70 dB SPL."<br>The threshold is set per participant and per ear, so the 45 dB is relative; the 70 dB SPL is the level of the normalized audio file. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 8 | comprehension questions | stated | Methods, Procedure: "Participants completed an eight-question multiple choice questionnaire concerning the contents of the story at the end of the experimental session."<br>The dataset README gives 4 questions for an early subset; see notes. |
| <a href="../tasks/vocabulary.html#setting-session-duration">session duration</a> | 1-1.5 | h | stated | Methods, Procedure: "The entire experimental session lasted 1–1.5 h." |
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | recording slowed by 20% | - | stated | Methods, Stimulus: "The audio was slowed by 20%" |
| <a href="../tasks/vocabulary.html#setting-performance-criterion">performance criterion</a> | at least 5 of 8 comprehension questions correct, to be kept | - | stated | Methods, Procedure: "Under the binomial distribution, correctly answering at least 5 questions is required to exceed chance at" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant sits in an isolated booth with insert earphones; the playback level is set 45 dB above their hearing threshold for each ear. | stated | Methods, Procedure: "Participants listened to the stimulus with insert earphones (EA-2, Etymotic Inc.) in an isolated booth."<br>Methods, Procedure: "The audiobook story was played at 45 dB above this threshold." |
| 2 | The participant listens to the 12.4-minute story from start to end, with no task during it. | inferred | Introduction: "asking participants to simply listen passively to a 12 minute audiobook story"<br>Methods, Stimulus: "The stimulus lasted 12.4 minutes."<br>No task during the story follows from 'simply listen passively'. |
| 3 | The participant answers eight multiple-choice questions about events in the story, each with four possible answers. | stated | Methods, Procedure: "Following the 12.4 m story, participants completed an eight-question multiple-choice questionnaire asking about events in the story."<br>Methods, Procedure: "Each question had four possible answers." |
| 4 | A participant with fewer than 5 of 8 correct is excluded from the analysis. | stated | Methods, Procedure: "Under the binomial distribution, correctly answering at least 5 questions is required to exceed chance at"<br>Methods, Participants: "ten participants did not meet behavioral criteria" |

| Manipulation | Basis | Evidence |
|---|---|---|
| None in the design: every participant hears the same story once. The analysis uses word-by-word predictors that vary naturally across the 2,129 words (Ngram, SRN and CFG surprisal of each word's part of speech, with sentence order, word order, log word frequency of the current, preceding and following word, and sound power at word onset as controls). | inferred | Methods, Statistical analysis: "Control predictors included sentence order, word order (within each sentence), word frequency (log-transformed) of the current, preceding, and following word, and sound power at word onset."<br>Methods, Statistical analysis: "To these control predictors we added surprisal values from each of our three language models."<br>The paper describes one stimulus heard by all participants and no experimental conditions; that there is no manipulation in the design is the coder's reading. |

| Measurement | Basis | Evidence |
|---|---|---|
| EEG time-locked to each word, regressed on the surprisal predictors | stated | EEG data processing: "divided into 2,129 epochs spanning -0.3–1 s around the onset of each word in the story"<br>Fig 2 caption: "Epochs aligned with the onset of each word are extracted from filtered EEG data and amplitudes from each time-point and electrode serve as the dependent measure of a regression model" |
| Comprehension score (correct answers out of 8), used only to exclude participants | stated | Methods, Procedure: "Participants completed an eight-question multiple choice questionnaire concerning the contents of the story at the end of the experimental session."<br>Methods, Procedure: "Under the binomial distribution, correctly answering at least 5 questions is required to exceed chance at" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | authors | keywords: "naturalistic auditory language-comprehension paradigm" (source: dataset metadata)<br>The paper studies language processing during listening. |
| [Syntactic parsing](../processes/language_comprehension_and_production.md#hed-syntactic-parsing) | authors | Title: "Hierarchical structure guides rapid linguistic predictions during naturalistic listening" |
| [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception) | coder | The input is continuous speech. |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | coder | The story is heard sentence by sentence (84 sentences). |

### Participants and recording

**Participants:** n = 52. 52 adult volunteers (44 women, 8 men), aged 18-28, median 20. Three were not analyzed because of experimenter error, ten did not meet the comprehension criterion, and six were removed for noise, leaving 33. The dataset README says 49 were recorded and 45 are in the BIDS dataset.

**Recorded:** EEG, 61 actively-amplified electrodes (actiCap cap, Easycap M10 layout; actiCHamp amplifier), 500 Hz, 0.1-200 Hz, right-mastoid reference. Per the dataset README (not the paper): 60 scalp channels plus a vertical EOG and an audio channel.

### What the vocabulary could not say

| Part of the model | Proposed | What it means | Evidence |
|---|---|---|---|
| answer label | `comprehension_check` | The list of answers says that questions about the content are asked, not what they are for. Here the comprehension questions are a screening check that excludes participants (at least 5 of 8 correct), not a measure analysed with the EEG. | Methods, Procedure: "Under the binomial distribution, correctly answering at least 5 questions is required to exceed chance at"<br>Methods, Participants: "ten participants did not meet behavioral criteria"<br>The paper uses the score only to exclude participants, not as a measure analysed with the EEG. |

### Game model limits

The eight questions after the story are only a check, and a participant who gets fewer than 5 right is excluded; the questions are not a measure that is analysed. The list of answers can say only that questions about the content follow, not that they are a check (proposed comprehension_check). The study itself is about how well each word of a continuous natural story can be predicted, and that is in the analysis, not in the game model.

### Notes

Is the comprehension test part of the game? It is an answer beyond the game's own, in the list of answers as content_presented: it follows the story in the same session and is about the story, and the paper does not say that it was announced. It does not break the boundary of experience_passively, because the score is used only to exclude participants (fewer than 5 of 8 correct), not as a main measure; that role is listed under not_in_vocabulary. Not stated in the paper: whether participants were told before listening that questions would follow (which would bear on how they listened), the exact instruction wording, any instruction about eyes or fixation, whether the 12 audio segments were separated by pauses, how and on what the questions were answered, and feedback. The study's real content, word-by-word prediction measured by surprisal, lives in the analysis and the events file, not in the game: the model is correctly almost empty. The catalog has no process for linguistic prediction or prediction in general; hed_syntactic_parsing is the nearest. Discrepancies: the paper says 52 participants and an online filter of 0.1-200 Hz; the dataset README says 49 recorded and 0.01-200 Hz, and calls the earphones ER-2 where the paper reads EA-2. The dataset README also says 4 comprehension questions for an early subset of participants; the paper does not mention this, and its 5-of-8 criterion cannot apply to them. The model was first coded from excerpts returned by an automated fetch of the paper page; the full text was then read from the PDF on 2026-12-03 and the quotations checked against it.

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Story listening with comprehension questions (dataset label alicelistening): 1 answers are still `assumed`
