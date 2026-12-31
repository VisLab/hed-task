# van Blooijs et al. (2023)

:::{warning}
**Draft model.** Coded 2026-12-09 by Claude; not reviewed. Every answer may change when the model is checked against the paper.
:::

van Blooijs, D., van den Boom, M. A., van der Aar, J. F., Huiskamp, G. M., Castegnaro, G., Demuru, M., Zweiphenning, W. J. E. M., van Eijsden, P., Miller, K. J., Leijten, F. S. S., &amp; Hermes, D. (2023). Developmental trajectory of transmission speed in the human brain. Nature Neuroscience, 26(4), 537-541.

**Paper:** DOI [10.1038/s41593-023-01272-0](https://doi.org/10.1038/s41593-023-01272-0); [full text read](https://doi.org/10.1038/s41593-023-01272-0)

**Datasets:** NEMAR [on004080](https://nemar.org/dataexplorer/detail?dataset_id=on004080); OpenNeuro [ds004080](https://openneuro.org/datasets/ds004080)

**Model file:** `data/paper_models/van_blooijs_2023_developmental_trajectory_transmission.json` (template version 0.9)

**Sources:**

- **paper** (paper; full text, 2026-12-09): The published Brief Communication with its Methods and the Nature Portfolio reporting summary; full text extracted from the PDF.
- **supplement** (supplement; not read): Supplementary information of the paper (Supplementary Figs. 1-9 and Supplementary Table 2); the methods are in the main text.
- **dataset readme** (dataset file; full text, 2026-12-09): README.md of dataset on004080 (OpenNeuro ds004080): dataset description and data organization, including the task label SPESclin and the naming of runs.

## Session structure

**clinical SPES during long-term ECoG monitoring.** During presurgical monitoring with implanted subdural grids and strips, the patient receives clinical single-pulse electrical stimulation, ten pulses to each of many pairs of adjacent electrodes, while ECoG is recorded. The dataset stores the recordings as runs named by the day of monitoring and the start time.

**Order of the parts:** fixed. Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria." Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes." Data organization: "The task key-value pair in long-term iEEG recordings describes the patient's state during the recording of this file. The task label is “SPESclin“ since these files contain data collected during clinical single pulse electrical stimulation (SPES)." (source: dataset readme) Data organization: "We use the optional run key-value pair to specify the day and the start time of the recording (e.g. run-021315, day 2 after implantation, which is day 1 of the monitoring period, at 13:15)." (source: dataset readme) There is one procedure, so there is no order of parts to set; the order of the electrode pairs is not stated.

| Step | Part | Model | Note |
|---|---|---|---|
| 1 | clinical single-pulse electrical stimulation | modeled below: **Clinical single-pulse electrical stimulation during ECoG monitoring (dataset label SPESclin)** | Ten pulses at 0.2 Hz per electrode pair; possibly over several runs on different days. |

## Clinical single-pulse electrical stimulation during ECoG monitoring (dataset label SPESclin)

A patient with epilepsy who has electrode grids on the surface of the brain for presurgical monitoring is given nothing to do. Pairs of neighbouring electrodes are stimulated one pair at a time with ten brief electrical pulses, one every 5 s, while the brain activity is recorded at all the other electrodes.

**In the study:** The only procedure of the study: clinical single-pulse electrical stimulation (SPES) of patients with implanted subdural grids and strips, analysed retrospectively for the latency of the evoked response.

**In the dataset:** [on004080](https://nemar.org/dataexplorer/detail?dataset_id=on004080) `SPESclin`

### Relation to the catalog

**New task.** No catalog task delivers stimulation directly to the brain with no task. The catalog tasks of Experience passively present sensory material (pictures, faces, tones, film); the nearest in form is the passive presentation of the Mismatch Negativity task (hedtsk_mismatch_negativity), but there the stream is heard and structured as an oddball. Proposed new task: single-pulse electrical stimulation for cortico-cortical evoked potentials.

### Game model

Each answer has a basis: **stated** by a source, **inferred** from what the sources say, or
**assumed** because they are silent. The evidence is the passage, with its place, and then
the coder's reasoning. A value marked *nearest value* is the closest the vocabulary has,
and *no value fits* means the answer was left empty.

| Part | This study | Basis | Evidence |
|---|---|---|---|
| Game type | <a href="../tasks/vocabulary.html#game-experience-passively">Experience passively</a> | inferred | Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria."<br>Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, Subjects: "No different experimental conditions were applied to the subjects and randomization was not possible."<br>Electrical pulses are delivered to the cortex and the measure is the brain's response to them; the patient is asked for no judgment, choice or report. Stimulation delivered with no task is Experience passively, also when nothing is perceived. It is not Be observed, because a stimulus is delivered, and not Hold a state, because no state is instructed. |
| Rule: *What is the player told to do while it runs?* | <a href="../tasks/vocabulary.html#rule-experience-passively-instruction-none">none</a> | assumed | Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria."<br>The paper does not say what the patients were told. The stimulation was a clinical procedure on the monitoring ward and nothing in the paper asks the patient to attend to it, so the value for no instruction about what is presented is taken. |
| Rule: *How is play laid out in time?* | <a href="../tasks/vocabulary.html#rule-every-game-temporal-structure-discrete-trials">discrete trials</a> (default) | inferred | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, N1 latency calculation: "For each electrode, ten epochs with a time window of 2 s prestimulus to 3 s poststimulus, time-locked to the stimulus, are corrected for baseline"<br>Each pulse is one event with its own onset, and 5 s pass before the next. |
| Answers | no answer is asked | - |  |
| Motivator: *Is there an incentive or motivating factor beyond being asked?* | <a href="../tasks/vocabulary.html#motivator-incentive-nothing-asked">nothing asked</a> | inferred | Methods, Subjects: "Subjects were not provided with compensation."<br>Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria."<br>Nothing is won or lost and no speed or accuracy instruction exists. The patient is asked to do nothing and has nothing to try for, which is nothing_asked. The statement about compensation concerns taking part in the study, not a motivator. |
| Phases | none | inferred | Methods, Subjects: "No different experimental conditions were applied to the subjects and randomization was not possible."<br>One procedure with no phases: the same ten-pulse stimulation is repeated over electrode pairs. |
| Facet: Stimulus type | <a href="../tasks/vocabulary.html#facet-stimulus-type-neuromodulation">neuromodulation</a> | stated | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, Acquisition: "Single-pulse electrical stimulation was performed during ECoG recordings with data sampled at 2,048 Hz using a MicroMed LTM64/128 express electroencephalography headbox with integrated programmable stimulator (MicroMed)."<br>Current is passed between two adjacent subdural electrodes on the cortex, which is stimulation applied to the brain directly. |
| Facet: Task I/O device | <a href="../tasks/vocabulary.html#facet-task-io-device-stimulator">stimulator</a> | stated | Methods, Acquisition: "Single-pulse electrical stimulation was performed during ECoG recordings with data sampled at 2,048 Hz using a MicroMed LTM64/128 express electroencephalography headbox with integrated programmable stimulator (MicroMed)."<br>Methods, Acquisition: "Long-term ECoG data were recorded with subdural electrode grids and strips of 4.2 mm2 contact surface and an interelectrode distance of 1 cm (Ad-Tech and PMT)."<br>The pulses come from the programmable stimulator built into the recording headbox and are delivered through the implanted subdural electrodes. There is no response device and no display. |
| Facet: Trial structure | <a href="../tasks/vocabulary.html#facet-trial-structure-fixed-time-trials">fixed time trials</a>, <a href="../tasks/vocabulary.html#facet-trial-structure-blocked-trials">blocked trials</a> | inferred | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, N1 latency calculation: "For each electrode, ten epochs with a time window of 2 s prestimulus to 3 s poststimulus, time-locked to the stimulus, are corrected for baseline"<br>Methods, Acquisition: "Polarity was alternated after five pulses in 27 of the subjects such that stimulation artifacts are reduced by averaging."<br>Each pulse is a trial whose epoch is cut around it, and pulses come at a fixed 0.2 Hz set by the stimulator, so the pace is fixed. The ten pulses of one electrode pair are averaged together, which is read as their being given as a run for that pair before the next pair: the stimulated pair is the condition and is blocked. That the ten pulses of a pair form one run is implied by the polarity being alternated after the fifth pulse for averaging. |
| Facet: Experimental environment | <a href="../tasks/vocabulary.html#facet-experimental-environment-clinical-setting">clinical setting</a> | inferred | Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria."<br>Methods, Acquisition: "Long-term ECoG data were recorded with subdural electrode grids and strips of 4.2 mm2 contact surface and an interelectrode distance of 1 cm (Ad-Tech and PMT)."<br>Reporting summary, Recruitment: "After 2018, subjects undergoing epilepsy monitoring and single pulse electrical stimulation for clinical purposes were asked for informed consent to include their data for research purposes."<br>The stimulation was done for clinical purposes during the long-term monitoring period with implanted grids, that is, on patients under care in hospital. The paper does not name the ward; the epilepsy monitoring unit is the usual place for such recordings. |
| Facet: Population | <a href="../tasks/vocabulary.html#facet-population-children">children</a>, <a href="../tasks/vocabulary.html#facet-population-adolescents">adolescents</a>, <a href="../tasks/vocabulary.html#facet-population-young-adults">young adults</a>, <a href="../tasks/vocabulary.html#facet-population-adults">adults</a>, <a href="../tasks/vocabulary.html#facet-population-patients">patients</a> | stated | Methods, Subjects: "In total, 74 subjects were included in this study (median age 17 years (4–51 years), 38 females)"<br>Methods, Subjects: "thus spanning age ranges from childhood (6–13 years), adolescence (14–18 years), young adult (19–33 years) and middle age (49–64 years)"<br>Methods, Subjects: "All subjects who underwent epilepsy surgery in the University Medical Center (UMC) Utrecht between 2008 and 2020 were included in a retrospective epilepsy surgery database"<br>Ages run from 4 to 51 years with a median of 17, which covers children, adolescents, young adults and adults; no one is 60 or older. All are patients with epilepsy evaluated for surgery. |

### Settings and material

**Material:** Monophasic electrical pulses of 1 ms passed between two adjacent subdural electrodes on the cortex.

| Setting | Value | Unit | Basis | Evidence |
|---|---|---|---|---|
| <a href="../tasks/vocabulary.html#setting-stimulus-frequency">stimulus frequency</a> | 0.2 | Hz | stated | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes." |
| <a href="../tasks/vocabulary.html#setting-number-of-trials">number of trials</a> | 10 | pulses per stimulated electrode pair | stated | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes." |
| <a href="../tasks/vocabulary.html#setting-stimulus-intensity">stimulus intensity</a> | 8 (4 near central nerves or in primary sensorimotor cortex) | mA | stated | Methods, Acquisition: "A current intensity of 8 mA was used, but in case electrodes were located near central nerves or in the primary sensorimotor cortex, the intensity was lowered to 4 mA to avoid pain or twitches." |
| <a href="../tasks/vocabulary.html#setting-stimulation-site">stimulation site</a> | two adjacent electrodes of the subdural grids and strips (1 cm apart), pair after pair | - | stated | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, Acquisition: "Long-term ECoG data were recorded with subdural electrode grids and strips of 4.2 mm2 contact surface and an interelectrode distance of 1 cm (Ad-Tech and PMT)." |

### Procedure, manipulations and measurements

| Step | What happens | Basis | Evidence |
|---|---|---|---|
| 1 | The patient has subdural electrode grids and strips implanted for presurgical epilepsy monitoring and is recorded with ECoG over the long-term monitoring period. | stated | Methods, Acquisition: "Long-term ECoG data were recorded with subdural electrode grids and strips of 4.2 mm2 contact surface and an interelectrode distance of 1 cm (Ad-Tech and PMT)."<br>Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria." |
| 2 | As a clinical procedure, two adjacent electrodes are stimulated with ten monophasic 1-ms pulses at 0.2 Hz, one pulse every 5 s; the patient is given nothing to do. | inferred | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, Subjects: "we included all subjects who underwent single-pulse electrical stimulation for clinical purposes during the intracranial grid monitoring period between 2012 and 2020 and met inclusion criteria."<br>The 5 s between pulses follows from 0.2 Hz. That nothing is asked of the patient is inferred from the absence of any instruction or response in the paper. |
| 3 | The current is 8 mA, or 4 mA where the electrodes lie near central nerves or in primary sensorimotor cortex, to avoid pain or twitches. | stated | Methods, Acquisition: "A current intensity of 8 mA was used, but in case electrodes were located near central nerves or in the primary sensorimotor cortex, the intensity was lowered to 4 mA to avoid pain or twitches." |
| 4 | In 27 patients the polarity of the pulses is reversed after the first five, so that averaging reduces the stimulation artifact. | stated | Methods, Acquisition: "Polarity was alternated after five pulses in 27 of the subjects such that stimulation artifacts are reduced by averaging." |
| 5 | The stimulation moves to the next pair of adjacent electrodes and is repeated, while ECoG is recorded at 2048 Hz at all electrodes. | inferred | Methods, Acquisition: "Single-pulse electrical stimulation was performed during ECoG recordings with data sampled at 2,048 Hz using a MicroMed LTM64/128 express electroencephalography headbox with integrated programmable stimulator (MicroMed)."<br>Methods, N1 latency calculation: "For each electrode, ten epochs with a time window of 2 s prestimulus to 3 s poststimulus, time-locked to the stimulus, are corrected for baseline"<br>The paper averages responses for each stimulus pair and compares connections between many electrode pairs, so many pairs were stimulated in turn; it does not describe the order of the pairs or how many there were. |

| Manipulation | Basis | Evidence |
|---|---|---|
| Stimulated electrode pair: each pair of adjacent electrodes stimulated in the clinical procedure | inferred | Methods, Acquisition: "Ten monophasic stimuli with a pulse width of 1 ms were applied at a frequency of 0.2 Hz to two adjacent electrodes."<br>Methods, N1 latency calculation: "For each electrode, ten epochs with a time window of 2 s prestimulus to 3 s poststimulus, time-locked to the stimulus, are corrected for baseline"<br>The stimulated pair is what differs from one run of ten pulses to the next; it is set by the clinical plan, not by an experimental design, and the paper says no experimental conditions were applied. The main contrast of the study is age, a property of the patients, not a manipulation. |
| Current intensity: 8 mA, 4 mA (near central nerves or in primary sensorimotor cortex) | inferred | Methods, Acquisition: "A current intensity of 8 mA was used, but in case electrodes were located near central nerves or in the primary sensorimotor cortex, the intensity was lowered to 4 mA to avoid pain or twitches."<br>Methods, Acquisition: "Changes in amplitude did not systematically influence the results (Supplementary Fig. 1)."<br>Methods, Subjects: "No different experimental conditions were applied to the subjects and randomization was not possible."<br>Set by the clinical protocol (the location of the electrodes), not by an experimental design; the paper says no experimental conditions were applied and reports that intensity did not systematically affect the results, so it is a varying factor rather than a manipulated one. |
| Polarity: alternated after five pulses (27 patients), not alternated (the others) | inferred | Methods, Acquisition: "Polarity was alternated after five pulses in 27 of the subjects such that stimulation artifacts are reduced by averaging."<br>Methods, Subjects: "No different experimental conditions were applied to the subjects and randomization was not possible."<br>Set by the clinical protocol in use for the patient, not by an experimental design; the paper says no experimental conditions were applied, and the alternation serves to reduce the stimulation artifact, so it is a varying factor rather than a manipulated one. |

| Measurement | Basis | Evidence |
|---|---|---|
| Latency of the N1, the earliest negative deflection of the evoked potential 9-100 ms after the pulse, averaged over the ten pulses of a pair | stated | Methods, N1 latency calculation: "To estimate conduction delays across different connections, we calculated the latency of the earliest surface negative deflection in the"<br>Methods, N1 latency calculation: "CCEP in 9–100 ms after stimulation."<br>Methods, N1 latency calculation: "N1s are detected when the evoked response exceeds 3.4 × s.d. in a time window of 9–100 ms poststimulation, excluding earlier times due to potential stimulation artifacts." |
| Transmission speed: N1 latency divided by the length of the white matter tract between the two sites | stated | Methods, Transmission speed estimation: "To estimate transmission speed, the latency of each CCEP along a specific tract was divided by the respective length of the tract to obtain a speed in meters per second." |
| Number of evoked responses (N1 detected) per patient | stated | Main text, association fibers: "We note that the number of CCEPs does not change consistently with age, indicating no age-related changes in the overall level of connectivity (Supplementary Fig. 2)." |
| Variance and width of the N1 response | stated | Main text, variability: "We indeed find that slower N1 responses often had increased variance (Supplementary Fig. 4) and increased widths (Supplementary Fig. 5)" |

### Participants and recording

**Participants:** n = 74. 74 patients who underwent epilepsy surgery at UMC Utrecht and had clinical single-pulse electrical stimulation during intracranial grid monitoring between 2012 and 2020; median age 17 years (range 4-51), 38 females. Not compensated.

**Recorded:** ECoG (subdural grids and strips, 1 cm spacing), 2048 Hz

### Game model limits

Experience passively with no instruction and an empty list of answers says only that something is delivered and nothing is asked; that the stimulus bypasses the senses and goes straight to the cortex is said only by the stimulus type and the device. The model does not say that the site of stimulation steps across the implanted grid pair by pair under a clinical plan; that is only in the procedure and the settings.

### Notes

Not stated in the paper: what the patients were told, whether they were awake or asleep during stimulation, whether they reported sensations, how many electrode pairs were stimulated per patient, the order of the pairs, how long the stimulation session lasted, and on which day of monitoring it took place (the dataset README says runs are named by day and start time). The ten pulses of a pair are given as one run (implied by the alternation of polarity after five pulses). The age groups the paper names include middle age 49-64 years, although the oldest patient is 51. The supplementary information (figures and Supplementary Table 2) was not read; the methods are in the main text. Dataset files against the paper: participants.tsv agrees (74 patients, 38 female, ages 4-51, median 17). The README gives the analysis code as mnl_ccepAge (README.md line 36), where the paper gives mnl_ccepBids. The README acknowledgements (README.md line 39) list R. van Griethuysen and leave out R. van Regteren, where the paper's acknowledgements list R. van Regteren and not R. van Griethuysen. Neither touches the task. No events sidecar is in the local mirror. Timing: stimulus duration 1 ms (pulse width, monophasic).

## Checker notes

What `python src/paper_models.py check` reports for this file. Notes do not make a model invalid.

- Clinical single-pulse electrical stimulation during ECoG monitoring (dataset label SPESclin): 2 answers are still `assumed`
