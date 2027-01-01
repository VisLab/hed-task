"""Tests of src/game_defs.py: the rules that every game type has, written once in the vocabulary."""

import copy
import sys
import unittest
from pathlib import Path

import jsonschema

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import game_defs  # noqa: E402
import phase_form  # noqa: E402
from generators import fragments, phase_form_pages, vocabulary_pages  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
RULE = "temporal_structure"
OTHER_GAME = "study_then_be_tested"


class GameDefsTestCase(unittest.TestCase):
    """The vocabulary as it is stored, and as the code reads it."""

    @classmethod
    def setUpClass(cls):
        cls.stored = load_json(DATA_DIR / "task_game_defs.json")
        cls.loaded = game_defs.load_game_defs(DATA_DIR / "task_game_defs.json")
        cls.facets = load_json(DATA_DIR / "task_facet_defs.json")["facets"]
        cls.phase_defs = load_json(DATA_DIR / "task_phase_defs.json")
        cls.schema = load_json(DATA_DIR / "schemas" / "task_game_defs.schema.json")
        cls.tasks = load_json(DATA_DIR / "task_details.json")


class TestSharedRules(GameDefsTestCase):
    def test_the_stored_vocabulary_states_the_rule_once_and_fits_the_schema(self):
        jsonschema.validate(self.stored, self.schema)
        self.assertEqual([rule["rule"] for rule in self.stored[game_defs.SHARED_KEY]], [RULE])
        for game in self.stored["game_types"]:
            self.assertNotIn(RULE, [rule["rule"] for rule in game["rules"]], game["game_type"])

    def test_a_rule_of_every_game_is_added_to_the_rules_of_each_game_type(self):
        for game in self.loaded["game_types"]:
            last = game["rules"][-1]
            self.assertEqual(last["rule"], RULE, game["game_type"])
            self.assertTrue(last[game_defs.EVERY_GAME])
            self.assertNotIn(RULE, [rule["rule"] for rule in game_defs.own_rules(game)])
        self.assertEqual(game_defs.rule_home(self.loaded, OTHER_GAME, RULE), game_defs.EVERY_GAME)
        self.assertEqual(game_defs.rule_home(self.loaded, OTHER_GAME, "test_form"), OTHER_GAME)

    def test_filling_in_twice_changes_nothing(self):
        twice = game_defs.with_shared_rules(copy.deepcopy(self.loaded))
        self.assertEqual(self.loaded, twice)

    def test_a_rule_of_every_game_that_a_game_type_also_states_is_refused(self):
        defs = copy.deepcopy(self.stored)
        defs["game_types"][0]["rules"].append(copy.deepcopy(defs[game_defs.SHARED_KEY][0]))
        with self.assertRaisesRegex(ValueError, "is a rule of every game and a rule of this game type"):
            game_defs.with_shared_rules(defs)

    def test_a_vocabulary_with_no_such_rule_is_left_as_it_is(self):
        defs = copy.deepcopy(self.stored)
        defs[game_defs.SHARED_KEY] = []
        before = copy.deepcopy(defs)
        self.assertEqual(game_defs.with_shared_rules(defs), before)


class TestSharedRulesOnThePages(GameDefsTestCase):
    def test_the_vocabulary_page_lists_the_rule_once_under_every_game_type(self):
        page = vocabulary_pages._vocabulary(self.loaded, self.facets)
        self.assertEqual(page.count("### Every game type\n"), 1)
        self.assertEqual(page.count('<span id="rule-every-game-temporal-structure"></span>'), 1)
        self.assertNotIn("rule-respond-based-on-rules-temporal-structure", page)
        without = copy.deepcopy(self.stored)
        without[game_defs.SHARED_KEY] = []
        self.assertNotIn("### Every game type", vocabulary_pages._vocabulary(without, self.facets))

    def test_a_term_of_any_game_links_to_the_one_entry(self):
        terms = phase_form_pages.Terms(self.loaded, self.facets, self.phase_defs, {})
        for game in ("respond_based_on_rules", OTHER_GAME, "hold_state"):
            self.assertEqual(terms.target(game, RULE, "continuous"), ("rule-every-game-temporal-structure-continuous", True))
            self.assertEqual(terms.target(game, RULE), ("rule-every-game-temporal-structure", True))
        self.assertEqual(terms.target(OTHER_GAME, "test_form"), ("rule-study-then-be-tested-test-form", True))

    def test_the_table_of_rules_has_one_row_for_the_rule(self):
        tables = fragments._game_model_fragments(self.loaded, self.facets, [])
        rows = [line for line in tables["game_rules_table.md"].splitlines() if "temporal-structure" in line]
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0].startswith("| Every game type |"), rows[0])

    def test_the_table_of_rules_names_a_game_type_on_its_first_row_only(self):
        tables = fragments._game_model_fragments(self.loaded, self.facets, [])
        rows = tables["game_rules_table.md"].splitlines()[2:]
        named = [row.split(" | ")[0].strip("| ") for row in rows]
        with_rules = [g["name"] for g in self.loaded["game_types"] if fragments.own_rules(g)]
        self.assertEqual([name for name in named if name], [*with_rules, "Every game type"])
        self.assertGreater(named.count(""), len(with_rules))

    def test_the_table_of_facets_says_where_a_facet_is_written(self):
        tables = fragments._game_model_fragments(self.loaded, self.facets, [])
        rows = tables["game_facets_table.md"].splitlines()[2:]
        in_a_phase = [row for row in rows if "| A phase: " in row]
        self.assertEqual(len(in_a_phase), len(phase_form.PLACED_FACETS))
        self.assertEqual(set(fragments.FACET_PLACE), set(phase_form.PLACED_FACETS))
        self.assertEqual(len([row for row in rows if "| The form |" in row]), len(rows) - len(in_a_phase))
        self.assertEqual(tables["game_facets_table.md"].splitlines()[0], "| Facet | Question | Written in | Values |")

    def test_the_table_of_phases_has_the_name_and_the_definition(self):
        tables = fragments._game_model_fragments(self.loaded, self.facets, [])
        rows = tables["game_phases_table.md"].splitlines()
        self.assertEqual(rows[0], "| Phase | Definition |")
        self.assertTrue(all(row.startswith('| <span class="vocab-name">') for row in rows[2:]), rows[2])


class TestTemporalStructureInTheCatalog(GameDefsTestCase):
    """How play is laid out in time is asked of every game, and the facet `trial_structure` does not say it."""

    def test_every_variation_answers_the_rule(self):
        values = {v["value"] for v in self.stored[game_defs.SHARED_KEY][0]["values"]}
        for task in self.tasks:
            for var in task["variants"]:
                self.assertIn(var.get("rules", {}).get(RULE), values, var["variant_id"])

    def test_the_facet_has_no_value_for_no_trial_boundaries(self):
        facet = next(f for f in self.facets if f["facet"] == "trial_structure")
        self.assertNotIn("continuous_recording", [v["value"] for v in facet["values"]])

    def test_the_phase_form_shows_the_rule_only_where_it_is_not_at_its_default(self):
        converter = phase_form.load(DATA_DIR)
        by_id = {t["hedtsk_id"]: t for t in self.tasks}
        rest = converter.task_file(by_id["hedtsk_rest"])
        self.assertEqual(rest["base_form"]["phases"][0]["rules"], {RULE: "continuous"})
        form = rest["variations"][0]
        self.assertEqual(form["phases"][0]["rules"][RULE], "continuous")
        self.assertNotIn(RULE, form.get("rules_at_default", {}))
        self.assertNotIn("trial_structure", form["phases"][0])
        recall = converter.task_file(by_id["hedtsk_free_recall"])["variations"][0]
        self.assertEqual(recall["rules_at_default"], {RULE: "discrete_trials"})
        for phase in recall["phases"]:
            self.assertNotIn(RULE, phase["rules"])
        self.assertNotIn(RULE, recall.get("stored_as_rules_today", {}))


if __name__ == "__main__":
    unittest.main()
