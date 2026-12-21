"""Tests of src/dataset_records.py (the rows the generators read), src/build_nemar_datasets.py and the dataset checks of src/paper_models.py."""

import copy
import csv
import json
import sys
import tempfile
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import build_nemar_datasets as builder  # noqa: E402
import dataset_records as records  # noqa: E402
import paper_models  # noqa: E402

TABLE = ROOT / "data" / "mappings" / "nemar_task_to_hed.tsv"
DRAFTS = ROOT / ".status" / "scratch" / "datasets_json_conversion" / "drafts.tsv"
FIXTURE = Path(__file__).resolve().parent / "fixtures" / "datasets_examples.json"
# A task drafted by the converter, or changed in step 10 of the conversion (the drafts checked by
# hand, and the single-game rows whose note named a second job), carries a history item whose
# `why` starts with one of these words; such a dataset is left out of the comparison with the table.
CONVERTER_WORDS = ("split by the converter", "drafted by the converter", "step 10 of the conversion")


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


def _task(game_type="hold_state", **values):
    task = {
        "does": "Sits still.",
        "game_type": game_type,
        "basis": "first_pass",
        "confidence": "high",
        "read_from": "mirror",
        "checked": False,
        "notes": "",
        "history": [],
    }
    task.update(values)
    return task


def _dataset(nemar, names, tasks, *, openneuro=None, title="A title", doi=None, dataset_id=None):
    ids = [{"repository": "NEMAR", "id": nemar, "name": title, "doi": doi}]
    if openneuro:
        ids.append({"repository": "OpenNeuro", "id": openneuro, "name": None, "doi": None, "role": "original"})
    return {
        "dataset_id": dataset_id or f"hedds_{nemar}",
        "ids": ids,
        "author_task_names": [{"name": n, "found_in": "file_names"} for n in names],
        "tasks": tasks,
        "notes": "",
    }


def _data(*entries):
    return {"description": "", "sources": {"mirror": "a mirror"}, "datasets": list(entries)}


class ModelClaimsTest(unittest.TestCase):
    """What a model says about each task label of its dataset."""

    def setUp(self):
        self.claims = records.model_claims("smith_2020_a", _model())["on000001"]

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
        self.assertEqual(list(records.model_claims("smith_2020_a", _model())), ["on000001"])


class RowsTest(unittest.TestCase):
    """The rows of the file are in the shape the generators read."""

    def setUp(self):
        self.claims = {"on000001": records.model_claims("smith_2020_a", _model())["on000001"]}

    def rows_of(self, *entries):
        return records.rows(_data(*entries), self.claims)

    def test_task_without_names_is_under_every_name(self):
        rows = self.rows_of(_dataset("nm000002", ["a", "b"], [_task()]))
        self.assertEqual(
            [(r["task_label"], r["game_type"], r["basis"]) for r in rows],
            [("a", "hold_state", "first_pass")] * 1 + [("b", "hold_state", "first_pass")],
        )

    def test_task_with_names_is_under_those_only(self):
        rows = self.rows_of(_dataset("nm000002", ["a", "b"], [_task(author_task_names=["b"])]))
        self.assertEqual([r["task_label"] for r in rows], ["b"])

    def test_dataset_without_names_gives_an_empty_label(self):
        rows = self.rows_of(_dataset("nm000002", [], [_task()]))
        self.assertEqual([r["task_label"] for r in rows], [""])

    def test_combined_game_follows_the_main_game(self):
        task = _task("respond_to_rule", combined_with=[{"game_type": "produce_movement", "how": "throughout"}])
        self.assertEqual(
            self.rows_of(_dataset("nm000002", ["a"], [task]))[0]["game_type"], "respond_to_rule; produce_movement"
        )

    def test_same_kind_and_none_tasks(self):
        same = _task("hold_state", basis="same_kind", same_kind_as={"hedtsk_id": "hedtsk_rest", "paper_model": None})
        none = _task(None, basis="none", does="", confidence=None, notes="The files do not say.")
        rows = self.rows_of(_dataset("nm000002", ["a", "b"], [same, none], openneuro="ds000002"))
        by_label = {r["task_label"]: r for r in rows}
        self.assertEqual(len(rows), 4)
        self.assertEqual({r["openneuro_id"] for r in rows}, {"ds000002"})
        self.assertEqual(
            Counter((r["basis"], r["hedtsk_id"], r["game_type"]) for r in rows),
            Counter({("same_kind", "hedtsk_rest", "hold_state"): 2, ("none", "", ""): 2}),
        )
        self.assertEqual(by_label["a"]["checked"], "no")

    def test_note_is_put_back_together(self):
        task = _task(
            does="Presses a key.",
            notes="One more remark.",
            confidence="medium",
            history=[{"date": "2026-12-18", "was": "experience_passively", "why": "a rating is respond_to_rule."}],
        )
        note = self.rows_of(_dataset("nm000002", ["a"], [task]))[0]["notes"]
        self.assertEqual(
            note,
            "First pass, medium confidence: Presses a key. One more remark. "
            "Recoded 2026-12-18: was experience_passively; a rating is respond_to_rule.",
        )

    def test_swept_history_is_written_as_swept(self):
        task = _task(
            history=[
                {
                    "date": "2026-12-18",
                    "was": "hold_state",
                    "why": "swept for the game types added on 2026-12-17; the note then read: Old.",
                }
            ]
        )
        note = self.rows_of(_dataset("nm000002", ["a"], [task]))[0]["notes"]
        self.assertTrue(note.endswith("Swept 2026-12-18 for the game types added on 2026-12-17: was hold_state; Old."))

    def test_every_label_of_a_named_dataset_gets_its_own_answer_from_the_model(self):
        entry = _dataset("on000001", ["flanker", "rest", "extra"], [], openneuro="ds000001")
        rows = self.rows_of(entry)
        self.assertEqual(
            {r["task_label"]: r["basis"] for r in rows}, {"flanker": "own_paper", "rest": "not_modeled", "extra": "unmatched"}
        )
        self.assertEqual({r["paper_model"] for r in rows}, {"smith_2020_a"})
        self.assertEqual({r["openneuro_id"] for r in rows}, {"ds000001"})

    def test_hand_tasks_of_a_named_dataset_are_not_read(self):
        entry = _dataset("on000001", ["flanker"], [_task()])
        self.assertEqual([r["basis"] for r in self.rows_of(entry)], ["own_paper"])
        self.assertEqual(len(records.covered_with_hand_tasks(_data(entry), self.claims)), 1)

    def test_dataset_without_a_nemar_id_gives_no_rows(self):
        entry = _dataset("nm000002", ["a"], [_task()])
        entry["ids"] = [{"repository": "OSF", "id": "abcde", "name": None, "doi": None}]
        self.assertEqual(self.rows_of(entry), [])

    def test_rows_are_sorted_by_id_and_label(self):
        rows = self.rows_of(_dataset("nm000009", ["b", "a"], [_task()]), _dataset("nm000002", ["z"], [_task()]))
        self.assertEqual(
            [(r["dataset_id"], r["task_label"]) for r in rows], [("nm000002", "z"), ("nm000009", "a"), ("nm000009", "b")]
        )

    def test_any_id_finds_the_entry(self):
        data = _data(_dataset("on000002", ["a"], [], openneuro="ds000002", dataset_id="hedds_x"))
        for key in ("on000002", "ds000002", "hedds_x"):
            self.assertEqual(records.find_entry(data, key)["dataset_id"], "hedds_x")
        self.assertIsNone(records.find_entry(data, "ds000002", "NEMAR"))
        self.assertIsNone(records.find_entry(data, "ds999999"))

    def test_titles(self):
        data = _data(_dataset("nm000002", [], [], title=None, doi="10.1/x"), _dataset("nm000003", [], [], title="T"))
        self.assertEqual(
            records.titles(data),
            {"nm000002": {"title": "", "dataset_doi": "10.1/x"}, "nm000003": {"title": "T", "dataset_doi": ""}},
        )


class RepositoryTest(unittest.TestCase):
    """The file and the paper models of this repository give the rows of the old table."""

    @unittest.skipUnless(TABLE.exists(), "data/mappings/nemar_task_to_hed.tsv is removed")
    def test_rows_equal_the_old_table_outside_the_drafts(self):
        """Every cell of every row of a dataset that the conversion did not draft is as the table had it."""
        data = records.load()
        rows = records.rows(data, records.all_claims())
        drafted = {
            repository
            for entry in data["datasets"]
            if any(h["why"].startswith(CONVERTER_WORDS) for t in entry["tasks"] for h in t["history"])
            for repository in [records.repository_id(entry, "NEMAR")]
        }
        if DRAFTS.exists():
            with DRAFTS.open(encoding="utf-8", newline="") as handle:
                drafted |= {r["dataset"] for r in csv.DictReader(handle, delimiter="\t", quoting=csv.QUOTE_NONE)}
        with TABLE.open(encoding="utf-8", newline="") as handle:
            old = [r for r in csv.DictReader(handle, delimiter="\t") if r["dataset_id"] not in drafted]
        new = [r for r in rows if r["dataset_id"] not in drafted]
        self.assertGreater(len(old), 2000)
        self.assertEqual(list(new[0]), list(records.COLUMNS))

        def cells(row):
            """The cells of a row; the notes of a paper-model row come from the model, which has been reworded since."""
            paper = row["basis"] in ("own_paper", "not_modeled", "unmatched")
            return tuple("" if paper and c == "notes" else row[c] for c in records.COLUMNS)

        self.assertEqual([cells(r) for r in new], [cells(r) for r in old])

    def test_paper_model_rows_are_the_claims(self):
        rows = records.rows(records.load(), records.all_claims())
        self.assertGreater(len([r for r in rows if r["basis"] == "own_paper"]), 300)
        self.assertLessEqual(
            {r["basis"] for r in rows}, {"own_paper", "not_modeled", "unmatched", "first_pass", "same_kind", "none"}
        )


class CheckDatasetTasksTest(unittest.TestCase):
    """The checker's reading of the links of one model."""

    DATA = _data(_dataset("on000001", ["flanker", "mixed", "rest", "extra"], []))

    def test_uncovered_label_is_a_note(self):
        problems, notes = paper_models.check_dataset_tasks("smith_2020_a", _model(), self.DATA)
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
        problems, _ = paper_models.check_dataset_tasks("smith_2020_a", model, self.DATA)
        self.assertEqual(len(problems), 3)

    def test_dataset_missing_from_the_file_is_a_note(self):
        _, notes = paper_models.check_dataset_tasks("smith_2020_a", _model(), _data())
        self.assertEqual(len(notes), 1)
        self.assertIn("is not in datasets.json", notes[0])

    def test_hand_tasks_of_a_covered_dataset_are_a_note_not_a_problem(self):
        data = _data(_dataset("on000001", ["flanker", "mixed", "rest", "extra"], [_task()]))
        problems, notes = paper_models.check_dataset_tasks("smith_2020_a", _model(), data)
        self.assertEqual(problems, [])
        self.assertTrue(any("tasks of its own" in n and "provisional" in n for n in notes))

    def test_a_name_a_model_claims_that_the_entry_lacks_is_a_problem_of_the_file(self):
        """Such a name gives no row, so the validator of generate_docs must refuse it, not only paper_models check."""
        game_defs = json.loads((ROOT / "data" / "task_game_defs.json").read_text(encoding="utf-8"))
        claims = {"on000001": records.model_claims("smith_2020_a", _model())["on000001"]}
        self.assertEqual(records.problems(self.DATA, game_defs, claims=claims), [])
        data = _data(_dataset("on000001", ["flanker", "rest", "extra"], []))
        found = records.problems(data, game_defs, claims=claims)
        self.assertEqual(len(found), 1)
        self.assertIn("names the task name mixed, which is not in the entry's author_task_names", found[0])


class BuilderTest(unittest.TestCase):
    """A run of the builder on a fixture mirror writes only the keys a program owns."""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        root = Path(self.tmp.name)
        self.mirror = root / "dataset_repos"
        self.file = root / "datasets.json"
        self.data = json.loads(FIXTURE.read_text(encoding="utf-8"))
        contents = {}
        for entry in self.data["datasets"]:
            nemar = records.repository_id(entry, "NEMAR")
            (self.mirror / nemar).mkdir(parents=True)
            description = {"Name": f"New \u2014 title of {nemar}", "DatasetDOI": f"doi:10.9/{nemar}"}
            if records.repository_id(entry, "OpenNeuro"):
                description["SourceDatasets"] = [
                    {"DOI": f"doi:10.18112/openneuro.{records.repository_id(entry, 'OpenNeuro')}.v1.0.0"}
                ]
            (self.mirror / nemar / "dataset_description.json").write_text(json.dumps(description), encoding="utf-8")
            contents[nemar] = {
                "top_level_files": [{"path": f"task-{n['name']}_events.json"} for n in entry["author_task_names"]],
                "event_files": [],
            }
        contents["on007056"]["event_files"] = [{"path": "sub-1/task-NewName_events.tsv"}]
        (self.mirror / "nm999999").mkdir()
        (root / "dataset_summaries").mkdir()
        (root / "dataset_summaries" / "repo_contents.json").write_text(json.dumps(contents), encoding="utf-8")
        self.file.write_text(builder.serialize(self.data), encoding="utf-8", newline="\n")
        self.contents = contents

    @staticmethod
    def without_program_keys(data):
        """Return the file text with the keys the builder owns removed."""
        data = copy.deepcopy(data)
        for entry in data["datasets"]:
            for item in entry["ids"]:
                if item["repository"] == "NEMAR":
                    item["name"] = item["doi"] = None
                elif item["repository"] == "OpenNeuro":
                    item["doi"] = None
            entry["author_task_names"] = [n for n in entry["author_task_names"] if n["found_in"] != "file_names"]
        return builder.serialize(data)

    def test_only_program_keys_change_and_a_second_run_changes_nothing(self):
        before = self.without_program_keys(self.data)
        data = json.loads(self.file.read_text(encoding="utf-8"))
        changed, report = builder.refresh(data, self.mirror, self.contents)
        self.assertEqual(self.without_program_keys(data), before)
        self.assertTrue(any("on007056: task name 'NewName' added" in c for c in changed))
        self.assertIn("1 datasets of the mirror are not in datasets.json, e.g. ['nm999999']", report)
        by_id = {records.repository_id(e, "NEMAR"): e for e in data["datasets"]}
        nemar = by_id["on007056"]["ids"][0]
        self.assertEqual((nemar["name"], nemar["doi"]), ("New - title of on007056", "10.9/on007056"))
        openneuro = by_id["on007056"]["ids"][1]
        self.assertEqual((openneuro["name"], openneuro["doi"]), (None, "10.18112/openneuro.ds007056.v1.0.0"))
        again = copy.deepcopy(data)
        self.assertEqual(builder.refresh(again, self.mirror, self.contents)[0], [])
        self.assertEqual(builder.serialize(again), builder.serialize(data))

    def test_a_name_no_longer_in_the_mirror_is_reported_not_removed(self):
        del self.contents["on002722"]["top_level_files"][0]
        data = json.loads(self.file.read_text(encoding="utf-8"))
        _, report = builder.refresh(data, self.mirror, self.contents)
        self.assertTrue(any("on002722: the name 'run1' is not in the indexed file names" in line for line in report))
        entry = next(e for e in data["datasets"] if records.repository_id(e, "NEMAR") == "on002722")
        self.assertIn("run1", [n["name"] for n in entry["author_task_names"]])

    def test_an_added_name_reports_the_tasks_that_list_no_names(self):
        """Provisional: those tasks now cover the new name; the builder says so and leaves them alone."""
        self.contents["on004033"]["event_files"] = [{"path": "sub-1/task-extra_events.tsv"}]
        self.contents["on004998"]["event_files"] = [{"path": "sub-1/task-extra_events.tsv"}]
        data = json.loads(self.file.read_text(encoding="utf-8"))
        tasks_before = copy.deepcopy([e["tasks"] for e in data["datasets"]])
        _, report = builder.refresh(data, self.mirror, self.contents)
        self.assertIn("on004033: task name 'extra' added; 4 tasks list no names and now cover it - check them", report)
        self.assertFalse(any(line.startswith("on004998: task name") for line in report))
        self.assertEqual([e["tasks"] for e in data["datasets"]], tasks_before)

    def test_a_decomposed_accent_is_composed_not_refused(self):
        """A title with e and a combining accent becomes one letter instead of stopping the run."""
        self.assertEqual(builder.title_and_doi({"Name": "Cafe\u0301 study"})[0], "Caf\u00e9 study")

    def test_a_second_nemar_id_is_reported_and_left_alone(self):
        data = json.loads(self.file.read_text(encoding="utf-8"))
        entry = next(e for e in data["datasets"] if records.repository_id(e, "NEMAR") == "on007056")
        entry["ids"].append({"repository": "NEMAR", "id": "nm999999", "name": "Hand", "doi": None})
        _, report = builder.refresh(data, self.mirror, self.contents)
        self.assertIn("on007056: the entry also has the NEMAR ids ['nm999999'], which are not refreshed", report)
        self.assertEqual(entry["ids"][-1]["name"], "Hand")

    def test_a_name_the_readme_gives_as_a_file_is_not_reported(self):
        """The index lists top-level and event files only; a beh file named in the README is not missing."""
        del self.contents["on002722"]["top_level_files"][0]
        (self.mirror / "on002722" / "README.md").write_text("Responses are in `task-run1_beh.tsv`.", encoding="utf-8")
        data = json.loads(self.file.read_text(encoding="utf-8"))
        _, report = builder.refresh(data, self.mirror, self.contents)
        self.assertFalse(any("'run1'" in line for line in report))

    def test_a_dataset_of_the_file_missing_from_the_mirror_is_reported(self):
        (self.mirror / "nm000173" / "dataset_description.json").unlink()
        data = json.loads(self.file.read_text(encoding="utf-8"))
        _, report = builder.refresh(data, self.mirror, self.contents)
        self.assertIn("nm000173: is not in the mirror", report)


if __name__ == "__main__":
    unittest.main()
