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
RULE = "play_in_time"
OTHER_GAME = "study_then_be_tested"
DROPPED = "temporal_structure"
# A rule of every game for the tests of the code: the vocabulary has none (provisional, 2027-01-01).
SHARED_RULE = {
    "rule": RULE,
    "question": "Is play divided into rounds?",
    "default": "in_rounds",
    "values": [
        {"value": "in_rounds", "definition": "Play is divided into rounds."},
        {"value": "unbroken", "definition": "Play is not divided into rounds."},
    ],
}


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
        # the vocabulary with one rule of every game put in, as stored and as the code reads it
        cls.stored_with_rule = copy.deepcopy(cls.stored)
        cls.stored_with_rule[game_defs.SHARED_KEY] = [copy.deepcopy(SHARED_RULE)]
        cls.loaded_with_rule = game_defs.with_shared_rules(copy.deepcopy(cls.stored_with_rule))


class TestSharedRules(GameDefsTestCase):
    def test_the_stored_vocabulary_has_no_rule_of_every_game_and_fits_the_schema(self):
        jsonschema.validate(self.stored, self.schema)
        jsonschema.validate(self.stored_with_rule, self.schema)
        self.assertEqual(self.stored[game_defs.SHARED_KEY], [])
        for game in self.stored["game_types"]:
            self.assertNotIn(DROPPED, [rule["rule"] for rule in game["rules"]], game["game_type"])

    def test_a_rule_of_every_game_is_added_to_the_rules_of_each_game_type(self):
        for game in self.loaded_with_rule["game_types"]:
            last = game["rules"][-1]
            self.assertEqual(last["rule"], RULE, game["game_type"])
            self.assertTrue(last[game_defs.EVERY_GAME])
            self.assertNotIn(RULE, [rule["rule"] for rule in game_defs.own_rules(game)])
        self.assertEqual(game_defs.rule_home(self.loaded_with_rule, OTHER_GAME, RULE), game_defs.EVERY_GAME)
        self.assertEqual(game_defs.rule_home(self.loaded_with_rule, OTHER_GAME, "test_form"), OTHER_GAME)

    def test_filling_in_twice_changes_nothing(self):
        twice = game_defs.with_shared_rules(copy.deepcopy(self.loaded_with_rule))
        self.assertEqual(self.loaded_with_rule, twice)

    def test_a_rule_of_every_game_that_a_game_type_also_states_is_refused(self):
        defs = copy.deepcopy(self.stored_with_rule)
        defs["game_types"][0]["rules"].append(copy.deepcopy(defs[game_defs.SHARED_KEY][0]))
        with self.assertRaisesRegex(ValueError, "is a rule of every game and a rule of this game type"):
            game_defs.with_shared_rules(defs)

    def test_a_vocabulary_with_no_such_rule_is_left_as_it_is(self):
        defs = copy.deepcopy(self.stored)
        before = copy.deepcopy(defs)
        self.assertEqual(game_defs.with_shared_rules(defs), before)


class TestSharedRulesOnThePages(GameDefsTestCase):
    def test_the_vocabulary_page_lists_the_rule_once_under_every_game_type(self):
        page = vocabulary_pages._vocabulary(self.loaded_with_rule, self.facets)
        self.assertEqual(page.count("### Every game type\n"), 1)
        self.assertEqual(page.count('<span id="rule-every-game-play-in-time"></span>'), 1)
        self.assertNotIn("rule-respond-based-on-rules-play-in-time", page)
        self.assertNotIn("### Every game type", vocabulary_pages._vocabulary(self.loaded, self.facets))

    def test_a_term_of_any_game_links_to_the_one_entry(self):
        terms = phase_form_pages.Terms(self.loaded_with_rule, self.facets, self.phase_defs, {})
        for game in ("respond_based_on_rules", OTHER_GAME, "hold_state"):
            self.assertEqual(terms.target(game, RULE, "unbroken"), ("rule-every-game-play-in-time-unbroken", True))
            self.assertEqual(terms.target(game, RULE), ("rule-every-game-play-in-time", True))
        self.assertEqual(terms.target(OTHER_GAME, "test_form"), ("rule-study-then-be-tested-test-form", True))

    def test_the_table_of_rules_has_one_row_for_the_rule(self):
        tables = fragments._game_model_fragments(self.loaded_with_rule, self.facets, [])
        rows = [line for line in tables["game_rules_table.md"].splitlines() if "play-in-time" in line]
        self.assertEqual(len(rows), 1)
        self.assertTrue(rows[0].startswith("| Every game type |"), rows[0])
        stored = fragments._game_model_fragments(self.loaded, self.facets, [])["game_rules_table.md"]
        self.assertNotIn("Every game type", stored)

    def test_the_table_of_rules_names_a_game_type_on_its_first_row_only(self):
        tables = fragments._game_model_fragments(self.loaded, self.facets, [])
        rows = tables["game_rules_table.md"].splitlines()[2:]
        named = [row.split(" | ")[0].strip("| ") for row in rows]
        with_rules = [g["name"] for g in self.loaded["game_types"] if fragments.own_rules(g)]
        self.assertEqual([name for name in named if name], with_rules)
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


class TestNoTrialsInTheCatalog(GameDefsTestCase):
    """No rule says how play is laid out in time; a form with no trials says so by its game or by the facet."""

    def test_no_record_states_the_dropped_rule(self):
        for task in self.tasks:
            self.assertNotIn(DROPPED, task.get("rules") or {}, task["hedtsk_id"])
            for var in task["variants"]:
                self.assertNotIn(DROPPED, var.get("rules") or {}, var["variant_id"])

    def test_the_facet_has_a_value_for_no_trial_boundaries(self):
        facet = next(f for f in self.facets if f["facet"] == "trial_structure")
        values = [v["value"] for v in facet["values"]]
        self.assertIn("no_trial_boundaries", values)
        self.assertNotIn("continuous_recording", values)

    def test_rest_states_nothing_and_a_display_that_never_stops_states_the_value(self):
        converter = phase_form.load(DATA_DIR)
        by_id = {t["hedtsk_id"]: t for t in self.tasks}
        rest = converter.task_file(by_id["hedtsk_rest"])
        self.assertEqual(rest["base_form"]["phases"][0]["rules"], {})
        form = rest["variations"][0]
        self.assertNotIn(DROPPED, form["phases"][0]["rules"])
        self.assertNotIn("trial_structure", form["phases"][0])
        self.assertNotIn("rules_at_default", form)
        go_no_go = converter.task_file(by_id["hedtsk_go_no_go"])
        gradual = next(v for v in go_no_go["variations"] if v["name"].startswith("Gradual-Onset CPT"))
        self.assertIn("no_trial_boundaries", gradual["phases"][0]["trial_structure"])
        self.assertNotIn(DROPPED, gradual["phases"][0]["rules"])

    def test_a_rapid_series_is_a_stored_line_written_under_what_is_presented(self):
        converter = phase_form.load(DATA_DIR)
        by_id = {t["hedtsk_id"]: t for t in self.tasks}
        task = by_id["hedtsk_rapid_serial_visual_presentation"]
        self.assertEqual(task["material_batch"], "rapid_series")
        file = converter.task_file(task)
        self.assertEqual(file["base_form"]["phases"][0]["presented"]["material_batch"], "rapid_series")
        for stored, form in zip(task["variants"], file["variations"], strict=True):
            self.assertEqual(stored["material_batch"], "rapid_series", stored["variant_id"])
            presented = form["phases"][0]["presented"]
            self.assertEqual(presented["material_batch"], "rapid_series")
            self.assertEqual(list(presented)[-1], "material")


if __name__ == "__main__":
    unittest.main()
