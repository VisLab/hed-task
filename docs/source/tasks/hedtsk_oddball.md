(hedtsk_oddball)=
# Oddball Task

**Family:** [Oddball, vigilance and continuous performance tasks](families/oddball_and_vigilance.md)

**Also known as:** P300 Task, Auditory Oddball, Visual Oddball

Participants are presented with a stimulus stream containing frequent standard stimuli (80% of trials) and infrequent target (oddball) stimuli (20%) that differ in some dimension (pitch, color, shape). Participants respond (button press) to targets. Target detection elicits the P3b ERP component (300-600 ms, parietal maximum), reflecting stimulus evaluation and working memory updating. Novel or unexpected stimuli also elicit the P3a component (frontocentral), reflecting automatic attention capture. The paradigm is widely used as a biomarker of cognitive function and has clinical applications in ADHD, schizophrenia, and traumatic brain injury.

## Base form

What every variation of the task has. The terms of the game are defined in the
[game vocabulary](vocabulary.md).

- Does: A sequence of frequent standard stimuli is occasionally interrupted by rare target (and sometimes novel) stimuli. Participants count or respond to targets.
- Game type: <a href="vocabulary.html#game-respond-to-rule">Respond under a rule</a>
- Reference: Depends on the variation
- Response demand: Depends on the variation
- Rule asks: Depends on the variation
- Rule source: <a href="vocabulary.html#rule-respond-to-rule-rule-source-instructed">instructed</a>
- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>
- Stream: <a href="vocabulary.html#rule-respond-to-rule-stream-discrete-trials">discrete trials</a>
- Target stimulus rate: <a href="vocabulary.html#rule-respond-to-rule-target-stimulus-rate-rare">rare</a>
- Incentive: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions only</a>
- Trial structure: <a href="vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>
- Population: <a href="vocabulary.html#facet-population-young-adults">young adults</a>
- Settings: <a href="vocabulary.html#setting-target-probability">target probability</a>
- Material: A stream of frequent standard items and rare target items that differ in pitch, shape or another feature - usually tones through headphones, or shapes or letters on a screen - sometimes with novel non-target events.

An experiment is an instance of the task when it has the base form, varies at least
one of the variables and records at least one of the measures below.

- Varies:
  - Target probability (typically 10-20%)
  - Stimulus modality (auditory, visual)
  - Inclusion of novel non-target deviants
  - ISI
  - Response requirement (none vs. count or respond)
  - Standard tone (roving vs. fixed)
- Measures:
  - P3b amplitude and latency to targets
  - P3a to novels
  - Target detection accuracy and RT
  - N2 component

## Cognitive processes

Every variation of the task is designed to engage:

- [Selective attention](../processes/selective_and_sustained_attention.md#hed-selective-attention)
- [Temporal attention](../processes/selective_and_sustained_attention.md#hed-temporal-attention)
- [Attentional capture](../processes/selective_and_sustained_attention.md#hed-attentional-capture)
- [Sustained attention](../processes/selective_and_sustained_attention.md#hed-sustained-attention)
- [Working memory updating](../processes/short_term_and_working_memory.md#hed-working-memory-updating)

Each variation lists the further processes it engages.

## Variations

The forms of the task that studies use, each described in full.

```{list-table}
:widths: 20 40 40
:header-rows: 1

* - Variation
  - Description
  - Variation differences
* - <span id="variation-active-counting-vs-button-press-response"></span>Active Counting vs. Button-Press Response
  - The participant keeps a silent count of the rare events and reports the total at the end instead of pressing to each one; the standard procedure already allows either.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-covert-response">covert response</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-count">count</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
* - <span id="variation-cross-modal-oddball"></span>Cross-Modal Oddball
  - Common and rare events come in different senses, or the stream mixes senses and the participant responds to rare events in either.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>, <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-duration-deviance-oddball"></span>Duration Deviance Oddball
  - The rare tone differs from the common one in duration rather than pitch.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
* - <span id="variation-emotional-oddball"></span>Emotional Oddball
  - The rare events are emotional pictures or faces in a stream of neutral ones, shown on a screen.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-pictures">pictures</a>, <a href="vocabulary.html#facet-stimulus-type-faces">faces</a>
    - Emotional aspect: <a href="vocabulary.html#facet-emotional-aspect-emotional-stimuli">emotional stimuli</a>
    - Social aspect: <a href="vocabulary.html#facet-social-aspect-social-stimuli">social stimuli</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
* - <span id="variation-oddball-task-original-form"></span>Oddball Task, original form
  - Provisional record of the form the task record described before 2026-12-12; its name and description are still to be written.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
* - <span id="variation-passive-oddball"></span>Passive Oddball
  - No response or count is required and the participant may do something else while the sounds play, so there is no job at all.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>
* - <span id="variation-roving-paradigm"></span>Roving Paradigm
  - A tone repeats and is then replaced by a new tone that becomes the new standard, so any response is to a change from the preceding tone rather than to a fixed rare stimulus; the description does not say whether a response is required.
  - - Reference: <a href="vocabulary.html#rule-respond-to-rule-reference-held-in-mind">held in mind</a>
    - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-compare">compare</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
* - <span id="variation-three-stimulus-novelty-oddball"></span>Three-Stimulus Novelty Oddball
  - Rare, varied novel sounds are added as a third event type that the participant ignores while still responding to the rare target.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-auditory">auditory</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-tones">tones</a>, <a href="vocabulary.html#facet-stimulus-type-nonvocal-sounds">nonvocal sounds</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-headphones">headphones</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
* - <span id="variation-visual-oddball"></span>Visual Oddball
  - The common and rare events are shapes or letters on a screen instead of tones.
  - - Response demand: <a href="vocabulary.html#rule-respond-to-rule-response-demand-withhold-on-some">withhold on some</a>
    - Rule asks: <a href="vocabulary.html#rule-respond-to-rule-rule-asks-detect">detect</a>
    - Stimulus modality: <a href="vocabulary.html#facet-stimulus-modality-visual">visual</a>
    - Stimulus type: <a href="vocabulary.html#facet-stimulus-type-shapes">shapes</a>, <a href="vocabulary.html#facet-stimulus-type-letters">letters</a>
    - Task I/O device: <a href="vocabulary.html#facet-task-io-device-computer-screen">computer screen</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys or buttons</a>
    - Also engages: [Visual perception](../processes/face_and_object_perception.md#hed-visual-perception)
```

## Studies compared with this task

- [Bathelt et al. (2026)](../papers/bathelt_2026_loneliness_brain_distinguishing.md), Roving oddball task with angry and happy faces (dataset labels RovingOddball, roddball): base form; 1 difference (draft model)
- [Cavanagh and Castellanos (2016)](../papers/cavanagh_2016_identification_canonical_neural.md), Oddball task (exemplar task): the variant "Active Counting vs. Button-Press Response"; 3 differences (draft model)
- [Cavanagh et al. (2019)](../papers/cavanagh_2019_erps_predict_symptomatic.md), Three-stimulus auditory oddball (dataset label ThreeStimAuditoryOddball): the variant "Active Counting vs. Button-Press Response"; 2 differences (draft model)
- [Clark and Hillyard (1996)](../papers/clark_1996_spatial_selective_attention.md), Sustained spatial attention to one of two checkerboard locations, rare-target detection (attend-left and attend-right runs): new variant; 3 differences (draft model)
- [Guttmann-Flury et al. (2025)](../papers/guttmann_flury_2025_dataset_combining_eeg.md), P300 speller with four-letter and five-letter words (P3004L, P3005L): new variant; 5 differences (draft model)
- [Hajcak et al. (2005)](../papers/hajcak_2005_brain_potentials_associated.md), Visual oddball counting task (Experiment 2 control, footnote 2): the variant "Active Counting vs. Button-Press Response"; 4 differences (draft model)
- [Huang et al. (2022)](../papers/huang_2022_m3cv_multi_subject.md), Visual oddball, counting red squares (dataset label p300): new variant; 3 differences (draft model)
- [Isbell et al. (2024)](../papers/isbell_2024_childhood_family_socioeconomic.md), Active visual oddball: new variant; 2 differences (draft model)
- [Isbell et al. (2025)](../papers/isbell_2025_cognitive_electrophysiology_socioeconomic.md), Active visual oddball: new variant; 2 differences (draft model)
- [Kappenman et al. (2021)](../papers/kappenman_2021_erp_core.md), P3: new variant; 2 differences (draft model)
- [Lee et al. (2019)](../papers/lee_2019_openbmi_bci.md), ERP speller paradigm: new variant; 4 differences (draft model)
- [Liebherr et al. (2021)](../papers/liebherr_2021_eeg_behavioral_correlates.md), Auditory oddball, Count task (deviants counted, in Lab, Field and Campus): new variant of the variant "Active Counting vs. Button-Press Response"; 3 differences (draft model)
- [Nugent et al. (2022)](../papers/nugent_2022_nimh_intramural_healthy.md), Three-stimulus oddball task (dataset label oddball): base form; 0 differences (draft model)
- [Reed et al. (2022)](../papers/reed_2022_selective_contributions_executive.md), visual oddball: new variant; 2 differences (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Words task (dataset label words): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Faces task (dataset label faces): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Emotions task (dataset labels emotions and emotios): base form; 1 difference (draft model)
- [Reinke et al. (2026)](../papers/reinke_2025_hemispheric_asymmetries_eeg.md), Houses task (dataset label houses): base form; 1 difference (draft model)
- [Singh et al. (2023)](../papers/singh_2023_evoked_midfrontal_activity.md), Cross-modal oddball distractor task (dataset label Oddball): new variant; 5 differences (draft model)

## Key references

- Sutton, S., Braren, M., Zubin, J., & John, E. R. (1965). Evoked-potential correlates of stimulus uncertainty. *Science*, 150(3700), 1187-1188. ([DOI](https://doi.org/10.1126/science.150.3700.1187), [PubMed](https://pubmed.ncbi.nlm.nih.gov/5852977/))
- Donchin, E., & Coles, M. G. H. (1988). Is the P300 component a manifestation of context updating? *Behavioral and Brain Sciences*, 11(3), 357-374. ([DOI](https://doi.org/10.1017/s0140525x00058027))
- Polich, J. (2007). Updating P300: An integrative theory of P3a and P3b. *Clinical Neurophysiology*, 118(10), 2128-2148. ([DOI](https://doi.org/10.1016/j.clinph.2007.04.019), [PubMed](https://pubmed.ncbi.nlm.nih.gov/17573239/))

## Further references

- Linden, D. E. J. (2005). The P300: Where in the brain is it produced and what does it tell us? *Neuroscientist*, 11(6), 563-576. [Updated: Bledowski, C., et al. (2004). Localizing P300 generators in visual target and distractor processing: A combined event-related potential and functional magnetic resonance imaging study. *Journal of Neuroscience*, 24(42), 9353-9360.] ([DOI](https://doi.org/10.1177/1073858405280524), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16282597/))
- Twomey, D. M., Murphy, P. R., Kelly, S. P., & O'Connell, R. G. (2015). The classic P300 encodes a build-to-threshold decision variable. *European Journal of Neuroscience*, 42(1), 1636-1643. ([DOI](https://doi.org/10.1111/ejn.12936), [PubMed](https://pubmed.ncbi.nlm.nih.gov/25925534/))
- Kelly, S. P., & O'Connell, R. G. (2013). Internal and external influences on the rate of sensory evidence accumulation in the human brain. *Journal of Neuroscience*, 33(50), 19434-19441. ([DOI](https://doi.org/10.1523/jneurosci.3355-13.2013), [PubMed](https://pubmed.ncbi.nlm.nih.gov/24336710/))

## External links

- Cognitive Atlas: [oddball task](https://www.cognitiveatlas.org/task/id/tsk_4a57abb949bf6)

- CogPO: [Oddball Discrimination Paradigm](http://www.wiki.cogpo.org/index.php?title=Oddball_Discrimination_Paradigm)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- ERP CORE: [10.82901/nemar.nm000132](https://doi.org/10.82901/nemar.nm000132)
- Guttmann-Flury et al. 2025 (P300) - Dataset combining EEG, eye-tracking, and high-speed video for ocular activity analysis across BCI paradigms: [10.82901/nemar.nm000136](https://doi.org/10.82901/nemar.nm000136)
- M3CV: Multi-subject, Multi-session, Multi-task EEG Database: [10.82901/nemar.nm000166](https://doi.org/10.82901/nemar.nm000166)
- EEG: Continuous gameplay of an 8-bit style video game: [10.82901/nemar.on003517](https://doi.org/10.82901/nemar.on003517) (variation [Active Counting vs. Button-Press Response](#variation-active-counting-vs-button-press-response))
- EEG: Three-Stim Auditory Oddball and Rest in Acute and Chronic TBI: [10.82901/nemar.on003522](https://doi.org/10.82901/nemar.on003522) (variation [Active Counting vs. Button-Press Response](#variation-active-counting-vs-button-press-response))
- Runabout: A mobile EEG study of auditory oddball processing in laboratory and real-world conditions: [10.82901/nemar.on003620](https://doi.org/10.82901/nemar.on003620) (variation [Active Counting vs. Button-Press Response](#variation-active-counting-vs-button-press-response))
- Cross-modal Oddball Task.: [10.82901/nemar.on004574](https://doi.org/10.82901/nemar.on004574)
- Pilot data for Loneliness in the Brain: Distinguishing Between Hypersensitivity and Hyperalertness: [10.82901/nemar.on004802](https://doi.org/10.82901/nemar.on004802)
- The NIMH Healthy Research Volunteer Dataset: [10.82901/nemar.on005752](https://doi.org/10.82901/nemar.on005752)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: [10.82901/nemar.on005863](https://doi.org/10.82901/nemar.on005863)
- Cognitive Electrophysiology in Socioeconomic Context in Adulthood: An EEG dataset: [10.82901/nemar.on006018](https://doi.org/10.82901/nemar.on006018)
- PURSUE P300 Visual Oddball: [10.82901/nemar.on007056](https://doi.org/10.82901/nemar.on007056)
- EEG-Asymmetries Dataset: [10.82901/nemar.on007172](https://doi.org/10.82901/nemar.on007172)
- Loneliness EEG - Roving Oddball Task: [10.18112/openneuro.ds007827.v1.0.0](https://doi.org/10.18112/openneuro.ds007827.v1.0.0)

Datasets that may run the task, not yet checked:

- MDD Patients and Healthy Controls EEG Data: [10.82901/nemar.nm000114](https://doi.org/10.82901/nemar.nm000114)
- BCI Competition 2020 Track 5 - ERP during walking (scalp, ear-EEG, and IMU): [10.82901/nemar.nm000184](https://doi.org/10.82901/nemar.nm000184)
- BigP3BCI Study N - 9x8 dry/wet electrode comparison (8 ALS subjects): [10.82901/nemar.nm000187](https://doi.org/10.82901/nemar.nm000187)
- BNCI 2014-009 P300 dataset: [10.82901/nemar.nm000188](https://doi.org/10.82901/nemar.nm000188)
- BNCI 2015-003 P300 dataset: [10.82901/nemar.nm000189](https://doi.org/10.82901/nemar.nm000189)
- BNCI 2015-012 PASS2D P300 dataset: [10.82901/nemar.nm000190](https://doi.org/10.82901/nemar.nm000190)
- BigP3BCI Study F - 6x6 multi-paradigm, 3 sessions (10 healthy subjects): [10.82901/nemar.nm000191](https://doi.org/10.82901/nemar.nm000191)
- BNCI 2015-006 Music BCI dataset: [10.82901/nemar.nm000192](https://doi.org/10.82901/nemar.nm000192)
- Kojima et al. 2024 (Dataset A) - An auditory brain-computer interface based on selective attention to multiple tone streams: [10.82901/nemar.nm000193](https://doi.org/10.82901/nemar.nm000193)
- BNCI 2015-010 RSVP P300 dataset: [10.82901/nemar.nm000194](https://doi.org/10.82901/nemar.nm000194)
- Mixture of LLP and EM for a visual matrix speller (ERP) dataset from: [10.82901/nemar.nm000195](https://doi.org/10.82901/nemar.nm000195)
- BigP3BCI Study M - 9x8 adaptive/checkerboard (21 ALS subjects): [10.82901/nemar.nm000197](https://doi.org/10.82901/nemar.nm000197)
- BNCI 2015-008 Center Speller P300 dataset: [10.82901/nemar.nm000198](https://doi.org/10.82901/nemar.nm000198)
- Learning from label proportions for a visual matrix speller (ERP): [10.82901/nemar.nm000199](https://doi.org/10.82901/nemar.nm000199)
- BigP3BCI Study I - 9x8 checkerboard/performance-based (13 healthy subjects): [10.82901/nemar.nm000200](https://doi.org/10.82901/nemar.nm000200)
- ERP paradigm of the Mobile BCI dataset: [10.82901/nemar.nm000201](https://doi.org/10.82901/nemar.nm000201)
- P300 dataset BI2012 from a "Brain Invaders" experiment: [10.82901/nemar.nm000202](https://doi.org/10.82901/nemar.nm000202)
- P300 dataset from initial spot study: [10.82901/nemar.nm000203](https://doi.org/10.82901/nemar.nm000203)
- Bluetooth speaker experiment (14 subjects, 6 classes, 31 EEG ch): [10.82901/nemar.nm000204](https://doi.org/10.82901/nemar.nm000204)
- RSVP collaborative BCI dataset from Zheng et al 2020: [10.82901/nemar.nm000205](https://doi.org/10.82901/nemar.nm000205)
- Kojima et al. 2024 (Dataset B) - Four-class ASME BCI: investigation of the feasibility and comparison of two strategies for multiclassing: [10.82901/nemar.nm000207](https://doi.org/10.82901/nemar.nm000207)
- Door lock control experiment (15 subjects, 4 classes, 31 EEG ch): [10.82901/nemar.nm000208](https://doi.org/10.82901/nemar.nm000208)
- BCIAUT-P300 dataset for autism from Simoes et al 2020: [10.82901/nemar.nm000210](https://doi.org/10.82901/nemar.nm000210)
- RSVP ERP dataset for authentication from Zhang et al 2025: [10.82901/nemar.nm000211](https://doi.org/10.82901/nemar.nm000211)
- BNCI 2015-007 Motion VEP (mVEP) Speller dataset: [10.82901/nemar.nm000212](https://doi.org/10.82901/nemar.nm000212)
- Television control experiment (30 subjects, 4 classes, 31 EEG ch): [10.82901/nemar.nm000213](https://doi.org/10.82901/nemar.nm000213)
- P300 dataset BI2014b from a "Brain Invaders" experiment: [10.82901/nemar.nm000215](https://doi.org/10.82901/nemar.nm000215)
- P300 dataset BI2015a from a "Brain Invaders" experiment: [10.82901/nemar.nm000216](https://doi.org/10.82901/nemar.nm000216)
- P300 dataset BI2015b from a "Brain Invaders" experiment: [10.82901/nemar.nm000217](https://doi.org/10.82901/nemar.nm000217)
- Air conditioner control experiment (10 subjects, 4 classes, 25 EEG ch): [10.82901/nemar.nm000222](https://doi.org/10.82901/nemar.nm000222)
- Electric light control experiment (15 subjects, 4 classes, 31 EEG ch): [10.82901/nemar.nm000223](https://doi.org/10.82901/nemar.nm000223)
- P300 dataset from Hoffmann et al 2008: [10.82901/nemar.nm000231](https://doi.org/10.82901/nemar.nm000231)
- BNCI 2015-009 AMUSE (Auditory Multi-class Spatial ERP) dataset: [10.82901/nemar.nm000234](https://doi.org/10.82901/nemar.nm000234)
- P300 dataset BI2014a from a "Brain Invaders" experiment: [10.82901/nemar.nm000244](https://doi.org/10.82901/nemar.nm000244)
- Van Veen, Barachant & Andreev 2012 - Building Brain Invaders: EEG data of an experimental validation (BI2012): [10.82901/nemar.nm000260](https://doi.org/10.82901/nemar.nm000260)
- Vaineau, Barachant & Andreev 2013 - Brain Invaders Adaptive versus Non-Adaptive P300 Brain-Computer Interface dataset (BI2013a): [10.82901/nemar.nm000264](https://doi.org/10.82901/nemar.nm000264)
- Sosulski et al. 2019 - Online Optimization of Stimulation Speed in an Auditory Brain-Computer Interface under Time Constraints: [10.82901/nemar.nm000266](https://doi.org/10.82901/nemar.nm000266)
- MEG-BIDS Brainstorm data sample: [10.82901/nemar.on000246](https://doi.org/10.82901/nemar.on000246)
- Visual Oddball Task (256 channels): [10.82901/nemar.on002578](https://doi.org/10.82901/nemar.on002578)
- Auditory-Visual Shift Study: [10.82901/nemar.on002893](https://doi.org/10.82901/nemar.on002893)
- EEG data from an auditory oddball task: [10.82901/nemar.on003061](https://doi.org/10.82901/nemar.on003061)
- The Nencki-Symfonia EEG/ERP dataset: [10.82901/nemar.on004621](https://doi.org/10.82901/nemar.on004621)
- Auditory oddball comparison (Optimum-1, Learning-oddball, and the local-global paradigm): [10.82901/nemar.on005429](https://doi.org/10.82901/nemar.on005429)
- Young Adult Resting State and Auditory Oddball Task EEG Data: [10.82901/nemar.on006480](https://doi.org/10.82901/nemar.on006480)

