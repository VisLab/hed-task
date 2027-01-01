# Nieuwland et al. (2018)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

Nieuwland, M. S., Politzer-Ahles, S., Heyselaar, E., Segaert, K., Darley, E., Kazanina, N., Von Grebmer Zu Wolfsthurn, S., Bartolozzi, F., Kogan, V., Ito, A., Mézière, D., Barr, D. J., Rousselet, G. A., Ferguson, H. J., Busch-Moreno, S., Fu, X., Tuomainen, J., Kulakova, E., Husband, E. M., Donaldson, D. I., Kohút, Z., Rueschemeyer, S.-A., &amp; Huettig, F. (2018). Large-scale replication study reveals a limit on probabilistic prediction in language comprehension. eLife, 7, e33468.

**Paper:** DOI [10.7554/eLife.33468](https://doi.org/10.7554/eLife.33468); [full text read](https://doi.org/10.7554/eLife.33468)

**Datasets:** NEMAR [nm000228](https://nemar.org/dataexplorer/detail?dataset_id=nm000228)

**Model file:** `data/paper_models/nieuwland_2018_large_scale_replication.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published paper (eLife); full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary file 1: the materials, the list of changes to them, and participant and recording information per laboratory.
- **dataset readme** (dataset file; full text, 2026-12-09): Dataset nm000228, README.md (whole file).

**Tasks modeled:** Sentence reading with comprehension questions (DeLong replication; dataset label delong), Article-noun agreement control sentences (dataset label control)

## Session structure

**single session.** Consent, then the replication experiment (80 sentences with occasional questions), then the control experiment (80 sentences), then a verbal fluency test and a reading span test.

**Order of the parts:** fixed. Methods, Procedure: "After giving written informed consent, participants were tested in a single session." Methods, Procedure: "The replication experiment was followed by a control experiment, which served to detect sensitivity to the correct use of the a/an rule in our participants." Methods, Procedure: "After the control experiment, participants performed a Verbal Fluency Test and a Reading Span test; the results from these tests are not discussed here." The paper gives the order of the two experiments and puts the two tests after them; the order of the two tests is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | written informed consent | not modeled here | Not a task. |
| 2 | replication experiment | modeled below: **Sentence reading with comprehension questions (DeLong replication; dataset label delong)** | - |
| 3 | control experiment | modeled below: **Article-noun agreement control sentences (dataset label control)** | - |
| 4 | Verbal Fluency Test | not modeled here; catalog task [Verbal Fluency Task](../tasks/hedtsk_verbal_fluency.md) | Not described or analysed in the paper; not in the dataset. |
| 5 | Reading Span test | not modeled here; catalog task [Operation Span Task](../tasks/hedtsk_operation_span.md) | The Reading Span variant (hedvar_operation_span__reading_span_rspan); not described or analysed in the paper; not in the dataset. Order relative to the fluency test not stated. |

## Sentence reading with comprehension questions (DeLong replication; dataset label delong)

The participant reads 80 sentences shown one word at a time in the middle of a computer screen at a fixed rate of two words per second. In each, an article (a or an) and a noun that are more or less expected from the context come part way through; after one sentence in four a yes/no question about it is answered with a hand-held button.

**In the study:** The replication experiment, first in the session.

**In the dataset:** [nm000228](https://nemar.org/dataexplorer/detail?dataset_id=nm000228) `delong`

### Relation to the catalog

**New task.** Fixed-rate word-by-word reading (RSVP) for ERPs with occasional comprehension questions, manipulating word predictability (cloze). hedtsk_language_comprehension has the same game type and also asks about the content, but its inclusion test requires sentences with a temporary syntactic ambiguity; hedtsk_language_comprehension lists word predictability as a manipulation, but the reader advances each word by key press and reading time is the measure. Neither is fixed-rate RSVP reading measured by ERPs. Proposed new task: RSVP sentence reading with an ERP measure (the N400 cloze paradigm). Recoded 2026-12-18 from experience_passively, with the question as a report afterwards, to study_then_be_tested (provisional).

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-study-then-be-tested">Study, then be tested</a> | stated | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>Provisional ruling of 2026-12-18: reading material and then answering questions about its content is study_then_be_tested when the participant knows the questions are coming. The participants were instructed to read the sentences for comprehension and to answer yes/no comprehension questions, so they know that questions come; a question follows one sentence in four. Before this ruling the entry was coded experience_passively, with the question as a report afterwards. The study analyses only the brain response to the article and noun, and the question after one sentence in four only keeps the reader attentive, so the result may look forced. |
| Rule: *How many study-test rounds?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-cycles-one">one</a> (default) | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>Each sentence is read once, and a question follows one in four; nothing is read again. |
| Rule: *What fills the interval?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-interval-filler-nothing">nothing</a> (default) | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The question follows the sentence it is about; the paper describes no other job between the two. |
| Rule: *Are study and test separate?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-and-test-separate">separate</a> (default) | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The sentence is read first and its question, when there is one, follows it; sentences with and without a question alternate through the run. |
| Rule: *How long is it held?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-retention-interval-seconds">seconds</a> | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The question follows the sentence it is about, so the sentence is held for seconds. The test is announced (see game_type). |
| Rule: *What is studied?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-studied-material-items">items</a> (default) | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The material is single sentences, each read once and asked about on its own; items is the closest value and fits a sentence as a single item. |
| Rule: *What is the player told to remember?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-instruction-remember-all">remember all</a> (default) | inferred | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>The participant is told to read the sentences for comprehension; nothing is cued to be forgotten. The paper does not say to remember them. |
| Rule: *What does the player do while studying?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-study-job-view">view</a> (default) | inferred | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>The participant reads each sentence as it is shown, one word at a time at a fixed rate; no judgment is made while reading. |
| Rule: *What form does the test take?* | <a href="../tasks/vocabulary.html#rule-study-then-be-tested-test-form-content-question">content question</a> | inferred | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>A yes/no question about the content of the sentence just read; the question does not ask whether the sentence was presented. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>Each sentence is one trial, although its words follow one another at a steady two per second, and some sentences are followed by a question. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *In what form is the answer given?* | <a href="../tasks/vocabulary.html#answer-form-categories">categories</a> | stated | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>Yes or no, by button. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *How many categories or scale steps is the answer picked from?* | 2 | stated | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons." |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *When is the answer asked?* | <a href="../tasks/vocabulary.html#answer-when-answer-later">answer later</a> | stated | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The question follows the sentence it is about. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: *Was the player told beforehand that the answer would be asked?* | <a href="../tasks/vocabulary.html#answer-told-told-in-advance">told in advance</a> | stated | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>The instructions ask for the answers. |
| Answer 1, <a href="../tasks/vocabulary.html#answer-label-game-answer">game answer</a>: note | Asked after one sentence in four. | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participants: "who received cash or course credit for taking part in the ERP experiment."<br>Nothing is won or lost for reading or for the answers; the cash or course credit is for taking part, which is not a motivator. |
| Phases | none | inferred | Methods, Experimental design and materials: "We divided the 160 items in two lists of 80 sentences such that each list contained each noun only once. Each participant was presented with only one list (thus, each context was seen only once)."<br>One list of 80 sentences is read; no learning or test phase is described. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | stated | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)." |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Methods, Experimental design and materials: "The materials were 80 sentence contexts with two possible continuations each: a more or less expected indefinite article + noun combination. The noun was followed by at least one subsequent word."<br>Written sentences, shown one word at a time; the sentence as a whole is the material, so text. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="../tasks/vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a> | stated | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>Words on a computer display; answers by pressing hand-held buttons. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Methods, Experimental design and materials: "We divided the 160 items in two lists of 80 sentences such that each list contained each noun only once. Each participant was presented with only one list (thus, each context was seen only once)."<br>Methods, Experimental design and materials: "Each article + noun combination served once as the more expected continuation and the other time as the less expected continuation, in different contexts."<br>Methods, Procedure: "in four labs (1, 3, 5 and 8, which used E-prime scripts) the critical articles and nouns, but not other words, were followed by a 380 ms blank instead of the intended 300 ms."<br>The program sets the pace of every word (200 ms on, 300 ms blank). Expected and unexpected continuations make up one list of 80 sentences with no blocks described, so the conditions are mixed within the list; the paper does not say how the sentences were ordered. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Participants: "were right-handed, native English speakers with normal or corrected-to-normal vision, between 18 and 35 years (mean, 19.8 years), free from any known language or learning disorder."<br>Students aged 18 to 35 (mean 19.8), most within the young_adults range. |

### Settings and material

**Material:** 80 sentence contexts from DeLong, Urbach and Kutas (2005), adapted to British spelling, each continued by an indefinite article (a or an) and a noun that is either more or less expected (article and noun cloze 0 to 100%), the noun followed by at least one more word; split into two lists of 80 so that each noun and each context appears once per participant, with yes/no questions after one sentence in four.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-presentation-rate">presentation rate</a> | 2 | words/s | stated | Results, opening paragraph: "read the sentences word-by-word from a computer display at a rate of 2 words per second"<br>Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Also follows from 200 ms of word plus 300 ms of blank, one word every 500 ms. |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 | sentences per participant (one of two lists of 80) | stated | Methods, Experimental design and materials: "We divided the 160 items in two lists of 80 sentences such that each list contained each noun only once. Each participant was presented with only one list (thus, each context was seen only once)." |
| <a href="../tasks/vocabulary.html#setting-proportion-congruent">proportion congruent</a> | 25 | % of sentences followed by a comprehension question | stated | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>The share of sentences of one type (followed by a question) is set by the design. |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The participant reads sentences shown one word at a time in the centre of a computer display; each word is on for 200 ms and is followed by a 300 ms blank. | stated | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)." |
| 2 | Part way through each sentence comes an indefinite article (a or an) and a noun, which are either the more or the less expected continuation; the noun is followed by at least one more word. | stated | Methods, Experimental design and materials: "The materials were 80 sentence contexts with two possible continuations each: a more or less expected indefinite article + noun combination. The noun was followed by at least one subsequent word." |
| 3 | After one sentence in four a yes/no question about it appears and the participant answers by pressing a hand-held button. | stated | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons." |
| 4 | Each participant reads one list of 80 sentences, seeing each context and each noun once. | stated | Methods, Experimental design and materials: "We divided the 160 items in two lists of 80 sentences such that each list contained each noun only once. Each participant was presented with only one list (thus, each context was seen only once)." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Expectedness of the article + noun continuation: more expected vs less expected, each pair serving once in each role in different contexts. | stated | Methods, Experimental design and materials: "Each article + noun combination served once as the more expected continuation and the other time as the less expected continuation, in different contexts." |
| Article cloze probability and noun cloze probability (continuous, 0 to 100%), from norms collected from a separate group. | stated | Methods, Experimental design and materials: "We obtained article cloze and noun cloze ratings from a separate group of native speakers of English who were students at the University of Edinburgh and did not participate in the ERP experiment." |
| Stimulus list (list 1 or list 2), between participants, counterbalancing which continuation each context gets. | stated | Methods, Experimental design and materials: "We divided the 160 items in two lists of 80 sentences such that each list contained each noun only once. Each participant was presented with only one list (thus, each context was seen only once)." |

| Measurement | Basis | Evidence |
|---|---|---|
| N400 amplitude to the article and to the noun (mean voltage at Cz, C3, C4, Pz, P3, P4 in 200-500 ms), modeled on cloze trial by trial | stated | Methods, Pre-registered single-trial analysis: "our dependent measure (N400 amplitude) was the average voltage across six centro-parietal channels (Cz/C3/C4/Pz/P3/P4) in the 200" |
| Correlation of ERP amplitude (200-500 ms) with mean cloze across 10% cloze bins, per channel (replication analysis) | stated | Methods, Pre-registered replication analysis: "For nouns and articles separately, and for each EEG channel, we computed the correlation between ERP amplitude in the 200" |
| Comprehension question accuracy (mean 95%), used as a covariate in an exploratory analysis | stated | Methods, Experimental design and materials: "One in four sentences was followed by a yes/no comprehension question, which yielded a mean response accuracy of 95%"<br>Methods, Exploratory single-trial analyses: "We also performed an exploratory analysis in which we control for a potential influence of response accuracy" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>The participant reads printed words. |
| [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension) | authors | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>Participants read for comprehension; the paper is about prediction during sentence comprehension. |
| [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension) | authors | Title: "Large-scale replication study reveals a limit on probabilistic prediction in language comprehension" |
| [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing) | coder | Methods, Pre-registered single-trial analysis: "our dependent measure (N400 amplitude) was the average voltage across six centro-parietal channels (Cz/C3/C4/Pz/P3/P4) in the 200"<br>The N400 to the noun indexes how well its meaning fits the context. |
| [Phonological encoding](../processes/language_comprehension_and_production.md#hed-phonological-encoding) | coder | Introduction: "Moreover, as a demonstration of pre-activation of phonological form (sound) during reading, it is sometimes cited as evidence for ‘prediction through production’ (e.g. Pickering and Garrod, 2013), the hypothesis that linguistic predictions are implicitly generated by the language production system."<br>The hypothesis tested is that readers pre-activate the phonological form (initial sound) of the upcoming noun, which ties it to the production system; the catalog has no process for linguistic prediction, and this is the nearest. It is the hypothesis the paradigm targets, not one the paper supports: the Discussion concludes there is not sufficient evidence that people routinely pre-activate the initial phoneme of an upcoming noun. |

### Participants and recording

**Participants:** n = 356. 356 right-handed native English speakers (222 women), 18-35 years (mean 19.8), students or participant-pool volunteers at nine UK laboratories; 334 kept after excluding those with fewer than 60/80 article or noun trials.

**Recorded:** EEG from at least 32 electrodes at each of nine laboratories. Per the dataset README (not the paper): BioSemi, BrainVision and Neuroscan systems, 32 to 128 EEG channels, 250 to 2048 Hz.

### Game model limits

A yes/no question follows only one sentence in four and, as the study analyses the brain response to the article and noun, only keeps the reader attentive; the rules cannot say that the test is sparse or that it is secondary. The share of question trials stays coded with proportion_congruent.

### Notes

Not stated in the paper: the order of the sentences within a list, whether practice trials were given, how the question was shown and how long the participant had to answer, any feedback, any fixation mark between sentences, and the inter-sentence interval. The comprehension questions were written new for this study because DeLong et al.'s were not available. Four labs had a 380 ms instead of 300 ms blank after the critical words by a programming error. The materials and per-lab details are in Supplementary file 1, which was not read. The cloze norms that define the manipulation came from a separate sentence-completion task done by other University of Edinburgh students (44 for article cloze, two lists of 30 for noun cloze), not by the EEG participants; it is not modeled because it is not part of the EEG session or the dataset. Dataset vs paper: no disagreement found for this task; the dataset README gives the same rate, list design and participant description as the paper, and participants.tsv has 356 rows with an included_in_paper flag for the 334 analysed. Timing: stimulus duration 200 ms (each word); between stimuli 300 ms; 380 after the critical article and noun in labs 1, 3, 5 and 8 by a programming error (blank between words).

## Article-noun agreement control sentences (dataset label control)

The participant reads 80 short sentences shown one word at a time at the same fixed rate as before (two words per second). Each contains one of the nouns of the first experiment preceded by an article that is either correct or wrong for it (a kite vs an kite); there are no questions and nothing to answer.

**In the study:** The control experiment, run right after the replication experiment in the same session.

**In the dataset:** [nm000228](https://nemar.org/dataexplorer/detail?dataset_id=nm000228) `control`

### Relation to the catalog

**New task.** Fixed-rate word-by-word reading of sentences with a grammatical (a/an) violation, measured by ERPs, with no task. hedtsk_language_comprehension lists the P600 as a measure but requires temporary syntactic ambiguity and has comprehension questions; no catalog task is a passive violation (ERP) reading paradigm. Same proposed new task as the replication experiment: RSVP sentence reading with an ERP measure, here with a grammatical violation and no questions.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5"<br>Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>Methods, Procedure: "There were no comprehension questions in this experiment."<br>The participant only reads; nothing is judged, chosen or answered, and the measure is the brain response (P600) to the noun after a correct or incorrect article. That is Experience passively. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-attend">attend</a> (default) | inferred | Methods, Procedure: "Participants were instructed to read sentences for comprehension and answer yes/no comprehension questions by pressing hand-held buttons."<br>Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>The paper gives the instruction to read for comprehension once, in the procedure that covers the session, and says the control sentences were presented like those of the replication experiment; that the same reading instruction held is the coder's reading. No grammaticality judgment is mentioned. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5"<br>Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>Each sentence is one trial, although its words follow one another at a steady two per second. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-instructions-only">instructions only</a> | inferred | Methods, Participants: "who received cash or course credit for taking part in the ERP experiment."<br>Nothing is won or lost for reading or for the answers; the cash or course credit is for taking part, which is not a motivator. |
| Phases | none | inferred | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5"<br>One run of 80 sentences; no learning or test phase. |
| Facet: Stimulus modality | <a href="../tasks/vocabulary.html#facet-stimulus-modality-visual">visual</a> | inferred | Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Presented like the replication sentences, which were shown on a computer display. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-text">text</a> | stated | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5" |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-computer-screen">computer screen</a> | inferred | Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>Methods, Procedure: "Sentences were presented visually in the center of a computer display, one word at a time (200 ms duration, followed by a blank screen of 300 ms duration)."<br>Methods, Procedure: "There were no comprehension questions in this experiment."<br>Words on the computer display as before; with no questions, no response device is used. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-interleaved-trials">interleaved trials</a> | inferred | Methods, Procedure: "All words were presented at the same rate as the replication experiment."<br>Methods, Procedure: "the same critical words as the replication experiment, preceded by a correct or incorrect article"<br>Words come at a fixed rate set by the program. Correct and incorrect articles occur in one run of 80 sentences with no blocks described; the paper does not say how they were ordered or in what proportion. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a> | stated | Methods, Participants: "were right-handed, native English speakers with normal or corrected-to-normal vision, between 18 and 35 years (mean, 19.8 years), free from any known language or learning disorder."<br>Students aged 18 to 35 (mean 19.8), most within the young_adults range. |

### Settings and material

**Material:** 80 short sentences (5 to 11 words, mean 8) containing the critical nouns of the replication experiment, each once, preceded by a phonologically correct or incorrect indefinite article and followed by at least one more word.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 80 | sentences | stated | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5" |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | Right after the replication experiment, the participant reads 80 short sentences shown one word at a time at the same rate as before. | stated | Methods, Procedure: "The replication experiment was followed by a control experiment, which served to detect sensitivity to the correct use of the a/an rule in our participants."<br>Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5"<br>Methods, Procedure: "All words were presented at the same rate as the replication experiment." |
| 2 | Each sentence contains one of the nouns of the replication experiment, preceded by an article that is correct or incorrect for it, and followed by at least one more word. | stated | Methods, Procedure: "the same critical words as the replication experiment, preceded by a correct or incorrect article"<br>Methods, Procedure: "As in the replication experiment, each critical word was presented only once, and was followed by at least one more word." |
| 3 | No questions are asked and nothing is answered. | stated | Methods, Procedure: "There were no comprehension questions in this experiment." |

| Manipulation | Basis | Evidence |
|---|---|---|
| Article correctness (grammaticality): correct (a kite) vs incorrect (an kite) article before the noun. | stated | Methods, Procedure: "the same critical words as the replication experiment, preceded by a correct or incorrect article"<br>Methods, Control experiment: "Analysis of the control experiment involved a comparison between a model with the categorical factor" |

| Measurement | Basis | Evidence |
|---|---|---|
| P600 amplitude to the noun (mean voltage at Cz, C3, C4, Pz, P3, P4 in 500-800 ms), ungrammatical vs grammatical | stated | Methods, Control experiment: "Our dependent measure (P600 amplitude; Osterhout and Holcomb, 1992; Wicha et al., 2004) was the average voltage across six centro-parietal channels (Cz/C3/C4/Pz/P3/P4) in the 500"<br>Results, Control experiment: "nouns following illicit articles elicited a late positive-going waveform compared to nouns following licit articles" |

### Cognitive processes

The source says who links the process to the task: the **authors** of the paper, the
**catalog** task it matches, or the **coder** of this model.

| Process | Source | Evidence |
|---|---|---|
| [Reading](../processes/language_comprehension_and_production.md#hed-reading) | coder | Methods, Procedure: "Participants read 80 relatively short sentences (average length eight words, range 5" |
| [Syntactic parsing](../processes/language_comprehension_and_production.md#hed-syntactic-parsing) | coder | Methods, Procedure: "The replication experiment was followed by a control experiment, which served to detect sensitivity to the correct use of the a/an rule in our participants."<br>The control experiment tests sensitivity to the a/an rule; the P600 to the violation is the standard index of grammatical processing. |

### Participants and recording

**Participants:** n = 356. The same participants as the replication experiment; the paper reports the P600 effect in each laboratory but does not give the number analysed. Per the dataset README, control recordings are in the dataset only for Bristol and London participants 1-2.

**Recorded:** EEG from at least 32 electrodes, as in the replication experiment.

### Game model limits

The game model says only that sentences are read with nothing to answer; the grammatical violation that is the point of the task is in the manipulations and the P600 measure, not in the game.

### Notes

Not stated in the paper: the instruction for this part (the reading-for-comprehension instruction is given once for the session), the proportion of incorrect articles, the order of the sentences, whether the 380 ms programming error of four labs applied here, and how many participants were analysed. Dataset vs paper: the dataset README (Tasks) says the control task holds only Bristol participants and London participants 1-2, while the paper describes the control experiment as part of every participant's session and reports a P600 in each laboratory; the dataset therefore holds control recordings for only part of the sample. The README calls it a 'Control grammaticality experiment' and names the conditions control_correct and control_incorrect, consistent with the paper. Timing: stimulus duration 200 ms (each word); between stimuli 300 ms (blank between words).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Sentence reading with comprehension questions (DeLong replication; dataset label delong): 1 answers are still `assumed`
