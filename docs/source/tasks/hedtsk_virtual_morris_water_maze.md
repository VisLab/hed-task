(hedtsk_virtual_morris_water_maze)=
# Place Navigation Task

**Family:** [Spatial cognition and navigation tasks](families/spatial_navigation.md)

**Also known as:** Virtual Morris Water Maze Task, vMWM, Morris Water Maze, Virtual Water Maze

Participants move through a virtual space to reach a goal location that is not marked, and must work out where it is from landmarks, boundaries or their own movement. In the usual setup they start from different positions in a circular arena and learn where a hidden platform is across trials; path length, latency and heading error index learning, and probe trials without the platform show where they search. The task engages hippocampal spatial mapping and separates place-based from response-based navigation.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** Participants move through a virtual space to find, or return to, a location that is not marked. They locate it from the environment's landmarks or boundaries, or from their own movement, across trials.

**Compares:** Search near the goal location against search elsewhere, as learning proceeds, after the goal is removed, or when the cues are changed.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-navigate">navigate</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: find the way to a place that is not marked</div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

**Varies:** Cue availability and configuration; Platform position; Probe trials (platform removed to assess spatial knowledge); Visible vs. hidden platform; Maze layout (radial corridors or Y/T maze vs. open pool); Environment scale (large-scale virtual town vs. single arena)

**Measures:** Path length and latency to reach the hidden platform; Probe trial time in target quadrant; Probe trial proximity to platform location; Learning curve across trials; Heading error

## Cognitive processes

Every variation of the task is designed to engage:

- [Spatial memory](../processes/spatial_cognition_and_navigation.md#hed-spatial-memory)
- [Encoding](../processes/long_term_memory.md#hed-encoding)
- [Retrieval](../processes/long_term_memory.md#hed-retrieval)
- [Spatial working memory](../processes/short_term_and_working_memory.md#hed-spatial-working-memory)
- [Strategy use](../processes/cognitive_flexibility_and_higher_order_executive_function.md#hed-strategy-use)

## Variations

The 3 variations follow, each written in full, in the stored order and all on the same level.

<div id="variation-hidden-platform-water-maze" class="variation-anchor"></div>

### Hidden-Platform Water Maze

Participants navigate a virtual circular arena from different starting positions to find a hidden platform, using distant landmarks, and over trials learn where it is. On probe trials the platform is removed and the search is recorded.

**Compares:** Time and path length to the hidden platform on later trials against earlier trials, and search near the platform's location against elsewhere when it is removed.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-navigate">navigate</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: find the way to a place that is not marked</div></td><td><div><b>Presented:</b> a virtual circular arena with distant landmarks and a hidden (or visible) goal platform.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> moves through the arena in search of the hidden platform</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-path-integration-tasks" class="variation-anchor"></div>

### Path Integration Tasks

After moving along a path, the landmarks vanish or the scene goes dark, and the participant must return to, or point to, the start using only their own movement.

**Compares:** Return or pointing errors when only self-motion is available against when landmarks are available.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-navigate">navigate</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: return to the start, or point to it <span class="phase-was">(base form: find the way to a place that is not marked)</span></div></td><td><div><b>Presented:</b> a virtual space in which the participant is moved or moves along a path and then loses the landmarks.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> moves back to the start, or points to it</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

<div id="variation-boundary-based-vs-landmark-based-navigation" class="variation-anchor"></div>

### Boundary-Based vs. Landmark-Based Navigation

The environment offers the shape of its enclosure, separate landmark objects, or both, and at test the two are moved independently to see which guides the participant to the goal.

**Compares:** Search guided by the enclosure's shape against search guided by the landmark objects.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-navigate">navigate</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: find the way to a place that is not marked</div></td><td><div><b>Presented:</b> a virtual enclosure with landmark objects, whose boundary and landmarks can be moved independently.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-scenes">scenes</a></div></div><div><b>Responds:</b> moves through the enclosure to the goal</div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-joystick">joystick</a>, <a href="vocabulary.html#facet-task-io-device-keys-or-buttons">keys_or_buttons</a>, <a href="vocabulary.html#facet-task-io-device-computer-screen">computer_screen</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv phase-same"><a href="vocabulary.html#facet-experimental-environment">experimental_environment</a>: <a href="vocabulary.html#facet-experimental-environment-virtual-world">virtual_world</a></div></td></tr></table>

## Studies compared with this task

- [Sterpenich et al. (2021)](../papers/sterpenich_2021_reward_biases_spontaneous.md), Maze game: base form; 8 differences (draft model)
- [Sterpenich et al. (2021)](../papers/sterpenich_2021_reward_biases_spontaneous.md), Maze start-point memory test: new variant; 3 differences (draft model)

## Key references

- Morris, R. G. M. (1984). Developments of a water-maze procedure for studying spatial learning in the rat. *Journal of Neuroscience Methods*, 11(1), 47-60. ([DOI](https://doi.org/10.1016/0165-0270(84)90007-4), [PubMed](https://pubmed.ncbi.nlm.nih.gov/6471907/))
- Maguire, E. A., Burgess, N., Donnett, J. G., Frackowiak, R. S. J., Frith, C. D., & O'Keefe, J. (1998). Knowing where and getting there: A human navigation network. *Science*, 280(5365), 921-924. ([DOI](https://doi.org/10.1126/science.280.5365.921), [PubMed](https://pubmed.ncbi.nlm.nih.gov/9572740/))
- Hartley, T., Maguire, E. A., Spiers, H. J., & Burgess, N. (2003). The well-worn route and the path less traveled: Distinct neural bases of route following and wayfinding in humans. *Neuron*, 37(5), 877-888. ([DOI](https://doi.org/10.1016/s0896-6273(03)00095-3), [PubMed](https://pubmed.ncbi.nlm.nih.gov/12628177/))

## Further references

- Epstein, R. A., Patai, E. Z., Julian, J. B., & Spiers, H. J. (2017). The cognitive map in humans: Spatial navigation and beyond. *Nature Neuroscience*, 20(11), 1504-1513. ([DOI](https://doi.org/10.1038/nn.4656), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29073650/))
- Ekstrom, A. D., & Isham, E. A. (2017). Human spatial navigation: Representations across dimensions and scales. *Current Opinion in Behavioral Sciences*, 17, 84-89. ([DOI](https://doi.org/10.1016/j.cobeha.2017.06.005), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29130062/))
- Coughlan, G., Laczó, J., Hort, J., Minihane, A. M., & Hornberger, M. (2018). Spatial navigation deficits - overlooked cognitive marker for preclinical Alzheimer disease? *Nature Reviews Neurology*, 14(8), 496-506. ([DOI](https://doi.org/10.1038/s41582-018-0031-x), [PubMed](https://pubmed.ncbi.nlm.nih.gov/29980763/))
- Spiers, H. J., & Barry, C. (2015). Neural systems supporting navigation. *Current Opinion in Behavioral Sciences*, 1, 47-55. ([DOI](https://doi.org/10.1016/j.cobeha.2014.08.005))

## External links

- Cognitive Atlas: [Morris water maze](https://www.cognitiveatlas.org/task/id/trm_4da890a9bd7a3) (close match)

### Datasets

Datasets on [NEMAR](https://nemar.org) that run the task, from the task models of their papers:

- Reward biases spontaneous neural reactivation during sleep: [10.82901/nemar.on003574](https://doi.org/10.82901/nemar.on003574)

