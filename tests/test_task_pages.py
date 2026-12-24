"""Tests of the task pages and the two task listings of src/generators/task_pages.py."""

import copy
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from generators import task_pages  # noqa: E402
from generators.utils import load_json, variation_anchor  # noqa: E402
from paper_models import Vocabulary  # noqa: E402

DATA_DIR = ROOT / "data"
STROOP = "hedtsk_stroop"
AX_CPT = "hedtsk_ax_continuous_performance"
# Two NEMAR links of the Stroop task: one from a task model, one guessed.
DATASETS = [
    {
        "dataset_id": "on000002",
        "task_label": "stroop",
        "basis": "own_paper",
        "title": "Second [pilot]",
        "dataset_doi": "10.1/b",
    },
    {"dataset_id": "on000001", "task_label": "", "basis": "same_kind", "title": "First", "dataset_doi": ""},
]


class TaskPagesTestCase(unittest.TestCase):
    """The games of the catalog, and the pages written from them."""

    @classmethod
    def setUpClass(cls):
        cls.tasks = sorted(load_json(DATA_DIR / "task_details.json"), key=lambda t: t["canonical_name"])
        cls.by_id = {t["hedtsk_id"]: t for t in cls.tasks}
        cls.game_defs = load_json(DATA_DIR / "task_game_defs.json")
        cls.names = {t["hedtsk_id"]: t["canonical_name"] for t in cls.tasks}
        cls.games = task_pages._Games(Vocabulary(DATA_DIR), cls.game_defs, cls.names)
        processes = {p["process_id"]: p for p in load_json(DATA_DIR / "process_details.json")["processes"]}
        families = {
            m["family_id"]: {"name": m["family_id"], "family_id": m["family_id"]} for t in cls.tasks for m in t["families"]
        }
        cls.pages = {}
        with tempfile.TemporaryDirectory() as tmp:
            tasks_dir = Path(tmp)
            task_pages._write_alphabetical(tasks_dir, cls.tasks)
            task_pages._write_by_base_task(tasks_dir, cls.tasks, cls.game_defs, cls.games)
            cls.a_to_z = (tasks_dir / "tasks_alphabetically.md").read_text(encoding="utf-8")
            cls.by_task = (tasks_dir / "by_base_task.md").read_text(encoding="utf-8")
            for tid in (STROOP, AX_CPT):
                task = cls.by_id[tid]
                fam = families[task["families"][0]["family_id"]]
                task_pages._write_task_page(
                    tasks_dir, task, fam, families, processes, {}, {}, {}, cls.game_defs, cls.names, [], cls.games, DATASETS
                )
                cls.pages[tid] = (tasks_dir / f"{tid}.md").read_text(encoding="utf-8")

    def test_a_variation_shows_its_own_settings_beside_those_of_the_task(self):
        task = copy.deepcopy(self.by_id[AX_CPT])
        task["settings"] = ["target_probability"]
        for variation in task["variants"]:
            variation.pop("settings", None)
        task["variants"][0]["settings"] = ["session_duration"]
        page = task_pages._variations_section(task, task["variants"], {}, {}, self.names, self.games)
        self.assertEqual(page.count("setting-session-duration"), 1)
        self.assertNotIn("setting-target-probability", page)

    def test_a_variation_shows_an_answer_that_differs_from_one_the_base_form_states(self):
        shown = 0
        for task in self.tasks:
            base = task_pages._stated_parts(task)
            page = task_pages._variations_section(task, task["variants"], {}, {}, self.names, self.games)
            for variation in task["variants"]:
                row = page.split(f'<span id="{variation_anchor(variation["name"])}"></span>')[1].split("\n* - ")[0]
                for part, value in task_pages._stated_parts(variation).items():
                    if part[0] in ("settings", "answers") or part not in base or task_pages._same(value, base[part]):
                        continue
                    with self.subTest(task=task["hedtsk_id"], variation=variation["name"], part=part):
                        self.assertIn(task_pages._part_line(part, value, task["game_type"], self.names), row)
                        shown += 1
        self.assertGreater(shown, 0)

    def test_only_the_variation_that_departs_from_the_base_form_shows_the_rule(self):
        task = self.by_id["hedtsk_dictator_game"]
        page = task_pages._variations_section(task, task["variants"], {}, {}, self.names, self.games)
        self.assertEqual(page.count("- Other player move: "), 1)
        row = page.split(f'<span id="{variation_anchor("Double Dictator")}"></span>')[1].split("\n* - ")[0]
        self.assertIn('other-player-move-same-choice">same choice</a>', row)
        questions = task_pages._Questions(self.game_defs)
        base_form = task_pages._task_section(task, task["variants"], questions, self.names, self.games)
        self.assertIn("unless its row below gives another answer", base_form)
        self.assertNotIn("unless its row below", self.pages[STROOP])

    def row(self, tid: str, name: str) -> str:
        """Return the table row of one variation on a task page."""
        return self.pages[tid].split(f'<span id="{variation_anchor(name)}"></span>')[1].split("* - ")[0]


class TestGames(TaskPagesTestCase):
    def test_a_delivery_change_plays_the_base_game(self):
        self.assertEqual(self.games.changes("hedvar_stroop__manual_button_press_stroop", STROOP, False), [])

    def test_a_rule_change_is_named_against_the_base(self):
        changes = self.games.changes("hedvar_stroop__counting_stroop", STROOP, linked=False)
        self.assertEqual(changes, ["rule asks: count (base: classify)"])

    def test_stroop_shares_its_base_game(self):
        # Until the base forms are compared by what they state, a task's base game is the
        # game of its original form (Color-Word Stroop), which the Simon task also plays.
        self.assertEqual(self.games.same_base_game(STROOP), ["hedtsk_simon"])

    def test_no_variant_has_a_stored_kind(self):
        self.assertFalse(any("kind" in v for t in self.tasks for v in t.get("variants", [])))


class TestTaskPage(TaskPagesTestCase):
    def test_no_identifier_is_shown(self):
        page = self.pages[STROOP]
        self.assertNotIn("hedvar_", page)
        self.assertNotIn("`hedtsk_", page)
        self.assertNotIn("HED task ID", page)

    def test_the_base_form_is_bullets_of_the_variation_column_form(self):
        section = self.pages[STROOP].split("## Base form")[1].split("## ")[0]
        self.assertIn("- Compares: Trials on which the ignored part", section)
        self.assertIn("- Competitor: Depends on the variation\n", section)
        self.assertIn(
            '- Rule stability: <a href="vocabulary.html#rule-respond-to-rule-rule-stability-fixed">fixed</a>', section
        )
        self.assertNotIn("- Reference:", section)  # its value is "none" in every variation
        self.assertIn("- Measures:\n  - Interference:", section)

    def test_the_original_form_is_a_row_like_the_others(self):
        self.assertIn("Color words (RED, BLUE) are printed", self.row(STROOP, "Color-Word Stroop"))

    def test_what_every_variation_has_is_said_once(self):
        intro = self.pages[STROOP].split("## Variations")[1].split("```")[0]
        self.assertIn("Every variation listed here also has, beyond the base form:", intro)
        self.assertIn("fixed time trials", intro)
        self.assertNotIn("fixed time trials", self.row(STROOP, "Counting Stroop"))

    def test_a_row_gives_its_own_value_of_what_differs(self):
        row = self.row(STROOP, "Counting Stroop")
        self.assertIn("- Compares: Number words that name another count against neutral words.", row)
        self.assertIn('rule-respond-to-rule-rule-asks-count">count</a>', row)
        self.assertIn("Also engages:", row)

    def test_no_sentence_on_which_variations_play_the_same_game(self):
        self.assertNotIn("How the variations differ as games", self.pages[STROOP])

    def test_processes_are_listed_once(self):
        self.assertEqual(self.pages[STROOP].count("## Cognitive processes"), 1)

    def test_datasets_from_task_models_come_before_guesses(self):
        part = self.pages[STROOP].split("### Datasets")[1]
        self.assertIn("- Second [pilot]: [10.1/b](https://doi.org/10.1/b)\n", part)
        self.assertIn("- First: [on000001](https://nemar.org/dataexplorer/detail?dataset_id=on000001)\n", part)
        self.assertNotIn("`stroop`", part)
        self.assertLess(part.index("Second [pilot]"), part.index("not yet checked"))
        self.assertLess(part.index("not yet checked"), part.index("on000001"))

    def test_a_task_with_one_variation_has_a_one_row_table_without_differences(self):
        page = self.pages[AX_CPT]
        self.assertEqual(len(self.by_id[AX_CPT]["variants"]), 1)
        self.assertIn("* - Variation\n  - Description\n* - ", page)
        self.assertNotIn("Variation differences", page)


class TestListings(TaskPagesTestCase):
    def test_a_to_z_has_one_line_per_task_and_variant(self):
        n = len(self.tasks) + sum(len(t.get("variants", [])) for t in self.tasks)
        self.assertEqual(sum(1 for line in self.a_to_z.splitlines() if line.startswith("- ")), n)

    def test_a_to_z_links_a_variation_to_its_row_by_name(self):
        self.assertIn(f'href="{STROOP}.html#variation-counting-stroop"', self.a_to_z)

    def test_by_base_task_has_a_section_per_task(self):
        self.assertEqual(sum(1 for line in self.by_task.splitlines() if line.startswith("### ")), len(self.tasks))

    def test_by_base_task_describes_the_base_game(self):
        section = self.by_task.split("### [Simon](")[1].split("### ")[0]
        self.assertIn("Base game `respond_to_rule[competitor=irrelevant_dimension]`", section)
        self.assertIn("*What competes with the correct response?*", section)

    def test_first_sentence_skips_abbreviations(self):
        text = "Pictures, e.g. faces, are shown. A second sentence follows."
        self.assertEqual(task_pages._first_sentence(text), "Pictures, e.g. faces, are shown.")

    def test_variation_anchor_is_made_from_the_name(self):
        self.assertEqual(variation_anchor("Manual (Button-Press) Stroop"), "variation-manual-button-press-stroop")


if __name__ == "__main__":
    unittest.main()
