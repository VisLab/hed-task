"""Tests of the game-model checks of src/generate_docs.py: what stops a run and what is a note."""

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import generate_docs  # noqa: E402
import paper_models  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
GO_NO_GO = "hedtsk_go_no_go"


class CatalogChecksTestCase(unittest.TestCase):
    """Problems stop the run; departures from a modeling convention are notes."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = load_json(DATA_DIR / "task_details.json")
        problems: list[str] = []
        cls.vocab = generate_docs.load_vocabularies(DATA_DIR, problems)
        assert not problems, problems
        cls.process_ids = {p["process_id"] for p in load_json(DATA_DIR / "process_details.json")["processes"]}

    def check(self, tasks):
        problems: list[str] = []
        notes: list[str] = []
        generate_docs.check_game_records(tasks, self.vocab, self.process_ids, problems, notes)
        return problems, notes

    def one_task(self):
        """Return a copy of the Go/No-Go task with its first variation only, and that variation."""
        task = copy.deepcopy(next(t for t in self.tasks if t["hedtsk_id"] == GO_NO_GO))
        task["variants"] = task["variants"][:1]
        return task, task["variants"][0]

    def test_the_catalog_has_no_problems(self):
        problems, _notes = self.check(self.tasks)
        self.assertEqual(problems, [])

    def test_every_variation_answers_every_rule(self):
        _problems, notes = self.check(self.tasks)
        self.assertEqual([n for n in notes if "is not answered" in n], [])
        for task in self.tasks:
            rules = set(self.vocab["game_types"][task["game_type"]])
            replaced = self.vocab["replaced_rules"][task["game_type"]]
            for variation in task["variants"]:
                # a variation with a list of answers does not answer a rule the list replaces
                expected = rules - replaced if "answers" in variation else rules
                self.assertEqual(set(variation.get("rules") or {}), expected, variation["variant_id"])

    def test_a_rule_left_unanswered_is_a_note(self):
        task, variation = self.one_task()
        del variation["rules"]["cue"]
        problems, notes = self.check([task])
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("rule cue is not answered", notes[0])

    def test_an_answer_that_differs_from_the_base_form_is_a_note(self):
        task, variation = self.one_task()
        self.assertEqual(task["rules"]["response_demand"], "withhold_on_some")
        variation["rules"]["response_demand"] = "always_respond"
        problems, notes = self.check([task])
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("but the base form states 'withhold_on_some'", notes[0])

    def test_a_default_and_a_repeated_answer_are_allowed(self):
        task, variation = self.one_task()
        # the base form may fix a rule at its default; the variation repeats what the base form states
        task["rules"]["cue"] = "none"
        self.assertEqual(variation["rules"]["response_demand"], task["rules"]["response_demand"])
        variation["rules"]["cue"] = "none"
        self.assertEqual(self.check([task]), ([], []))

    def test_an_unknown_value_is_a_problem(self):
        task, variation = self.one_task()
        variation["rules"]["cue"] = "no_such_value"
        problems, _notes = self.check([task])
        self.assertEqual(len(problems), 1)
        self.assertIn("rule cue has unknown value", problems[0])

    def test_population_is_not_a_catalog_facet(self):
        task, variation = self.one_task()
        variation["task_facets"]["population"] = ["children"]
        problems, _notes = self.check([task])
        self.assertEqual(len(problems), 1)
        self.assertIn("designed_for", problems[0])
        self.assertFalse(any("population" in r.get("task_facets", {}) for t in self.tasks for r in [t, *t["variants"]]))


class CatalogFormTestCase(unittest.TestCase):
    """A variation's game model is what the variation stores."""

    def setUp(self):
        self.vocab = paper_models.Vocabulary(DATA_DIR)

    def test_a_variation_takes_nothing_from_its_base_form_or_a_default(self):
        task = copy.deepcopy(self.vocab.tasks[GO_NO_GO])
        self.vocab.tasks[GO_NO_GO] = task
        variation = task["variants"][0]
        stored = dict(variation["rules"])
        self.assertEqual(self.vocab.catalog_form(GO_NO_GO, variation["variant_id"])["rules"], stored)
        task["rules"]["response_demand"] = "always_respond"
        del variation["rules"]["cue"]
        form = self.vocab.catalog_form(GO_NO_GO, variation["variant_id"])
        self.assertEqual(form["rules"]["response_demand"], stored["response_demand"])
        self.assertEqual(form["rules"]["cue"], "")
        game = paper_models.game_of(self.vocab, form["game_type"], form["rules"], form["phases"], form["combined_with"])
        self.assertEqual(game["rules"]["cue"], paper_models.UNKNOWN)

    def test_new_paper_models_carry_both_population_and_designed_for(self):
        entry = paper_models.new_model(self.vocab, hedtsk_id="hedtsk_attention_network")["tasks"][0]
        self.assertIn("population", entry["task_facets"])
        self.assertIn("designed_for", entry["task_facets"])

    def test_designed_for_is_compared_with_the_catalog_and_population_is_not(self):
        entry = paper_models.new_model(self.vocab, hedtsk_id="hedtsk_attention_network")["tasks"][0]
        form = self.vocab.catalog_form("hedtsk_attention_network", "")
        form["task_facets"]["designed_for"] = ["children"]
        form["task_facets"]["population"] = ["children"]
        lines = paper_models._differences(entry, form)
        self.assertTrue(any(line.startswith("facet designed_for") for line in lines))
        self.assertFalse(any(line.startswith("facet population") for line in lines))


if __name__ == "__main__":
    unittest.main()
