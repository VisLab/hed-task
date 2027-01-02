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
import phase_form  # noqa: E402
from generators import paper_pages, phase_form_pages, vocabulary_pages  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
PASSIVE = "hedtsk_affective_picture_viewing"  # experience_passively, asks for no answer
FLANKER = "hedtsk_eriksen_flanker"  # respond_based_on_rules
INTEROCEPTIVE = "hedtsk_interoceptive_detection"
METAMEMORY = "hedtsk_metamemory_judgment"
TOWER = "hedtsk_tower"  # solve_puzzle


def catalog_answer(label="game_response", form="categories", when="respond_each_item", told="told_in_advance", **more):
    """Return one line of a catalog record's `responses`."""
    return {label: form, "when": when, "told": told, **more}


def paper_answer(label="game_response", form="categories", options="2", when="respond_each_item", told="told_in_advance"):
    """Return one line of a paper model's `responses`, every part assumed."""
    values = {label: form, "options": options, "when": when, "told": told}
    return {**{key: paper_models._answer(v, "assumed" if v else "") for key, v in values.items()}, "note": ""}


# Lines whose keys are not of the decided shape: one label as a key, the form as its value.
REST = {"when": "respond_each_item", "told": "told_in_advance"}
BAD_SHAPES = {
    "the old keys": {"answer": "main_answer", "form": "categories", **REST},
    "the key answer beside a label": {"game_response": "categories", "answer": "game_response", **REST},
    "the key form beside a label": {"game_response": "categories", "form": "categories", **REST},
    "no label": dict(REST),
    "two labels": {"game_response": "categories", "own_state": "categories", **REST},
    "the old label": {"main_answer": "categories", **REST},
}


class TestVocabulary(unittest.TestCase):
    """The `responses` section of data/task_game_defs.json."""

    @classmethod
    def setUpClass(cls):
        cls.games = load_json(DATA_DIR / "task_game_defs.json")
        cls.schema = load_json(DATA_DIR / "schemas" / "task_game_defs.schema.json")

    def test_the_section_matches_its_schema(self):
        jsonschema.Draft7Validator(self.schema).validate(self.games)
        self.assertEqual([p["part"] for p in self.games["responses"]["parts"]], list(paper_models.ANSWER_PARTS))

    def test_the_schema_refuses_an_unknown_key_and_a_missing_section(self):
        for change in (lambda g: g["responses"].update(extra=1), lambda g: g.pop("responses")):
            games = copy.deepcopy(self.games)
            change(games)
            self.assertFalse(jsonschema.Draft7Validator(self.schema).is_valid(games))

    def test_the_schemas_name_the_labels_of_the_vocabulary(self):
        labels = [v["value"] for v in self.games["responses"]["parts"][0]["values"]]
        self.assertEqual(labels[0], paper_models.GAME_ANSWER)
        for name, definition in (("task_details", "responses"), ("paper_task_model", "asked_response")):
            with self.subTest(schema=name):
                line = load_json(DATA_DIR / "schemas" / f"{name}.schema.json")["definitions"][definition]
                line = line.get("items", line)
                self.assertEqual([key for key in line["properties"] if key not in (*paper_models.ANSWER_KEYS, "note")], labels)
                self.assertEqual([case["required"] for case in line["oneOf"]], [[label] for label in labels])

    def test_every_game_type_is_named_once_under_game_response(self):
        who = self.games["responses"]["game_response"]
        named = [*who["always"], *(case["game_type"] for case in who["sometimes"]), *who["never"]]
        self.assertEqual(len(named), 20)
        self.assertEqual(sorted(named), sorted(g["game_type"] for g in self.games["game_types"]))

    def test_the_names_the_list_replaced_are_not_in_the_vocabulary(self):
        rules = {r["rule"]: r for g in self.games["game_types"] for r in g["rules"]}
        self.assertEqual({"report_after", "inserted_judgment", "answer_form"} & set(rules), set())
        self.assertNotIn("surprise", [v["value"] for v in rules["retention_interval"]["values"]])
        settings = {s["setting"] for s in self.games["settings"]}
        self.assertNotIn("number_of_alternatives", settings)
        self.assertIn("number_of_actions", settings)


class TestCatalogValidator(unittest.TestCase):
    """The two tiers of src/generate_docs.py for a record that has `responses`."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = {t["hedtsk_id"]: t for t in load_json(DATA_DIR / "task_details.json")}
        cls.vocab = generate_docs.load_vocabularies(DATA_DIR, [])
        cls.process_ids = {p["process_id"] for p in load_json(DATA_DIR / "process_details.json")["processes"]}
        cls.schema = load_json(DATA_DIR / "schemas" / "task_details.schema.json")

    def one(self, hedtsk_id, answers):
        """Return a copy of a task with its first variation only, given `responses`."""
        task = copy.deepcopy(self.tasks[hedtsk_id])
        task["variants"] = task["variants"][:1]
        variation = task["variants"][0]
        variation["responses"] = answers
        return task, variation

    def check(self, task):
        """Return (problems, notes about the answers)."""
        problems, notes = [], []
        generate_docs.check_game_records([task], self.vocab, self.process_ids, problems, notes)
        return problems, [n for n in notes if "response" in n]

    def test_a_filled_variation_gives_nothing(self):
        self.assertEqual(self.check(self.one(FLANKER, [catalog_answer(options=2)])[0]), ([], []))

    def test_a_variation_without_answers_is_a_problem(self):
        task, variation = self.one(PASSIVE, [])
        validator = jsonschema.Draft7Validator(
            {**self.schema["definitions"]["variant"], "definitions": self.schema["definitions"]}
        )
        self.assertEqual(self.check(task), ([], []))
        self.assertTrue(validator.is_valid(variation))
        del variation["responses"]
        problems, _notes = self.check(task)
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("responses is missing", problems[0])
        self.assertFalse(validator.is_valid(variation))

    def test_unknown_values_are_problems(self):
        for part in ("form", "when", "told"):
            with self.subTest(part=part):
                problems, _notes = self.check(self.one(FLANKER, [catalog_answer(**{part: "no_such_value"})])[0])
                self.assertTrue(any(f"unknown {part} 'no_such_value'" in p for p in problems), problems)

    def test_a_line_of_another_shape_is_a_problem(self):
        validator = jsonschema.Draft7Validator(
            {**self.schema["definitions"]["responses"], "definitions": self.schema["definitions"]}
        )
        for name, line in BAD_SHAPES.items():
            with self.subTest(shape=name):
                problems, _notes = self.check(self.one(FLANKER, [line])[0])
                self.assertTrue(any("label key" in p or "unknown key" in p for p in problems), problems)
                self.assertFalse(validator.is_valid([line]))

    def test_two_game_responses_are_accepted_and_each_needs_a_note(self):
        first, second = catalog_answer(options=9, note="Pleasantness."), catalog_answer(options=9, note="Arousal.")
        self.assertEqual(self.check(self.one(FLANKER, [first, second])[0]), ([], []))
        del second["note"]
        problems, notes = self.check(self.one(FLANKER, [first, second])[0])
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1, notes)
        self.assertIn("1 of 2 game_response lines have no note", notes[0])

    def test_no_line_of_the_catalog_has_the_old_shape(self):
        labels = self.vocab["responses"]["label"]
        lines = [a for t in self.tasks.values() for v in t["variants"] for a in v["responses"]]
        self.assertTrue(lines)
        self.assertEqual([a for a in lines if paper_models.answer_shape_problems(a, labels)], [])
        self.assertEqual([a for a in lines if next(iter(a)) not in labels], [])

    def test_options_on_a_form_without_them_is_a_problem(self):
        problems, _notes = self.check(self.one(FLANKER, [catalog_answer(form="number", options=3)])[0])
        self.assertTrue(any("gives options" in p for p in problems), problems)

    def test_conventions_are_notes(self):
        line = catalog_answer()
        cases = [
            (FLANKER, [line, line], "2 of 2 game_response lines have no note"),
            (FLANKER, [], "no game_response is listed"),
            (PASSIVE, [line], "has none"),
            (INTEROCEPTIVE, [], "the rule response_asked is 'count'"),
        ]
        for hedtsk_id, answers, text in cases:
            with self.subTest(text=text):
                problems, notes = self.check(self.one(hedtsk_id, answers)[0])
                self.assertEqual(problems, [])
                self.assertEqual(len(notes), 1, notes)
                self.assertIn(text, notes[0])

    def test_a_game_response_beside_response_asked_none_is_a_note(self):
        task, variation = self.one(INTEROCEPTIVE, [catalog_answer()])
        variation["rules"]["response_asked"] = "none"
        problems, notes = self.check(task)
        self.assertEqual(problems, [])
        self.assertTrue(any("game_response is listed, but the rule response_asked is 'none'" in n for n in notes), notes)

    def test_a_name_the_list_replaced_is_a_problem(self):
        for hedtsk_id, rule, value, text in (
            (PASSIVE, "report_after", "none", "rule 'report_after' does not belong"),
            (METAMEMORY, "inserted_judgment", "none", "rule 'inserted_judgment' does not belong"),
            (METAMEMORY, "retention_interval", "surprise", "unknown value 'surprise'"),
            (TOWER, "answer_form", "single_answer", "rule 'answer_form' does not belong"),
        ):
            with self.subTest(rule=rule):
                task, variation = self.one(hedtsk_id, [])
                variation["rules"][rule] = value
                problems, _notes = self.check(task)
                self.assertEqual(len(problems), 1, problems)
                self.assertIn(text, problems[0])
        task, variation = self.one(FLANKER, [catalog_answer()])
        variation["settings"] = ["number_of_alternatives"]
        self.assertIn("unknown setting 'number_of_alternatives'", self.check(task)[0][0])

    def test_the_schema_checks_the_other_keys_of_a_line(self):
        validator = jsonschema.Draft7Validator(
            {**self.schema["definitions"]["responses"], "definitions": self.schema["definitions"]}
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
            entry["responses"] = answers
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
    """The checker on the list of answers and on the rows of not_in_vocabulary."""

    def test_only_the_present_version_is_accepted(self):
        model, _entry = self.model(answers=[paper_answer()])
        self.assertEqual(model["template_version"], "0.10")
        self.assertEqual(self.check(model)[0], [])
        for version in ("0.8", "0.9"):
            model["template_version"] = version
            self.assert_problem(model, "it must be '0.10'")

    def test_an_entry_without_answers_is_a_problem(self):
        model, entry = self.model(hedtsk_id=PASSIVE, answers=[])
        self.assertEqual(self.check(model)[0], [])
        del entry["responses"]
        self.assert_problem(model, "'responses' is a required property")
        problems, _notes = paper_models.check_entry(self.vocab, entry, "the task", {})
        self.assertEqual(len(problems), 1, problems)
        self.assertIn("responses is missing", problems[0])

    def test_a_name_the_list_replaced_is_a_problem_or_unknown(self):
        model, entry = self.model(hedtsk_id=PASSIVE, answers=[])
        entry["rules"]["report_after"] = paper_models._answer("none", "assumed")
        self.assert_problem(model, "'report_after' is not a rule of experience_passively")
        del entry["rules"]["report_after"]
        entry["settings"][0].update(setting="number_of_alternatives", value="2", basis="assumed")
        problems, notes = self.check(model)
        self.assertEqual(problems, [])
        self.assertTrue(any("setting 'number_of_alternatives' is not in the vocabulary" in n for n in notes), notes)

    def gap_row(self, part, name):
        return {"part": part, "name": name, "proposed": "x", "description": "x", "evidence": [], "reasoning": ""}

    def test_a_gap_row_names_a_part_of_the_closed_list_and_a_slug(self):
        properties = self.schema["definitions"]["task"]["properties"]["not_in_vocabulary"]["items"]["properties"]
        self.assertEqual(properties["part"]["enum"], ["", *paper_models.GAP_PARTS])
        model, entry = self.model(answers=[paper_answer()])
        for part, name in (("rule cue", ""), ("cue", "cue"), ("rule", "a new rule")):
            with self.subTest(part=part, name=name):
                row = self.gap_row(part, name)
                entry["not_in_vocabulary"] = [row]
                self.assert_problem(model, "schema, at tasks/0/not_in_vocabulary/0")
                problems = []
                paper_models._check_gap_row(self.vocab, "respond_based_on_rules", row, "the task", problems, [])
                self.assertEqual(len(problems), 1, problems)

    def test_a_gap_name_the_vocabulary_lacks_is_a_note(self):
        model, entry = self.model(answers=[paper_answer()])
        for part, name, noted in (
            ("rule", "cue", False),
            ("rule", "movement", True),  # a rule of another game type
            ("setting", "no_such_setting", True),
            ("response", "when", False),
            ("phases", "", False),
            ("facet", "", True),
        ):
            with self.subTest(part=part, name=name):
                entry["not_in_vocabulary"] = [self.gap_row(part, name)]
                problems, notes = self.check(model)
                self.assertEqual(problems, [])
                self.assertEqual(any("not_in_vocabulary name" in n for n in notes), noted, notes)

    def test_a_line_of_another_shape_is_a_problem(self):
        for name, line in BAD_SHAPES.items():
            with self.subTest(shape=name):
                parts = {key: paper_models._answer(value, "assumed") for key, value in {**line, "options": ""}.items()}
                self.assert_problem(self.model(answers=[{**parts, "note": ""}])[0], "schema, at tasks/0/responses/0")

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
        entry["responses"][0]["game_response"]["fit"] = "nearest"
        for part, name in (("response", "when"), ("rule", "form")):
            entry["not_in_vocabulary"] = [self.gap_row(part, name)]
            self.assert_problem(model, "part 'response', name 'form'")
        for name in ("form", "label"):
            entry["not_in_vocabulary"] = [self.gap_row("response", name)]
            self.assertEqual(self.check(model)[0], [])

    def test_a_blank_line_is_skipped(self):
        blank = load_json(DATA_DIR / "paper_models" / "template.json")["tasks"][0]["responses"]
        model, entry = self.model(answers=blank)
        self.assertEqual(len(entry["responses"]), 1)
        self.assertEqual(paper_models.given_answers(entry), [])
        self.assertEqual(self.check(model)[0], [])

    def test_the_conventions_are_notes(self):
        model, _entry = self.model(answers=[paper_answer(), paper_answer()])
        problems, notes = self.check(model)
        self.assertEqual(problems, [])
        self.assertTrue(any("2 of 2 game_response lines have no note" in n for n in notes), notes)

    def test_a_new_entry_takes_the_answers_of_a_filled_task(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        given = paper_models.given_answers(entry)
        self.assertEqual([paper_models.answer_label(a) for a in given], ["game_response"] * 2 + ["prediction_of_own_memory"])
        self.assertEqual(paper_models.catalog_differences(self.vocab, entry), [])


class TestGameKey(PaperTestCase):
    """Extra answers are part of the game; the game's own answers are not."""

    def game(self, answers, game_type="respond_based_on_rules", rules=None):
        return paper_models.game_of(self.vocab, game_type, rules or {}, [], [], answers)

    def test_an_extra_response_is_in_the_key_and_a_game_response_is_not(self):
        extra = catalog_answer("confidence_in_own_response", "continuous")
        key = paper_models.game_key(self.vocab, self.game([catalog_answer(), extra]))
        self.assertEqual(key, "respond_based_on_rules & confidence_in_own_response(respond_each_item)")
        for answers in (None, [], [catalog_answer()], [catalog_answer(), catalog_answer(form="number")]):
            self.assertEqual(paper_models.game_key(self.vocab, self.game(answers)), "respond_based_on_rules")

    def test_a_base_form_with_no_list_is_not_compared_on_extra_responses(self):
        extra = catalog_answer("confidence_in_own_response", "continuous")
        game = self.game([catalog_answer(), extra])
        self.assertEqual(paper_models.game_differences(game, self.game(None)), [])
        differences = paper_models.game_differences(game, self.game([catalog_answer()]))
        self.assertEqual(len(differences), 1)
        self.assertTrue(differences[0].startswith("extra_responses"))

    def test_an_unknown_label_matches_one_answer(self):
        both = [("expectation", "respond_later"), ("own_state", "respond_later")]
        unknown = [(paper_models.UNKNOWN, "respond_later"), ("expectation", "respond_later")]
        self.assertEqual(paper_models.unmatched_answers(unknown, both), ([], []))
        self.assertEqual(paper_models.unmatched_answers(unknown[:1], both), ([], [("own_state", "respond_later")]))

    def test_two_scales_of_one_extra_response_are_one_kind_of_answer(self):
        valence = catalog_answer("own_state", "ordered_scale", options=9, note="Valence.")
        arousal = catalog_answer("own_state", "ordered_scale", options=9, note="Arousal.")
        later = catalog_answer("own_state", "ordered_scale", when="respond_later")
        self.assertEqual(paper_models.extra_responses([valence, arousal]), [("own_state", "respond_each_item")])
        self.assertEqual(len(paper_models.extra_responses([valence, later])), 2)
        self.assertEqual(paper_models.extra_responses([catalog_answer()]), [])

    def test_records_with_one_and_two_game_responses_are_compared_line_for_line(self):
        one, other = catalog_answer(options=2), catalog_answer(form="number")
        line = ("number", "", "respond_each_item", "told_in_advance")
        self.assertEqual(paper_models.unmatched_game_responses([one], [one, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_responses([other, one], [one]), ([line], []))
        self.assertEqual(paper_models.unmatched_game_responses([other, one], [one, other]), ([], []))
        self.assertEqual(paper_models.unmatched_game_responses([catalog_answer()], [one, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_responses([one], []), ([("categories", "2", *line[2:])], []))
        self.assertEqual(paper_models.unmatched_game_responses([one], None), ([], []))
        self.assertEqual(paper_models.game_response_differences([one], [one, other]), {})
        # one line on each side is compared part by part
        self.assertEqual(paper_models.unmatched_game_responses([one], [other]), ([], []))
        self.assertEqual(paper_models.game_response_differences([one], [other]), {"form": ("categories", "number")})
        # equal lines count each time: one rating is not two ratings of the same form
        self.assertEqual(paper_models.unmatched_game_responses([other], [other, other]), ([], [line]))
        self.assertEqual(paper_models.unmatched_game_responses([other, other], [other, other]), ([], []))
        self.assertEqual(paper_models.game_response_differences([one], [other, other]), {})

    def test_an_extra_response_decides_the_relation_and_a_game_response_does_not(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        recognized = entry["responses"].pop(1)
        differences = paper_models.catalog_differences(self.vocab, entry)
        missing = "game_response categories(respond_later, told_in_advance): not asked, catalog 'asked'"
        self.assertEqual(differences, [missing])
        self.assertFalse(paper_models.decides_relation(differences[0]))
        entry["responses"] = [recognized]
        extra = paper_models.catalog_differences(self.vocab, entry)[1]
        self.assertTrue(extra.startswith("extra_response prediction_of_own_memory(respond_later): not asked"))
        self.assertTrue(paper_models.decides_relation(extra))


class TestPages(PaperTestCase):
    """An answer on a page of each generator."""

    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.game_defs = load_json(DATA_DIR / "task_game_defs.json")

    def test_the_vocabulary_page_has_a_section(self):
        page = vocabulary_pages._vocabulary(self.game_defs, load_json(DATA_DIR / "task_facet_defs.json")["facets"])
        section = page.split("## Responses\n")[1].split("\n## ")[0]
        self.assertIn('<span id="response-form-ordered-scale"></span>`ordered_scale` | The response is one step', section)
        self.assertIn("- Never: ", section)
        self.assertEqual(page.count("**What does the player produce?**"), 1)
        self.assertLess(page.index("## Settings"), page.index("## Responses"))

    def test_a_task_page_shows_the_answers_of_each_variation(self):
        # The task pages show the phase form (provisional, 2026-12-30): an answer is a line
        # under "Responds:" in the phase it is given in, its label and its form both linked.
        stored = load_json(DATA_DIR / "task_details.json")
        converter = phase_form.load(DATA_DIR)
        facets = load_json(DATA_DIR / "task_facet_defs.json")["facets"]
        phase = phase_form_pages.PhasePages(phase_form.task_files(converter, stored), self.game_defs, facets, converter.defs)
        label = '<a href="vocabulary.html#response-label-{0}">{1}</a>: <a href="vocabulary.html#response-form-{2}">{3}</a>'
        for hedtsk_id, texts in (
            (
                INTEROCEPTIVE,
                [
                    label.format("confidence-in-own-response", "confidence_in_own_response", "continuous", "continuous"),
                    "<div><b>Responds:</b> nothing</div>",
                ],
            ),
            (
                METAMEMORY,
                [
                    label.format("prediction-of-own-memory", "prediction_of_own_memory", "number", "number"),
                    '<a href="vocabulary.html#response-when-respond-later">respond_later</a>',
                ],
            ),
        ):
            page = "".join(phase.variation_section(hedtsk_id, var) for var in phase.files[hedtsk_id]["variations"])
            for text in texts:
                self.assertIn(text, page)
            self.assertNotIn("Inserted judgment", page)

    def test_a_paper_page_shows_an_answer_and_marks_a_difference(self):
        _model, entry = self.model(hedtsk_id=METAMEMORY)
        entry["responses"][0]["game_response"]["value"] = "number"
        rating = entry["responses"].pop()
        entry["responses"].append({"own_state": rating.pop("prediction_of_own_memory"), **rating})
        table = paper_pages._game_table(entry, self.vocab.catalog_form(METAMEMORY), self.game_defs, {})
        rows = [line for line in table.splitlines() if line.startswith("| Response")]
        forms = [r for r in rows if "*In what form" in r]
        self.assertEqual(["not asked (differs)" in r for r in forms], [True, False, True])
        self.assertIn(">game response</a>: *In what form", forms[0])
        self.assertIn(">own state</a>: *In what form", forms[2])
        self.assertTrue(any(r.startswith("| Response: prediction of own memory") for r in rows))
        self.assertTrue(any(r.startswith("| Response: game response, free response, respond later") for r in rows))
        self.assertTrue(any(r.startswith("| Response 3, ") and "</a>: note |" in r for r in rows))


if __name__ == "__main__":
    unittest.main()
