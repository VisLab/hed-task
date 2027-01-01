"""Tests of the task pages and the listings: src/generators/task_pages.py and phase_form_pages.py.

The sections "Base form" and "Variations" of a task page are the phase form, which is
provisional (2026-12-30); the tests here hold what the pages show, not what a form should be.
"""

import re
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

import phase_form  # noqa: E402
from game_defs import load_game_defs  # noqa: E402
from generators import phase_form_pages, task_pages, vocabulary_pages  # noqa: E402
from generators.utils import load_json, variation_anchor  # noqa: E402

DATA_DIR = ROOT / "data"
STROOP = "hedtsk_stroop"
AX_CPT = "hedtsk_ax_continuous_performance"
PAVLOVIAN = "hedtsk_pavlovian_conditioning"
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
    """The phase form of the catalog, and the pages written from it."""

    @classmethod
    def setUpClass(cls):
        stored = load_json(DATA_DIR / "task_details.json")
        cls.tasks = sorted(stored, key=lambda t: t["canonical_name"])
        cls.by_id = {t["hedtsk_id"]: t for t in cls.tasks}
        cls.game_defs = load_game_defs(DATA_DIR / "task_game_defs.json")
        cls.facets = load_json(DATA_DIR / "task_facet_defs.json")["facets"]
        converter = phase_form.load(DATA_DIR)
        cls.files = phase_form.task_files(converter, stored)
        cls.phase = phase_form_pages.PhasePages(cls.files, cls.game_defs, cls.facets, converter.defs)
        processes = {p["process_id"]: p for p in load_json(DATA_DIR / "process_details.json")["processes"]}
        families = {
            m["family_id"]: {"name": m["family_id"], "family_id": m["family_id"]} for t in cls.tasks for m in t["families"]
        }
        cls.pages = {}
        with tempfile.TemporaryDirectory() as tmp:
            tasks_dir = Path(tmp) / "tasks"
            task_pages._write_alphabetical(tasks_dir, cls.tasks)
            cls.n_large = phase_form_pages.generate(Path(tmp), cls.phase)
            cls.a_to_z = (tasks_dir / "tasks_alphabetically.md").read_text(encoding="utf-8")
            cls.base_tasks = (tasks_dir / "by_base_task.md").read_text(encoding="utf-8")
            cls.catalog = (tasks_dir / "phase_form.md").read_text(encoding="utf-8")
            cls.not_written = (tasks_dir / "not_written.md").read_text(encoding="utf-8")
            cls.game_pages = {p.stem: p.read_text(encoding="utf-8") for p in (tasks_dir / "games").glob("*.md")}
            for tid in (STROOP, AX_CPT, PAVLOVIAN):
                task = cls.by_id[tid]
                fam = families[task["families"][0]["family_id"]]
                task_pages._write_task_page(tasks_dir, task, fam, families, processes, {}, {}, {}, [], DATASETS, cls.phase)
                cls.pages[tid] = (tasks_dir / f"{tid}.md").read_text(encoding="utf-8")

    def section(self, tid: str, name: str) -> str:
        """Return the section of one variation on a task page, from its anchor to the next one."""
        start = f'<div id="{variation_anchor(name)}" class="variation-anchor"></div>'
        return self.pages[tid].split(start)[1].split('<div id="variation-')[0].split("\n## ")[0]


class TestTaskPage(TaskPagesTestCase):
    def test_no_identifier_is_shown(self):
        page = self.pages[STROOP]
        self.assertNotIn("hedvar_", page)
        self.assertNotIn("`hedtsk_", page)
        self.assertNotIn("HED task ID", page)

    def test_the_page_says_once_that_the_phase_form_is_provisional(self):
        self.assertEqual(self.pages[STROOP].count(phase_form_pages.PROVISIONAL_LINE), 1)
        self.assertLess(self.pages[STROOP].index(phase_form_pages.PROVISIONAL_LINE), self.pages[STROOP].index("## Base form"))

    def test_the_base_form_is_a_table_of_phases(self):
        section = self.pages[STROOP].split("## Base form")[1].split("\n## ")[0]
        self.assertIn("**Compares:** Trials on which the ignored part", section)
        self.assertIn("<th>Phase</th><th>Game information</th><th>Additional information</th>", section)
        self.assertIn('1. <a href="vocabulary.html#working-phase-perform-game">perform_game</a>', section)
        self.assertIn('<a href="vocabulary.html#game-respond-based-on-rules">respond_based_on_rules</a>', section)
        self.assertIn('<tr class="phase-all"><td>Whole task</td>', section)
        self.assertIn("**Measures:** Interference", section)
        self.assertEqual(section.count('<table class="phase-form">'), 1)

    def test_a_table_is_one_block_of_html_with_no_blank_line_in_it(self):
        for page in self.pages.values():
            tables = [line for line in page.splitlines() if '<table class="phase-form">' in line]
            self.assertTrue(tables)
            for line in tables:
                self.assertTrue(line.startswith('<table class="phase-form">'))
                self.assertTrue(line.endswith(("</table>", "</details>")))

    def test_no_json_is_on_the_page(self):
        for page in self.pages.values():
            self.assertNotIn('"phases": [', page)
            self.assertNotIn("```json", page)

    def test_each_variation_is_a_section_of_its_own_in_the_stored_order(self):
        for tid, page in self.pages.items():
            names = [v["name"] for v in self.by_id[tid]["variants"]]
            part = page.split("## Variations")[1].split("\n## ")[0]
            self.assertEqual(re.findall(r"^### (.+)$", part, flags=re.M), names)
            for name in names:
                anchor = f'<div id="{variation_anchor(name)}" class="variation-anchor"></div>\n\n### {name}\n'
                self.assertEqual(page.count(anchor), 1, name)

    def test_the_original_form_is_a_section_like_the_others(self):
        self.assertIn("Color words (RED, BLUE) are printed", self.section(STROOP, "Color-Word Stroop"))

    def test_a_variation_is_written_in_full(self):
        section = self.section(STROOP, "Counting Stroop")
        self.assertIn("**Compares:** Number words that name another count against neutral words.", section)
        self.assertIn("<b>Presented:</b>", section)
        self.assertIn("<b>Responds:</b>", section)
        self.assertIn("<td>Whole task</td>", section)
        self.assertIn("**Also engages:**", section)

    def test_a_line_that_is_the_same_as_in_the_base_form_is_marked(self):
        section = self.section(PAVLOVIAN, "Differential Fear Conditioning")
        same = '<div class="kv phase-same"><a href="vocabulary.html#motivator-incentive">incentive</a>'
        self.assertIn(same, section)
        self.assertIn('<td class="kv phase-same">1. ', section)

    def test_a_line_that_differs_shows_the_answer_of_the_base_form(self):
        section = self.section(PAVLOVIAN, "Appetitive Conditioning")
        self.assertIn('motivator-sign-gain">gain</a> <span class="phase-was">(base form: <a href=', section)
        self.assertIn('motivator-sign-loss">loss</a>)</span>', section)

    def test_an_answer_that_is_the_default_of_its_rule_is_marked(self):
        section = self.section(STROOP, "Color-Word Stroop")
        marked = 'rule-respond-based-on-rules-cue-none">none</a> <span class="phase-was">(default)</span></div>'
        self.assertIn(marked, section)
        # an answer that is not the default of its rule has no mark
        line = section.split('rule-respond-based-on-rules-competitor-irrelevant-dimension">irrelevant_dimension</a>')[1]
        self.assertTrue(line.startswith("</div>"), line[:80])
        self.assertIn(phase_form_pages.DEFAULT_LINE, self.pages[STROOP])

    def test_a_rule_of_every_game_at_its_default_is_not_on_the_page(self):
        self.assertNotIn("discrete_trials", self.section(STROOP, "Color-Word Stroop"))

    def test_a_phase_the_variation_adds_is_marked_in_words(self):
        section = self.section(PAVLOVIAN, "Differential Fear Conditioning")
        self.assertIn('working-phase-update-expectation">update_expectation</a> <span class="phase-was">added</span>', section)

    def test_what_is_not_written_is_in_a_box(self):
        section = self.section(PAVLOVIAN, "Contextual Conditioning")
        self.assertIn('<div class="phase-gaps"><b>Not written yet.</b> The stored phases are', section)
        self.assertNotIn("phase-gaps", self.section(PAVLOVIAN, "Differential Fear Conditioning"))

    def test_processes_are_listed_once(self):
        self.assertEqual(self.pages[STROOP].count("## Cognitive processes"), 1)
        self.assertLess(self.pages[STROOP].index("## Cognitive processes"), self.pages[STROOP].index("## Variations"))

    def test_datasets_from_task_models_come_before_guesses(self):
        part = self.pages[STROOP].split("### Datasets")[1]
        self.assertIn("- Second [pilot]: [10.1/b](https://doi.org/10.1/b)\n", part)
        self.assertIn("- First: [on000001](https://nemar.org/dataexplorer/detail?dataset_id=on000001)\n", part)
        self.assertNotIn("`stroop`", part)
        self.assertLess(part.index("Second [pilot]"), part.index("not yet checked"))
        self.assertLess(part.index("not yet checked"), part.index("on000001"))

    def test_a_task_with_one_variation_has_one_section(self):
        page = self.pages[AX_CPT]
        self.assertEqual(len(self.by_id[AX_CPT]["variants"]), 1)
        self.assertIn("The one variation follows, written in full.", page)
        self.assertEqual(page.count('<table class="phase-form">'), 2)

    def test_no_variant_has_a_stored_kind(self):
        self.assertFalse(any("kind" in v for t in self.tasks for v in t.get("variants", [])))


class TestTerms(TaskPagesTestCase):
    def test_every_term_of_a_table_links_to_the_vocabulary_or_is_listed_as_not_defined(self):
        terms = self.phase.terms
        vocabulary = vocabulary_pages._vocabulary(self.game_defs, self.facets, self.phase)
        ids = set(re.findall(r'<span id="([^"]+)"></span>', vocabulary))
        ids |= {"game-types", "settings", "ways-of-combining-games"}  # the headings a key links to
        self.assertGreater(len(terms.uses), 300)
        self.assertLessEqual(set(terms.uses), ids)
        for key, value in list(terms.no_entry) + list(terms.no_definition):
            shown = f"`{key}`" if value is None else f"`{key}`: `{value}`"
            self.assertIn(shown, self.not_written)

    def test_a_working_name_stands_beside_the_stored_name(self):
        page = vocabulary_pages._vocabulary(self.game_defs, self.facets, self.phase)
        phases = page.split("## Game phases\n")[1].split("### Phase names of the stored records\n")[0]
        row = next(line for line in phases.splitlines() if 'id="working-phase-update-expectation"' in line)
        self.assertIn("| Phase | Stored as | Definition | In use |", phases)
        section = page.split("## Working names of the phase form\n")[1]
        self.assertNotIn('working-phase-update-expectation"></span>', section)
        self.assertIn('<a href="#phase-extinction">`extinction`</a>', row)
        self.assertIn("3 tasks, 11 variations; e.g. <a href=", row)
        row = next(line for line in section.splitlines() if 'id="working-study-strategy-carry-out-item"' in line)
        self.assertIn("The player acts each item out.", row)
        self.assertIn("one task only", row)

    def test_a_stored_name_says_under_which_working_name_it_is_shown(self):
        page = vocabulary_pages._vocabulary(self.game_defs, self.facets, self.phase)
        row = next(line for line in page.splitlines() if '<span id="phase-extinction"></span>' in line)
        self.assertIn('shown as <a href="#working-phase-update-expectation">update_expectation</a>', row)

    def test_without_the_phase_form_the_vocabulary_page_has_no_count(self):
        page = vocabulary_pages._vocabulary(self.game_defs, self.facets)
        self.assertNotIn("In use", page)
        self.assertNotIn("Working names of the phase form", page)

    def test_a_borrowed_rule_links_to_the_game_that_defines_it(self):
        anchor, defined = self.phase.terms.target("undergo_conditioning", "retention_interval", "hours_or_days")
        self.assertEqual(anchor, "rule-study-then-be-tested-retention-interval-hours-or-days")
        self.assertTrue(defined)

    def test_two_lists_of_the_same_names_are_the_same_answer_in_any_order(self):
        tables = phase_form_pages._Tables(self.phase.terms, "respond_based_on_rules", {})
        base = {"emotional_aspect": ["explicit_emotion_task", "emotional_stimuli"]}
        line = tables.from_base("emotional_aspect", ["emotional_stimuli", "explicit_emotion_task"], base)
        self.assertIn('class="kv phase-same"', line)
        self.assertEqual(tables.differs, [])
        line = tables.from_base("emotional_aspect", ["emotional_stimuli"], base)
        self.assertIn("(base form: ", line)
        self.assertEqual(len(tables.differs), 1)

    def test_the_default_of_a_rule_is_known_under_the_name_a_page_shows(self):
        terms = self.phase.terms
        self.assertTrue(terms.is_default("respond_based_on_rules", "response_demand", "always_respond"))
        self.assertFalse(terms.is_default("respond_based_on_rules", "response_demand", "withhold_on_some"))
        # a stored rule shown under a working name, with its stored answers or with working answers
        self.assertTrue(terms.is_default("respond_based_on_rules", "asks", "classify"))
        self.assertTrue(terms.is_default("study_then_be_tested", "study_strategy", "attend_to_item"))
        # a line that is not a rule of the game, and a rule of another game
        self.assertFalse(terms.is_default("respond_based_on_rules", "goal", "none"))
        self.assertFalse(terms.is_default("hold_state", "cue", "none"))

    def test_the_mark_of_a_default_comes_before_the_answer_of_the_base_form(self):
        tables = phase_form_pages._Tables(self.phase.terms, "respond_based_on_rules", {})
        line = tables.rule_lines({"competitor": "none"}, {"competitor": "neighbouring_items"})
        self.assertIn('(default)</span> <span class="phase-was">(base form: ', line)
        line = tables.rule_lines({"competitor": "none"}, {"competitor": "none"})
        self.assertIn('class="kv phase-same"', line)
        self.assertIn("(default)", line)

    def test_a_term_with_no_entry_is_plain_text(self):
        self.assertEqual(self.phase.terms.link("respond_based_on_rules", "no_such_term"), "<code>no_such_term</code>")


class TestListings(TaskPagesTestCase):
    def test_a_to_z_has_one_line_per_task_and_variation(self):
        n = len(self.tasks) + sum(len(t.get("variants", [])) for t in self.tasks)
        self.assertEqual(sum(1 for line in self.a_to_z.splitlines() if line.startswith("- ")), n)
        self.assertTrue(self.a_to_z.startswith("# Tasks alphabetically\n"))

    def test_a_to_z_links_a_variation_to_its_section_by_name(self):
        self.assertIn(f'href="{STROOP}.html#variation-counting-stroop"', self.a_to_z)

    def test_the_index_of_base_tasks_counts_the_variations_with_other_phases(self):
        base = {"phases": [{"phase": "perform_game"}]}
        same = {"id": "a", "phases": [{"phase": "perform_game"}]}
        more = {"id": "b", "phases": [{"phase": "perform_game"}, {"phase": "take_test"}]}
        other = {"id": "c", "phases": [{"phase": "take_test"}]}
        count = phase_form_pages.other_phases
        self.assertEqual(count({"base_form": base, "variations": [same, more, other]}), 2)
        self.assertEqual(count({"base_form": base, "variations": [same]}), 0)
        self.assertEqual(count({"base_form": {"phases": []}, "variations": [same, more]}), 2)
        self.assertIn("| Task | Game | Base phases | Variations | Other phases | With gaps |", self.base_tasks)

    def test_the_index_of_base_tasks_has_one_row_per_task_under_its_letter(self):
        rows = [line for line in self.base_tasks.splitlines() if line.startswith("| [")]
        self.assertEqual(len(rows), len(self.tasks))
        letters = re.findall(r"^## (.+)$", self.base_tasks, flags=re.M)
        self.assertEqual(letters, sorted(set(letters)))
        row = next(line for line in rows if line.startswith("| [Pavlovian Conditioning]("))
        self.assertIn(f"]({PAVLOVIAN}.md) | [Undergo conditioning](games/undergo_conditioning.md) | ", row)
        self.assertTrue(row.endswith(">perform_game</a> | 10 | 10 | 7 |"), row)
        self.assertNotIn("Base game `", self.base_tasks)

    def test_first_sentence_skips_abbreviations(self):
        text = "Pictures, e.g. faces, are shown. A second sentence follows."
        self.assertEqual(task_pages._first_sentence(text), "Pictures, e.g. faces, are shown.")

    def test_variation_anchor_is_made_from_the_name(self):
        self.assertEqual(variation_anchor("Manual (Button-Press) Stroop"), "variation-manual-button-press-stroop")


class TestTheCatalogInTheLarge(TaskPagesTestCase):
    def test_there_is_a_page_for_each_game_that_has_a_task(self):
        used = {t["game_type"] for t in self.tasks}
        self.assertEqual(set(self.game_pages), used)
        self.assertEqual(self.n_large, 3 + len(used))
        for game in self.game_defs["game_types"]:
            link = f"[{game['name']}](games/{game['game_type']}.md)"
            self.assertEqual(link in self.catalog, game["game_type"] in used, game["game_type"])

    def test_the_catalog_counts_every_task_and_variation(self):
        n = sum(len(t["variants"]) for t in self.tasks)
        row = next(line for line in self.catalog.splitlines() if line.startswith("| All games |"))
        cells = [c.strip() for c in row.strip("|").split("|")]
        self.assertEqual(cells[1:3], [str(len(self.tasks)), str(n)])
        self.assertEqual(int(cells[3]) + int(cells[4]), n)

    def test_a_game_page_counts_how_the_variations_stand_to_the_base_form(self):
        page = self.game_pages["undergo_conditioning"]
        row = next(line for line in page.splitlines() if line.startswith("| [Pavlovian Conditioning]("))
        self.assertTrue(row.endswith(" | 10 | 0 | 10 | 0 | 7 |"), row)
        departs = page.split("## Variations that depart from their base form")[1]
        self.assertIn("10 variations of 10", departs)
        self.assertIn("1 phase added", departs)
        self.assertIn("(base form: ", departs)

    def test_what_is_not_written_counts_every_gap_sentence(self):
        kinds = load_json(DATA_DIR / "task_phase_defs.json")["gap_kinds"]
        section = self.not_written.split("## Gaps by kind")[1].split("\n## ")[0]
        rows = [line for line in section.splitlines() if line.startswith("| `")]
        self.assertEqual(len(rows), len(kinds))
        sentences = sum(len(v.get("gaps", [])) for f in self.files for v in f["variations"])
        self.assertEqual(sum(int(r.split("|")[3]) for r in rows), sentences)
        for row in rows:
            if int(row.split("|")[3]):
                self.assertIn(".html#variation-", row)
            else:  # a kind that no form has: no sentence, no form and no example
                self.assertTrue(row.endswith(" | 0 | 0 | - |"), row)


class TestGoalLine(TaskPagesTestCase):
    """The line of a phase table that says, in plain words, what the player is trying to do in the phase."""

    def setUp(self):
        self.tables = phase_form_pages._Tables(self.phase.terms, "respond_based_on_rules", {})

    def test_the_goal_is_a_line_of_words_after_a_term_that_links_to_the_vocabulary(self):
        line = self.tables.goal_line({"goal": "name the color"})
        self.assertEqual(line, '<div class="kv"><a href="vocabulary.html#working-goal">goal</a>: name the color</div>')

    def test_a_goal_in_the_words_of_the_base_form_is_marked_as_the_same(self):
        line = self.tables.goal_line({"goal": "name the color"}, "name the color")
        self.assertIn('class="kv phase-same"', line)
        self.assertEqual(self.tables.differs, [])

    def test_a_goal_in_other_words_shows_the_goal_of_the_base_form(self):
        line = self.tables.goal_line({"goal": "name the color"}, "say what is shown")
        self.assertIn('name the color <span class="phase-was">(base form: say what is shown)</span>', line)
        self.assertEqual(self.tables.differs, [("goal", "name the color", "say what is shown")])

    def test_a_phase_whose_goal_a_gap_says_is_missing_reads_not_written(self):
        line = self.tables.goal_line({"goal": None}, "say what is shown")
        self.assertIn("</a>: not written</div>", line)
        self.assertEqual(self.tables.differs, [])

    def test_a_phase_with_no_goal_entry_has_no_line(self):
        self.assertEqual(self.tables.goal_line({"phase": "perform_game"}), "")

    def test_what_a_phase_uses_is_a_line_with_the_number_of_the_earlier_phase(self):
        uses = {"what": "the sum earned", "from": "perform_game_1", "number": 1}
        line = self.tables.uses_line({"uses": uses})
        self.assertEqual(
            line, '<div class="kv"><a href="vocabulary.html#working-uses">uses</a>: the sum earned in phase 1</div>'
        )
        self.assertIn('class="kv phase-same"', self.tables.uses_line({"uses": uses}, "the sum earned"))

    def test_a_phase_that_uses_nothing_has_no_line(self):
        self.assertEqual(self.tables.uses_line({"phase": "perform_game"}), "")

    def test_the_goal_is_the_first_line_of_the_game_information_after_the_game(self):
        phases = [{"phase": "perform_game", "goal": "g", "rules": {}}, {"phase": "take_test", "goal": "h", "rules": {}}]
        table = self.tables.base_table({"game": "respond_based_on_rules", "motivators": {}, "phases": phases})
        goal = '<div class="kv"><a href="vocabulary.html#working-goal">goal</a>: '
        self.assertIn(f"respond_based_on_rules</a></div>{goal}g</div>", table)
        self.assertIn(f"take_test</a></td><td>{goal}h</div>", table)

    def test_a_phase_stands_for_the_base_phase_of_its_name_with_the_same_goal(self):
        base_names, base_goals = ["perform_game", "take_test"], ["find the target", "name the target"]
        learn = {"phase": "perform_game", "goal": "memorize the targets"}
        play = {"phase": "perform_game", "goal": "find the target"}
        test = {"phase": "take_test", "goal": "say where the target was"}
        stands_for = phase_form_pages.stands_for
        self.assertEqual(stands_for(base_names, base_goals, [learn, play, test]), [None, 0, 1])
        self.assertEqual(stands_for(base_names, base_goals, [play, play, test]), [0, None, 1])
        self.assertEqual(stands_for(base_names, base_goals, [learn, test]), [0, 1])
        self.assertEqual(stands_for([], [], [learn]), [None])

    def test_a_phase_with_no_answer_reads_nothing_or_its_act(self):
        phase = {"phase": "perform_game", "rules": {}, "presented": {"material": "A digit sequence."}}
        self.assertIn("<div><b>Responds:</b> nothing</div>", self.tables.additional(phase, {}, {}))
        acted = self.tables.additional({**phase, "act": "presses the keys <in order>"}, {}, {})
        self.assertIn("<div><b>Responds:</b> presses the keys &lt;in order&gt;</div>", acted)
        self.assertNotIn("nothing", acted)

    def test_a_wait_that_nothing_fills_reads_nothing_or_its_act(self):
        wait = {"phase": "hold_in_memory", "rules": {"interval_filler": "nothing"}}
        self.assertIn("<div><b>Responds:</b> nothing</div>", self.tables.additional(wait, {}, {}))
        acted = self.tables.additional({**wait, "act": "carries on"}, {}, {})
        self.assertIn("<div><b>Presented:</b> nothing</div><div><b>Responds:</b> carries on</div>", acted)

    def test_several_phases_are_bullet_points_and_one_phase_is_its_name(self):
        one = self.phase.phase_links([{"phase": "perform_game"}], "study_then_be_tested")
        self.assertEqual(one, '<a href="vocabulary.html#working-phase-perform-game">perform_game</a>')
        three = self.phase.phase_links(
            [{"phase": "perform_game"}, {"phase": None, "label": "a rest"}, {"phase": "take_test"}], "study_then_be_tested"
        )
        self.assertTrue(three.startswith(f'<ul class="phase-list"><li>{one}</li><li>a rest (no phase name)</li><li>'))
        self.assertEqual(three.count("<li>"), 3)
        self.assertEqual(self.phase.phase_links([], "study_then_be_tested"), "none stated")

    def test_the_vocabulary_page_defines_the_goal(self):
        self.assertEqual(self.phase.terms.target("respond_based_on_rules", "goal"), ("working-goal", True))
        self.assertIn("### Lines of a phase in plain words", vocabulary_pages._working_section(self.phase))


if __name__ == "__main__":
    unittest.main()
