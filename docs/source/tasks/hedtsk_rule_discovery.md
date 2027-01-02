(hedtsk_rule_discovery)=
# Rule Discovery Task

**Family:** [Rule use, planning and reasoning tasks](families/executive_and_reasoning.md)

**Also known as:** 2-4-6 Task, Wason 2-4-6 Task, Rule Induction Task

A rule is hidden, and one example that fits it is given. The participant proposes items of their own, is told after each whether it fits the rule, and finally states the rule. Many participants propose only items that their current guess predicts will fit, and so never learn that the guess is too narrow; the items proposed show how hypotheses are tested.

*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): every name and every definition may change.*

## Base form

What every variation has. Each variation below is written in full.
<span class="phase-same">A line in gray italics is the same as in the base form.</span>
Where a variation differs, the answer of the base form is shown beside its own, and a
phase it adds is marked. An answer marked "(default)" is the default of its rule. Every term links to its definition in the
[game vocabulary](vocabulary.md).

**Does:** A rule is hidden and one example that fits it is given. The participant proposes items and is told after each whether it fits the rule. The participant states the rule.

**Compares:** Items the participant expects to fit against items expected not to fit, and their relation to finding the rule.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-solve-puzzle">solve_puzzle</a></div><div class="kv"><a href="vocabulary.html#working-goal">goal</a>: find the hidden rule by proposing examples and hearing whether each fits</div><div class="kv"><a href="vocabulary.html#rule-solve-puzzle-attempts">attempts</a>: <a href="vocabulary.html#rule-solve-puzzle-attempts-try-and-feedback">try_and_feedback</a></div></td><td></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div></td></tr></table>

**Varies:** Instruction to seek items that do not fit; Number of hidden rules (one vs. two complementary rules); Rule breadth

**Measures:** Rule found or not; Number of items proposed; Proportion of items expected to fit (positive tests)

## Cognitive processes

Every variation of the task is designed to engage:

- [Hypothesis testing](../processes/reasoning_and_problem_solving.md#hed-hypothesis-testing)
- [Inductive reasoning](../processes/reasoning_and_problem_solving.md#hed-inductive-reasoning)

## Variations

The one variation follows, written in full.

<div id="variation-wason-2-4-6" class="variation-anchor"></div>

### Wason 2-4-6

The experimenter says that the triple 2-4-6 fits a hidden rule. The participant writes down number triples of their own, is told whether each fits, and states the rule when sure of it.

**Compares:** Triples the participant expects to fit against triples expected not to fit.

<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr><tr><td class="kv phase-same">1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a></td><td><div class="kv phase-same"><a href="vocabulary.html#game-types">game</a>: <a href="vocabulary.html#game-solve-puzzle">solve_puzzle</a></div><div class="kv phase-same"><a href="vocabulary.html#working-goal">goal</a>: find the hidden rule by proposing examples and hearing whether each fits</div><div class="kv"><a href="vocabulary.html#rule-solve-puzzle-what-is-produced">what_is_produced</a>: <a href="vocabulary.html#rule-solve-puzzle-what-is-produced-one-response">one_response</a> <span class="phase-was">(default)</span></div><div class="kv phase-same"><a href="vocabulary.html#rule-solve-puzzle-attempts">attempts</a>: <a href="vocabulary.html#rule-solve-puzzle-attempts-try-and-feedback">try_and_feedback</a></div><div class="kv"><a href="vocabulary.html#rule-solve-puzzle-problem-in-view">problem_in_view</a>: <a href="vocabulary.html#rule-solve-puzzle-problem-in-view-stays-in-view">stays_in_view</a> <span class="phase-was">(default)</span></div><div class="kv"><a href="vocabulary.html#rule-solve-puzzle-what-is-worked-out">what_is_worked_out</a>: <a href="vocabulary.html#rule-solve-puzzle-what-is-worked-out-hidden-rule">hidden_rule</a> <span class="phase-was">(default)</span></div></td><td><div><b>Presented:</b> number triples proposed by the participant, starting from the example 2-4-6.</div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-sensory-presentation">sensory_presentation</a>: <a href="vocabulary.html#facet-stimulus-modality-visual">visual_presentation</a></div><div class="kv"><a href="vocabulary.html#working-presented-material">presented_material</a>: <a href="vocabulary.html#facet-stimulus-type-numbers">numbers</a></div></div><div><b>Responds:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-free-response">free_response</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>Each number triple the participant proposes to test a guess.</div><div class="kv"><a href="vocabulary.html#response-label-game-response">game_response</a>: <a href="vocabulary.html#response-form-free-response">free_response</a></div><div class="kv"><a href="vocabulary.html#response-when">when</a>: <a href="vocabulary.html#response-when-respond-each-item">respond_each_item</a></div><div class="kv"><a href="vocabulary.html#response-told">told</a>: <a href="vocabulary.html#response-told-told-in-advance">told_in_advance</a></div><div>The rule, stated when the participant is sure of it.</div></div><div><b>Run:</b></div><div class="phase-sub"><div class="kv"><a href="vocabulary.html#working-io-device">io_device</a>: <a href="vocabulary.html#facet-task-io-device-writing-device">writing_device</a></div><div class="kv"><a href="vocabulary.html#facet-trial-structure">trial_structure</a>: <a href="vocabulary.html#facet-trial-structure-self-paced-trials">self_paced_trials</a></div></div></td></tr><tr class="phase-all"><td>Whole task</td><td></td><td><div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>: <a href="vocabulary.html#motivator-incentive-instructions-only">instructions_only</a></div><div class="kv"><a href="vocabulary.html#facet-feedback">feedback</a>: <a href="vocabulary.html#facet-feedback-trial-feedback">trial_feedback</a></div></td></tr></table>

## Key references

- Wason, P. C. (1960). On the failure to eliminate hypotheses in a conceptual task. *Quarterly Journal of Experimental Psychology*, 12(3), 129-140. ([DOI](https://doi.org/10.1080/17470216008416717))

