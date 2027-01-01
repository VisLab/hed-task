"""Tests of src/phase_form.py: the task files of the phase form, computed from the stored records."""

import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import phase_form  # noqa: E402
from game_defs import load_game_defs  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
PAVLOVIAN = "hedtsk_pavlovian_conditioning"
PAIRED = "hedtsk_paired_associates_learning"
FLANKER = "hedtsk_eriksen_flanker"
RECOGNITION = "hedtsk_recognition_memory"
MOTOR_IMAGERY = "hedtsk_motor_imagery"
FLANKER_FORM = "hedvar_eriksen_flanker__original_form"


def without_when(line: dict) -> str:
    """Return one line of answers without its `when`, as text to compare."""
    return json.dumps({k: v for k, v in line.items() if k != "when"}, sort_keys=True)


class PhaseFormTestCase(unittest.TestCase):
    """The task files of the whole catalog."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = load_json(DATA_DIR / "task_details.json")
        cls.games = load_game_defs(DATA_DIR / "task_game_defs.json")
        cls.converter = phase_form.load(DATA_DIR)
        cls.files = phase_form.task_files(cls.converter, cls.tasks)
        cls.by_id = {f["id"]: f for f in cls.files}


class TestTheTwoFiles(PhaseFormTestCase):
    def test_the_hand_entries_are_consistent(self):
        self.assertEqual(self.converter.problems(self.tasks), [])
        self.assertEqual(self.converter.notes, [])

    def test_an_entry_for_a_form_that_is_not_stored_is_a_problem(self):
        defs = load_json(DATA_DIR / "task_phase_defs.json")
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        entries["variations"]["hedvar_no_such_task__no_such_form"] = {"gaps": []}
        problems = phase_form.PhaseForm(defs, entries, self.games).problems(self.tasks)
        self.assertTrue(any("hedvar_no_such_task__no_such_form" in p for p in problems), problems)

    def test_a_gap_of_no_known_kind_is_a_problem(self):
        defs = load_json(DATA_DIR / "task_phase_defs.json")
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        key = next(k for k, e in entries["variations"].items() if e.get("gaps"))
        entries["variations"][key]["gaps"][0]["kind"] = "no_such_kind"
        problems = phase_form.PhaseForm(defs, entries, self.games).problems(self.tasks)
        self.assertTrue(any("no_such_kind" in p for p in problems), problems)

    def test_the_words_of_a_form_of_respond_under_a_rule_are_checked(self):
        defs = load_json(DATA_DIR / "task_phase_defs.json")
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        words = entries["variations"][FLANKER_FORM]["words"]
        self.assertEqual(sorted(words), ["competitor", "rule_asks"])
        del words["competitor"]
        words["cue"] = "a cue that the stored record does not have"
        problems = phase_form.PhaseForm(defs, entries, self.games).problems(self.tasks)
        self.assertTrue(any(FLANKER_FORM in p and "no words for the stored rule 'competitor'" in p for p in problems))
        self.assertTrue(any(FLANKER_FORM in p and "words for 'cue', which is at its default" in p for p in problems))

    def test_every_gap_has_a_kind_and_a_sentence(self):
        kinds = {k["kind"] for k in load_json(DATA_DIR / "task_phase_defs.json")["gap_kinds"]}
        for task_file in self.files:
            for var in task_file["variations"]:
                self.assertEqual(len(var.get("gaps", [])), len(var.get("gap_kinds", [])), var["id"])
                self.assertLessEqual(set(var.get("gap_kinds", [])), kinds, var["id"])

    def test_the_two_files_are_ascii(self):
        for name in ("task_phase_defs.json", "task_phase_entries.json"):
            text = (DATA_DIR / name).read_bytes()
            self.assertTrue(text.isascii(), name)
            self.assertNotIn(b"\r", text, name)


class TestTaskFiles(PhaseFormTestCase):
    def test_every_task_and_every_variation_is_written_in_the_stored_order(self):
        self.assertEqual([f["id"] for f in self.files], [t["hedtsk_id"] for t in self.tasks])
        for task, task_file in zip(self.tasks, self.files, strict=True):
            self.assertEqual([v["id"] for v in task_file["variations"]], [v["variant_id"] for v in task["variants"]])
            self.assertEqual([v["name"] for v in task_file["variations"]], [v["name"] for v in task["variants"]])

    def test_a_form_of_respond_under_a_rule_states_what_the_rule_asks_and_then_every_other_rule(self):
        task_file = self.by_id[FLANKER]
        self.assertEqual(
            task_file["base_form"]["phases"][0]["rules"], {"asks": "classify", "competitor": "neighbouring_items"}
        )
        form = next(v for v in task_file["variations"] if v["id"] == FLANKER_FORM)
        phase = form["phases"][0]
        self.assertEqual(
            phase["rules"],
            {
                "asks": "classify",
                "competitor": "neighbouring_items",
                "cue": "none",
                "reference": "none",
                "response_demand": "always_respond",
                "rule_source": "instructed",
                "rule_stability": "fixed",
                "target_stimulus_rate": "frequent",
            },
        )
        self.assertEqual(list(phase["rules"])[0], "asks")
        # words are written for a rule that is not at its default
        self.assertEqual(list(phase["words"]), ["asks", "competitor"])
        self.assertEqual(form["rules_at_default"], {"temporal_structure": "discrete_trials"})
        self.assertNotIn("stored_as_rules_today", form)

    def test_a_rule_of_the_game_is_stated_at_its_default_as_well(self):
        """Provisional, 2027-01-01: only a rule that every game has is left out at its default."""
        shared = set(self.converter.every_game)
        for task, task_file in zip(self.tasks, self.files, strict=True):
            for stored, var in zip(task["variants"], task_file["variations"], strict=True):
                self.assertLessEqual(set(var.get("rules_at_default", {})), shared, var["id"])
                if task["game_type"] != phase_form.RULE_GAME:
                    continue
                wanted = {"asks" if k == phase_form.RULE_LINE else k: v for k, v in stored["rules"].items()}
                wanted = {k: v for k, v in wanted.items() if k not in var.get("rules_at_default", {})}
                holders = [p for p in var["phases"] if "asks" in p["rules"]]
                self.assertTrue(holders, var["id"])
                self.assertTrue(any(wanted.items() <= p["rules"].items() for p in holders), var["id"])

    def test_a_form_has_at_least_one_phase_and_every_phase_an_id_of_its_own(self):
        names = self.converter.phase_names | {None}
        for task_file in self.files:
            for var in task_file["variations"]:
                ids = [p["id"] for p in var["phases"]]
                self.assertTrue(ids, var["id"])
                self.assertEqual(len(ids), len(set(ids)), var["id"])
                self.assertLessEqual({p["phase"] for p in var["phases"]}, names, var["id"])
                if "experiment_orchestration" in var:
                    # the order of a form of several phases names each of them once
                    order = var["experiment_orchestration"]["order"]
                    flat = [i for e in order for i in (e["repeat"] if isinstance(e, dict) else [e])]
                    self.assertEqual(sorted(flat), sorted(ids), var["id"])
                else:
                    self.assertEqual(len(ids), 1, var["id"])

    def test_a_stored_phase_is_written_under_its_working_name(self):
        var = self.by_id[PAVLOVIAN]["variations"][0]
        self.assertEqual([p["phase"] for p in var["phases"]], ["perform_game", "update_expectation"])
        self.assertEqual(var["phases"][1]["rules"], {"what_is_changed": "outcome_withheld"})
        self.assertEqual(var["said_by_the_structure"]["phases"], ["acquisition", "extinction"])

    def test_a_stored_transfer_is_a_test_on_new_material_or_conditions(self):
        stored = {v["variant_id"] for t in self.tasks for v in t["variants"] if "transfer" in (v.get("phases") or [])}
        self.assertEqual(len(stored), 7)
        shown = set()
        for task_file in self.files:
            for var in task_file["variations"]:
                for phase in var["phases"]:
                    self.assertNotEqual(phase["phase"], "transfer", var["id"])
                    if "tested_on" in phase["rules"]:
                        self.assertEqual(phase["phase"], "take_test", var["id"])
                        self.assertEqual(phase["rules"]["tested_on"], "new_material_or_conditions")
                        shown.add(var["id"])
        self.assertEqual(shown, stored)

    def test_a_stored_studied_material_that_the_test_form_says_is_not_kept_apart(self):
        said = self.converter.said_by_test_form
        by_var = {v["variant_id"]: v for t in self.tasks for v in t["variants"]}
        moved = kept = 0
        for task_file in self.files:
            for var in task_file["variations"]:
                rules = by_var[var["id"]].get("rules") or {}
                stored = rules.get("studied_material")
                if stored not in said:
                    continue
                apart = var.get("stored_as_rules_today", {}).get("studied_material")
                if rules["test_form"] == said[stored]:
                    self.assertIsNone(apart, var["id"])
                    self.assertEqual(var["said_by_the_structure"]["studied_material"], stored)
                    self.assertTrue(any(p["rules"].get("test_form") == said[stored] for p in var["phases"]), var["id"])
                    moved += 1
                else:
                    self.assertEqual(apart, stored, var["id"])
                    kept += 1
        self.assertEqual((moved, kept), (23, 3))

    def test_a_study_task_has_the_three_phases_of_its_game(self):
        base = self.by_id[PAIRED]["base_form"]
        self.assertEqual([p["phase"] for p in base["phases"]], ["perform_game", "hold_in_memory", "take_test"])

    def test_how_the_phases_of_a_variation_stand_to_the_base_form(self):
        fit = Counter(phase_form.base_fit(self.by_id[PAVLOVIAN]).values())
        self.assertEqual(fit, {"more": 10})
        counts = Counter(v for f in self.files for v in phase_form.base_fit(f).values())
        self.assertEqual(sum(counts.values()), sum(len(t["variants"]) for t in self.tasks))
        self.assertLessEqual(set(counts), {"exactly", "more", "other", "no_base_phases"})

    def test_a_base_form_may_state_no_phases_and_no_base_form_of_the_catalog_does(self):
        self.assertTrue(all(f["base_form"]["phases"] for f in self.files))
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        entries["tasks"][MOTOR_IMAGERY] = {"base_phases": []}
        converter = phase_form.PhaseForm(load_json(DATA_DIR / "task_phase_defs.json"), entries, self.games)
        self.assertEqual(converter.problems(self.tasks), [])
        task_file = converter.task_file(next(t for t in self.tasks if t["hedtsk_id"] == MOTOR_IMAGERY))
        self.assertEqual(task_file["base_form"]["phases"], [])
        self.assertEqual(set(phase_form.base_fit(task_file).values()), {"no_base_phases"})

    def test_a_form_that_lacks_a_base_phase_is_counted_as_other(self):
        # Motor Imagery: one form is calibration and then control, and one is control alone
        fit = Counter(phase_form.base_fit(self.by_id[MOTOR_IMAGERY]).values())
        self.assertEqual(fit, {"exactly": 5, "other": 2})

    def test_a_base_form_states_the_phases_of_most_variations_and_the_others_are_counted(self):
        # Recognition Memory: study, hold and test; two forms have three tests, so those two are
        # not the base phases exactly
        task_file = self.by_id[RECOGNITION]
        names = [p["phase"] for p in task_file["base_form"]["phases"]]
        self.assertEqual(names, ["perform_game", "hold_in_memory", "take_test"])
        fit = Counter(phase_form.base_fit(task_file).values())
        self.assertEqual(fit, {"exactly": 9, "more": 2})

    def test_continuous_recognition_is_a_stream_answered_item_by_item_and_not_a_study_form(self):
        # each item of one stream is judged against the earlier items, as in N-Back (provisional, 2026-12-31)
        task_file = self.by_id["hedtsk_continuous_recognition"]
        self.assertEqual(task_file["base_form"]["game"], "respond_based_on_rules")
        self.assertEqual([p["phase"] for p in task_file["base_form"]["phases"]], ["perform_game"])
        self.assertEqual(set(phase_form.base_fit(task_file).values()), {"exactly"})
        for form in task_file["variations"]:
            (phase,) = form["phases"]
            self.assertEqual(phase["rules"]["reference"], "held_in_mind")
            self.assertEqual([a["when"] for a in phase["responses"]], ["answer_each_item"])
        merged = [v["variant_id"] for t in self.tasks for v in t["variants"] if v["rules"].get("study_and_test") == "merged"]
        self.assertEqual(merged, [])

    def test_no_phase_is_named_learn_something(self):
        names = {p["phase"] for f in self.files for v in f["variations"] for p in v["phases"]}
        names |= {p["phase"] for f in self.files for p in f["base_form"]["phases"]}
        self.assertNotIn("learn_something", names)
        rules = {k for f in self.files for v in f["variations"] for p in v["phases"] for k in p["rules"]}
        self.assertNotIn("what_is_learned", rules)

    def test_the_study_of_a_study_form_has_the_rules_of_taking_the_material_in_and_no_answer(self):
        form = next(
            v for v in self.by_id[PAIRED]["variations"] if v["id"] == "hedvar_paired_associates_learning__original_form"
        )
        study = form["phases"][0]
        self.assertEqual(study["phase"], "perform_game")
        self.assertEqual(sorted(study["rules"]), ["study_instruction", "study_strategy"])
        self.assertNotIn("responses", study)
        self.assertIn("material", study["presented"])


class TestNothingStoredIsDropped(PhaseFormTestCase):
    """Every stored fact of every variation has a place in its task file."""

    def test_rules(self):
        conv = self.converter
        for task, task_file in zip(self.tasks, self.files, strict=True):
            renamed = conv.renamed.get(task["game_type"], {})
            for record, var in zip(task["variants"], task_file["variations"], strict=True):
                written: dict[str, list] = {}
                for phase in var["phases"]:
                    for name, answer in phase["rules"].items():
                        written.setdefault(name, []).append(answer)
                groups = [e for e in var.get("experiment_orchestration", {}).get("order", []) if isinstance(e, dict)]
                said = var.get("said_by_the_structure", {})
                kept = {**var.get("stored_as_rules_today", {}), **var.get("rules_at_default", {})}
                batches = [p["presented"].get("material_batch") for p in var["phases"] if "presented" in p]
                for rule, value in (record.get("rules") or {}).items():
                    placed = (
                        kept.get(rule) == value
                        or said.get(rule) == value
                        or value in written.get(renamed.get(rule, rule), [])
                        or (rule == "study_job" and conv.strategy.get(value) in written.get("study_strategy", []))
                        or (rule == "studied_material" and conv.batch.get(value) in batches)
                        or (rule == "cycles" and any(g["cycles"] == value for g in groups))
                    )
                    self.assertTrue(placed, f"{var['id']}: rule {rule}: {value}")

    def test_answer_lines(self):
        for task, task_file in zip(self.tasks, self.files, strict=True):
            for record, var in zip(task["variants"], task_file["variations"], strict=True):
                responses = [r for p in var["phases"] for r in p.get("responses") or []]
                said = var.get("said_by_the_structure", {})
                for answer in record["answers"]:
                    same = [r for r in responses if without_when(r) == without_when(answer)]
                    self.assertTrue(same, f"{var['id']}: answer {answer}")
                    when_kept = any(r.get("when") == answer["when"] for r in same) or said.get("when") == answer["when"]
                    self.assertTrue(when_kept, f"{var['id']}: when of {answer}")

    def test_motivators_facets_settings_and_second_games(self):
        # A facet that is placed in a phase is written whole in one phase, or (two forms of
        # Body Ownership Illusion) spread over the phases; either way no stored value is lost.
        suffix = self.converter.suffix

        def over_the_phases(phases: list[dict], name: str, presented: bool) -> set:
            lists = [(p.get("presented", {}) if presented else p).get(name) or [] for p in phases]
            return {value for one in lists for value in one}

        for task, task_file in zip(self.tasks, self.files, strict=True):
            for record, var in zip(task["variants"], task_file["variations"], strict=True):
                phases = var["phases"]
                self.assertEqual(var["motivators"], record["motivators"], var["id"])
                for key, value in record["task_facets"].items():
                    if not value:
                        continue
                    if key == "task_io_device":
                        ok = over_the_phases(phases, "io_device", False) == set(value)
                    elif key == "trial_structure":
                        ok = over_the_phases(phases, key, False) == set(value)
                    elif key == "stimulus_modality":
                        ok = over_the_phases(phases, "sensory_presentation", True) == {v + suffix for v in value}
                    elif key == "stimulus_type":
                        ok = over_the_phases(phases, "presented_material", True) == set(value)
                    else:
                        ok = var.get("task_facets", {}).get(key) == value
                    self.assertTrue(ok, f"{var['id']}: facet {key}")
                if record.get("settings"):
                    self.assertEqual(var.get("settings"), record["settings"], var["id"])
                if record.get("phases"):
                    self.assertEqual(var["said_by_the_structure"].get("phases"), record["phases"], var["id"])
                if record.get("combined_with"):
                    self.assertEqual(var.get("combined_with"), record["combined_with"], var["id"])

    def test_the_material_sentence(self):
        for task, task_file in zip(self.tasks, self.files, strict=True):
            for record, var in zip(task["variants"], task_file["variations"], strict=True):
                if not record.get("material"):
                    continue
                sentences = [p.get("presented", {}).get("material") for p in var["phases"]]
                kept = var.get("material_as_stored") == record["material"]
                self.assertTrue(record["material"] in sentences or kept, var["id"])


class TestGoals(PhaseFormTestCase):
    """The goal of a phase: one line of words, written by hand for the base form and for each variation."""

    def converted(self, task_entry: dict | None, form_entry: dict, build: bool = True) -> tuple:
        """Return a converter with the given hand entries for goals, and the task file of the flanker task.

        The task file is None when `build` is false: a converter stops on entries that are wrong.
        """
        defs = load_json(DATA_DIR / "task_phase_defs.json")
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        entries["tasks"].pop(FLANKER, None)
        if task_entry is not None:
            entries["tasks"][FLANKER] = task_entry
        form = entries["variations"][FLANKER_FORM]
        form.pop("goals", None)
        form["gaps"] = [gap for gap in form.get("gaps", []) if "no_goal" not in gap]
        for key, value in form_entry.items():
            form[key] = form.get(key, []) + value if key == "gaps" else value
        converter = phase_form.PhaseForm(defs, entries, self.games)
        task = next(t for t in self.tasks if t["hedtsk_id"] == FLANKER)
        return converter, converter.task_file(task) if build else None

    def form(self, task_file: dict) -> dict:
        return next(v for v in task_file["variations"] if v["id"] == FLANKER_FORM)

    def test_the_ids_of_the_phases_count_each_name(self):
        phases = [{"phase": "perform_game"}, {"phase": None}, {"phase": "perform_game"}, {"phase": "take_test"}]
        self.assertEqual(phase_form.phase_ids(phases), ["perform_game_1", "unnamed_1", "perform_game_2", "take_test_1"])

    def test_a_goal_is_carried_from_the_hand_entry_to_its_phase(self):
        converter, task_file = self.converted(
            {"goals": {"perform_game_1": "a goal of the base form"}}, {"goals": {"perform_game_1": "a goal of the form"}}
        )
        self.assertEqual(converter.problems(self.tasks), [])
        self.assertEqual(task_file["base_form"]["phases"][0]["goal"], "a goal of the base form")
        phase = self.form(task_file)["phases"][0]
        self.assertEqual(phase["goal"], "a goal of the form")
        self.assertEqual(list(phase)[:3], ["id", "phase", "goal"])

    def test_a_gap_says_that_a_phase_has_no_goal(self):
        gap = {"kind": "not_said_by_the_description", "text": "The phase has no goal.", "no_goal": ["perform_game_1"]}
        converter, task_file = self.converted(None, {"gaps": [gap]})
        self.assertEqual(converter.problems(self.tasks), [])
        form = self.form(task_file)
        self.assertIsNone(form["phases"][0]["goal"])
        self.assertIn("The phase has no goal.", form["gaps"])
        self.assertNotIn(f"{FLANKER_FORM}: perform_game_1", phase_form.without_goal(task_file))

    def test_a_phase_with_neither_a_goal_nor_a_gap_is_listed(self):
        _, task_file = self.converted(None, {})
        self.assertNotIn("goal", self.form(task_file)["phases"][0])
        missing = phase_form.without_goal(task_file)
        self.assertIn(f"{FLANKER}: base phase perform_game_1", missing)
        self.assertIn(f"{FLANKER_FORM}: perform_game_1", missing)

    def test_a_goal_for_a_phase_the_form_does_not_have_is_a_problem(self):
        converter, _ = self.converted({"goals": {"take_test_1": "a goal"}}, {"goals": {"take_test_1": "a goal"}}, build=False)
        problems = converter.problems(self.tasks)
        self.assertTrue(any(p.startswith(f"tasks/{FLANKER}: a goal for 'take_test_1'") for p in problems), problems)
        self.assertTrue(any(p.startswith(f"variations/{FLANKER_FORM}: a goal for 'take_test_1'") for p in problems), problems)

    def test_a_goal_and_a_gap_for_the_same_phase_is_a_problem(self):
        gap = {"kind": "not_said_by_the_description", "text": "The phase has no goal.", "no_goal": ["perform_game_1"]}
        converter, _ = self.converted(None, {"goals": {"perform_game_1": "a goal"}, "gaps": [gap]}, build=False)
        problems = converter.problems(self.tasks)
        self.assertTrue(any("has a goal and a gap that says it has none" in p for p in problems), problems)

    def test_a_goal_that_is_not_a_line_of_words_is_a_problem(self):
        converter, _ = self.converted(None, {"goals": {"perform_game_1": "  "}}, build=False)
        self.assertTrue(any("is not a line of words" in p for p in converter.problems(self.tasks)))
        converter, _ = self.converted(None, {"goals": {"perform_game_1": None}}, build=False)
        self.assertTrue(any("is said by a gap" in p for p in converter.problems(self.tasks)))


class TestUses(PhaseFormTestCase):
    """What a phase takes from an earlier phase of the form."""

    HYBRID = "hedvar_visual_search__hybrid_search_visual_memory"

    def with_uses(self, form: str, uses: dict) -> phase_form.PhaseForm:
        """Return a converter whose hand entry for one variation has the given lines `uses`."""
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        entries["variations"].setdefault(form, {})["uses"] = uses
        return phase_form.PhaseForm(load_json(DATA_DIR / "task_phase_defs.json"), entries, self.games)

    def test_what_a_phase_uses_is_carried_to_the_phase_with_the_number_of_the_earlier_phase(self):
        task_file = next(f for f in self.files if f["id"] == "hedtsk_visual_search")
        var = next(v for v in task_file["variations"] if v["id"] == self.HYBRID)
        self.assertNotIn("uses", var["phases"][0])
        self.assertEqual(var["phases"][1]["uses"], {"what": "the targets memorized", "from": "perform_game_1", "number": 1})

    def test_a_base_form_carries_the_line_too(self):
        base = next(f for f in self.files if f["id"] == "hedtsk_think_no_think")["base_form"]
        self.assertEqual(base["phases"][1]["uses"], {"what": "the pairs learned", "from": "perform_game_1", "number": 1})

    def test_every_line_names_an_earlier_phase_of_its_form(self):
        count = 0
        for task_file in self.files:
            for var in task_file["variations"]:
                ids = [p["id"] for p in var["phases"]]
                for number, phase in enumerate(var["phases"], 1):
                    if "uses" in phase:
                        count += 1
                        self.assertLess(phase["uses"]["number"], number, var["id"])
                        self.assertEqual(ids[phase["uses"]["number"] - 1], phase["uses"]["from"], var["id"])
        self.assertGreater(count, 0)

    def test_a_line_that_names_the_phase_itself_or_a_phase_the_form_does_not_have_is_a_problem(self):
        for named in ("perform_game_2", "take_test_1"):
            uses = {"perform_game_2": {"what": "the targets memorized", "from": named}}
            problems = self.with_uses(self.HYBRID, uses).problems(self.tasks)
            self.assertTrue(any("which is not an earlier phase of the form" in p for p in problems), problems)

    def test_a_line_with_no_words_is_a_problem(self):
        uses = {"perform_game_2": {"what": " ", "from": "perform_game_1"}}
        problems = self.with_uses(self.HYBRID, uses).problems(self.tasks)
        self.assertTrue(any("what 'perform_game_2' uses is not a line of words" in p for p in problems), problems)


class TestActs(PhaseFormTestCase):
    """The act of a phase: the words that say what the player does where no answer is collected."""

    KEYS = "hedvar_motor_sequence_learning__original_form"

    def with_acts(self, form: str, acts: dict) -> phase_form.PhaseForm:
        """Return a converter whose hand entry for one variation has the given acts."""
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        entries["variations"].setdefault(form, {})["acts"] = acts
        return phase_form.PhaseForm(load_json(DATA_DIR / "task_phase_defs.json"), entries, self.games)

    def variation(self, converter: phase_form.PhaseForm, form: str) -> dict:
        task, var = next((t, v) for t in self.tasks for v in t["variants"] if v["variant_id"] == form)
        return converter.variation(task, var)

    def test_an_act_is_carried_from_the_hand_entry_to_its_phase(self):
        converter = self.with_acts(self.KEYS, {"perform_game_1": "presses the keys"})
        self.assertEqual(converter.problems(self.tasks), [])
        phase = self.variation(converter, self.KEYS)["phases"][0]
        self.assertEqual(phase["act"], "presses the keys")
        self.assertNotIn("responses", phase)

    def test_an_act_is_written_only_where_no_answer_is_collected(self):
        for task_file in self.files:
            for var in task_file["variations"]:
                for phase in var["phases"]:
                    if "act" in phase:
                        self.assertNotIn("responses", phase, var["id"])
                        if phase["phase"] == "hold_in_memory":
                            self.assertEqual(phase["rules"]["interval_filler"], "nothing", var["id"])

    def test_an_act_beside_an_answer_stops_the_conversion(self):
        converter = self.with_acts(FLANKER_FORM, {"perform_game_1": "presses a key"})
        with self.assertRaisesRegex(ValueError, "an act in perform_game_1, a phase with an answer"):
            self.variation(converter, FLANKER_FORM)

    def test_an_act_for_a_phase_the_form_does_not_have_is_a_problem(self):
        problems = self.with_acts(self.KEYS, {"take_test_1": "presses the keys"}).problems(self.tasks)
        self.assertTrue(any(p.startswith(f"variations/{self.KEYS}: an act for 'take_test_1'") for p in problems), problems)

    def test_an_act_that_is_not_a_line_of_words_is_a_problem(self):
        problems = self.with_acts(self.KEYS, {"perform_game_1": " "}).problems(self.tasks)
        self.assertTrue(any("the act of 'perform_game_1' is not a line of words" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
