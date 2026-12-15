"""Tests of data/brainmap_class_map.json and src/generators/crossref_brainmap_pages.py."""

import copy
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from generators import crossref_brainmap_pages as bm  # noqa: E402
from generators.utils import load_json  # noqa: E402

DATA_DIR = ROOT / "data"


class BrainMapTestCase(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.class_map = load_json(DATA_DIR / "brainmap_class_map.json")
        cls.summary = load_json(DATA_DIR / "brainmap_summary.json")
        cls.cogpo = load_json(DATA_DIR / "cogpo_summary.json")
        cls.tasks = load_json(DATA_DIR / "task_details.json")

    def entry(self, name: str) -> dict:
        """Return a copy of the entry of one class."""
        return copy.deepcopy(next(e for e in self.class_map["entries"] if bm.entry_name(e) == name))

    def problems_with(self, name: str, **changes) -> list[str]:
        """Validate the class map with one entry changed."""
        changed = copy.deepcopy(self.class_map)
        for e in changed["entries"]:
            if bm.entry_name(e) == name:
                e.update(changes)
        return bm.validate(changed, self.summary, self.cogpo, self.tasks)


class TestSchema(BrainMapTestCase):
    def test_both_files_match_their_schemas(self):
        import jsonschema

        for name in ("brainmap_class_map", "brainmap_summary"):
            schema = load_json(DATA_DIR / "schemas" / f"{name}.schema.json")
            errors = list(jsonschema.Draft7Validator(schema).iter_errors(load_json(DATA_DIR / f"{name}.json")))
            self.assertEqual(errors, [], name)

    def test_a_question_needs_its_text(self):
        import jsonschema

        schema = load_json(DATA_DIR / "schemas" / "brainmap_class_map.schema.json")
        validator = jsonschema.Draft7Validator(schema)
        for review, question in (("question", None), ("draft", "Why?")):
            changed = copy.deepcopy(self.class_map)
            changed["entries"][0]["review"] = review
            changed["entries"][0]["question"] = question
            self.assertTrue(list(validator.iter_errors(changed)), (review, question))


class TestSections(BrainMapTestCase):
    def test_each_section_rule(self):
        e = self.entry("Go/No-Go")
        self.assertEqual(bm.section(e), "settled")
        e["review"] = "decided"
        self.assertEqual(bm.section(e), "settled")
        out = self.entry("Acupuncture")
        self.assertEqual(bm.section(out), "out_of_scope")

    def test_an_open_question_wins_over_out_of_scope(self):
        e = self.entry("Acupuncture")
        e["review"], e["question"] = "question", "In scope after all?"
        self.assertEqual(bm.section(e), "undecided")

    def test_every_entry_is_in_exactly_one_section(self):
        sections = [bm.section(e) for e in self.class_map["entries"]]
        self.assertEqual(len(sections), len(self.class_map["entries"]))
        self.assertTrue(set(sections) <= set(bm.SECTIONS))


class TestValidation(BrainMapTestCase):
    def test_the_data_is_consistent(self):
        self.assertEqual(bm.validate(self.class_map, self.summary, self.cogpo, self.tasks), [])

    def test_an_unknown_task_is_reported(self):
        self.assertTrue(self.problems_with("Go/No-Go", hedtsk_id="hedtsk_no_such_task"))

    def test_a_variant_of_another_task_is_reported(self):
        problems = self.problems_with("Stroop-Counting", hedtsk_id="hedtsk_eriksen_flanker")
        self.assertTrue(any("belongs to" in p for p in problems), problems)

    def test_would_need_must_match_the_match_type(self):
        self.assertTrue(self.problems_with("Go/No-Go", would_need="new_task"))
        self.assertTrue(self.problems_with("Driving", would_need=None))

    def test_a_none_entry_has_no_task(self):
        problems = self.problems_with("Driving", hedtsk_id="hedtsk_go_no_go", match_level="task")
        self.assertTrue(any("exactly when" in p for p in problems), problems)

    def test_a_missing_brainmap_class_is_reported(self):
        changed = copy.deepcopy(self.class_map)
        changed["entries"] = [e for e in changed["entries"] if e["brainmap_class"] != "Go/No-Go"]
        problems = bm.validate(changed, self.summary, self.cogpo, self.tasks)
        self.assertTrue(any("'Go/No-Go'" in p for p in problems), problems)

    def test_a_missing_cogpo_class_is_reported(self):
        changed = copy.deepcopy(self.class_map)
        changed["entries"] = [
            e
            for e in changed["entries"]
            if e["brainmap_class"] is not None or e["cogpo"][0]["cogpo_label"] != "Whistling Paradigm"
        ]
        problems = bm.validate(changed, self.summary, self.cogpo, self.tasks)
        self.assertTrue(any("Whistling" in p for p in problems), problems)


class TestFragments(BrainMapTestCase):
    @classmethod
    def setUpClass(cls):
        super().setUpClass()
        with tempfile.TemporaryDirectory() as tmp:
            n = bm.generate(Path(tmp), DATA_DIR, cls.tasks)
            cls.n = n
            cls.fragments = {p.name: p.read_text(encoding="utf-8") for p in (Path(tmp) / "_generated").iterdir()}

    def rows(self, name: str) -> list[str]:
        return [
            line
            for line in self.fragments[name].splitlines()
            if line.startswith("| ") and not line.startswith("| BrainMap class |") and not line.startswith("| Catalog task |")
        ]

    def test_three_sections_each_way(self):
        for direction in ("brainmap_to_catalog", "catalog_to_brainmap"):
            for s in bm.SECTIONS:
                self.assertIn(f"{direction}_{s}.md", self.fragments)

    def test_every_entry_has_one_row_in_the_class_direction(self):
        counts = {s: sum(1 for e in self.class_map["entries"] if bm.section(e) == s) for s in bm.SECTIONS}
        for s, n in counts.items():
            self.assertEqual(len(self.rows(f"brainmap_to_catalog_{s}.md")), n, s)

    def test_both_directions_show_the_same_links(self):
        # Every settled link of an entry to a task appears on that task's row, and nothing else does.
        variant_parent = {v["variant_id"]: t["hedtsk_id"] for t in self.tasks for v in t.get("variants") or []}
        expected = sum(len(bm.task_links(e, variant_parent)) for e in self.class_map["entries"] if bm.section(e) == "settled")
        found = sum(
            row.count("](https://www.brainmap.org/") + row.count("(CogPO only)")
            for row in self.rows("catalog_to_brainmap_settled.md")
        )
        self.assertEqual(found, expected)
        undecided = sum(
            len(bm.task_links(e, variant_parent)) for e in self.class_map["entries"] if bm.section(e) == "undecided"
        )
        self.assertEqual(len(self.rows("catalog_to_brainmap_undecided.md")), undecided)

    def test_provisional_rows_are_marked(self):
        for row in self.rows("brainmap_to_catalog_settled.md"):
            self.assertTrue(row.rstrip().split(" | ")[-2] in ("provisional", "decided"), row)

    def test_fragments_are_ascii_apart_from_brainmap_text(self):
        # BrainMap's definitions keep their own punctuation; everything the generator writes is ASCII.
        definitions = {c["definition"] for c in self.summary["paradigm_classes"]}
        for name, text in self.fragments.items():
            for d in definitions:
                text = text.replace(d, "")
            self.assertTrue(text.isascii(), name)


class TestTaskPageLinks(BrainMapTestCase):
    def test_a_task_page_names_its_exact_classes(self):
        links = bm.task_page_links(self.class_map, self.summary, self.cogpo, self.tasks)
        self.assertTrue(any(line.startswith("[Go/No-Go](") for line in links["hedtsk_go_no_go"]))
        self.assertTrue(all("provisional" in line for line in links["hedtsk_go_no_go"]))

    def test_undecided_and_related_entries_stay_off_task_pages(self):
        links = bm.task_page_links(self.class_map, self.summary, self.cogpo, self.tasks)
        # Gambling is undecided; Passive Listening is related to the Mismatch Negativity Task.
        self.assertFalse(any("Gambling" in line for line in links.get("hedtsk_risky_choice", [])))
        self.assertNotIn("hedtsk_mismatch_negativity", links)

    def test_a_variant_match_links_its_row(self):
        links = bm.task_page_links(self.class_map, self.summary, self.cogpo, self.tasks)
        line = next(x for x in links["hedtsk_stroop"] if x.startswith("[Stroop-Counting]("))
        self.assertIn("(#variation-counting-stroop)", line)


if __name__ == "__main__":
    unittest.main()
