"""Tests of data/datasets.json and its schema, data/schemas/datasets.schema.json.

The fixture tests/fixtures/datasets_examples.json holds the examples of the conversion plan.
The checks the schema cannot make (vocabulary, names, pointers, unique ids) are
`dataset_records.problems`, which `src/generate_docs.py` runs; they are tried here on broken
copies of the fixture and run on the file itself.
"""

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import dataset_records  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "datasets_examples.json"
DATASETS_FILE = DATA_DIR / "datasets.json"


class DatasetsTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        import jsonschema

        cls.schema = load_json(DATA_DIR / "schemas" / "datasets.schema.json")
        cls.validator = jsonschema.Draft7Validator(cls.schema)
        cls.game_defs = load_json(DATA_DIR / "task_game_defs.json")
        cls.fixture = load_json(FIXTURE)

    def schema_errors(self, data: dict) -> list[str]:
        """Return the schema errors of a datasets file."""
        return [e.message for e in self.validator.iter_errors(data)]

    def changed(self, dataset_id: str, change) -> dict:
        """Return a copy of the fixture with one entry changed by a function."""
        data = copy.deepcopy(self.fixture)
        change(next(e for e in data["datasets"] if e["dataset_id"] == dataset_id))
        return data


class TestFixture(DatasetsTestCase):
    def test_fixture_matches_the_schema(self):
        self.assertEqual(self.schema_errors(self.fixture), [])

    def test_fixture_has_no_problems(self):
        self.assertEqual(dataset_records.problems(self.fixture, self.game_defs), [])

    def test_game_type_not_in_vocabulary(self):
        data = self.changed("hedds_affective_bcmi_calibration", lambda e: e["tasks"][0].update(game_type="listen"))
        self.assertTrue(any("game type listen" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_combined_game_type_not_in_vocabulary(self):
        data = self.changed(
            "hedds_electrode_walking_study", lambda e: e["tasks"][2]["combined_with"][0].update(game_type="walk")
        )
        self.assertTrue(any("combined game type walk" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_how_not_in_vocabulary(self):
        data = self.changed(
            "hedds_electrode_walking_study", lambda e: e["tasks"][2]["combined_with"][0].update(how="meanwhile")
        )
        self.assertTrue(any("how meanwhile" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_found_in_not_in_list(self):
        data = self.changed("hedds_pursue_p300_visual_oddball", lambda e: e["author_task_names"][0].update(found_in="paper"))
        self.assertTrue(self.schema_errors(data))

    def test_task_name_not_in_entry(self):
        data = self.changed(
            "hedds_exploring_electrophysiology_parkinson", lambda e: e["tasks"][0].update(author_task_names=["run7"])
        )
        self.assertTrue(any("task name run7" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_duplicate_dataset_id(self):
        data = self.changed(
            "hedds_affective_bcmi_calibration", lambda e: e.update(dataset_id="hedds_ofner_2017_motor_imagery")
        )
        self.assertTrue(any("used by more than one entry" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_id_in_two_entries(self):
        def change(e):
            e["ids"].append({"repository": "NEMAR", "id": "nm000173", "name": None, "doi": None})

        data = self.changed("hedds_affective_bcmi_calibration", change)
        self.assertTrue(any("id NEMAR nm000173 also belongs to" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_same_kind_pointer_to_a_missing_task_or_model(self):
        def change(e):
            e["tasks"][0]["same_kind_as"] = {"hedtsk_id": "hedtsk_nothing", "paper_model": "nobody_1999_nothing"}

        data = self.changed("hedds_same_kind_example", change)
        self.assertEqual(dataset_records.problems(data, self.game_defs), [])  # not checked without the sets
        found = dataset_records.problems(data, self.game_defs, catalog_ids={"hedtsk_rest"}, model_stems={"smith_2020_a"})
        self.assertTrue(any("catalog task hedtsk_nothing" in p for p in found))
        self.assertTrue(any("paper model nobody_1999_nothing" in p for p in found))

    def test_dataset_named_by_a_model_but_not_in_the_file(self):
        claims = {"on999999": {None: {"paper_model": "smith_2020_a"}}}
        found = dataset_records.problems(self.fixture, self.game_defs, claims=claims)
        self.assertTrue(any("on999999: a paper model names the dataset (smith_2020_a)" in p for p in found))

    def test_ascii_outside_names(self):
        data = self.changed(
            "hedds_ofner_2017_motor_imagery", lambda e: e["tasks"][0].update(does="Moves an arm \u2192 and rests.")
        )
        self.assertTrue(any("non-ASCII U+2192" in p for p in dataset_records.ascii_problems(data)))

    def test_a_letter_in_a_name_is_allowed_but_a_symbol_is_not(self):
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e["ids"][0].update(name="Caf\u00e9 dataset"))
        self.assertEqual(dataset_records.ascii_problems(data), [])
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e["ids"][0].update(name="Caf\u00e9 \u2014 dataset"))
        self.assertTrue(any("the name of nm000173 has non-ASCII symbols" in p for p in dataset_records.ascii_problems(data)))

    def test_read_from_not_in_sources(self):
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e["tasks"][0].update(read_from="somewhere"))
        self.assertTrue(any("read_from somewhere" in p for p in dataset_records.problems(data, self.game_defs)))

    def test_same_kind_needs_its_pointer(self):
        data = self.changed("hedds_same_kind_example", lambda e: e["tasks"][0].pop("same_kind_as"))
        self.assertTrue(self.schema_errors(data))

    def test_pointer_only_with_same_kind(self):
        def change(e):
            e["tasks"][0]["basis"] = "first_pass"

        self.assertTrue(self.schema_errors(self.changed("hedds_same_kind_example", change)))

    def test_basis_none_has_no_game_type(self):
        data = self.changed("hedds_same_kind_example", lambda e: e["tasks"][1].update(game_type="hold_state"))
        self.assertTrue(self.schema_errors(data))

    def test_game_type_needed_unless_basis_none(self):
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e["tasks"][0].update(game_type=None))
        self.assertTrue(self.schema_errors(data))

    def test_dataset_id_shape(self):
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e.update(dataset_id="nm000173"))
        self.assertTrue(self.schema_errors(data))

    def test_paper_model_first_pass_has_the_task_shape(self):
        """The `first_pass` tasks of a paper model use the same task definition as this file."""
        paper_schema = load_json(DATA_DIR / "schemas" / "paper_task_model.schema.json")
        self.assertEqual(paper_schema["definitions"]["dataset_task"], self.schema["definitions"]["task"])


@unittest.skipUnless(DATASETS_FILE.exists(), "data/datasets.json is not written yet")
class TestDatasetsFile(DatasetsTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        cls.data = load_json(DATASETS_FILE)

    def test_file_matches_the_schema(self):
        self.assertEqual(self.schema_errors(self.data)[:5], [])

    def test_file_has_no_problems(self):
        """The checks of generate_docs, on the file itself, with the catalog and the paper models."""
        tasks = load_json(DATA_DIR / "task_details.json")
        stems = {p.stem for p in (DATA_DIR / "paper_models").glob("*.json") if p.name != "template.json"}
        found = dataset_records.problems(
            self.data,
            self.game_defs,
            catalog_ids={t["hedtsk_id"] for t in tasks},
            model_stems=stems,
            claims=dataset_records.all_claims(),
        )
        self.assertEqual(found[:10], [])

    def test_file_is_ascii_outside_names(self):
        """Only the `name` of an id (a title) may hold letters outside ASCII."""
        self.assertEqual(dataset_records.ascii_problems(self.data)[:5], [])

    def test_no_dataset_has_its_own_tasks_and_a_paper_model(self):
        """Provisional: the tasks of a dataset leave the file when a model covers it. A note in generate_docs, a test here."""
        self.assertEqual(dataset_records.covered_with_hand_tasks(self.data, dataset_records.all_claims()), [])


if __name__ == "__main__":
    unittest.main()
