(hedtsk_pavlovian_fear_conditioning)=
# Pavlovian Fear Conditioning Task

**Family:** [Conditioning, reinforcement and implicit learning tasks](families/conditioning_and_reinforcement.md)

**Also known as:** Fear Conditioning, Classical Conditioning, FC

A neutral conditioned stimulus (CS; auditory tone or visual cue) is paired with an aversive unconditioned stimulus (US; mild shock, loud noise). After conditioning, the CS alone elicits conditioned fear responses including skin conductance increases, heart rate changes, freezing (in animals), and subjective fear ratings (in humans). Extinction is measured in a subsequent phase where the CS is presented without the US. The task is fundamental to understanding emotional learning and has been used extensively to study the amygdala's role in fear acquisition and the prefrontal cortex's role in extinction.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: Participants view a neutral stimulus (CS+) paired with an aversive unconditioned stimulus (US, typically mild shock or loud noise). Another stimulus (CS-) is never paired. Acquisition is followed by extinction (CS+ presented without US). Optional: A day or more after extinction the extinguished CS is tested again without the US to measure retention of extinction. Optional: A single reactivation presentation of the CS a day after acquisition is followed by extinction within a window of minutes to hours. Optional: After acquisition to one CS, cues differing from it by graded amounts are tested and fear is plotted against similarity.
- Game type: <a href="vocabulary.html#game-experience-passively">Experience passively</a>
- Instruction: <a href="vocabulary.html#rule-experience-passively-instruction-none">none</a>
- Report after: <a href="vocabulary.html#rule-experience-passively-report-after-rating">rating</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a>
- Sign: <a href="vocabulary.html#motivator-sign-loss">loss</a>
- Earned by: <a href="vocabulary.html#motivator-earned-by-nothing">nothing</a>
- What: <a href="vocabulary.html#motivator-what-aversive">aversive</a>
- Real: <a href="vocabulary.html#motivator-real-paid">paid</a>
- Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotion-induction">emotion induction</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-reward-probability">reward probability</a>
- Material: A neutral visual cue or tone (CS+) paired with a mild shock or loud noise, and a second cue (CS-) that is never paired.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - CS+/CS- discrimination
  - Reinforcement schedule (partial vs. 100%)
  - Extinction timing
  - Reinstatement/renewal context
  - CS-US interval (trace gap vs. delay)
  - Predictive cue (context as the CS vs. discrete cue)
  - Number of conditioned cues (compound CS vs. single CS)
- Measures:
  - Differential SCR (CS+ > CS-)
  - Startle potentiation
  - FMRI amygdala and vmPFC activation
  - Fear ratings
  - Extinction learning curve

## Cognitive processes

Every variation of the task is designed to engage:

- [Pavlovian conditioning](../processes/associative_learning_and_reinforcement.md#hed-pavlovian-conditioning)
- [Associative learning](../processes/associative_learning_and_reinforcement.md#hed-associative-learning)
- [Extinction](../processes/associative_learning_and_reinforcement.md#hed-extinction)
- [Avoidance motivation](../processes/reward_anticipation_and_motivation.md#hed-avoidance-motivation)
- [Emotion regulation](../processes/emotion_perception_and_regulation.md#hed-emotion-regulation)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-compound-cs-conditioning"></span>Compound CS Conditioning
  - Two cues (a light and a tone) are presented together before the US and later tested as elements and as a compound.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
    - Also engages: [Auditory perception](../processes/auditory_and_pre_attentive_deviance_processing.md#hed-auditory-perception)
* - <span id="variation-contextual-conditioning"></span>Contextual Conditioning
  - No discrete cue predicts the US; it arrives at unpredictable times within one of two settings, so the setting itself becomes the CS.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a>, <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
* - <span id="variation-extinction-recall"></span>Extinction Recall
  - A day or more after extinction the extinguished CS is tested again without the US to measure retention of extinction.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>, <a href="vocabulary.html#phase-test">test</a>
    - Also engages: [Consolidation](../processes/long_term_memory.md#hed-consolidation)
* - <span id="variation-generalization-gradient"></span>Generalization Gradient
  - After acquisition to one CS, cues differing from it by graded amounts are tested and fear is plotted against similarity.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-test">test</a>
* - <span id="variation-instructed-vs-uninstructed"></span>Instructed vs. Uninstructed
  - Some participants are told in advance which cue predicts the US, so the contingency is given verbally rather than learned by exposure.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
* - <span id="variation-pavlovian-fear-conditioning-task-original-form"></span>Pavlovian Fear Conditioning Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
* - <span id="variation-reconsolidation-paradigm"></span>Reconsolidation Paradigm
  - A single reactivation presentation of the CS a day after acquisition is followed by extinction within a window of minutes to hours.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>, <a href="vocabulary.html#phase-test">test</a>
    - Also engages: [Reconsolidation](../processes/long_term_memory.md#hed-reconsolidation)
* - <span id="variation-reinstatement"></span>Reinstatement
  - After extinction a few unsignalled USs are given and the CS is then tested, where fear returns.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
* - <span id="variation-renewal-context-change"></span>Renewal (Context Change)
  - Acquisition in one setting, extinction in another, and the CS tested back in the original or a new setting where fear returns.
  - - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>, <a href="vocabulary.html#facet-stimulus-modality-somatic">somatic</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-electrical">electrical</a>, <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-stimulator">stimulator</a>
    - Phases: <a href="vocabulary.html#phase-acquisition">acquisition</a>, <a href="vocabulary.html#phase-extinction">extinction</a>
```

## Studies compared with this task

- [Miltner et al. (1999)](../papers/miltner_1999_coherence_gamma_band.md), Differential classical conditioning with colored room lights and painful shock: base form; 3 differences (draft model)
- [Pavlov et al. (2026)](../papers/pavlov_2026_contingency_awareness_shapes.md), Semantic fear conditioning (dataset label conditioning): new variant; 7 differences (draft model)

## Key references

- LeDoux, J. E. (2000). Emotion circuits in the brain. *Annual Review of Neuroscience*, 23, 155-184. ([DOI](https://doi.org/10.1146/annurev.neuro.23.1.155), [PubMed](https://pubmed.ncbi.nlm.nih.gov/10845062/))
- Phelps, E. A., Delgado, M. R., Nearing, K. I., & LeDoux, J. E. (2004). Extinction learning in humans: Role of the amygdala and vmPFC. *Neuron*, 43(6), 897-905. ([DOI](https://doi.org/10.1016/j.neuron.2004.08.042), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15363399/))
- Quirk, G. J., & Mueller, D. (2008). Neural mechanisms of extinction learning and retrieval. *Neuropsychopharmacology*, 33(1), 56-72. ([DOI](https://doi.org/10.1038/sj.npp.1301555))

## Further references

- Fullana, M. A., Harrison, B. J., Soriano-Mas, C., et al. (2016). Neural signatures of human fear conditioning: An updated and extended meta-analysis of fMRI studies. *Molecular Psychiatry*, 21(4), 500-508. ([DOI](https://doi.org/10.1038/mp.2015.88))
- Lonsdorf, T. B., Menz, M. M., Andreatta, M., et al. (2017). Don't fear 'fear conditioning': Methodological considerations for the design and analysis of studies on human fear acquisition, extinction, and return of fear. *Neuroscience & Biobehavioral Reviews*, 77, 247-285. ([DOI](https://doi.org/10.1016/j.neubiorev.2017.02.026), [PubMed](https://pubmed.ncbi.nlm.nih.gov/28263758/))
- Duits, P., Cath, D. C., Lissek, S., et al. (2015). Updated meta-analysis of classical fear conditioning in the anxiety disorders. *Depression and Anxiety*, 32(4), 239-253. ([DOI](https://doi.org/10.1002/da.22353), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25703487/))
- Radua, J., Savage, H. S., Vilajosana, E., et al. (2025). Neural correlates of human fear conditioning and sources of variability in 2199 individuals. *Nature Communications*, 16(1), 7869.
- López-Blanco, A., et al. (2025). Pharmacological enhancement of fear extinction. *Trends in Cognitive Sciences*, 29(2). doi:10.1016/j.tics.2025.xxx ([DOI](https://doi.org/10.1016/j.tics.2025.xxx))

## External links

- Cognitive Atlas: [pavlovian conditioning task](https://www.cognitiveatlas.org/task/id/trm_4c898acd1f28e) (close match)

- CogPO: [Classical Conditioning Paradigm](http://www.wiki.cogpo.org/index.php?title=Classical_Conditioning_Paradigm) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Semantic_conditioning: [10.82901/nemar.on005410](https://doi.org/10.82901/nemar.on005410)

Datasets that may run the task, not yet checked:

- SUBEMOcondEEG1: [10.82901/nemar.on007114](https://doi.org/10.82901/nemar.on007114)

