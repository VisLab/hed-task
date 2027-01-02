"""Tests of src/paper_models.py: the template, the checker and the quotation lookup."""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import jsonschema  # noqa: E402

import paper_models  # noqa: E402

DATA_DIR = ROOT / "data"
MODELS_DIR = DATA_DIR / "paper_models"


def _filled_entry(vocab):
    """Return a model whose one task is the base form of a catalog task, with a gap row."""
    model = paper_models.new_model(vocab, hedtsk_id="hedtsk_eriksen_flanker")
    entry = model["tasks"][0]
    entry["task_label"] = "flankers"
    entry["catalog_match"]["relation"] = "base_form"
    model["sessions"][0].update({"label": "session", "order": "fixed"})
    model["sessions"][0]["parts"] = [{"what": "flanker task", "task_label": "flankers", "catalog_task": "", "note": ""}]
    return model


class PaperModelTestCase(unittest.TestCase):
    """Shared setup: the vocabulary and the schema, loaded once."""

    @classmethod
    def setUpClass(cls):
        cls.vocab = paper_models.Vocabulary(DATA_DIR)
        cls.schema = json.loads((DATA_DIR / "schemas" / "paper_task_model.schema.json").read_text(encoding="utf-8"))

    def check(self, model, texts=None, stem="model"):
        """Write a model to a temporary file and return the checker's (problems, notes)."""
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / f"{stem}.json"
            path.write_text(json.dumps(model), encoding="utf-8", newline="\n")
            return paper_models.check_file(self.vocab, path, self.schema, texts)


class TestTemplate(PaperModelTestCase):
    """What `new` writes."""

    def test_blank_template_matches_the_schema(self):
        model = paper_models.new_model(self.vocab)
        jsonschema.Draft7Validator(self.schema).validate(model)
        self.assertEqual(model["template_version"], paper_models.TEMPLATE_VERSION)

    def test_a_game_with_no_game_response_starts_with_an_empty_list_of_answers(self):
        entry = paper_models.new_model(self.vocab, game_type="hold_state")["tasks"][0]
        self.assertEqual(entry["responses"], [])
        entry = paper_models.new_model(self.vocab, game_type="respond_based_on_rules")["tasks"][0]
        self.assertEqual(len(entry["responses"]), 1)

    def test_template_file_is_what_new_writes(self):
        on_disk = json.loads((MODELS_DIR / "template.json").read_text(encoding="utf-8"))
        self.assertEqual(on_disk, paper_models.new_model(self.vocab))

    def test_every_game_type_gives_a_valid_entry_with_all_its_rules(self):
        for game_type, rules in self.vocab.rules.items():
            with self.subTest(game_type=game_type):
                model = paper_models.new_model(self.vocab, game_type)
                jsonschema.Draft7Validator(self.schema).validate(model)
                expected = set(rules)
                self.assertEqual(set(model["tasks"][0]["rules"]), expected)

    def test_entry_from_a_catalog_task_does_not_differ_from_it(self):
        model = _filled_entry(self.vocab)
        self.assertEqual(paper_models.catalog_differences(self.vocab, model["tasks"][0]), [])
        problems, _notes = self.check(model)
        self.assertEqual(problems, [])

    def test_population_is_not_compared_with_the_catalog(self):
        model = _filled_entry(self.vocab)
        entry = model["tasks"][0]
        entry["task_facets"]["population"]["value"] = ["older_adults", "patients"]
        self.assertEqual(paper_models.catalog_differences(self.vocab, entry), [])
        entry["task_facets"]["stimulus_modality"]["value"] = ["auditory"]
        differences = paper_models.catalog_differences(self.vocab, entry)
        self.assertEqual(len(differences), 1)
        self.assertIn("facet stimulus_modality", differences[0])

    def test_a_facet_the_catalog_form_leaves_unset_is_not_compared(self):
        model = _filled_entry(self.vocab)
        entry = model["tasks"][0]
        self.assertNotIn("feedback", self.vocab.catalog_form("hedtsk_eriksen_flanker")["task_facets"])
        entry["task_facets"]["feedback"]["value"] = ["block_feedback"]
        self.assertEqual(paper_models.catalog_differences(self.vocab, entry), [])


class TestRelation(PaperModelTestCase):
    """The relation is decided by the job."""

    def setUp(self):
        self.model = paper_models.new_model(self.vocab, hedtsk_id="hedtsk_oddball")
        self.entry = self.model["tasks"][0]
        self.entry["task_label"] = "oddball"
        self.entry["catalog_match"]["relation"] = "base_form"
        self.model["sessions"][0].update({"label": "session", "order": "fixed"})
        self.model["sessions"][0]["parts"] = [{"what": "oddball", "task_label": "oddball", "catalog_task": "", "note": ""}]
        self.visual = "hedvar_oddball__visual_oddball"
        self.answer("task_facets", "stimulus_modality", ["visual"])

    def answer(self, part, key, value):
        """Give one answer a value, a basis and a fit."""
        self.entry[part][key].update({"value": value, "basis": "assumed", "fit": "exact"})

    def test_a_visual_oddball_is_the_base_form_with_no_differences(self):
        # the oddball's base form leaves sense, material and device open
        self.answer("task_facets", "stimulus_type", ["shapes", "letters"])
        self.answer("task_facets", "task_io_device", ["computer_screen", "keys_or_buttons"])
        self.assertEqual(paper_models.catalog_differences(self.vocab, self.entry), [])
        problems, notes = self.check(self.model)
        self.assertEqual(problems, [])
        self.assertFalse(any("relation is" in n for n in notes))

    def test_a_delivery_only_record_may_be_named(self):
        # the catalog no longer stores a kind, so any record of the task may be named
        self.entry["catalog_match"].update({"relation": "variant", "hedvar_id": self.visual})
        problems, _notes = self.check(self.model)
        self.assertFalse(any("is not a variant" in p for p in problems))

    def test_new_variant_without_a_job_difference_is_noted(self):
        self.entry["catalog_match"]["relation"] = "new_variant"
        _problems, notes = self.check(self.model)
        self.assertTrue(any("no coded part of the job differs" in n for n in notes))

    def test_a_form_designed_for_a_group_is_a_new_variation(self):
        # provisional (2026-12-16): designed_for decides the relation along with the job
        self.answer("task_facets", "designed_for", ["children"])
        lines = paper_models.catalog_differences(self.vocab, self.entry)
        deciding = [line for line in lines if paper_models.decides_relation(line)]
        self.assertEqual(deciding, ["facet designed_for: ['children'], catalog []"])
        _problems, notes = self.check(self.model)
        self.assertTrue(any("designed for a different group" in n for n in notes))
        self.entry["catalog_match"]["relation"] = "new_variant"
        problems, notes = self.check(self.model)
        self.assertEqual(problems, [])
        self.assertFalse(any("relation is" in n for n in notes))

    def test_base_form_with_a_job_difference_is_noted(self):
        rule = "target_stimulus_rate"
        self.assertIn(rule, self.entry["rules"])
        current = self.entry["rules"][rule]["value"]
        self.entry["rules"][rule]["value"] = next(v for v in ("frequent", "balanced", "rare") if v != current)
        _problems, notes = self.check(self.model)
        self.assertTrue(any("but the job differs" in n for n in notes))

    def test_an_empty_rule_with_fit_none_is_not_a_difference(self):
        rule = "target_stimulus_rate"
        self.entry["rules"][rule].update({"value": "", "fit": "none"})
        self.assertEqual(paper_models.catalog_differences(self.vocab, self.entry), [])

    def test_a_delivery_difference_does_not_change_the_relation(self):
        self.answer("task_facets", "feedback", ["block_feedback"])
        self.answer("motivators", "incentive", ["instructed_emphasis"])
        _problems, notes = self.check(self.model)
        self.assertFalse(any("relation is" in n for n in notes))


class TestGames(PaperModelTestCase):
    """The game of a task, its key, and the computed comparison with the catalog."""

    def entry_from(self, hedtsk_id):
        """Return a task entry whose answers are the base form of a catalog task."""
        entry = paper_models.new_model(self.vocab, hedtsk_id=hedtsk_id)["tasks"][0]
        entry["catalog_match"]["hedtsk_id"] = hedtsk_id
        return entry

    def key_of(self, hedtsk_id, hedvar_id=""):
        return paper_models.game_key(self.vocab, paper_models.catalog_game(self.vocab, hedtsk_id, hedvar_id))

    def test_key_names_the_game_type_and_its_non_default_rules_in_order(self):
        self.assertEqual(self.key_of("hedtsk_eriksen_flanker"), "respond_based_on_rules[competitor=neighbouring_items]")
        self.assertEqual(
            self.key_of("hedtsk_oddball"),
            "respond_based_on_rules[response_demand=withhold_on_some,rule_asks=detect,target_stimulus_rate=rare]",
        )

    def test_key_of_a_game_type_with_no_rules_is_the_game_type(self):
        self.assertEqual(self.key_of("hedtsk_virtual_morris_water_maze"), "find_way")

    def test_an_entry_from_a_catalog_task_plays_its_base_game(self):
        found = paper_models.compare_game(self.vocab, self.entry_from("hedtsk_eriksen_flanker"))
        self.assertEqual(found["same_as"], "base_form")
        self.assertEqual(found["differences"], [])
        self.assertEqual(found["key"], self.key_of("hedtsk_eriksen_flanker"))

    def test_a_changed_rule_is_a_difference_from_the_base_game(self):
        entry = self.entry_from("hedtsk_oddball")
        entry["rules"]["response_demand"]["value"] = "always_respond"
        found = paper_models.compare_game(self.vocab, entry)
        self.assertEqual(found["same_as"], "")
        self.assertEqual(found["differences"], ["rule response_demand: 'always_respond', other 'withhold_on_some'"])

    def test_a_game_of_a_named_variant_is_found(self):
        entry = self.entry_from("hedtsk_sternberg_item_recognition")
        entry["rules"]["study_instruction"]["value"] = "remember_cued_subset"
        found = paper_models.compare_game(self.vocab, entry)
        self.assertEqual(found["same_as"], ["hedvar_sternberg_item_recognition__sternberg_with_ignored_items"])

    def test_an_empty_rule_is_unknown_and_matches_any_value(self):
        entry = self.entry_from("hedtsk_oddball")
        entry["rules"]["rule_asks"].update({"value": "", "fit": "none"})
        found = paper_models.compare_game(self.vocab, entry)
        self.assertIn("rule_asks=?", found["key"])
        self.assertEqual(found["same_as"], "base_form")

    def test_motivators_and_facets_are_not_part_of_the_game(self):
        entry = self.entry_from("hedtsk_eriksen_flanker")
        entry["motivators"]["incentive"]["value"] = ["outcome"]
        entry["task_facets"]["stimulus_modality"]["value"] = ["auditory"]
        self.assertEqual(paper_models.compare_game(self.vocab, entry)["same_as"], "base_form")

    def test_a_game_combined_twice_differs_from_one_combined_once(self):
        triple = "hedvar_psychological_refractory_period__triple_task_prp"
        self.assertNotEqual(
            self.key_of("hedtsk_psychological_refractory_period", triple),
            self.key_of("hedtsk_psychological_refractory_period"),
        )

    def test_other_catalog_tasks_playing_the_same_game_are_listed(self):
        found = paper_models.compare_game(self.vocab, self.entry_from("hedtsk_stroop"))
        self.assertIn("hedtsk_simon", found["played_by"])
        self.assertNotIn("hedtsk_stroop", found["played_by"])
        # a record that plays its own base game stands under its task, not on its own
        for record_id in found["played_by"]:
            if record_id.startswith("hedvar_"):
                task_id = "hedtsk_" + record_id[len("hedvar_") :].split("__")[0]
                self.assertNotEqual(self.key_of(task_id, record_id), self.key_of(task_id))

    def test_report_has_a_row_per_catalog_form_and_paper_entry(self):
        path = MODELS_DIR / "kappenman_2021_erp_core.json"
        rows = paper_models.games_report(self.vocab, [path])
        records = sum(len(t.get("variants", [])) for t in self.vocab.tasks.values())
        entries = len(json.loads(path.read_text(encoding="utf-8"))["tasks"])
        self.assertEqual(len(rows), len(self.vocab.tasks) + records + entries)
        self.assertEqual({r["level"] for r in rows}, {"task", "variant", "paper"})
        visual = next(r for r in rows if r["id"] == "hedvar_oddball__visual_oddball")
        self.assertEqual(visual["same_as"], "base_form")


class TestChecker(PaperModelTestCase):
    """What the checker accepts and rejects."""

    def setUp(self):
        self.model = _filled_entry(self.vocab)
        self.entry = self.model["tasks"][0]
        self.rule = next(iter(self.entry["rules"]))

    def test_value_outside_the_vocabulary_is_a_problem(self):
        self.entry["rules"][self.rule]["value"] = "not_a_value"
        problems, _notes = self.check(self.model)
        self.assertTrue(any("not in the vocabulary" in p for p in problems))

    def test_evidence_must_name_a_listed_source(self):
        self.entry["game_type"]["evidence"] = [{"source": "lab_notebook", "where": "page 3", "quote": ""}]
        problems, _notes = self.check(self.model)
        self.assertTrue(any("lab_notebook" in p for p in problems))

    def test_evidence_from_a_listed_source_is_accepted(self):
        self.entry["game_type"]["evidence"] = [{"source": "paper", "where": "Methods", "quote": "a quotation"}]
        problems, _notes = self.check(self.model)
        self.assertEqual(problems, [])

    def test_answer_with_a_basis_needs_a_fit(self):
        self.entry["rules"][self.rule]["fit"] = ""
        problems, _notes = self.check(self.model)
        self.assertTrue(any("needs a fit" in p for p in problems))

    def test_nearest_needs_a_named_gap(self):
        self.entry["rules"][self.rule]["fit"] = "nearest"
        problems, _notes = self.check(self.model)
        self.assertTrue(any("name the gap" in p for p in problems))
        self.entry["not_in_vocabulary"] = [
            {"part": "rule", "name": self.rule, "proposed": "a_new_value", "description": "x", "evidence": [], "reasoning": ""}
        ]
        problems, notes = self.check(self.model)
        self.assertEqual(problems, [])
        self.assertTrue(any("1 answers use the nearest value" in n for n in notes))

    def test_game_type_without_reasoning_is_noted(self):
        self.entry["game_type"]["reasoning"] = ""
        _problems, notes = self.check(self.model)
        self.assertTrue(any("game_type has no reasoning" in n for n in notes))
        self.entry["game_type"]["reasoning"] = "The answer depends only on the stimulus just shown."
        _problems, notes = self.check(self.model)
        self.assertFalse(any("game_type has no reasoning" in n for n in notes))

    def test_empty_game_model_limits_is_noted_when_an_answer_does_not_fit(self):
        _problems, notes = self.check(self.model)
        self.assertFalse(any("game_model_limits" in n for n in notes))
        self.entry["rules"][self.rule]["fit"] = "nearest"
        self.entry["not_in_vocabulary"] = [
            {"part": "rule", "name": self.rule, "proposed": "a_new_value", "description": "x", "evidence": [], "reasoning": ""}
        ]
        _problems, notes = self.check(self.model)
        self.assertTrue(any("game_model_limits is empty" in n for n in notes))
        self.entry["game_model_limits"] = "The rule has no value for what this task asks."
        _problems, notes = self.check(self.model)
        self.assertFalse(any("game_model_limits" in n for n in notes))

    def test_empty_rule_is_a_problem_unless_its_fit_is_none(self):
        self.entry["rules"][self.rule]["value"] = ""
        problems, _notes = self.check(self.model)
        self.assertTrue(any("has no answer" in p for p in problems))
        self.entry["rules"][self.rule]["fit"] = "none"
        self.entry["not_in_vocabulary"] = [
            {"part": "rule", "name": self.rule, "proposed": "a_new_value", "description": "x", "evidence": [], "reasoning": ""}
        ]
        problems, _notes = self.check(self.model)
        self.assertEqual(problems, [])

    def test_fit_none_with_a_value_is_a_problem(self):
        self.entry["rules"][self.rule]["fit"] = "none"
        self.entry["not_in_vocabulary"] = [
            {"part": "rule", "name": self.rule, "proposed": "a_new_value", "description": "x", "evidence": [], "reasoning": ""}
        ]
        problems, _notes = self.check(self.model)
        self.assertTrue(any("fit is `none` but a value is given" in p for p in problems))

    def test_empty_game_type_needs_the_gap_named(self):
        model = paper_models.new_model(self.vocab)
        model["tasks"][0]["motivators"]["incentive"].update(
            {"value": ["instructions_only"], "basis": "assumed", "fit": "exact"}
        )
        problems, _notes = self.check(model)
        self.assertTrue(any("game_type is empty" in p for p in problems))
        model["tasks"][0]["not_in_vocabulary"] = [
            {
                "part": "game_type",
                "name": "",
                "proposed": "imagine_performing_action",
                "description": "x",
                "evidence": [],
                "reasoning": "",
            }
        ]
        problems, _notes = self.check(model)
        self.assertEqual(problems, [])

    def test_stated_only_by_a_dataset_file_is_noted(self):
        self.model["sources"].append(
            {"id": "dataset_readme", "kind": "dataset_file", "description": "README", "read": "full_text", "read_on": ""}
        )
        answer = self.entry["rules"][self.rule]
        answer["basis"] = "stated"
        answer["evidence"] = [{"source": "dataset_readme", "where": "Tasks", "quote": "a quotation"}]
        _problems, notes = self.check(self.model)
        self.assertTrue(any("only by a dataset file" in n for n in notes))

    def test_session_part_must_name_an_existing_task(self):
        self.model["sessions"][0]["parts"][0]["task_label"] = "no such task"
        problems, _notes = self.check(self.model)
        self.assertTrue(any("is not the task_label" in p for p in problems))

    def test_duplicate_source_ids_are_a_problem(self):
        self.model["sources"].append(copy.deepcopy(self.model["sources"][0]))
        problems, _notes = self.check(self.model)
        self.assertTrue(any("same id" in p for p in problems))


class TestQuotations(PaperModelTestCase):
    """The lookup of quotations in extracted source text."""

    TEXT = "Participants pressed a but-\nton with the left or right hand. The array was shown for 200 ms."

    def lookup(self, quote, source="paper"):
        model = _filled_entry(self.vocab)
        model["sources"].append({"id": "supplement", "kind": "supplement", "description": "", "read": "", "read_on": ""})
        model["tasks"][0]["game_type"]["evidence"] = [{"source": source, "where": "Methods", "quote": quote}]
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "model.md").write_text(self.TEXT, encoding="utf-8", newline="\n")
            return paper_models.check_quotations(model, "model", Path(folder))

    def test_quotation_is_found_across_a_line_break_and_a_hyphen(self):
        notes = self.lookup("Participants pressed a button with the left or right hand.")
        self.assertEqual(notes, ["1 quotations looked up in the extracted text, 0 not found"])

    def test_quotation_with_words_left_out_is_found_by_its_pieces(self):
        notes = self.lookup("Participants pressed a button ... The array was shown for 200 ms.")
        self.assertIn("0 not found", notes[-1])

    def test_changed_wording_is_not_found(self):
        notes = self.lookup("Participants pressed a key with the left or right hand.")
        self.assertIn("1 not found", notes[-1])
        self.assertTrue(notes[0].startswith("quotation not found in model.md"))

    def test_text_with_bytes_that_are_not_utf8_is_still_looked_up(self):
        model = _filled_entry(self.vocab)
        quote = "The array was shown for 200 ms."
        model["tasks"][0]["game_type"]["evidence"] = [{"source": "paper", "where": "Methods", "quote": quote}]
        with tempfile.TemporaryDirectory() as folder:
            (Path(folder) / "model.md").write_bytes(b"A symbol \xed\xa0\xb5\xed\xb1\x93 here. " + self.TEXT.encode("utf-8"))
            notes = paper_models.check_quotations(model, "model", Path(folder))
        self.assertEqual(notes, ["1 quotations looked up in the extracted text, 0 not found"])

    def test_missing_text_file_is_reported_once(self):
        notes = self.lookup("Anything at all, quoted from it.", source="supplement")
        self.assertEqual(len(notes), 1)
        self.assertIn("model_supplement.md", notes[0])


class TestModelsInTheRepository(PaperModelTestCase):
    """Every model file under data/paper_models/ passes the checker."""

    def test_every_model_has_no_problems(self):
        files = sorted(p for p in MODELS_DIR.glob("*.json") if p.name != "template.json")
        self.assertTrue(files)
        for path in files:
            with self.subTest(model=path.name):
                problems, _notes = paper_models.check_file(self.vocab, path, self.schema)
                self.assertEqual(problems, [])


class TestLineEnds(PaperModelTestCase):
    """A model file is written with LF line ends."""

    def test_crlf_line_ends_are_a_problem(self):
        model = _filled_entry(self.vocab)
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.json"
            path.write_bytes(json.dumps(model, indent=2).replace("\n", "\r\n").encode("utf-8"))
            problems, _ = paper_models.check_file(self.vocab, path, self.schema)
        self.assertTrue(any("CRLF" in p for p in problems), problems)

    def test_lf_line_ends_are_accepted(self):
        problems, _ = self.check(_filled_entry(self.vocab))
        self.assertFalse(any("CRLF" in p for p in problems), problems)


if __name__ == "__main__":
    unittest.main()
