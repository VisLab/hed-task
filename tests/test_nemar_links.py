"""Tests of src/build_nemar_links.py: the table that links NEMAR task labels to the task entries of paper models."""

import copy
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_nemar_links as links  # noqa: E402
import paper_models  # noqa: E402


def _row(dataset_id, label, **values):
    row = dict.fromkeys(links.COLUMNS, "")
    row.update(dataset_id=dataset_id, task_label=label, basis="none", checked="no")
    row.update(values)
    return row


def _entry(label, game_type, hedtsk_id, *dataset_tasks):
    return {
        "task_label": label,
        "game_type": {"value": game_type},
        "catalog_match": {"hedtsk_id": hedtsk_id, "hedvar_id": ""},
        "dataset_tasks": [{"dataset_id": d, "author_task_name": k, "note": ""} for d, k in dataset_tasks],
    }


def _model():
    """Return a model of one dataset with three labels: one per entry, one shared by nothing, one not modeled."""
    return {
        "paper": {
            "datasets": [
                {
                    "repository": "NEMAR",
                    "id": "on000001",
                    "url": "",
                    "tasks_not_modeled": [{"task_label": "rest", "why": "no entry"}],
                },
                {"repository": "OpenNeuro", "id": "ds000001", "url": "", "tasks_not_modeled": []},
            ]
        },
        "tasks": [
            _entry("Flanker task", "respond_to_rule", "hedtsk_eriksen_flanker", ("on000001", "flanker")),
            _entry("Go task", "respond_to_rule", "", ("on000001", "mixed")),
            _entry("Maze", "navigate", "hedtsk_maze", ("on000001", "mixed")),
            _entry("Online task", "respond_to_rule", ""),
        ],
    }


class ReshapeTest(unittest.TestCase):
    """A row of the automatic first pass becomes a row of the present columns."""

    OLD = {
        "dataset_id": "on000001", "task_label": "rest", "match_type": "task", "hedtsk_id": "hedtsk_rest",
        "hed_task_name": "Rest Task", "hed_variant_id": "", "hed_variant_name": "", "differs": "", "proposal": "",
        "confidence": "review", "evidence": "label", "notes": "auto: label matched canonical_name 'Rest'",
    }  # fmt: skip

    def test_name_match_keeps_the_catalog_task(self):
        row = links.reshape(self.OLD)
        self.assertEqual(list(row), links.COLUMNS)
        self.assertEqual((row["basis"], row["hedtsk_id"], row["openneuro_id"]), ("name_match", "hedtsk_rest", "ds000001"))
        self.assertEqual(row["notes"], "label matched canonical_name 'Rest'")

    def test_unresolved_row_has_no_basis(self):
        old = {**self.OLD, "dataset_id": "nm000002", "match_type": "unresolved", "hedtsk_id": "", "notes": "auto: no match"}
        row = links.reshape(old)
        self.assertEqual((row["basis"], row["openneuro_id"], row["notes"]), ("none", "", ""))


class ModelClaimsTest(unittest.TestCase):
    """What a model says about each task label of its dataset."""

    def setUp(self):
        self.claims = links.model_claims("smith_2020_a", _model())["on000001"]

    def test_label_of_one_entry_carries_that_entry(self):
        cells = self.claims["flanker"]
        self.assertEqual(
            (cells["basis"], cells["paper_task"], cells["game_type"], cells["hedtsk_id"]),
            ("own_paper", "Flanker task", "respond_to_rule", "hedtsk_eriksen_flanker"),
        )

    def test_label_shared_by_two_entries_lists_both_in_step(self):
        cells = self.claims["mixed"]
        self.assertEqual(cells["paper_task"], "Go task; Maze")
        self.assertEqual((cells["game_type"], cells["hedtsk_id"]), ("respond_to_rule; navigate", "-; hedtsk_maze"))

    def test_label_listed_as_not_modeled_and_label_not_mentioned(self):
        self.assertEqual((self.claims["rest"]["basis"], self.claims["rest"]["notes"]), ("not_modeled", "no entry"))
        self.assertEqual(self.claims[None]["basis"], "unmatched")

    def test_only_the_nemar_dataset_is_claimed(self):
        self.assertEqual(list(links.model_claims("smith_2020_a", _model())), ["on000001"])


class SameBatteryTest(unittest.TestCase):
    """A label listed as the same as a modeled label takes that label's task entry."""

    def setUp(self):
        self.claims = {"on000001": links.model_claims("smith_2020_a", _model())["on000001"]}

    @staticmethod
    def _item(dataset_id, label, like_label, like_dataset="on000001"):
        return {
            "dataset_id": dataset_id,
            "task_label": label,
            "like_dataset_id": like_dataset,
            "like_task_label": like_label,
            "note": "same lab",
        }

    def test_listed_label_takes_the_entry_and_other_labels_are_left_alone(self):
        self.assertEqual(links.add_batteries(self.claims, [self._item("on000005", "Flank", "flanker")]), [])
        rows = [_row("on000005", "Flank"), _row("on000005", "other", basis="first_pass", game_type="hold_state")]
        links.apply_links(rows, self.claims)
        self.assertEqual(
            (rows[0]["basis"], rows[0]["paper_model"], rows[0]["paper_task"], rows[0]["game_type"], rows[0]["notes"]),
            ("same_battery", "smith_2020_a", "Flanker task", "respond_to_rule", "same lab"),
        )
        self.assertEqual((rows[1]["basis"], rows[1]["game_type"]), ("first_pass", "hold_state"))

    def test_label_that_is_not_modeled_or_whose_dataset_has_a_model_is_reported(self):
        items = [
            self._item("on000005", "r", "rest"),
            self._item("on000005", "x", "nothing"),
            self._item("on000001", "extra", "flanker"),
        ]
        lines = links.add_batteries(self.claims, items)
        self.assertEqual(len(lines), 3)
        self.assertNotIn("on000005", self.claims)

    def test_row_is_reset_when_its_label_leaves_the_list(self):
        rows = [_row("on000005", "Flank", basis="same_battery", paper_model="smith_2020_a", game_type="respond_to_rule")]
        links.apply_links(rows, self.claims)
        self.assertEqual((rows[0]["basis"], rows[0]["paper_model"], rows[0]["game_type"]), ("none", "", ""))


class ApplyLinksTest(unittest.TestCase):
    """The rows follow what the paper models say."""

    def setUp(self):
        self.claims = {"on000001": links.model_claims("smith_2020_a", _model())["on000001"]}

    def test_every_label_of_a_named_dataset_gets_its_own_answer(self):
        rows = [
            _row("on000001", "flanker", basis="name_match", hedtsk_id="hedtsk_stroop", notes="label matched"),
            _row("on000001", "rest"),
            _row("on000001", "extra"),
            _row("on000002", "go", basis="same_kind", paper_model="jones_2021_b"),
        ]
        links.apply_links(rows, self.claims)
        self.assertEqual([r["basis"] for r in rows], ["own_paper", "not_modeled", "unmatched", "same_kind"])
        self.assertEqual((rows[0]["hedtsk_id"], rows[0]["notes"]), ("hedtsk_eriksen_flanker", ""))
        self.assertEqual(rows[2]["paper_model"], "smith_2020_a")

    def test_link_is_dropped_when_no_model_names_the_dataset(self):
        rows = [
            _row("on000009", "rest", basis="own_paper", paper_model="smith_2020_a", paper_task="Rest", game_type="hold_state")
        ]
        links.apply_links(rows, self.claims)
        self.assertEqual((rows[0]["basis"], rows[0]["paper_model"], rows[0]["game_type"]), ("none", "", ""))

    def test_second_run_changes_nothing_and_keeps_checked(self):
        rows = [_row("on000001", "flanker"), _row("on000001", "mixed"), _row("on000001", "rest")]
        links.apply_links(rows, self.claims)
        rows[0]["checked"] = "yes"
        before = copy.deepcopy(rows)
        self.assertEqual(links.apply_links(rows, self.claims), [])
        self.assertEqual(rows, before)
        self.assertEqual(links.link_problems(rows, self.claims), {"stale": [], "absent": [], "no_such_label": []})

    def test_missing_dataset_and_missing_label_are_reported(self):
        rows = [_row("on000001", "flanker")]
        found = links.link_problems(rows, {**self.claims, "on000007": {None: {}}})
        self.assertEqual(found["stale"], ["on000001"])
        self.assertEqual(found["absent"], ["on000007"])
        self.assertEqual(len(found["no_such_label"]), 2)


class CheckDatasetTasksTest(unittest.TestCase):
    """The checker's reading of the links of one model."""

    TABLE = [_row("on000001", "flanker"), _row("on000001", "mixed"), _row("on000001", "rest"), _row("on000001", "extra")]

    def test_uncovered_label_is_a_note(self):
        problems, notes = paper_models.check_dataset_tasks("smith_2020_a", _model(), self.TABLE)
        self.assertEqual(problems, [])
        self.assertEqual(len(notes), 1)
        self.assertIn("'extra'", notes[0])

    def test_wrong_dataset_wrong_label_and_double_listing_are_problems(self):
        model = _model()
        model["tasks"][3]["dataset_tasks"] = [
            {"dataset_id": "on000005", "author_task_name": "x", "note": ""},
            {"dataset_id": "on000001", "author_task_name": "nolabel", "note": ""},
            {"dataset_id": "on000001", "author_task_name": "rest", "note": ""},
        ]
        problems, _ = paper_models.check_dataset_tasks("smith_2020_a", model, self.TABLE)
        self.assertEqual(len(problems), 3)


class RepositoryTableTest(unittest.TestCase):
    """The table in data/mappings/ agrees with the paper models in data/paper_models/."""

    def test_table_is_up_to_date(self):
        rows = links.read_table(links.TABLE)
        self.assertEqual(list(rows[0]), links.COLUMNS)
        found = links.link_problems(rows, links.current_claims()[0])
        self.assertEqual((found["stale"], found["no_such_label"]), ([], []))
        self.assertLessEqual({row["basis"] for row in rows}, set(links.BASES))


if __name__ == "__main__":
    unittest.main()
