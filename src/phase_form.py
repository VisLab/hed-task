"""The phase form of the catalog: one task file for every task, computed from its stored record.

Everything here is provisional (2026-12-30). The stored data is not changed: a task file is made
in memory from a record of data/task_details.json and from the hand entries of
data/task_phase_entries.json, under the working names of data/task_phase_defs.json. The page
generators read task files only. When the stored data is moved to the phase form, this module is
dropped and the generators stay.

A task file has the keys `id`, `name`, `short_definition`, `description`, `base_form` and
`variations`. The base form states the phases of the game and what the task record itself stores;
every variation is written in full, as a list of phases. A phase has a `goal`: one line in plain
words that says what the participant is trying to do in it, written by hand; `"goal": null` says
that none is written, and a gap of the form says why. A phase may have `uses`: what the phase
takes from an earlier phase of the form, in plain words (`what`), the id of that phase (`from`)
and its number in the form (`number`).

Usage (from the repository root, with the virtual environment active):
    python src/phase_form.py check             validate the two files and print counts
    python src/phase_form.py write OUT_DIR     write one JSON task file for each task
"""

from __future__ import annotations

import argparse
import json
import sys
from collections import Counter
from pathlib import Path

from game_defs import SHARED_KEY, load_game_defs

STUDY_GAME = "study_then_be_tested"
RULE_GAME = "respond_based_on_rules"
PERFORM, HOLD, TEST, UPDATE = "perform_game", "hold_in_memory", "take_test", "update_expectation"
# The stored rule of the game Respond based on rules that a form states first.
RULE_LINE = "rule_asks"
# The stored rules of that game that a form shows with words when they are not at their default;
# these rules at their default, and the other rules, are shown with their stored answer alone.
WORDED_RULES = ("competitor", "response_demand", "cue", "rule_stability", "rule_source", "reference")
# The stored facets that are written in a phase; the others are written for the whole form.
PLACED_FACETS = ("stimulus_modality", "stimulus_type", "task_io_device", "trial_structure")
# The parts of an answer line that are not its label.
ANSWER_PARTS = ("options", "when", "told", "note")
# The order of the stored rules of the study game where the game is one phase.
STUDY_RULE_ORDER = (
    "cycles",
    "retention_interval",
    "interval_filler",
    "study_and_test",
    "study_job",
    "study_instruction",
    "test_form",
)
# The base phase in which an answer that a task of the study game states is written.
BASE_PLACE = {
    "study_instruction": PERFORM,
    "study_job": PERFORM,
    "cycles": PERFORM,
    "studied_material": PERFORM,
    "retention_interval": HOLD,
    "interval_filler": HOLD,
    "test_form": TEST,
}
ENTRY_KEYS = {
    "words",
    "study_strategy",
    "judged_property",
    "material_batch",
    "study_material",
    "test_material",
    "phases",
    "presented",
    "responses",
    "order",
    "said",
    "kept",
    "gaps",
    "goals",
    "acts",
    "uses",
}
TASK_ENTRY_KEYS = {"base_phases", "goals", "uses"}
SPEC_KEYS = {
    "phase",
    "learns",
    "label",
    "rules",
    "rules_first",
    "rules_change",
    "rules_exact",
    "what",
    "test_form",
    "tested_on",
    "cycles",
    "facets",
    "material",
    "responses",
    "run",
}


def used(use: dict, ids: list[str]) -> dict:
    """Return the `uses` of a phase for a task file.

    Parameters:
        use: The hand entry: `what` is taken, in plain words, and the id of the phase it is taken `from`.
        ids: The ids of the phases of the form, in order.
    """
    return {"what": use["what"], "from": use["from"], "number": ids.index(use["from"]) + 1}


class _State:
    """What the conversion of one variation has done with the stored rules and answers so far."""

    def __init__(self) -> None:
        self.used: set[str] = set()  # stored rules written in a phase
        self.kept: dict[str, str] = {}  # stored rules kept and not shown as rules
        self.said: dict[str, str] = {}  # stored rules that the structure says
        self.at_default: dict[str, str] = {}  # stored rules of every game at their default, which no phase shows
        self.placed: Counter = Counter()  # how often each stored answer line is written
        self.when_said = False


class PhaseForm:
    """The converter from stored records to task files.

    Parameters:
        phase_defs: The loaded data/task_phase_defs.json.
        entries: The loaded data/task_phase_entries.json.
        game_defs: The loaded data/task_game_defs.json, for the default of each stored rule.
    """

    def __init__(self, phase_defs: dict, entries: dict, game_defs: dict) -> None:
        self.defs = phase_defs
        self.terms = {t["key"]: t for t in phase_defs["terms"]}
        self.stored_phase = phase_defs["stored_phases"]
        self.task_entries = entries["tasks"]
        self.variation_entries = entries["variations"]
        self.gap_kinds = {k["kind"] for k in phase_defs["gap_kinds"]}
        self.phase_names = {v["value"] for v in self.terms["phase"]["values"]}
        self.tested_on = {v["value"] for v in self.terms["tested_on"]["values"]}
        self.defaults = {
            g["game_type"]: {r["rule"]: r.get("default") for r in g.get("rules", [])} for g in game_defs["game_types"]
        }
        # the rules that every game has: rule -> default
        self.every_game = {r["rule"]: r["default"] for r in game_defs.get(SHARED_KEY, [])}
        self.strategy = self._stored_values("study_strategy")
        self.judged = self._stored_values("judged_property")
        self.batch = self._stored_values("material_batch")
        self.not_a_batch = set(self.terms["material_batch"]["not_a_batch"])
        # A stored answer that is not a batch, and the test form that says the rest of it.
        self.said_by_test_form = self.terms["material_batch"]["said_by_test_form"]
        self.suffix = self.terms["sensory_presentation"]["value_suffix"]
        # Stored rules shown under a working name with their stored answers: game -> {stored: working}.
        self.renamed: dict[str, dict[str, str]] = {}
        for term in phase_defs["terms"]:
            if term["kind"] == "rule" and term.get("stored_as") and not term.get("values"):
                self.renamed.setdefault(term["game"], {})[term["stored_as"]] = term["key"]
        self.notes: list[str] = []

    def _stored_values(self, key: str) -> dict[str, str]:
        """Return stored answer -> working answer for one working term."""
        return {s: v["value"] for v in self.terms[key]["values"] for s in v.get("stored_as", [])}

    # ------------------------------------------------------------------ a variation

    def variation(self, task: dict, var: dict) -> dict:
        """Return one variation in the phase form, from its stored record and its hand entry.

        Parameters:
            task: The task record.
            var: The variation record.
        """
        game = task["game_type"]
        study = game == STUDY_GAME
        hand = self.variation_entries.get(var["variant_id"], {})
        rules = var.get("rules") or {}
        state = _State()
        # a rule of every game at its default is shown in no phase
        state.at_default = {k: v for k, v in self.every_game.items() if rules.get(k) == v}

        plan = self._plan(game, var, hand)
        for spec, phase_id in zip(plan, phase_ids(plan), strict=True):
            spec["id"] = phase_id
        by_id = {spec["id"]: spec for spec in plan}
        for phase_id, goal in self._goals(hand).items():
            by_id[phase_id]["goal"] = goal
        for phase_id, sentence in hand.get("acts", {}).items():
            by_id[phase_id]["act"] = sentence
        for phase_id, use in hand.get("uses", {}).items():
            by_id[phase_id]["uses"] = used(use, [spec["id"] for spec in plan])
        for phase_id, sentence in hand.get("presented", {}).items():
            by_id[phase_id]["material"] = sentence
        for phase_id, wanted in hand.get("responses", {}).items():
            by_id[phase_id]["responses"] = wanted
        phases = [self._phase(spec, game, var, hand, state) for spec in plan]
        self._stored_batch(phases, var)

        ids = [p["id"] for p in phases]
        order: list = ids
        if "order" in hand:
            order = []
            for entry in hand["order"]:
                if isinstance(entry, dict) and entry["cycles"] is True:
                    entry = {"repeat": entry["repeat"], "cycles": rules["cycles"]}
                    state.used.add("cycles")
                order.append(entry)
        elif "phases" not in hand and study and len(phases) > 1 and rules["cycles"] != "one":
            order = [{"repeat": ids, "cycles": rules["cycles"]}]
            state.used.add("cycles")
        flat = [i for e in order for i in (e["repeat"] if isinstance(e, dict) else [e])]
        if sorted(flat) != sorted(ids):
            raise ValueError(f"{var['variant_id']}: the order {flat} does not name the phases {ids}")
        unplaced = [i for i in range(len(var["responses"])) if not state.placed[i]]
        if unplaced:
            self.notes.append(f"{var['variant_id']}: stored answer lines written in no phase: {unplaced}")

        # Every stored rule is written in a phase, said by the structure, or kept.
        said: dict = {}
        kept = dict(state.kept)
        if study:
            if "study_and_test" not in state.used and "study_and_test" not in hand.get("kept", []):
                said["study_and_test"] = rules["study_and_test"]
            if state.when_said:
                said["when"] = "respond_later"
            for name in hand.get("said", []):
                said[name] = rules[name]
            if "cycles" not in state.used and rules["cycles"] == "one" and "cycles" not in hand.get("kept", []):
                said["cycles"] = rules["cycles"]
            said.update(state.said)
            stored = kept.get("studied_material")
            test_form = self.said_by_test_form.get(stored)
            if test_form and any(p["rules"].get("test_form") == test_form for p in phases):
                # the test form on the page says that the order or the source is kept
                said["studied_material"] = kept.pop("studied_material")
            for name in rules:
                if name in state.used or name in said or name in state.at_default:
                    continue
                kept[name] = rules[name]
                if name not in hand.get("kept", []):
                    self.notes.append(f"{var['variant_id']}: stored rule {name} kept without a hand entry")
        elif var.get("phases"):
            said["phases"] = var["phases"]
        if var.get("phases"):
            names = iter(p["phase"] for p in phases)
            wanted = [self.stored_phase[s]["phase"] for s in var["phases"]]
            if not all(any(w == n for n in names) for w in wanted):
                raise ValueError(f"{var['variant_id']}: the stored phases are not all written, in order")

        out = {
            "name": var["name"],
            "id": var["variant_id"],
            "description": var["description"],
            "comparison": var["comparison"],
            "phases": phases,
        }
        if len(phases) > 1 or any(isinstance(entry, dict) for entry in order):
            out["experiment_orchestration"] = {"order": order}
        out["motivators"] = var["motivators"]
        whole = {k: v for k, v in var["task_facets"].items() if k not in PLACED_FACETS}
        if whole:
            out["task_facets"] = whole
        if var.get("settings"):
            out["settings"] = var["settings"]
        if var.get("combined_with"):
            out["combined_with"] = var["combined_with"]
        if hand.get("gaps"):
            out["gaps"] = [gap["text"] for gap in hand["gaps"]]
            out["gap_kinds"] = [gap["kind"] for gap in hand["gaps"]]
        if said:
            out["said_by_the_structure"] = said
        if kept:
            out["stored_as_rules_today"] = kept
        if state.at_default:
            out["rules_at_default"] = state.at_default
        if var["material"] not in [p.get("presented", {}).get("material") for p in phases]:
            out["material_as_stored"] = var["material"]
        return out

    @staticmethod
    def _goals(hand: dict) -> dict[str, str | None]:
        """Return phase id -> goal for one hand entry; None where a gap says that no goal is written."""
        out: dict[str, str | None] = dict(hand.get("goals", {}))
        for gap in hand.get("gaps", []):
            out.update(dict.fromkeys(gap.get("no_goal", [])))
        return out

    def _plan(self, game: str, var: dict, hand: dict) -> list[dict]:
        """Return the phases of a variation as a list of phase entries, before anything is filled in.

        The hand entry gives them where they were read from the description. Otherwise the stored
        phases are taken; a form of the study game with none is a study, a hold and a test, or one
        phase where the study and the test are on every trial; any other form is one phase.

        A phase entry with `learns` is a `perform_game` in which the player learns what a later
        phase calls on, as the study of a study game is: the rules of the game and the stored
        answer lines are not written in it unless the entry says so. What is learned is said by
        the goal of the phase.
        """
        if "phases" in hand:
            return [dict(spec) for spec in hand["phases"]]
        if var.get("phases"):
            return [dict(self.stored_phase[name]) for name in var["phases"]]
        rules = var.get("rules") or {}
        if game != STUDY_GAME or rules["retention_interval"] == "seconds" or rules["study_and_test"] == "merged":
            return [{"phase": PERFORM}]
        test = {"phase": TEST, "responses": list(range(len(var["responses"])))}
        if "test_material" in hand:
            test["material"] = hand["test_material"]
        learn = {"phase": PERFORM, "learns": True}
        if "study_material" in hand:
            learn["material"] = hand["study_material"]
        return [learn, {"phase": HOLD}, test]

    def _phase(self, spec: dict, game: str, var: dict, hand: dict, state: _State) -> dict:
        """Return one phase of a variation: its rules, what is presented, the responses and how it is run.

        A phase in which no answer is collected may have an `act`: the words that say what the
        player does in it, such as the movement that is the game. An act beside an answer, or in
        a wait that something fills, is an error.
        """
        name = spec["phase"]
        phase = {"id": spec["id"], "phase": name}
        if name is None:
            phase["label"] = spec["label"]
        if "goal" in spec:
            phase["goal"] = spec["goal"]
        if "uses" in spec:
            phase["uses"] = spec["uses"]
        phase["rules"] = self._rules(spec, game, var, hand, state)
        names = self.renamed.get(game, {})
        words = {names.get(k, k): text for k, text in hand.get("words", {}).items()}
        words = {k: text for k, text in words.items() if k in phase["rules"]}
        if words and ((name == PERFORM and not spec.get("learns")) or spec.get("rules") == "game"):
            phase["words"] = words
        if name == HOLD:
            if "act" in spec:
                if phase["rules"].get("interval_filler") != "nothing":
                    raise ValueError(f"{var['variant_id']}: an act in {spec['id']}, a wait that something fills")
                phase["act"] = spec["act"]
            return phase
        presented = self._presented(spec, game, var, hand, state)
        if presented:
            phase["presented"] = presented
        answers = self._responses(spec, var, state)
        if answers is None or answers:
            phase["responses"] = answers
        if "act" in spec:
            if "responses" in phase:
                raise ValueError(f"{var['variant_id']}: an act in {spec['id']}, a phase with an answer")
            phase["act"] = spec["act"]
        if spec.get("run", True):
            facets = var["task_facets"]
            if facets.get("task_io_device"):
                phase["io_device"] = facets["task_io_device"]
            if facets.get("trial_structure"):
                phase["trial_structure"] = facets["trial_structure"]
        return phase

    def _study_rules(self, var: dict, hand: dict, state: _State) -> dict:
        """Return the working rules of taking the material in, from the stored rules and the hand entry."""
        rules = var["rules"]
        out = {"study_strategy": hand.get("study_strategy") or self.strategy[rules["study_job"]]}
        if "study_strategy" in hand:
            state.kept["study_job"] = rules["study_job"]
        state.used.add("study_job")
        judged = hand.get("judged_property")
        if not judged and rules["study_job"] in self.judged:
            judged = [self.judged[rules["study_job"]]]
        if judged:
            out["judged_property"] = judged
        game_responses = [a for a in var["responses"] if "game_response" in a]
        if game_responses and game_responses[0]["told"] == "not_told_in_advance":
            # whether a test was announced is said once, by `told` on the game answer
            state.said["study_instruction"] = rules["study_instruction"]
        else:
            out["study_instruction"] = rules["study_instruction"]
        state.used.add("study_instruction")
        return out

    def _game_rules(self, game: str, var: dict, hand: dict, state: _State) -> dict:
        """Return the rules of the game of a variation, as the phase in which the game is played states them.

        The study game: the stored rules, the two about taking the material in under their working
        names. Respond based on rules: what the rule asks, then every other stored rule. Any other
        game: the stored rules. A rule of the game is stated at its default as well (provisional,
        2027-01-01); only a rule that every game has is left out where it is at its default.
        """
        rules = var.get("rules") or {}
        if game == STUDY_GAME:
            taken = self._study_rules(var, hand, state)
            out = {}
            for name in STUDY_RULE_ORDER:
                if name == "study_job":
                    out.update({k: v for k, v in taken.items() if k != "study_instruction"})
                elif name == "study_instruction":
                    out.update({k: v for k, v in taken.items() if k == "study_instruction"})
                else:
                    out[name] = rules[name]
            out.update(self._of_every_game(rules))
            return out
        names = self.renamed.get(game, {})
        if game == RULE_GAME:
            shown = [RULE_LINE, *(k for k in rules if k != RULE_LINE and k not in state.at_default)]
            return {names.get(k, k): rules[k] for k in shown}
        return {names.get(k, k): v for k, v in rules.items() if k not in state.at_default}

    def _stored_batch(self, phases: list[dict], record: dict) -> None:
        """Write the stored line `material_batch` of a record under what is presented.

        A form of a game other than the study game states how much of the material comes at one
        time on a line of its own, where the material does not come as single items. The line
        is written in the first phase that says what is presented, or in the first phase.

        Parameters:
            phases: The phases of one form, changed in place.
            record: The stored record of the form: a variation, or the task for a base form.
        """
        batch = record.get("material_batch")
        if not batch or not phases:
            return
        index = next((i for i, phase in enumerate(phases) if "presented" in phase), 0)
        phase = phases[index]
        presented = phase.get("presented", {})
        if "material_batch" in presented:
            raise ValueError(f"{record.get('variant_id') or record['hedtsk_id']}: the material batch is said twice")
        ordered = {k: v for k, v in presented.items() if k != "material"}
        ordered["material_batch"] = batch
        if "material" in presented:
            ordered["material"] = presented["material"]
        if "presented" in phase:
            phase["presented"] = ordered
        else:
            # what is presented comes after the rules and the words that go with the rules
            after = "words" if "words" in phase else "rules"
            rebuilt = {}
            for key, value in phase.items():
                rebuilt[key] = value
                if key == after:
                    rebuilt["presented"] = ordered
            phases[index] = rebuilt

    def _of_every_game(self, rules: dict) -> dict:
        """Return the stored answers to the rules of every game that are not at their default."""
        return {k: rules[k] for k, default in self.every_game.items() if k in rules and rules[k] != default}

    def _rules(self, spec: dict, game: str, var: dict, hand: dict, state: _State) -> dict:
        """Return the rules of one phase.

        `rules` of the phase entry is a map (written as it is), "game" (the rules of the game), or
        absent: then the rules follow from the name of the phase and the stored record.
        """
        name, given = spec["phase"], spec.get("rules")
        study = game == STUDY_GAME
        rules = var.get("rules") or {}
        out: dict = {}
        if isinstance(given, dict):
            out = dict(given)
        elif given == "game" or (name == PERFORM and not spec.get("learns")):
            out = {**spec.get("rules_first", {}), **self._game_rules(game, var, hand, state)}
        elif name == PERFORM:
            if study:
                out.update(self._study_rules(var, hand, state))
                out.update(self._of_every_game(rules))
            if spec.get("cycles"):
                out["cycles"] = rules["cycles"]
                state.used.add("cycles")
        elif name == HOLD:
            if study:
                for rule in spec.get("rules_exact", ("retention_interval", "interval_filler")):
                    out[rule] = rules[rule]
                    state.used.add(rule)
        elif name == TEST:
            if study:
                if "test_form" in spec:
                    out["test_form"] = spec["test_form"]
                else:
                    out["test_form"] = rules["test_form"]
                    state.used.add("test_form")
        elif name == UPDATE:
            out["what_is_changed"] = spec["what"]
        if spec.get("tested_on"):
            # the rule of a test comes before the rules of the game that the test is played under
            out = {"tested_on": spec["tested_on"], **out}
        for rule, value in spec.get("rules_change", {}).items():
            if value is None:
                out.pop(rule, None)
            else:
                out[rule] = value
        if study:
            # a stored rule is written where a phase shows it with its stored answer
            state.used.update(k for k, v in out.items() if rules.get(k) == v)
        return out

    def _presented(self, spec: dict, game: str, var: dict, hand: dict, state: _State) -> dict:
        """Return what is presented in one phase: the facets of the material, then the sentence.

        `facets` of the phase entry is "stored" (the stored facets of the form), "none" or a map
        written as it is. Absent, the stored facets are written in the phase in which the game is
        played and in the study of the study game. The sentence is the entry's `material`,
        or the stored sentence where the stored facets are written.
        """
        name, study = spec["phase"], game == STUDY_GAME
        facets = var["task_facets"]
        chosen = spec.get("facets")
        if chosen is None:
            chosen = "stored" if name == PERFORM and (study or not spec.get("learns")) else "none"
        out: dict = {}
        if isinstance(chosen, dict):
            out.update(chosen)
        elif chosen == "stored":
            if facets.get("stimulus_modality"):
                out["sensory_presentation"] = [v + self.suffix for v in facets["stimulus_modality"]]
            if facets.get("stimulus_type"):
                out["presented_material"] = facets["stimulus_type"]
            if study:
                stored = var["rules"]["studied_material"]
                out["material_batch"] = hand.get("material_batch") or self.batch[stored]
                state.used.add("studied_material")
                if stored in self.not_a_batch or "material_batch" in hand:
                    state.kept["studied_material"] = stored
        material = spec.get("material")
        if material == "stored" or (material is None and chosen == "stored"):
            out["material"] = var["material"]
        elif material is not None:
            out["material"] = material
        return out

    def _responses(self, spec: dict, var: dict, state: _State) -> list | None:
        """Return the answer lines of one phase; None for "not written"; an empty list for none.

        `responses` of the phase entry is "stored" (every stored line), "none", "not_written", a
        list of places in the stored list, or a list of lines written as they are. Absent, the
        phase in which the game is played has every stored line and any other phase has none. A
        stored line written in a test loses `when: respond_later`, which the phase says.
        """
        wanted = spec.get("responses")
        if wanted == "not_written":
            return None
        if wanted is None:
            wanted = "stored" if spec["phase"] == PERFORM and not spec.get("learns") else "none"
        if wanted == "stored":
            wanted = list(range(len(var["responses"])))
        elif wanted == "none":
            wanted = []
        out = []
        for index in wanted:
            if isinstance(index, dict):
                out.append(dict(index))
                continue
            line = dict(var["responses"][index])
            state.placed[index] += 1
            if spec["phase"] == TEST and line.get("when") == "respond_later":
                del line["when"]
                state.when_said = True
            out.append(line)
        return out

    # ------------------------------------------------------------------ a task

    def shared_asks(self, task: dict) -> str | None:
        """Return what the rule asks where every variation of a task stores the same answer, or None."""
        answers = {(v.get("rules") or {}).get(RULE_LINE) for v in task["variants"]}
        return answers.pop() if len(answers) == 1 else None

    def base_form(self, task: dict) -> dict:
        """Return the base form of a task: what the task record itself stores, above its variations.

        The task record stores no phases. The phases are from the hand entry of the task; where
        there is none the base form has the one phase `perform_game`. The hand entry states no
        phases where no phase is the same in every variation. An answer the task states is
        written in the phase it belongs to, or in the first phase. For Respond based on rules the
        first phase states what the rule asks: the answer the task stores, or the answer that
        every variation stores where the task stores none. The goal of each phase is from the
        hand entry of the task, in general words.
        """
        game = task["game_type"]
        test = task["inclusion_test"]
        hand = self.task_entries.get(task["hedtsk_id"], {})
        stated = hand.get("base_phases", [{"phase": PERFORM, "rules": {}}])
        goals = hand.get("goals", {})
        ids = phase_ids(stated)
        phases = []
        for entry, phase_id in zip(stated, ids, strict=True):
            phase = {"phase": entry["phase"]}
            if entry["phase"] is None:
                phase["label"] = entry["label"]
            if phase_id in goals:
                phase["goal"] = goals[phase_id]
            if phase_id in hand.get("uses", {}):
                phase["uses"] = used(hand["uses"][phase_id], ids)
            phase["rules"] = dict(entry["rules"])
            phases.append(phase)
        names = [p["phase"] for p in phases]
        renamed = self.renamed.get(game, {})
        if game == RULE_GAME and phases:
            asks = (task.get("rules") or {}).get(RULE_LINE) or self.shared_asks(task)
            if asks:
                phases[0]["rules"] = {renamed.get(RULE_LINE, RULE_LINE): asks, **phases[0]["rules"]}
        for rule, value in (task.get("rules") or {}).items():
            target = phases[names.index(BASE_PLACE[rule])] if BASE_PLACE.get(rule) in names else phases[0]
            if rule == "studied_material":
                if value not in self.not_a_batch:
                    target.setdefault("presented", {})["material_batch"] = self.batch[value]
            elif rule == "study_job":
                target["rules"]["study_strategy"] = self.strategy[value]
                if value in self.judged:
                    target["rules"]["judged_property"] = [self.judged[value]]
            else:
                target["rules"][renamed.get(rule, rule)] = value
        self._stored_batch(phases, task)
        base = {"does": test["procedure"], "compares": test["comparison"], "game": game, "phases": phases}
        base["motivators"] = task["motivators"]
        facets = {k: v for k, v in task["task_facets"].items() if v}
        if facets:
            base["task_facets"] = facets
        if task.get("settings"):
            base["settings"] = task["settings"]
        if task.get("combined_with"):
            base["combined_with"] = task["combined_with"]
        base["varies"] = test["manipulations"]
        base["measures"] = test["measurements"]
        return base

    def task_file(self, task: dict) -> dict:
        """Return the task file of one task: the base form, then every variation in the stored order."""
        return {
            "id": task["hedtsk_id"],
            "name": task["canonical_name"],
            "short_definition": task["short_definition"],
            "description": task["description"],
            "base_form": self.base_form(task),
            "variations": [self.variation(task, v) for v in task["variants"]],
        }

    # ------------------------------------------------------------------ checks

    def problems(self, tasks: list[dict]) -> list[str]:
        """Return what is wrong with the hand entries: an id, a phase, a rule or a kind that does not exist.

        Parameters:
            tasks: The task records of data/task_details.json.
        """
        out = []
        by_task = {t["hedtsk_id"]: t for t in tasks}
        by_var = {v["variant_id"]: (t, v) for t in tasks for v in t["variants"]}

        def check_phase(where: str, spec: dict) -> None:
            if spec.get("phase") is None:
                if not spec.get("label"):
                    out.append(f"{where}: a phase with no name needs a label")
            elif spec["phase"] not in self.phase_names:
                out.append(f"{where}: unknown phase {spec['phase']!r}")
            if spec.get("learns") and spec.get("phase") != PERFORM:
                out.append(f"{where}: `learns` is for a phase {PERFORM!r} only")
            given = spec.get("rules")
            tested_on = spec.get("tested_on") or (given.get("tested_on") if isinstance(given, dict) else None)
            if tested_on and spec.get("phase") != TEST:
                out.append(f"{where}: `tested_on` is a rule of the phase {TEST!r} only")
            elif tested_on and tested_on not in self.tested_on:
                out.append(f"{where}: unknown answer of `tested_on` {tested_on!r}")

        def check_goals(where: str, goals: dict, ids: list[str], none_allowed: bool) -> None:
            for phase_id, goal in goals.items():
                if phase_id not in ids:
                    out.append(f"{where}: a goal for {phase_id!r}, which is not a phase of the form {ids}")
                elif goal is None and not none_allowed:
                    out.append(f"{where}: no goal for {phase_id!r} is said by a gap with `no_goal`, not by null")
                elif goal is not None and (not isinstance(goal, str) or not goal.strip()):
                    out.append(f"{where}: the goal of {phase_id!r} is not a line of words")

        def check_uses(where: str, uses: dict, ids: list[str]) -> None:
            for phase_id, use in uses.items():
                if phase_id not in ids:
                    out.append(f"{where}: a line `uses` for {phase_id!r}, which is not a phase of the form {ids}")
                elif not isinstance(use, dict) or set(use) != {"what", "from"}:
                    out.append(f"{where}: the line `uses` of {phase_id!r} has `what` and `from` and nothing else")
                elif not isinstance(use["what"], str) or not use["what"].strip():
                    out.append(f"{where}: what {phase_id!r} uses is not a line of words")
                elif use["from"] not in ids[: ids.index(phase_id)]:
                    out.append(
                        f"{where}: {phase_id!r} uses something from {use['from']!r}, which is not an earlier phase of the form"
                    )

        for task_id, entry in self.task_entries.items():
            if task_id not in by_task:
                out.append(f"tasks/{task_id}: no such task")
                continue
            if set(entry) - TASK_ENTRY_KEYS:
                out.append(f"tasks/{task_id}: unknown keys {sorted(set(entry) - TASK_ENTRY_KEYS)}")
            stated = entry.get("base_phases", [{"phase": PERFORM}])
            for spec in entry.get("base_phases", []):
                check_phase(f"tasks/{task_id}", spec)
            check_goals(f"tasks/{task_id}", entry.get("goals", {}), phase_ids(stated), none_allowed=True)
            check_uses(f"tasks/{task_id}", entry.get("uses", {}), phase_ids(stated))
            if entry.get("base_phases") == [] and (by_task.get(task_id) or {}).get("rules"):
                out.append(f"tasks/{task_id}: a base form with no phases has no place for the rules the task states")
        for variant_id, entry in self.variation_entries.items():
            where = f"variations/{variant_id}"
            if variant_id not in by_var:
                out.append(f"{where}: no such variation")
                continue
            task, var = by_var[variant_id]
            if set(entry) - ENTRY_KEYS:
                out.append(f"{where}: unknown keys {sorted(set(entry) - ENTRY_KEYS)}")
            stored = var.get("rules") or {}
            for name in entry.get("words", {}):
                if name not in stored:
                    out.append(f"{where}: words for {name!r}, which is not a stored rule of the form")
                elif task["game_type"] == RULE_GAME and name != RULE_LINE and stored[name] == self.defaults[RULE_GAME][name]:
                    out.append(f"{where}: words for {name!r}, which is at its default")
            for spec in entry.get("phases", []):
                check_phase(where, spec)
                if set(spec) - SPEC_KEYS:
                    out.append(f"{where}: unknown keys of a phase {sorted(set(spec) - SPEC_KEYS)}")
            ids = phase_ids(self._plan(task["game_type"], var, entry))
            check_goals(where, entry.get("goals", {}), ids, none_allowed=False)
            check_uses(where, entry.get("uses", {}), ids)
            for phase_id, act in entry.get("acts", {}).items():
                if phase_id not in ids:
                    out.append(f"{where}: an act for {phase_id!r}, which is not a phase of the form {ids}")
                elif not isinstance(act, str) or not act.strip():
                    out.append(f"{where}: the act of {phase_id!r} is not a line of words")
            for gap in entry.get("gaps", []):
                if gap.get("kind") not in self.gap_kinds:
                    out.append(f"{where}: unknown kind of gap {gap.get('kind')!r}")
                for phase_id in gap.get("no_goal", []):
                    if phase_id not in ids:
                        out.append(f"{where}: a gap says no goal for {phase_id!r}, which is not a phase of the form {ids}")
                    elif phase_id in entry.get("goals", {}):
                        out.append(f"{where}: {phase_id!r} has a goal and a gap that says it has none")
            for name in entry.get("said", []) + entry.get("kept", []):
                if name not in (var.get("rules") or {}):
                    out.append(f"{where}: {name!r} is not a stored rule of the form")
        for variant_id, (task, var) in by_var.items():
            if task["game_type"] != RULE_GAME:
                continue
            words = self.variation_entries.get(variant_id, {}).get("words", {})
            defaults = self.defaults[RULE_GAME]
            for name in (RULE_LINE, *(r for r in WORDED_RULES if var["rules"][r] != defaults[r])):
                if name not in words:
                    out.append(f"variations/{variant_id}: no words for the stored rule {name!r}")
        return out


def phase_ids(phases: list[dict]) -> list[str]:
    """Return the id of each phase of a form, in order: its name and its count among the phases of that name.

    A phase with no name counts as `unnamed`. The hand entries name a phase by this id.

    Parameters:
        phases: The phases, each with the key `phase`.
    """
    counts: Counter = Counter()
    out = []
    for phase in phases:
        stem = phase["phase"] or "unnamed"
        counts[stem] += 1
        out.append(f"{stem}_{counts[stem]}")
    return out


def without_goal(task_file: dict) -> list[str]:
    """Return the phases of a task file that have neither a goal nor a gap that says why not.

    Parameters:
        task_file: One task file.
    """
    out = [
        f"{task_file['id']}: base phase {phase_id}"
        for phase, phase_id in zip(task_file["base_form"]["phases"], phase_ids(task_file["base_form"]["phases"]), strict=True)
        if "goal" not in phase
    ]
    for var in task_file["variations"]:
        out.extend(f"{var['id']}: {phase['id']}" for phase in var["phases"] if "goal" not in phase)
    return out


def load(data_dir: Path, phase_dir: Path | None = None) -> PhaseForm:
    """Return the converter over the two files of the phase form.

    Parameters:
        data_dir: The data/ directory.
        phase_dir: The directory that holds the two files, when it is not `data_dir`.
    """
    phase_dir = phase_dir or data_dir
    phase_defs = json.loads((phase_dir / "task_phase_defs.json").read_text(encoding="utf-8"))
    entries = json.loads((phase_dir / "task_phase_entries.json").read_text(encoding="utf-8"))
    game_defs = load_game_defs(data_dir / "task_game_defs.json")
    return PhaseForm(phase_defs, entries, game_defs)


def task_files(converter: PhaseForm, tasks: list[dict]) -> list[dict]:
    """Return the task file of every task, in the stored order; stop on a hand entry that is wrong."""
    problems = converter.problems(tasks)
    if problems:
        raise ValueError("data/task_phase_entries.json:\n  " + "\n  ".join(problems))
    return [converter.task_file(task) for task in tasks]


def base_fit(task_file: dict) -> dict[str, str]:
    """Return, for each variation id, how its phases stand to the phases of the base form.

    "exactly" the base phases; "more" (the base phases in order, and others); "other"; or
    "no_base_phases" where the base form states none.
    """
    base = [p["phase"] for p in task_file["base_form"]["phases"]]
    out = {}
    for var in task_file["variations"]:
        names = [p["phase"] for p in var["phases"]]
        rest = iter(names)
        if not base:
            out[var["id"]] = "no_base_phases"
        elif names == base:
            out[var["id"]] = "exactly"
        elif all(any(b == n for n in rest) for b in base):
            out[var["id"]] = "more"
        else:
            out[var["id"]] = "other"
    return out


def main() -> None:
    """Check the two files, and write the task files when asked."""
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(description="The phase form of the catalog (provisional).")
    parser.add_argument("command", choices=("check", "write"))
    parser.add_argument("out_dir", nargs="?", type=Path, help="Where `write` puts the task files.")
    parser.add_argument("--data-dir", type=Path, default=root / "data")
    parser.add_argument("--phase-dir", type=Path, default=None, help="The directory of the two phase-form files.")
    args = parser.parse_args()
    tasks = json.loads((args.data_dir / "task_details.json").read_text(encoding="utf-8"))
    converter = load(args.data_dir, args.phase_dir)
    files = task_files(converter, tasks)
    forms = [v for f in files for v in f["variations"]]
    print(f"{len(files)} tasks, {len(forms)} variations, {sum(1 for v in forms if v.get('gaps'))} with gaps")
    print("variations by number of phases:", dict(sorted(Counter(len(v["phases"]) for v in forms).items())))
    for note in converter.notes:
        print("NOTE", note)
    missing = [line for task_file in files for line in without_goal(task_file)]
    phases = sum(len(f["base_form"]["phases"]) + sum(len(v["phases"]) for v in f["variations"]) for f in files)
    print(f"{phases} phases, {len(missing)} with neither a goal nor a gap that says why not")
    for line in missing[:10]:
        print("NOTE no goal:", line)
    if args.command == "write":
        if args.out_dir is None:
            sys.exit("write needs OUT_DIR")
        args.out_dir.mkdir(parents=True, exist_ok=True)
        for task_file in files:
            with open(args.out_dir / (task_file["id"] + ".json"), "w", encoding="ascii", newline="\n") as handle:
                handle.write(json.dumps(task_file, indent=2) + "\n")
        print(f"wrote {len(files)} task files to {args.out_dir}")


if __name__ == "__main__":
    main()
