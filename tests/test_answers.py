"""Tests of the list of answers: the vocabulary, the two checkers, the game key and the pages."""

import copy
import json
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import jsonschema  # noqa: E402

import generate_docs  # noqa: E402
import paper_models  # noqa: E402
from generators import paper_pages, task_pages, vocabulary_pages  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
PASSIVE = "hedtsk_affective_picture_viewing"  # experience_passively, asks for no answer
FLANKER = "hedtsk_eriksen_flanker"  # respond_to_rule
INTEROCEPTIVE = "hedtsk_interoceptive_detection"
METAMEMORY = "hedtsk_metamemory_judgment"


def catalog_answer(label="game_answer", form="categories", when="answer_each_item", told="told_in_advance", **more):
    """Return one line of a catalog record's `answers`."""
    return {label: form, "when": when, "told": told, **more}


def paper_answer(label="game_answer", form="categories", options="2", when="answer_each_item", told="told_in_advance"):
    """Return one line of a paper model's `answers`, every part assumed."""
    values = {label: form, "options": options, "when": when, "told": told}
    return {**{key: paper_models._answer(v, "assumed" if v else "") for key, v in values.items()}, "note": ""}


# Lines whose keys are not of the decided shape: one label as a key, the form as its value.
REST = {"when": "answer_each_item", "told": "told_in_advance"}
BAD_SHAPES = {
    "the old keys": {"answer": "main_answer", "form": "categories", **REST},
    "the key answer beside a label": {"game_answer": "categories", "answer": "game_answer", **REST},
    "the key form beside a label": {"game_answer": "categories", "form": "categories", **REST},
    "no label": dict(REST),
    "two labels": {"game_answer": "categories", "own_state": "categories", **REST},
    "the old label": {"main_answer": "categories", **REST},
}


class TestVocabulary(unittest.TestCase):
    """The `answers` section of data/task_game_defs.json."""

    @classmethod
    def setUpClass(cls):
        cls.games = load_json(DATA_DIR / "task_game_defs.json")
        cls.schema = load_json(DATA_DIR / "schemas" / "task_game_defs.schema.json")

    def test_the_section_matches_its_schema(self):
        jsonschema.Draft7Validator(self.schema).validate(self.games)
        self.assertEqual([p["part"] for p in self.games["answers"]["parts"]], list(paper_models.ANSWER_PARTS))

    def test_the_schema_refuses_an_unknown_key_and_a_missing_section(self):
        for change in (lambda g: g["answers"].update(extra=1), lambda g: g.pop("answers")):
            games = copy.deepcopy(self.games)
            change(games)
            self.assertFalse(jsonschema.Draft7Validator(self.schema).is_valid(games))

    def test_the_schemas_name_the_labels_of_the_vocabulary(self):
        labels = [v["value"] for v in self.games["answers"]["parts"][0]["values"]]
        self.assertEqual(labels[0], paper_models.GAME_ANSWER)
        for name, definition in (("task_details", "answers"), ("paper_task_model", "asked_answer")):
            with self.subTest(schema=name):
                line = load_json(DATA_DIR / "schemas" / f"{name}.schema.json")["definitions"][definition]
                line = line.get("items", line)
                self.assertEqual([key for key in line["properties"] if key not in (*paper_models.ANSWER_KEYS, "note")], labels)
                self.assertEqual([case["required"] for case in line["oneOf"]], [[label] for label in labels])

    def test_every_game_type_is_named_once_under_game_answer(self):
        who = self.games["answers"]["game_answer"]
        named = [*who["always"], *(case["game_type"] for case in who["sometimes"]), *who["never"]]
        self.assertEqual(len(named), 18)
        self.assertEqual(sorted(named), sorted(g["game_type"] for g in self.games["game_types"]))

    def test_four_names_are_flagged(self):
        rules = {r["rule"] for g in self.games["game_types"] for r in g["rules"] if r.get("replaced_by_answers")}
        settings = {s["setting"] for s in self.games["settings"] if s.get("replaced_by_answers")}
        self.assertEqual((rules, settings), ({"report_after", "inserted_judgment", "answer_form"}, {"number_of_alternatives"}))


class TestCatalogValidator(unittest.TestCase):
    """The two tiers of src/generate_docs.py for a record that has `answers`."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = {t["hedtsk_id"]: t for t in load_json(DATA_DIR / "task_details.json")}
        cls.vocab = generate_docs.load_vocabularies(DATA_DIR, [])
        cls.process_ids = {p["process_id"] for p in load_json(DATA_DIR / "process_details.json")["processes"]}
        cls.schema = load_json(DATA_DIR / "schemas" / "task_details.schema.json")

    def one(self, hedtsk_id, answers):
        """Return a copy of a task with its first variation only, given `answers`."""
        task = copy.deepcopy(self.tasks[hedtsk_id])
        task["variants"] = task["variants"][:1]
        variation = task["variants"][0]
        variation["answers"] = answers
        for rule in self.vocab["replaced_rules"][task["game_type"]]:
            variation["rules"].pop(rule, None)
        return task, variation

    def check(self, task):
        """Return (problems, notes about the answers)."""
        problems, notes = [], []
        generate_docs.check_game_records([task], self.vocab, self.process_ids, problems, notes)
        return problems, [n for n in notes if "answer" in n]

    def test_a_filled_variation_gives_nothing(self):
        self.assertEqual(self.check(self.one(FLANKER, [catalog_answer(options=2)])[0]), ([], []))

    def test_an_unfilled_variation_gives_nothing(self):
        task, variation = self.one(FLANKER, [])
        del variation["answers"]
        self.assertEqual(self.check(task), ([], []))

    def test_a_filled_solve_problem_record_says_what_is_produced_and_has_no_answer_form(self):
        filled = [
            variation
            for task in self.tasks.values()
            if task["game_type"] == "solve_problem"
            for variation in task["variants"]
            if "answers" in variation
        ]
        self.assertTrue(filled)
        for variation in filled:
            with self.subTest(variation=variation["variant_id"]):
                self.assertIn("what_is_produced", variation["rules"])
                self.assertNotIn("answer_form", variation["rules"])

    def test_unknown_values_are_problems(self):
        for part in ("form", "when", "told"):
            with self.subTest(part=part):
                problems, _notes = self.check(self.one(FLANKER, [catalog_answer(**{part: "no_such_value"})])[0])
                self.assertTrue(any(f"unknown {part} 'no_such_value'" in p for p in problems), problems)

    def test_a_line_of_another_shape_is_a_problem(self):
        validator = jsonschema.Draft7Validator(
            {**self.schema["definitions"]["answers"], "definitions": self.schema["definitions"]}
        )
        for name, line in BAD_SHAPES.items():
            with self.subTest(shape=name):
                problems, _notes = self.check(self.one(FLANKER, [line])[0])
                self.assertTrue(any("label key" in p or "unknown key" in p for p in problems), problems)
                self.assertFalse(validator.is_valid([line]))

    def test_two_game_answers_are_accepted_and_each_needs_a_note(self):
        first, second = catalog_answer(options=9, note="Pleasantness."), catalog_answer(options=9, note="Arousal.")
        self.assertEqual(self.check(self.one(FLANKER, [first, second])[0]), ([], []))
        del second["note"]
        problems, notes = self.check(self.one(FLANKER, [first, second])[0])
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1, notes)
        self.assertIn("1 of 2 game_answer lines have no note", notes[0])

    def test_no_line_of_the_catalog_has_the_old_shape(self):
        labels = self.vocab["answers"]["label"]
        lines = [a for t in self.tasks.values() for v in t["variants"] for a in v["answers"]]
        self.assertTrue(lines)
        self.assertEqual([a for a in lines if paper_models.answer_shape_problems(a, labels)], [])
        self.assertEqual([a for a in lines if next(iter(a)) not in labels], [])

    def test_options_on_a_form_without_them_is_a_problem(self):
        problems, _notes = self.check(self.one(FLANKER, [catalog_answer(form="number", options=3)])[0])
        self.assertTrue(any("gives options" in p for p in problems), problems)

    def test_conventions_are_notes(self):
        line = catalog_answer()
        cases = [
            (FLANKER, [line, line], "2 of 2 game_answer lines have no note"),
            (FLANKER, [], "no game_answer is listed"),
            (PASSIVE, [line], "has none"),
            (INTEROCEPTIVE, [], "the rule answer_asked is 'count'"),
        ]
        for hedtsk_id, answers, text in cases:
            with self.subTest(text=text):
                problems, notes = self.check(self.one(hedtsk_id, answers)[0])
                self.assertEqual(problems, [])
                self.assertEqual(len(notes), 1, notes)
                self.assertIn(text, notes[0])

    def test_a_game_answer_beside_answer_asked_none_is_a_note(self):
        task, variation = self.one(INTEROCEPTIVE, [catalog_answer()])
        variation["rules"]["answer_asked"] = "none"
        problems, notes = self.check(task)
        self.assertEqual(problems, [])
        self.assertTrue(any("game_answer is listed, but the rule answer_asked is 'none'" in n for n in notes), notes)

    def test_a_replaced_rule_still_answered_is_a_note_and_left_out_is_not(self):
        task, variation = self.one(PASSIVE, [])
        self.assertEqual(self.check(task), ([], []))
        variation["rules"]["report_after"] = "none"
        problems, notes = self.check(task)
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1, notes)
        self.assertIn("rule report_after is still answered", notes[0])

    def test_the_replaced_setting_beside_a_game_answer_is_a_note(self):
        task, variation = self.one(FLANKER, [catalog_answer()])
        variation["settings"] = ["number_of_alternatives"]
        problems, notes = self.check(task)
        self.assertEqual(problems, [])
        self.assertTrue(any("setting number_of_alternatives" in n for n in notes), notes)

    def test_the_schema_checks_the_other_keys_of_a_line(self):
        validator = jsonschema.Draft7Validator(
            {**self.schema["definitions"]["answers"], "definitions": self.schema["definitions"]}
        )
        self.assertTrue(validator.is_valid([catalog_answer(options=1, note="A note.")]))
        self.assertTrue(validator.is_valid([]))
        for bad in ({"options": 0}, {"options": "3"}, {"note": ""}, {"extra": "x"}):
            self.assertFalse(validator.is_valid([catalog_answer(**bad)]), bad)


class PaperTestCase(unittest.TestCase):
    """Shared setup: a filled model of the Flanker task."""

    @classmethod
    def setUpClass(cls):
        cls.vocab = paper_models.Vocabulary(DATA_DIR)
        cls.schema = load_json(DATA_DIR / "schemas" / "paper_task_model.schema.json")

    def model(self, hedtsk_id=FLANKER, answers=None):
        model = paper_models.new_model(self.vocab, hedtsk_id=hedtsk_id)
        entry = model["tasks"][0]
        entry["task_label"] = "the task"
        entry["catalog_match"]["relation"] = "base_form"
        model["sessions"][0].update({"label": "session", "order": "fixed"})
        model["sessions"][0]["parts"] = [{"what": "the task", "task_label": "the task", "catalog_task": "", "note": ""}]
        if answers is not None:
            entry["answers"] = answers
        return model, entry

    def check(self, model):
        with tempfile.TemporaryDirectory() as folder:
            path = Path(folder) / "model.json"
            path.write_text(json.dumps(model), encoding="utf-8", newline="\n")
            return paper_models.check_file(self.vocab, path, self.schema)

    def assert_problem(self, model, text):
        problems, _notes = self.check(model)
        self.assertTrue(any(text in p for p in problems), problems)


class TestPaperChecker(PaperTestCase):
    """The checker on files of both template versions."""

    def unfill(self, entry):
        """Turn an entry into one of version 0.7."""
        del entry["answers"]
        for rule in self.vocab.replaced_rules[entry["game_type"]["value"]]:
            entry["rules"][rule] = paper_models._answer("none", "assumed")

    def test_a_filled_file_is_version_0_8(self):
        model, _entry = self.model(answers=[paper_answer()])
        self.assertEqual(model["template_version"], "0.8")
        self.assertEqual(self.check(model)[0], [])
        model["template_version"] = "0.7"
        self.assert_problem(model, "it must be '0.8'")

    def test_an_unfilled_file_is_version_0_7(self):
        model, entry = self.model(hedtsk_id=PASSIVE)
        self.unfill(entry)
        self.assert_problem(model, "it must be '0.7'")
        model["template_version"] = "0.7"
        self.assertEqual(self.check(model)[0], [])

    def test_a_mixed_file_is_a_problem(self):
        model, entry = self.model(answers=[paper_answer()])
        other = copy.deepcopy(entry)
        del other["answers"]
        model["tasks"].append(other)
        self.assert_problem(model, "1 of 2 task entries have the list")

    def test_a_replaced_rule_answered_is_a_problem_and_left_out_is_not(self):
        model, entry = self.model(hedtsk_id=PASSIVE, answers=[])
        self.assertEqual(self.check(model)[0], [])
        entry["rules"]["report_after"] = paper_models._answer("none", "assumed")
        self.assert_problem(model, "rule report_after is answered")

    def test_a_line_of_another_shape_is_a_problem(self):
        for name, line in BAD_SHAPES.items():
            with self.subTest(shape=name):
                parts = {key: paper_models._answer(value, "assumed") for key, value in {**line, "options": ""}.items()}
                self.assert_problem(self.model(answers=[{**parts, "note": ""}])[0], "schema, at tasks/0/answers/0")

    def test_options_must_be_digits_on_a_form_that_has_them(self):
        self.assert_problem(self.model(answers=[paper_answer(form="number", options="3")])[0], "options are given")
        self.assert_problem(self.model(answers=[paper_answer(options="three")])[0], "not a whole number")
        _problems, notes = self.check(self.model(answers=[paper_answer(options="")])[0])
        self.assertTrue(any("options is empty" in n for n in notes), notes)

    def test_a_part_is_checked_as_every_answer_is(self):
        self.assert_problem(self.model(answers=[paper_answer(form="shouting")])[0], "'shouting' is not in the vocabulary")
        self.assert_problem(self.model(answers=[paper_answer(told="")])[0], "told is not answered")
        _problems, notes = self.check(self.model(answers=[paper_answer()])[0])
        _problems, without = self.check(self.model(answers=[])[0])
        count = [int(next(n for n in ns if "still `assumed`" in n).split(": ")[1].split()[0]) for ns in (notes, without)]
        self.assertEqual(count[0] - count[1], 4)

    def test_a_nearest_part_needs_a_row_that_names_that_part(self):
        model, entry = self.model(answers=[paper_answer()])
        entry["answers"][0]["game_answer"]["fit"] = "nearest"
        row = {"part": "answer when", "proposed": "x", "description": "x", "evidence": [], "reasoning": ""}
        entry["not_in_vocabulary"] = [row]
        self.assert_problem(model, "'answer form' in its part")
        row["part"] = "rule answer_form"
        self.assert_problem(model, "'answer form' in its part")
        for part in ("answer form", "answer label"):
            row["part"] = part
            self.assertEqual(self.check(model)[0], [])

    def test_a_blank_line_is_skipped(self):
        blank = load_json(DATA_DIR / "paper_models" / "template.json")["tasks"][0]["answers"]
        model, entry = self.model(answers=blank)
        self.assertEqual(len(entry["answers"]), 1)
        self.assertEqual(paper_models.given_answers(entry), [])
        self.assertEqual(self.check(model)[0], [])

    def test_the_conventions_and_the_replaced_setting_are_notes(self):
        model, entry = self.model(answers=[paper_answer(), paper_answer()])
        entry["settings"][0].update(setting="number_of_alternatives", value="2", basis="assumed")
        problems, notes = self.check(model)
        self.assertEqual(problems, [])
        self.assertTrue(any("2 of 2 game_answer lines have no note" in n for n in notes), notes)
        self.assertTrue(any("setting number_of_alternatives is listed" in n for n in notes), notes)

    def test_a_new_entry_takes_the_answers_of_a_filled_task(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        given = paper_models.given_answers(entry)
        self.assertEqual([paper_models.answer_label(a) for a in given], ["game_answer"] * 2 + ["prediction_of_own_memory"])
        self.assertEqual(paper_models.catalog_differences(self.vocab, entry), [])


class TestGameKey(PaperTestCase):
    """Extra answers are part of the game; the game's own answers and the replaced rules are not."""

    def game(self, answers, game_type="respond_to_rule", rules=None):
        return paper_models.game_of(self.vocab, game_type, rules or {}, [], [], answers)

    def test_an_extra_answer_is_in_the_key_and_a_game_answer_is_not(self):
        extra = catalog_answer("confidence_in_own_answer", "continuous")
        key = paper_models.game_key(self.vocab, self.game([catalog_answer(), extra]))
        self.assertEqual(key, "respond_to_rule & confidence_in_own_answer(answer_each_item)")
        for answers in (None, [], [catalog_answer()], [catalog_answer(), catalog_answer(form="number")]):
            self.assertEqual(paper_models.game_key(self.vocab, self.game(answers)), "respond_to_rule")

    def test_a_replaced_rule_is_not_in_the_game(self):
        game = self.game(None, "experience_passively", {"report_after": "none"})
        self.assertNotIn("report_after", game["rules"])
        self.assertEqual(paper_models.game_key(self.vocab, game), "experience_passively")

    def test_an_unfilled_record_is_not_compared_on_extra_answers(self):
        extra = catalog_answer("confidence_in_own_answer", "continuous")
        filled = self.game([catalog_answer(), extra])
        self.assertEqual(paper_models.game_differences(filled, self.game(None)), [])
        differences = paper_models.game_differences(filled, self.game([catalog_answer()]))
        self.assertEqual(len(differences), 1)
        self.assertTrue(differences[0].startswith("extra_answers"))

    def test_an_unknown_label_matches_one_answer(self):
        both = [("expectation", "answer_later"), ("own_state", "answer_later")]
        unknown = [(paper_models.UNKNOWN, "answer_later"), ("expectation", "answer_later")]
        self.assertEqual(paper_models.unmatched_answers(unknown, both), ([], []))
        self.assertEqual(paper_models.unmatched_answers(unknown[:1], both), ([], [("own_state", "answer_later")]))

    def test_two_scales_of_one_extra_answer_are_one_kind_of_answer(self):
        valence = catalog_answer("own_state", "ordered_scale", options=9, note="Valence.")
        arousal = catalog_answer("own_state", "ordered_scale", options=9, note="Arousal.")
        later = catalog_answer("own_state", "ordered_scale", when="answer_later")
        self.assertEqual(paper_models.extra_answers([valence, arousal]), [("own_state", "answer_each_item")])
        self.assertEqual(len(paper_models.extra_answers([valence, later])), 2)
        self.assertEqual(paper_models.extra_answers([catalog_answer()]), [])

    def test_records_with_one_and_two_game_answers_are_compared_line_for_line(self):
        one, other = catalog_answer(options=2), catalog_answer(form="number")
        line = ("number", "", "answer_each_item", "told_in_advance")
        self.assertEqual(paper_models.unmatched_game_answers([one], [one, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_answers([other, one], [one]), ([line], []))
        self.assertEqual(paper_models.unmatched_game_answers([other, one], [one, other]), ([], []))
        self.assertEqual(paper_models.unmatched_game_answers([catalog_answer()], [one, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_answers([one], []), ([("categories", "2", *line[2:])], []))
        self.assertEqual(paper_models.unmatched_game_answers([one], None), ([], []))
        self.assertEqual(paper_models.game_answer_differences([one], [one, other]), {})
        # one line on each side is compared part by part
        self.assertEqual(paper_models.unmatched_game_answers([one], [other]), ([], []))
        self.assertEqual(paper_models.game_answer_differences([one], [other]), {"form": ("categories", "number")})
        # equal lines count each time: one rating is not two ratings of the same form
        self.assertEqual(paper_models.unmatched_game_answers([other], [other, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_answers([other, other], [other, other]), ([], []))
        self.assertEqual(paper_models.game_answer_differences([one], [other, other]), {})

    def test_an_extra_answer_decides_the_relation_and_a_game_answer_does_not(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        recognized = entry["answers"].pop(1)
        differences = paper_models.catalog_differences(self.vocab, entry)
        missing = "game_answer categories(answer_later, told_in_advance): not asked, catalog 'asked'"
        self.assertEqual(differences, [missing])
        self.assertFalse(paper_models.decides_relation(differences[0]))
        entry["answers"] = [recognized]
        extra = paper_models.catalog_differences(self.vocab, entry)[1]
        self.assertTrue(extra.startswith("extra_answer prediction_of_own_memory(answer_later): not asked"))
        self.assertTrue(paper_models.decides_relation(extra))
        del entry["answers"]
        self.assertEqual(paper_models.catalog_differences(self.vocab, entry), [])


class TestPages(PaperTestCase):
    """An answer on a page of each generator."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.game_defs = load_json(DATA_DIR / "task_game_defs.json")

    def test_the_vocabulary_page_has_a_section(self):
        page = vocabulary_pages._vocabulary(self.game_defs, load_json(DATA_DIR / "task_facet_defs.json")["facets"])
        section = page.split("## Answers\n")[1].split("\n## ")[0]
        self.assertIn('<span id="answer-form-ordered-scale"></span>`ordered_scale` | The answer is one step', section)
        self.assertIn("- Never: ", section)
        self.assertEqual(page.count("being replaced by the list of answers"), 4)
        self.assertLess(page.index("## Settings"), page.index("## Answers"))

    def test_an_answer_line_is_in_plain_words(self):
        line = task_pages._answer_line(catalog_answer(options=4))
        self.assertTrue(line.endswith(">Game answer</a>: one of 4 categories, on each item; the player is told beforehand."))
        line = task_pages._answer_line(
            catalog_answer("own_state", "ordered_scale", told="not_stated", options=7, note="Pain.")
        )
        self.assertIn("one step on a scale of 7 steps", line)
        self.assertTrue(line.endswith("is not stated. Pain."))

    def test_a_task_page_shows_the_answers_of_each_variation(self):
        names = {i: t["canonical_name"] for i, t in self.vocab.tasks.items()}
        games = task_pages._Games(self.vocab, self.game_defs, names)
        for hedtsk_id, texts in (
            (INTEROCEPTIVE, ["Confidence in own answer</a>: a place on a continuous scale", "- No answer is asked."]),
            (METAMEMORY, ["Prediction of own memory</a>: a number, asked later"]),
        ):
            task = self.vocab.tasks[hedtsk_id]
            page = task_pages._variations_section(task, task["variants"], {}, {}, names, games)
            page += task_pages._task_section(task, task["variants"], task_pages._Questions(self.game_defs), names, games)
            for text in texts:
                self.assertIn(text, page)
            self.assertNotIn("Inserted judgment", page)

    def test_a_paper_page_shows_an_answer_and_marks_a_difference(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        entry["answers"][0]["game_answer"]["value"] = "number"
        rating = entry["answers"].pop()
        entry["answers"].append({"own_state": rating.pop("prediction_of_own_memory"), **rating})
        table = paper_pages._game_table(entry, self.vocab.catalog_form(METAMEMORY), self.game_defs, {})
        rows = [line for line in table.splitlines() if line.startswith("| Answer")]
        forms = [r for r in rows if "*In what form" in r]
        self.assertEqual(["not asked (differs)" in r for r in forms], [True, False, True])
        self.assertIn(">game answer</a>: *In what form", forms[0])
        self.assertIn(">own state</a>: *In what form", forms[2])
        self.assertTrue(any(r.startswith("| Answer: prediction of own memory") for r in rows))
        self.assertTrue(any(r.startswith("| Answer: game answer, free response, answer later") for r in rows))
        self.assertTrue(any(r.startswith("| Answer 3, ") and "</a>: note |" in r for r in rows))


if __name__ == "__main__":
    unittest.main()
