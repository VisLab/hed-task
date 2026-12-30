"""Tests of src/phase_form.py: the task files of the phase form, computed from the stored records."""

import json
import sys
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import phase_form  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
PAVLOVIAN = "hedtsk_pavlovian_conditioning"
PAIRED = "hedtsk_paired_associates_learning"


def without_when(line: dict) -> str:
    """Return one line of answers without its `when`, as text to compare."""
    return json.dumps({k: v for k, v in line.items() if k != "when"}, sort_keys=True)


class PhaseFormTestCase(unittest.TestCase):
    """The task files of the whole catalog."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = load_json(DATA_DIR / "task_details.json")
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
        problems = phase_form.PhaseForm(defs, entries).problems(self.tasks)
        self.assertTrue(any("hedvar_no_such_task__no_such_form" in p for p in problems), problems)

    def test_a_gap_of_no_known_kind_is_a_problem(self):
        defs = load_json(DATA_DIR / "task_phase_defs.json")
        entries = load_json(DATA_DIR / "task_phase_entries.json")
        key = next(k for k, e in entries["variations"].items() if e.get("gaps"))
        entries["variations"][key]["gaps"][0]["kind"] = "no_such_kind"
        problems = phase_form.PhaseForm(defs, entries).problems(self.tasks)
        self.assertTrue(any("no_such_kind" in p for p in problems), problems)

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

    def test_a_form_has_at_least_one_phase_and_every_phase_an_id_of_its_own(self):
        names = self.converter.phase_names | {None}
        for task_file in self.files:
            self.assertTrue(task_file["base_form"]["phases"], task_file["id"])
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

    def test_a_study_task_has_the_three_phases_of_its_game(self):
        base = self.by_id[PAIRED]["base_form"]
        self.assertEqual([p["phase"] for p in base["phases"]], ["learn_something", "hold_in_memory", "take_test"])

    def test_how_the_phases_of_a_variation_stand_to_the_base_form(self):
        fit = Counter(phase_form.base_fit(self.by_id[PAVLOVIAN]).values())
        self.assertEqual(fit, {"more": 10})
        counts = Counter(v for f in self.files for v in phase_form.base_fit(f).values())
        self.assertEqual(sum(counts.values()), sum(len(t["variants"]) for t in self.tasks))
        self.assertLessEqual(set(counts), {"exactly", "more", "other"})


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
                said, kept = var.get("said_by_the_structure", {}), var.get("stored_as_rules_today", {})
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


if __name__ == "__main__":
    unittest.main()
