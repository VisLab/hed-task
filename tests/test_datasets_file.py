"""Tests of data/datasets.json and its schema, data/schemas/datasets.schema.json.

The fixture tests/fixtures/datasets_examples.json holds the examples of the conversion plan.
The vocabulary checks (game types and combinations) are done here against
data/task_game_defs.json rather than by enums copied into the schema.
"""

import copy
import json
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "datasets_examples.json"
DATASETS_FILE = DATA_DIR / "datasets.json"


def vocabulary(game_defs: dict) -> tuple[set[str], set[str]]:
    """Return the game types and the combination words of the game vocabulary.

    Parameters:
        game_defs: The contents of data/task_game_defs.json.

    Returns:
        The set of game types and the set of combination words (`how`).
    """
    return {g["game_type"] for g in game_defs["game_types"]}, {c["how"] for c in game_defs["combinations"]}


def problems(data: dict, game_defs: dict) -> list[str]:
    """Check what the schema cannot: vocabulary, names, and unique ids.

    Parameters:
        data: The contents of a datasets file.
        game_defs: The contents of data/task_game_defs.json.

    Returns:
        One message per problem; empty when there is none.
    """
    game_types, hows = vocabulary(game_defs)
    found = []
    seen_ids: dict[str, str] = {}
    seen_repository_ids: dict[tuple[str, str], str] = {}
    for entry in data["datasets"]:
        did = entry["dataset_id"]
        if did in seen_ids:
            found.append(f"{did}: dataset_id is used by more than one entry")
        seen_ids[did] = did
        for item in entry["ids"]:
            key = (item["repository"], item["id"])
            if key in seen_repository_ids and seen_repository_ids[key] != did:
                found.append(f"{did}: id {key[0]} {key[1]} also belongs to {seen_repository_ids[key]}")
            elif key in seen_repository_ids:
                found.append(f"{did}: id {key[0]} {key[1]} is listed twice")
            seen_repository_ids[key] = did
        names = {n["name"] for n in entry["author_task_names"]}
        for i, task in enumerate(entry["tasks"]):
            where = f"{did} task {i + 1}"
            if task["game_type"] is not None and task["game_type"] not in game_types:
                found.append(f"{where}: game type {task['game_type']} is not in the vocabulary")
            for combined in task.get("combined_with", []):
                if combined["game_type"] not in game_types:
                    found.append(f"{where}: combined game type {combined['game_type']} is not in the vocabulary")
                if combined["how"] not in hows:
                    found.append(f"{where}: how {combined['how']} is not a combination of the vocabulary")
            for name in task.get("author_task_names", []):
                if name not in names:
                    found.append(f"{where}: task name {name} is not in the entry's author_task_names")
            if task["read_from"] not in data["sources"]:
                found.append(f"{where}: read_from {task['read_from']} is not in sources")
    return found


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
        self.assertEqual(problems(self.fixture, self.game_defs), [])

    def test_game_type_not_in_vocabulary(self):
        data = self.changed("hedds_affective_bcmi_calibration", lambda e: e["tasks"][0].update(game_type="listen"))
        self.assertTrue(any("game type listen" in p for p in problems(data, self.game_defs)))

    def test_combined_game_type_not_in_vocabulary(self):
        data = self.changed(
            "hedds_electrode_walking_study", lambda e: e["tasks"][2]["combined_with"][0].update(game_type="walk")
        )
        self.assertTrue(any("combined game type walk" in p for p in problems(data, self.game_defs)))

    def test_how_not_in_vocabulary(self):
        data = self.changed(
            "hedds_electrode_walking_study", lambda e: e["tasks"][2]["combined_with"][0].update(how="meanwhile")
        )
        self.assertTrue(any("how meanwhile" in p for p in problems(data, self.game_defs)))

    def test_found_in_not_in_list(self):
        data = self.changed("hedds_pursue_p300_visual_oddball", lambda e: e["author_task_names"][0].update(found_in="paper"))
        self.assertTrue(self.schema_errors(data))

    def test_task_name_not_in_entry(self):
        data = self.changed(
            "hedds_exploring_electrophysiology_parkinson", lambda e: e["tasks"][0].update(author_task_names=["run7"])
        )
        self.assertTrue(any("task name run7" in p for p in problems(data, self.game_defs)))

    def test_duplicate_dataset_id(self):
        data = self.changed(
            "hedds_affective_bcmi_calibration", lambda e: e.update(dataset_id="hedds_ofner_2017_motor_imagery")
        )
        self.assertTrue(any("used by more than one entry" in p for p in problems(data, self.game_defs)))

    def test_id_in_two_entries(self):
        def change(e):
            e["ids"].append({"repository": "NEMAR", "id": "nm000173", "name": None, "doi": None})

        data = self.changed("hedds_affective_bcmi_calibration", change)
        self.assertTrue(any("id NEMAR nm000173 also belongs to" in p for p in problems(data, self.game_defs)))

    def test_read_from_not_in_sources(self):
        data = self.changed("hedds_ofner_2017_motor_imagery", lambda e: e["tasks"][0].update(read_from="somewhere"))
        self.assertTrue(any("read_from somewhere" in p for p in problems(data, self.game_defs)))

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
        self.assertEqual(problems(self.data, self.game_defs)[:10], [])

    def test_file_is_ascii_outside_names_and_authors(self):
        """Only dataset titles (the `name` of an id) may hold non-ASCII characters."""
        data = copy.deepcopy(self.data)
        for entry in data["datasets"]:
            for item in entry["ids"]:
                item["name"] = None
        text = json.dumps(data, ensure_ascii=False)
        self.assertEqual([c for c in text if ord(c) > 127], [])


if __name__ == "__main__":
    unittest.main()
