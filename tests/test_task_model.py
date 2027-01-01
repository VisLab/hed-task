"""Tests of data/task_model.json and src/task_model.py: the model file agrees with the task files."""

import copy
import sys
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import phase_form  # noqa: E402
import task_model  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"


class TaskModelTestCase(unittest.TestCase):
    """The model file, the stored records and the task files computed from them."""

    @classmethod
    def setUpClass(cls):
        cls.model = task_model.load(DATA_DIR)
        cls.schema = load_json(DATA_DIR / "schemas" / "task_model.schema.json")
        cls.tasks = load_json(DATA_DIR / "task_details.json")
        cls.task_files = phase_form.task_files(phase_form.load(DATA_DIR), cls.tasks)

    def part(self, model: dict, level: str, name: str) -> dict:
        return next(p for p in model["parts"] if (p["level"], p["part"]) == (level, name))


class TestTheModelFile(TaskModelTestCase):
    def test_the_file_fits_its_schema_and_is_ascii(self):
        jsonschema.validate(self.model, self.schema)
        (DATA_DIR / "task_model.json").read_text(encoding="utf-8").encode("ascii")

    def test_the_file_names_every_key_of_the_task_files_and_no_other(self):
        self.assertEqual(task_model.problems(self.model, self.task_files, self.tasks), [])

    def test_every_level_is_defined_and_has_parts(self):
        levels = [level["level"] for level in self.model["levels"]]
        self.assertEqual(levels, ["task", "form", "phase"])
        for level in levels:
            self.assertTrue([p for p in self.model["parts"] if p["level"] == level], level)

    def test_a_word_without_a_definition_is_open_and_a_defined_word_is_not(self):
        for word in self.model["words"]:
            self.assertEqual(word["status"] == "open", not word["definition"], word["word"])

    def test_the_vocabulary_repeats_the_definition_of_a_trial_word_for_word(self):
        trial = next(word["definition"] for word in self.model["words"] if word["word"] == "trial")
        games = load_json(DATA_DIR / "task_game_defs.json")
        rule = next(r for r in games["rules_of_every_game"] if r["rule"] == "temporal_structure")
        discrete = next(v["definition"] for v in rule["values"] if v["value"] == "discrete_trials")
        self.assertEqual(discrete, "Play is a series of trials. " + trial)

    def test_the_parts_a_base_form_does_not_write_yet_are_listed(self):
        unlike = task_model.not_yet_the_same(self.model)
        self.assertIn("phase: responses is written only in variation_phase", unlike)
        self.assertIn("form: description is `does` in base_form and `description` in variation", unlike)
        self.assertIn("phase: game is written in no phase, once in base_form", unlike)
        self.assertFalse([line for line in unlike if ": goal " in line])


class TestTheCheck(TaskModelTestCase):
    def test_a_key_the_file_does_not_name_is_a_problem(self):
        task_files = copy.deepcopy(self.task_files)
        task_files[0]["variations"][0]["phases"][0]["mood"] = "calm"
        found = task_model.problems(self.model, task_files, self.tasks)
        self.assertEqual(len(found), 1)
        self.assertIn("the key mood in variation_phase", found[0])

    def test_a_part_no_task_file_has_is_a_problem(self):
        model = copy.deepcopy(self.model)
        self.part(model, "phase", "goal")["written_today"]["base_form_phase"] = "aim"
        found = task_model.problems(model, self.task_files, self.tasks)
        self.assertTrue(any("as aim, which no task file has" in line for line in found), found)
        self.assertTrue(any("the key goal in base_form_phase" in line for line in found), found)

    def test_a_key_inside_a_part_that_the_file_does_not_name_is_a_problem(self):
        model = copy.deepcopy(self.model)
        self.part(model, "phase", "uses")["has"].remove("number")
        found = task_model.problems(model, self.task_files, self.tasks)
        self.assertTrue(found)
        self.assertTrue(all("['number']" in line for line in found), found)

    def test_a_stored_key_that_no_record_has_is_a_problem(self):
        model = copy.deepcopy(self.model)
        self.part(model, "phase", "game")["stored_as"] = ["task.kind_of_game"]
        found = task_model.problems(model, self.task_files, self.tasks)
        self.assertEqual(len(found), 1)
        self.assertIn("task.kind_of_game", found[0])

    def test_a_part_written_in_a_place_of_another_level_is_a_problem(self):
        model = copy.deepcopy(self.model)
        self.part(model, "phase", "act")["written_today"] = {"task": "act"}
        found = task_model.problems(model, self.task_files, self.tasks)
        self.assertTrue(any("cannot be written in task" in line for line in found), found)


if __name__ == "__main__":
    unittest.main()
