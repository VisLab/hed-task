(hedtsk_language_comprehension)=
# Language Comprehension Task

**Family:** [Language comprehension and production tasks](families/language.md)

**Also known as:** Garden-Path Reading, Syntactic Ambiguity Task, Self-Paced Reading Task, Moving-Window Reading Task, Word-by-Word Reading Task, Non-Cumulative Self-Paced Reading, Cumulative Self-Paced Reading, Phrase-by-Phrase Reading Task, Sentence Comprehension, Self-Paced Reading

The participant reads or listens to language - single sentences, passages or whole stories - shown all at once, a word or a phrase at a time at the participant's own pace, or heard as continuous speech. No judgment is asked while it runs; a question about the content follows. Reading times, eye movements or brain responses at places that are hard to understand, such as a temporarily ambiguous or an unexpected word, are compared with those at easier places, or are related to the language as it unfolds.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Sentences, passages or stories are read or heard. A question about the content follows each item, and the participant knows it is coming; no judgment is made while the item is read or heard.
- Compares: Places in the language that are hard to understand (ambiguous, implausible or unpredictable) against easier places, or the response at each word against a property of that word.
- Game type: <a href="vocabulary.html#game-study-then-test">Study, then be tested</a>
- Cycles: <a href="vocabulary.html#rule-study-then-test-cycles-one">one</a>
- Interval filler: <a href="vocabulary.html#rule-study-then-test-interval-filler-nothing">nothing</a>
- Study and test: <a href="vocabulary.html#rule-study-then-test-study-and-test-separate">separate</a>
- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Studied material: <a href="vocabulary.html#rule-study-then-test-studied-material-items">items</a>
- Study instruction: <a href="vocabulary.html#rule-study-then-test-study-instruction-remember-all">remember all</a>
- Study job: <a href="vocabulary.html#rule-study-then-test-study-job-view">view</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-content-question">content question</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Ambiguity type (main verb/reduced relative, NP/S, etc.)
  - Disambiguation point
  - Plausibility
  - Context sentences
  - Syntactic ambiguity at the critical region (reduced relative clause, garden-path)
  - Semantic plausibility (plausible vs. implausible continuation)
  - Discourse coherence (coherent vs. incoherent continuation)
  - Anaphor type (pronoun, repeated name, definite NP)
  - Word predictability (high vs. low cloze probability)
  - Syntactic complexity (embedded clause, long-distance dependency)
  - Reading unit (phrase or clause vs. single word)
  - Text length (single sentence vs. multi-sentence passage)
- Measures:
  - Reading time at disambiguating region (self-paced reading, eye tracking)
  - Regression probability
  - ERP (P600, N400)
  - Comprehension question accuracy
  - Reading time at the critical region (ms)
  - Spillover reading time (region + 1, + 2)
  - Wrap-up effects (sentence-final reading time)
  - Reading time differences between conditions at the critical region

## Cognitive processes

Every variation of the task is designed to engage:

- [Language comprehension](../processes/language_comprehension_and_production.md#hed-language-comprehension)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

Every variation listed here also has, beyond the base form:

- Retention interval: <a href="vocabulary.html#rule-study-then-test-retention-interval-seconds">seconds</a>
- Test form: <a href="vocabulary.html#rule-study-then-test-test-form-content-question">content question</a>
- <a href="vocabulary.html#answer-label-game-answer">Game answer</a>: one of a set of categories, asked later; the player is told beforehand.
- Stimulus type: <a href="vocabulary.html#facet-stimulus-type-text">text</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self paced trials</a>

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-cross-modal-self-paced-listening"></span>Cross-Modal Self-Paced Listening
  - The sentence is spoken in segments; each key press plays the next segment, and the time between presses is the listening time.
  - - Compares: Listening time at the critical segment against the same place in a control sentence.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing), [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing), [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access), [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition), [Speech perception](../processes/language_comprehension_and_production.md#hed-speech-perception)
* - <span id="variation-cumulative-self-paced-reading"></span>Cumulative Self-Paced Reading
  - As in self-paced reading, each key press shows the next word or phrase, but the earlier words stay on screen so the reader can look back at them.
  - - Compares: Reading time at the critical region against a control sentence, with the earlier words still visible.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing), [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing), [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access), [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition)
* - <span id="variation-eye-tracking-reading"></span>Eye-Tracking Reading
  - The whole sentence is shown at once and the participant reads it freely while the eyes are tracked, so gaze time at each word and looks back to earlier words are recorded instead of key-press times.
  - - Compares: Gaze time and looks back at the disambiguating word of an ambiguous sentence against an unambiguous one.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-eye-tracker">eye tracker</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Syntactic parsing](../processes/language_comprehension_and_production.md#hed-syntactic-parsing), [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension), [Reading](../processes/language_comprehension_and_production.md#hed-reading), [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
* - <span id="variation-garden-path-reading"></span>Garden-Path Reading
  - The participant reads sentences that contain a temporary syntactic ambiguity, such as 'The horse raced past the barn fell', at their own pace and answers a question about each one afterwards.
  - - Compares: Reading at the disambiguating word of an ambiguous sentence against the same place in an unambiguous one.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Syntactic parsing](../processes/language_comprehension_and_production.md#hed-syntactic-parsing), [Sentence comprehension](../processes/language_comprehension_and_production.md#hed-sentence-comprehension), [Reading](../processes/language_comprehension_and_production.md#hed-reading), [Error detection](../processes/inhibitory_control_and_conflict_monitoring.md#hed-error-detection), [Conflict monitoring](../processes/inhibitory_control_and_conflict_monitoring.md#hed-conflict-monitoring)
* - <span id="variation-self-paced-reading"></span>Self-Paced Reading
  - A sentence or passage is revealed a word or a phrase at a time: each key press shows the next piece and hides the previous one, and the time between presses is the reading time. A question follows each item.
  - - Compares: Reading time at the critical word or phrase against the same place in a control sentence.
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>
    - Also engages: [Discourse processing](../processes/language_comprehension_and_production.md#hed-discourse-processing), [Semantic processing](../processes/language_comprehension_and_production.md#hed-semantic-processing), [Lexical access](../processes/language_comprehension_and_production.md#hed-lexical-access), [Word recognition](../processes/language_comprehension_and_production.md#hed-word-recognition)
```

## Studies compared with this task

- [Accou et al. (2024)](../papers/accou_2024_sparrkulee_speech_evoked.md), Listening to stories and podcasts with a question after each (dataset label listeningActive): new variant of the variant "Cross-Modal Self-Paced Listening"; 7 differences (draft model)
- [Habersetzer et al. (2025)](../papers/habersetzer_2025_meg_scans_comprehensive.md), Listening to audiobooks with comprehension questions (task-audiobook): new variant of the variant "Cross-Modal Self-Paced Listening"; 5 differences (draft model)

## Key references

- Frazier, L., & Rayner, K. (1982). Making and correcting errors during sentence comprehension: Eye movements in the analysis of structurally ambiguous sentences. *Cognitive Psychology*, 14(2), 178-210. ([DOI](https://doi.org/10.1016/0010-0285(82)90008-1))
- Friederici, A. D. (2002). Towards a neural basis of auditory sentence processing. *Trends in Cognitive Sciences*, 6(2), 78-84. ([DOI](https://doi.org/10.1016/s1364-6613(00)01839-8), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15866191/))
- Novick, J. M., Trueswell, J. C., & Thompson-Schill, S. L. (2005). Cognitive control and parsing: Reexamining the role of Broca's area in sentence comprehension. *Cognitive, Affective, & Behavioral Neuroscience*, 5(3), 263-281. ([DOI](https://doi.org/10.3758/cabn.5.3.263), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16396089/))
- Just, M. A., Carpenter, P. A., & Woolley, J. D. (1982). Paradigms and processes in reading comprehension. Journal of Experimental Psychology: General, 111(2), 228-238. ([DOI](https://doi.org/10.1037/0096-3445.111.2.228), [PubMed](https://pubmed.ncbi.nlm.nih.gov/6213735/))
- Ferreira, F., & Clifton, C. (1986). The independence of syntactic processing. Journal of Memory and Language, 25(3), 348-368. ([DOI](https://doi.org/10.1016/0749-596x(86)90006-9))

## Further references

- Levy, R. (2008). Expectation-based syntactic comprehension. *Cognition*, 106(3), 1126-1177. ([DOI](https://doi.org/10.1016/j.cognition.2007.05.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17662975/))
- Fedorenko, E., & Thompson-Schill, S. L. (2014). Reworking the language network. *Trends in Cognitive Sciences*, 18(3), 120-126. ([DOI](https://doi.org/10.1016/j.tics.2013.12.006), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24440115/))
- Staub, A. (2015). The effect of lexical predictability on eye movements in reading: Critical review and theoretical interpretation. *Language and Linguistics Compass*, 9(8), 311-327. ([DOI](https://doi.org/10.1111/lnc3.12151))
- Jegerski, J. (2014). Self-paced reading. In J. Jegerski & B. VanPatten (Eds.), Research Methods in Second Language Psycholinguistics (pp. 20-49). Routledge. ([DOI](https://doi.org/10.4324/9780203123430))
- Vasishth, S., & Nicenboim, B. (2016). Statistical methods for linguistic research: Foundational ideas -- Part I. Language and Linguistics Compass, 10(8), 349-369. ([DOI](https://doi.org/10.1111/lnc3.12201))
- Smith, N. J., & Levy, R. (2013). The effect of word predictability on reading time is logarithmic. Cognition, 128(3), 302-319. ([DOI](https://doi.org/10.1016/j.cognition.2013.02.013), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23747651/))

## External links

- BrainMap: [Reading (Covert)](https://www.brainmap.org/taxonomy/paradigms/Reading_(Covert).html) (close match, provisional); CogPO: [Reading (Covert) Paradigm](http://www.wiki.cogpo.org/index.php?title=Reading_%28Covert%29_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- SparrKULee: A Speech-Evoked Auditory Response Repository from KU Leuven, Containing the EEG of 85 Participants: [10.82901/nemar.nm000238](https://doi.org/10.82901/nemar.nm000238) (variation [Cross-Modal Self-Paced Listening](#variation-cross-modal-self-paced-listening))
- MEG-SCANS - A comprehensive magnetoencephalography speech dataset with Stories, Chirps And Noisy Sentences.: [10.82901/nemar.on006468](https://doi.org/10.82901/nemar.on006468) (variation [Cross-Modal Self-Paced Listening](#variation-cross-modal-self-paced-listening))

