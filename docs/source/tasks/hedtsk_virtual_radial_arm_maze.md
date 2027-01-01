(hedtsk_virtual_radial_arm_maze)=
# Radial Arm Maze Task

**Family:** [Spatial cognition and navigation tasks](families/spatial_navigation.md)

**Also known as:** Virtual Radial Arm Maze Task, Radial Arm Maze, vRAM, Virtual Radial Arm Maze, RAM

Participants move through a virtual maze in which arms radiate from a central platform, some of them baited with rewards, and collect each reward once, remembering from spatial cues which arms they have already visited. Revisiting an arm shows a failure of working memory, and entering an arm that is never baited shows a failure of reference memory. The task, adapted from the rodent paradigm, engages hippocampal spatial memory and is used in pharmacological and developmental research.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants move through a virtual maze with arms radiating from a central platform, some of them baited with reward. They visit arms to collect the rewards, using spatial cues to remember which arms they have visited.

**Compares:** Visits to arms already visited or never baited against visits to baited arms not yet visited.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: collect the rewards without entering any arm twice</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div><div class="kv"><a href="vocabulary.html#settings">settings</a>: <a href="vocabulary.html#setting-set-size">set_size</a>, <a href="vocabulary.html#setting-number-of-targets">number_of_targets</a></div></td></tr></table>

**Varies:** Number of arms; Number of baited arms; Intra-maze vs. extra-maze cues; Delay between visits; Reward schedule (probabilistic vs. deterministic arm baiting)

**Measures:** Reference memory errors (entering never-baited arms); Working memory errors (re-entering already-visited baited arms); Total errors to criterion

## Cognitive processes

Every variation of the task is designed to engage:

- [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
- [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)

Each variation lists the further processes it engages.

## Variations

The 5 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-eight-arm-baited-maze" class="variation-anchor"></div>

### Eight-Arm Baited Maze

Participants steer through a virtual maze of eight arms around a central platform on a computer screen, collect rewards from the baited arms, and try not to enter an arm twice or an arm that is never baited.

**Compares:** Entries into arms already visited and into never-baited arms against entries into baited arms not yet visited.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: collect the rewards without entering any arm twice</div></td><td><div><b>Presented:</b> a virtual maze of eight or more arms radiating from a central platform, some baited with rewards, with cues inside or outside the maze.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> steers through the maze, entering arms to collect the rewards</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-gain">gain</a></div><div class="kv phase-same"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-points">points</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-partially-baited-maze-4-of-8" class="variation-anchor"></div>

### Partially Baited Maze (4 of 8)

Only the same four arms are ever baited, so the participant must learn across trials which arms are worth entering as well as remember which arms were already visited in the trial.

**Compares:** Entries into never-baited arms against entries into the four baited arms.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: learn which arms hold rewards and enter each of them only once <span class="phase-was">(base form: collect the rewards without entering any arm twice)</span></div></td><td><div><b>Presented:</b> a virtual eight-arm maze in which the same four arms are baited on every trial.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> steers through the maze, entering arms to collect the rewards</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-gain">gain</a></div><div class="kv phase-same"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-points">points</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-virtual-reality-immersive-vr" class="variation-anchor"></div>

### Virtual Reality (Immersive VR)

The maze is shown in a head-mounted display that tracks head and body movement, instead of on a monitor steered with a joystick.

**Compares:** Entries into arms already visited and into never-baited arms against entries into baited arms not yet visited.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: collect the rewards without entering any arm twice</div></td><td><div><b>Presented:</b> a virtual maze of eight or more arms, seen in a head-mounted display and walked through.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> walks through the maze, entering arms to collect the rewards</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-immersive-display">immersive_display</a>, <a href="vocabulary.html#facet-task-io-device-motion-capture">motion_capture</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-gain">gain</a></div><div class="kv phase-same"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-points">points</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-maze-with-landmarks" class="variation-anchor"></div>

### Maze with Landmarks

Distinctive objects are placed on the walls of the room (far) or inside the arms (near), so that the arms can be told apart by distant and by close cues.

**Compares:** Entries into arms already visited when the cues are far against when they are near.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: collect the rewards without entering any arm twice</div></td><td><div><b>Presented:</b> a virtual maze whose room walls or arms carry distinctive objects.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> steers through the maze, entering arms to collect the rewards</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-gain">gain</a></div><div class="kv phase-same"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-points">points</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-probabilistic-reward-maze" class="variation-anchor"></div>

### Probabilistic Reward Maze

Each arm pays off only some of the time, so the participant learns across trials which arms are most often rewarded and does not simply avoid arms already emptied.

**Compares:** Visits to arms that pay often against visits to arms that pay rarely.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-find-way">find_way</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: learn which arms pay off most often and collect the rewards <span class="phase-was">(base form: collect the rewards without entering any arm twice)</span></div></td><td><div><b>Presented:</b> a virtual maze whose arms each pay off with a fixed probability.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> steers through the maze, entering arms to collect the rewards</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-outcome">outcome</a></div><div class="kv"><a href="vocabulary.html#motivator-sign">sign</a>: <a href="vocabulary.html#motivator-sign-gain">gain</a></div><div class="kv phase-same"><a href="vocabulary.html#motivator-earned-by">earned_by</a>: <a href="vocabulary.html#motivator-earned-by-performance">performance</a></div><div class="kv"><a href="vocabulary.html#motivator-outcome-type">outcome_type</a>: <a href="vocabulary.html#motivator-outcome-type-points">points</a></div><div class="kv"><a href="vocabulary.html#motivator-real">real</a>: <a href="vocabulary.html#motivator-real-hypothetical">hypothetical</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

**Also engages:** [Reinforcement learning](../processes/associative_learning_and_reinforcement.md#hed-reinforcement-learning)

## Key references

- Olton, D. S., & Samuelson, R. J. (1976). Remembrance of places passed: Spatial memory in rats. *Journal of Experimental Psychology: Animal Behavior Processes*, 2(2), 97-116. ([DOI](https://doi.org/10.1037/0097-7403.2.2.97))
- Levy, L. J., Astur, R. S., & Frick, K. M. (2005). Men and women differ in object memory but not performance of a virtual radial maze. *Behavioral Neuroscience*, 119(4), 853-862. ([DOI](https://doi.org/10.1037/0735-7044.119.4.853), [PubMed](https://pubmed.ncbi.nlm.nih.gov/16187814/))
- Astur, R. S., Tropp, J., Sava, S., Constable, R. T., & Markus, E. J. (2004). Sex differences and correlations in a virtual Morris water task, a virtual radial arm maze, and mental rotation. *Behavioural Brain Research*, 151(1-2), 103-115. ([DOI](https://doi.org/10.1016/j.bbr.2003.08.024), [PubMed](https://pubmed.ncbi.nlm.nih.gov/15084426/))

## Further references

- Bohbot, V. D., Lerch, J., Bherer, L., Bhatt, P., & Graham, S. (2007). Gray matter differences correlate with spontaneous strategies in a human virtual navigation task. *Journal of Neuroscience*, 27(38), 10078-10083. ([DOI](https://doi.org/10.1523/JNEUROSCI.1763-07.2007))
- Korthauer, L. E., Nowak, N. T., Frahmand, M., & Driscoll, I. (2017). Cognitive correlates of spatial navigation: Associations between executive function and the virtual radial arm maze. *Behavioural Brain Research*, 317, 82-92. ([DOI](https://doi.org/10.1016/j.bbr.2016.10.007), [PubMed](https://pubmed.ncbi.nlm.nih.gov/27720743/))
- Cánovas, R., Espínola, M., Iribarne, L., & Cimadevilla, J. M. (2008). A new virtual task to evaluate human place learning. *Behavioural Brain Research*, 190(1), 112-118. ([DOI](https://doi.org/10.1016/j.bbr.2008.02.024), [PubMed](https://pubmed.ncbi.nlm.nih.gov/18374426/))
- Wiener, J. M., de Condappa, O., Harris, M. A., & Wolbers, T. (2013). Maladaptive bias for extrahippocampal navigation strategies in aging humans. *Journal of Neuroscience*, 33(14), 6012-6017. ([DOI](https://doi.org/10.1523/jneurosci.0717-12.2013), [PubMed](https://pubmed.ncbi.nlm.nih.gov/23554482/))

