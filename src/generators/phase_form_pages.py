"""Render the phase form of the catalog (provisional, 2026-12-30).

Everything here reads task files only: the output of `phase_form.task_files`, one for each task.
No stored record is read, so that the module stays when the stored data is moved to the phase
form and the converter is dropped.

`PhasePages` renders, once, the phase table of every base form and of every variation, and counts
while it does so where each term is used. task_pages.py takes the two sections "Base form" and
"Variations" of a task page from it; vocabulary_pages.py takes the count of every term.

Files written by `generate`, all under docs/source/tasks/ (a generated path):

- by_base_task.md          the index "Tasks by base task": every base task in name order, under a
                           heading for each initial letter, with its game, its base phases and
                           the number of its variations
- phase_form.md            the catalog in phase form: one row for each game
- games/<game_type>.md     one page for each game that has a task: its tasks with their base
                           phases, then the variations that depart from their base form
- not_written.md           what the task pages say is not written, by kind, with counts

A phase table is raw HTML inside the Markdown page, written as one block with no blank line in
it, because a cell holds several lines. Its styles are in docs/source/_static/custom.css. Every
term in a table is a link to its place on tasks/vocabulary.md: a stored term to the anchor it has
there, a working term to the section of working names. No definition is written here; the
definitions are in data/task_game_defs.json, data/task_facet_defs.json and
data/task_phase_defs.json.
"""

from __future__ import annotations

import html
from collections import Counter
from pathlib import Path

from game_defs import EVERY_GAME, shared_rule_names
from generators.utils import count_phrase, table, variation_anchor, vocab_anchor, write_page
from phase_form import base_fit

PROVISIONAL_LINE = (
    "*The base form and the variations are shown in the phase form, which is provisional (2026-12-30): "
    "every name and every definition may change.*"
)
WORKING_SECTION = "working-names-of-the-phase-form"

# The parts of a line of answers that are not its label.
_ANSWER_PARTS = ("options", "when", "told", "note")
_RUN_KEYS = ("io_device", "trial_structure")
# First words that keep their capital after a title ("Presented: Stroop color words").
_PROPER = {
    "Black",
    "Braille",
    "Corsi",
    "English",
    "Hanoi",
    "Heider",
    "I",
    "International",
    "Libet",
    "Likert",
    "London",
    "Navon",
    "Pavlovian",
    "Posner",
    "Raven",
    "Simon",
    "Stroop",
    "Tower",
    "White",
    "Wisconsin",
}


# What the mark "added" beside a phase means; written on every page that uses the mark.
ADDED_LINE = 'A phase marked "added" is a phase of the variation that the base form does not state.'
# The mark after an answer that is the default of its rule, and what the mark means.
DEFAULT_MARK = ' <span class="phase-was">(default)</span>'
DEFAULT_LINE = 'An answer marked "(default)" is the default of its rule.'


def esc(text: object) -> str:
    """Escape text for HTML and turn `code` spans into <code>."""
    parts = html.escape(str(text)).split("`")
    return "".join(p if i % 2 == 0 else "<code>" + p + "</code>" for i, p in enumerate(parts))


def lower_first(text: str) -> str:
    """Return text with its first letter in lower case, unless the first word is an acronym or a proper noun.

    The text follows a title on the same line ("Presented: pairs of words"), so it does not start a
    sentence. A first word is kept as it is when a capital, a digit, a plus sign or a slash follows
    its first letter (RAVLT, CS+, 3D), when it is one letter and a hyphen (N-back), or when it is in
    the list of proper nouns.
    """
    word = text.split(" ", 1)[0].strip(".,:;()'")
    if not word or not word[0].isupper() or word in _PROPER:
        return text
    if any(c.isupper() or c.isdigit() or c in "+/" for c in word[1:]) or word[1:2] == "-":
        return text
    return text[0].lower() + text[1:]


def stands_for(base_names: list, base_goals: list, phases: list[dict]) -> list[int | None]:
    """Return, for each phase of a variation, the place of the base phase it stands for, or None.

    A phase stands for a base phase of its own name: first for one with the same goal, in order;
    then, among the phases and base phases still free, for the first of its name. So where a
    stretch of learning comes before the game, as the memorizing before a search, the game and
    not the learning stands for the one phase of the base form.

    Parameters:
        base_names: The names of the phases of the base form.
        base_goals: Their goals, in the same order; None where none is written.
        phases: The phases of the variation.
    """
    places: list[int | None] = [None] * len(phases)
    free = list(range(len(base_names)))
    for by_goal in (True, False):
        for number, phase in enumerate(phases):
            if places[number] is not None:
                continue
            for place in free:
                same_goal = base_goals[place] is not None and base_goals[place] == phase.get("goal")
                if base_names[place] == phase["phase"] and (same_goal or not by_goal):
                    places[number] = place
                    free.remove(place)
                    break
    return places


def spoken(numbers: list[int]) -> str:
    """Return numbers as "1 and 3" or "1, 2 and 3"."""
    words = [str(n) for n in numbers]
    return words[0] if len(words) == 1 else ", ".join(words[:-1]) + " and " + words[-1]


class Terms:
    """Where each term of a task file is defined on tasks/vocabulary.md, and where it is used.

    Parameters:
        game_defs: The loaded data/task_game_defs.json.
        facets: The facets of data/task_facet_defs.json.
        phase_defs: The loaded data/task_phase_defs.json.
        names: Task id -> canonical name, for the example a count links to.
    """

    def __init__(self, game_defs: dict, facets: list[dict], phase_defs: dict, names: dict[str, str]) -> None:
        self.names = names
        self.game_names = {g["game_type"]: g["name"] for g in game_defs["game_types"]}
        self.shared = shared_rule_names(game_defs)
        self.rules = {
            (g["game_type"], r["rule"]): {v["value"]: v["definition"] for v in r["values"]}
            for g in game_defs["game_types"]
            for r in g.get("rules", [])
        }
        self.questions = {
            (g["game_type"], r["rule"]): r["question"] for g in game_defs["game_types"] for r in g.get("rules", [])
        }
        # (game, rule as a page shows it) -> the default of the rule, as a page shows it
        self.defaults = {
            (g["game_type"], r["rule"]): r["default"]
            for g in game_defs["game_types"]
            for r in g.get("rules", [])
            if r.get("default") is not None
        }
        for term in phase_defs["terms"]:
            stored = self.defaults.get((term.get("game"), term.get("stored_as")))
            if term["kind"] == "rule" and stored is not None:
                shown = [v["value"] for v in term.get("values") or [] if stored in (v.get("stored_as") or [])]
                self.defaults[(term["game"], term["key"])] = shown[0] if shown else stored
        self.motivators = {m["key"]: {v["value"]: v["definition"] for v in m["values"]} for m in game_defs["motivators"]}
        self.facets = {f["facet"]: {v["value"]: v["definition"] for v in f["values"]} for f in facets}
        self.facet_questions = {f["facet"]: f["question"] for f in facets}
        self.settings = {s["setting"]: s["definition"] for s in game_defs["settings"]}
        self.hows = {c["how"]: c["definition"] for c in game_defs["combinations"]}
        self.answers = {
            p["part"]: {v["value"]: v["definition"] for v in p.get("values", [])} for p in game_defs["responses"]["parts"]
        }
        self.stored_phases = {p["phase"]: p["definition"] for p in game_defs["phases"]}
        self.working = {t["key"]: t for t in phase_defs["terms"]}
        # anchor -> the tasks and the variations that show the term, and one of them to link to
        self.uses: dict[str, dict] = {}
        # (key, value) of a term a page shows that has no entry on the vocabulary page, or no definition there
        self.no_entry: dict[tuple[str, str | None], dict] = {}
        self.no_definition: dict[tuple[str, str | None], dict] = {}
        # A stored value that the pages show under a working name: stored anchor -> working (key, value).
        self.shown_as: dict[str, list[tuple[str, str]]] = {}
        for term in phase_defs["terms"]:
            for value in term.get("values") or []:
                for stored in value.get("stored_as") or []:
                    anchor = self.stored_anchor(term, stored)
                    if anchor:
                        self.shown_as.setdefault(anchor, []).append((term["key"], value["value"]))
        # The form being rendered: (task id, variation id or None, variation name or None).
        self.context: tuple[str, str | None, str | None] | None = None

    # ------------------------------------------------------------------ where a term is defined

    def definition(self, term: dict, value: dict) -> str:
        """Return the definition of one value of a working term, or "" when none is written.

        A phase with no definition of its own takes the definition of the stored phase it stands for.
        """
        text = value.get("definition") or ""
        if not text and term["kind"] == "phase" and value.get("stored_as"):
            text = self.stored_phases.get(value["stored_as"][0], "")
        return (text + " " + (value.get("note") or "")).strip()

    def is_default(self, game: str, key: str, value: object) -> bool:
        """Return whether an answer a page shows is the default of its rule.

        Parameters:
            game: The game type of the form.
            key: The rule, under the name a page shows.
            value: The answer a page shows.
        """
        return (game, key) in self.defaults and self.defaults[(game, key)] == value

    def question(self, term: dict) -> str:
        """Return the question of a working term: its own, or the one of the stored name it stands for."""
        if term.get("question"):
            return term["question"]
        stored = term.get("stored_as")
        if term["kind"] == "facet" and term.get("stored_kind") != "rule":
            return self.facet_questions.get(stored, "")
        return self.questions.get((term.get("game"), stored), "")

    def home(self, game: str, rule: str) -> str:
        """Return where the vocabulary page lists a rule: under its game type, or under the rules of every game."""
        return EVERY_GAME if rule in self.shared else game

    def stored_anchor(self, term: dict, stored: str) -> str | None:
        """Return the anchor of a stored name that one value of a working term stands for."""
        if term["kind"] == "phase":
            return vocab_anchor("phase", stored) if stored in self.stored_phases else None
        game, rule = term.get("game"), term.get("stored_as")
        if rule and stored in self.rules.get((game, rule), {}):
            return vocab_anchor("rule", self.home(game, rule), rule, stored)
        for (other_game, other_rule), values in self.rules.items():
            if other_game == game and stored in values:
                return vocab_anchor("rule", self.home(game, other_rule), other_rule, stored)
        return None

    def stored_key_anchor(self, term: dict) -> str | None:
        """Return the anchor of the stored rule or facet a working term stands for, if it stands for one."""
        stored = term.get("stored_as")
        if not stored:
            return None
        if term["kind"] == "facet" and term.get("stored_kind") != "rule":
            return vocab_anchor("facet", stored) if stored in self.facets else None
        return (
            vocab_anchor("rule", self.home(term["game"], stored), stored) if (term.get("game"), stored) in self.rules else None
        )

    def _working(self, term: dict, value: str | None) -> tuple[str | None, bool]:
        key = term["key"]
        if value is None:
            return vocab_anchor("working", key), True
        for entry in term.get("values") or []:
            if entry["value"] == value:
                return vocab_anchor("working", key, value), bool(self.definition(term, entry))
        stored = term.get("stored_as")
        if not stored:
            return None, False
        if term["kind"] == "facet" and term.get("stored_kind") != "rule":
            plain = value.removesuffix(term.get("value_suffix") or "")
            return (vocab_anchor("facet", stored, plain), True) if plain in self.facets.get(stored, {}) else (None, False)
        if value in self.rules.get((term.get("game"), stored), {}):
            return vocab_anchor("rule", self.home(term["game"], stored), stored, value), True
        return None, False

    def target(self, game: str, key: str, value: str | None = None) -> tuple[str | None, bool]:
        """Return the anchor of a term on tasks/vocabulary.md and whether it has a definition there.

        A working term is looked up first, unless the game stores a rule of the same name; then
        the rules of the game, the keys every game shares, the motivators, the facets, and last a
        rule of the same name in another game (a rule a form borrows, as a form of Pavlovian
        conditioning borrows `retention_interval`).

        Parameters:
            game: The game type of the form the term is shown in.
            key: The term on the left of a line.
            value: The answer on the right, or None for the term itself.
        """
        term = self.working.get(key)
        if term is not None and (game, key) not in self.rules:
            return self._working(term, value)
        if (game, key) in self.rules:
            return self._rule(game, key, value)
        if key in ("game", "combined_with"):
            if value is None:
                return ("game-types" if key == "game" else "ways-of-combining-games"), True
            return (vocab_anchor("game", value), True) if value in self.game_names else (None, False)
        if key == "how":
            if value is None:
                return "ways-of-combining-games", True
            return (vocab_anchor("how", value), True) if value in self.hows else (None, False)
        if key == "settings":
            if value is None:
                return "settings", True
            return (vocab_anchor("setting", value), True) if value in self.settings else (None, False)
        for kind, group in (("response", self.answers), ("motivator", self.motivators), ("facet", self.facets)):
            if key in group:
                if value is None:
                    return vocab_anchor(kind, key), True
                return (vocab_anchor(kind, key, value), bool(group[key][value])) if value in group[key] else (None, False)
        for other_game, rule in self.rules:
            if rule == key and (value is None or value in self.rules[(other_game, rule)]):
                return self._rule(other_game, key, value)
        return None, False

    def _rule(self, game: str, rule: str, value: str | None) -> tuple[str | None, bool]:
        if value is None:
            return vocab_anchor("rule", self.home(game, rule), rule), True
        values = self.rules[(game, rule)]
        return (
            (vocab_anchor("rule", self.home(game, rule), rule, value), bool(values[value]))
            if value in values
            else (None, False)
        )

    # ------------------------------------------------------------------ links and counts

    def link(self, game: str, key: str, value: object = None, prefix: str = "") -> str:
        """Return a term as a link to its definition, or as plain code when the vocabulary has no entry for it.

        Parameters:
            game: The game type of the form the term is shown in.
            key: The term on the left of a line.
            value: The answer on the right, or None to link the term itself.
            prefix: Path from the linking page's directory to tasks/ ("" from tasks/).
        """
        text = esc(key if value is None else value)
        anchor, defined = self.target(game, key, None if value is None else str(value))
        if self.context is not None:
            if anchor is None:
                self._count(self.no_entry, (key, None if value is None else str(value)))
            else:
                self._count(self.uses, anchor)
                if not defined:
                    self._count(self.no_definition, (key, None if value is None else str(value)))
        if anchor is None:
            return f"<code>{text}</code>"
        return f'<a href="{prefix}vocabulary.html#{anchor}">{text}</a>'

    def _count(self, where: dict, what: object) -> None:
        task_id, variation_id, name = self.context
        use = where.setdefault(what, {"tasks": set(), "variations": set(), "example": None})
        use["tasks"].add(task_id)
        if variation_id is not None:
            use["variations"].add(variation_id)
            if use["example"] is None or use["example"][1] is None:
                use["example"] = (task_id, name)
        elif use["example"] is None:
            use["example"] = (task_id, None)

    def example(self, use: dict, prefix: str = "") -> str:
        """Return a link to the one form a count gives as its example."""
        task_id, name = use["example"]
        if name is None:
            return f'<a href="{prefix}{task_id}.html">{html.escape(self.names[task_id])}</a>'
        return f'<a href="{prefix}{task_id}.html#{variation_anchor(name)}">{html.escape(name)}</a>'

    def counts(self, use: dict) -> str:
        """Return "N tasks, M variations", and "one task only" where that is so."""
        text = f"{count_phrase(len(use['tasks']), 'task')}, {count_phrase(len(use['variations']), 'variation')}"
        return text + ("; one task only" if len(use["tasks"]) == 1 else "")

    def in_use(self, anchor: str) -> str:
        """Return the cell "In use" of one row of tasks/vocabulary.md.

        Parameters:
            anchor: The anchor of the row.
        """
        use = self.uses.get(anchor)
        if use:
            return f"{self.counts(use)}; e.g. {self.example(use)}"
        shown = self.shown_as.get(anchor)
        if shown:
            links = ", ".join(f'<a href="#{vocab_anchor("working", key, value)}">{value}</a>' for key, value in shown)
            return f"shown as {links}"
        return "not on a task page"


class _Tables:
    """The phase tables of the forms of one task.

    Parameters:
        terms: The term index, which also counts what is shown.
        game: The game type of the task.
        names: Task id -> canonical name, for a second game that is a task.
    """

    def __init__(self, terms: Terms, game: str, names: dict[str, str]) -> None:
        self.terms = terms
        self.game = game
        self.names = names
        # (key, answer, answer of the base form) of every line of the form being rendered that differs
        self.differs: list[tuple[str, object, object]] = []

    def link(self, key: str, value: object = None) -> str:
        return self.terms.link(self.game, key, value)

    def kv(self, key: str, values: object, same: bool = False, after: str = "") -> str:
        """Return one line `key: value`, both linked."""
        values = values if isinstance(values, list) else [values]
        shown = ", ".join(self.link(key, v) for v in values)
        return f'<div class="kv{" phase-same" if same else ""}">{self.link(key)}: {shown}{after}</div>'

    def from_base(self, key: str, values: object, base: dict, mark: str = "") -> str:
        """Return one line `key: value`, marked when the base form states the same answer.

        A line that is the same as in the base form is gray and in italics: two signs, so that the
        mark does not rest on color alone. Where the base form states another answer, that answer
        is shown after the line. Two lists of the same names are the same answer in any order.

        Parameters:
            key: The term of the line.
            values: Its answer, or its answers.
            base: What the base form states, or an empty map for the base form itself.
            mark: A remark that follows the answer, such as the mark of a default.
        """
        if key not in base:
            return self.kv(key, values, after=mark)
        was = base[key]
        if was == values or (
            isinstance(was, list) and isinstance(values, list) and sorted(map(str, was)) == sorted(map(str, values))
        ):
            return self.kv(key, values, same=True, after=mark)
        self.differs.append((key, values, base[key]))
        was = base[key] if isinstance(base[key], list) else [base[key]]
        note = ", ".join(self.link(key, v) for v in was)
        return self.kv(key, values, after=f'{mark} <span class="phase-was">(base form: {note})</span>')

    def response_lines(self, phase: dict) -> str:
        """Return the lines of what the player responds with in a phase, each answer under its stored label."""
        lines = []
        for response in phase["responses"]:
            label = next(k for k in response if k not in _ANSWER_PARTS)
            lines.append(f'<div class="kv">{self.link("label", label)}: {self.link("form", response[label])}</div>')
            if "options" in response:
                lines.append(f'<div class="kv">{self.link("options")}: {esc(response["options"])}</div>')
            lines += [self.kv(k, response[k]) for k in ("when", "told") if k in response]
            if "note" in response:
                lines.append(f"<div>{esc(response['note'])}</div>")
        return "".join(lines)

    @staticmethod
    def common_run(var: dict) -> dict:
        """Return the facts about how a phase is run that are the same in every one of several phases."""
        phases = [p for p in var["phases"] if any(k in p for k in _RUN_KEYS)]
        if len(phases) < 2:
            return {}
        return {k: phases[0][k] for k in _RUN_KEYS if k in phases[0] and all(p.get(k) == phases[0][k] for p in phases)}

    @staticmethod
    def titled(title: str, text: str, lines: str) -> str:
        """Return a title with its text on the same line and its lines indented under it."""
        head = f"<div><b>{title}:</b> {text}</div>" if text else f"<div><b>{title}:</b></div>"
        return head + (f'<div class="phase-sub">{lines}</div>' if lines else "")

    def additional(self, phase: dict, common: dict, base: dict) -> str:
        """Return the third column of a phase: what is presented, the response and how the phase is run.

        Where no answer is collected the response reads "nothing", or the act of the phase where
        one is written: what the player does, such as the movement that is the game.
        """
        act = esc(phase["act"]) if "act" in phase else "nothing"
        if phase["phase"] == "hold_in_memory":
            if phase["rules"].get("interval_filler") != "nothing":
                return ""
            return self.titled("Presented", "nothing", "") + self.titled("Responds", act, "")
        presented = phase.get("presented", {})
        out = self.titled(
            "Presented",
            esc(lower_first(presented.get("material", "not written"))),
            "".join(self.from_base(k, v, base) for k, v in presented.items() if k != "material"),
        )
        if phase.get("responses"):
            out += self.titled("Responds", "", self.response_lines(phase))
        elif "responses" in phase:
            out += self.titled("Responds", "not written", "")
        else:
            out += self.titled("Responds", act, "")
        run = "".join(self.kv(k, phase[k]) for k in _RUN_KEYS if k in phase and k not in common)
        if run:
            out += self.titled("Run", "", run)
        return out

    def rule_lines(self, rules: dict, base: dict, words: dict | None = None) -> str:
        """Return the lines of the column "Game information"; the words of a rule are indented under its line.

        An answer that is the default of its rule is followed by the mark "(default)".

        Parameters:
            rules: The rules of the phase.
            base: What the base form states, or an empty map for the base form itself.
            words: Rule -> the words that say its answer for this form, where any are written.
        """
        words = words or {}
        out = []
        for key, value in rules.items():
            mark = DEFAULT_MARK if self.terms.is_default(self.game, key, value) else ""
            out.append(self.from_base(key, value, base, mark))
            if key in words:
                out.append(f'<div class="phase-sub">{esc(words[key])}</div>')
        return "".join(out)

    def goal_line(self, phase: dict, base_goal: str | None = None) -> str:
        """Return the line that says what the player is trying to do in a phase, in plain words.

        The line is the first of the column "Game information", after the game in the first
        phase. A goal in the same words as the
        goal of the phase of the base form is marked as every line that is the same; one in other
        words has the goal of the base form after it. A phase whose goal a gap says is not written
        reads "not written"; a phase with no goal entry has no line.

        Parameters:
            phase: The phase of a base form or of a variation.
            base_goal: The goal of the phase of the base form that this phase stands for, if any.
        """
        if "goal" not in phase:
            return ""
        goal = phase["goal"]
        if goal is None:
            return f'<div class="kv">{self.link("goal")}: not written</div>'
        same, after = "", ""
        if base_goal == goal:
            same = " phase-same"
        elif base_goal:
            self.differs.append(("goal", goal, base_goal))
            after = f' <span class="phase-was">(base form: {esc(base_goal)})</span>'
        return f'<div class="kv{same}">{self.link("goal")}: {esc(goal)}{after}</div>'

    def uses_line(self, phase: dict, base_what: str | None = None) -> str:
        """Return the line that says what a phase takes from an earlier phase, or "" where it has none.

        The line follows the goal: the words, then the number of the earlier phase. A line in
        the words of the phase of the base form is marked as every line that is the same.

        Parameters:
            phase: The phase of a base form or of a variation.
            base_what: What the phase of the base form that this phase stands for uses, if anything.
        """
        if "uses" not in phase:
            return ""
        use = phase["uses"]
        same = " phase-same" if base_what == use["what"] else ""
        return f'<div class="kv{same}">{self.link("uses")}: {esc(use["what"])} in phase {use["number"]}</div>'

    def phase_name(self, phase: dict) -> str:
        """Return the name of a phase as a link, or the label of a phase that has no name."""
        if phase["phase"] is None:
            return f'{esc(phase["label"])} <span class="phase-was">(no phase name)</span>'
        return self.link("phase", phase["phase"])

    def combined_lines(self, combined: list[dict] | None) -> str:
        """Return the lines of the second games stored with a task or a variation, as stored."""
        out = ""
        for entry in combined or []:
            if "game_type" in entry:
                second = self.link("combined_with", entry["game_type"])
            else:
                second = f'<a href="{entry["task"]}.html">{html.escape(self.names.get(entry["task"], entry["task"]))}</a>'
            out += f'<div class="kv">{self.link("combined_with")}: {second}, {self.link("how")}: {self.link("how", entry["how"])}</div>'
            if entry.get("note"):
                out += f'<div class="phase-sub">{esc(entry["note"])}</div>'
        return out

    def stored_today(self, var: dict) -> str:
        """Return, folded, the facts that are stored as rules today and are not shown as rules on the page."""
        stored = var.get("stored_as_rules_today")
        if not stored:
            return ""
        lines = "".join(self.kv(k, v) for k, v in stored.items())
        return (
            '<details class="phase-stored"><summary>Stored today as rules of this form</summary>'
            f'<div class="phase-sub">{lines}</div></details>'
        )

    @staticmethod
    def stated_by(base: dict) -> dict:
        """Return what the base form states, as one map from a term to its answer."""
        stated = {"game": base["game"], **base["motivators"], **base.get("task_facets", {})}
        for phase in base["phases"]:
            stated.update(phase["rules"])
            stated.update(phase.get("presented", {}))
        stated["phases"] = [phase["phase"] for phase in base["phases"]]
        stated["goals"] = [phase.get("goal") for phase in base["phases"]]
        stated["uses"] = [phase.get("uses", {}).get("what") for phase in base["phases"]]
        if base.get("settings"):
            stated["settings"] = base["settings"]
        return stated

    _HEAD = '<table class="phase-form"><tr><th>Phase</th><th>Game information</th><th>Additional information</th></tr>'

    def base_table(self, base: dict) -> str:
        """Return the base form as a table: a row for each phase of the game, and a row for the whole task."""
        rows = []
        for number, phase in enumerate(base["phases"], 1):
            rules = (self.kv("game", base["game"]) if number == 1 else "") + self.goal_line(phase) + self.uses_line(phase)
            rules += self.rule_lines(phase["rules"], {})
            more = ""
            if phase.get("presented"):
                more = self.titled("Presented", "", "".join(self.kv(k, v) for k, v in phase["presented"].items()))
            rows.append(f'<tr><td class="kv">{number}. {self.phase_name(phase)}</td><td>{rules}</td><td>{more}</td></tr>')
        more = "".join(self.kv(k, v) for k, v in base["motivators"].items())
        more += "".join(self.kv(k, v) for k, v in base.get("task_facets", {}).items())
        if base.get("settings"):
            more += self.kv("settings", base["settings"])
        more += self.combined_lines(base.get("combined_with"))
        if not rows:
            rows.append(
                f"<tr><td>No phase is the same in every variation</td><td>{self.kv('game', base['game'])}</td><td></td></tr>"
            )
        rows.append(f'<tr class="phase-all"><td>Whole task</td><td></td><td>{more}</td></tr>')
        return self._HEAD + "".join(rows) + "</table>"

    def form_table(self, var: dict, base: dict) -> str:
        """Return one variation as a table of three columns: the phase, its rules, and additional information.

        The variation is complete; a line that the base form states with the same answer is marked.

        Parameters:
            var: The variation of a task file.
            base: What the base form states, from `stated_by`.
        """
        common = self.common_run(var)
        order = var.get("experiment_orchestration", {}).get("order", [])
        ids = [p["id"] for p in var["phases"]]
        rows = []
        places = stands_for(base["phases"], base["goals"], var["phases"])
        for number, (phase, place) in enumerate(zip(var["phases"], places, strict=True), 1):
            added, same, base_goal, base_what = ' <span class="phase-was">added</span>', "", None, None
            if not base["phases"]:
                added = ""  # the base form states no phases, so no phase is added to them
            elif place is not None:
                base_goal, base_what = base["goals"][place], base["uses"][place]
                added, same = "", " phase-same"
            game = self.from_base("game", base["game"], base) if number == 1 else ""
            rows.append(
                f'<tr><td class="kv{same}">{number}. {self.phase_name(phase)}{added}</td>'
                f"<td>{game}{self.goal_line(phase, base_goal)}{self.uses_line(phase, base_what)}"
                f"{self.rule_lines(phase['rules'], base, phase.get('words'))}</td>"
                f"<td>{self.additional(phase, common, base)}</td></tr>"
            )
        for entry in order:
            if isinstance(entry, dict):
                numbers = spoken([ids.index(i) + 1 for i in entry["repeat"]])
                what = (
                    f"Phase {numbers} is run"
                    if len(entry["repeat"]) == 1
                    else f"Phases {numbers} are run one after the other,"
                )
                rows.append(
                    f'<tr class="phase-all"><td>again and again</td><td>{self.kv("cycles", entry["cycles"])}</td>'
                    f"<td>{what} several times.</td></tr>"
                )
        if common:
            run = [n for n, p in enumerate(var["phases"], 1) if any(k in p for k in _RUN_KEYS)]
            label = "Every phase" if len(run) == len(var["phases"]) else "Phases " + spoken(run)
            lines = "".join(self.kv(k, v) for k, v in common.items())
            rows.append(f'<tr class="phase-all"><td>{label}</td><td></td><td>{lines}</td></tr>')
        pairs = list(var["motivators"].items()) + list(var.get("task_facets", {}).items())
        if var.get("settings"):
            pairs.append(("settings", var["settings"]))
        whole = "".join(self.from_base(k, v, base) for k, v in pairs) + self.combined_lines(var.get("combined_with"))
        if whole:
            rows.append(f'<tr class="phase-all"><td>Whole task</td><td></td><td>{whole}</td></tr>')
        return self._HEAD + "".join(rows) + "</table>"


class PhasePages:
    """The rendered phase form of every task, and the counts the pages in the large are made of.

    Parameters:
        task_files: The task files of the catalog, from `phase_form.task_files`.
        game_defs: The loaded data/task_game_defs.json.
        facets: The facets of data/task_facet_defs.json.
        phase_defs: The loaded data/task_phase_defs.json.
    """

    def __init__(self, task_files: list[dict], game_defs: dict, facets: list[dict], phase_defs: dict) -> None:
        self.files = {f["id"]: f for f in task_files}
        self.game_defs = game_defs
        self.phase_defs = phase_defs
        self.names = {f["id"]: f["name"] for f in task_files}
        self.terms = Terms(game_defs, facets, phase_defs, self.names)
        self._base: dict[str, str] = {}
        self._forms: dict[str, str] = {}
        # variation id -> the lines on which the variation gives another answer than its base form
        self.differs: dict[str, list[tuple[str, object, object]]] = {}
        for task_file in task_files:
            tables = _Tables(self.terms, task_file["base_form"]["game"], self.names)
            self.terms.context = (task_file["id"], None, None)
            self._base[task_file["id"]] = tables.base_table(task_file["base_form"])
            stated = tables.stated_by(task_file["base_form"])
            for var in task_file["variations"]:
                self.terms.context = (task_file["id"], var["id"], var["name"])
                tables.differs = []
                self._forms[var["id"]] = tables.form_table(var, stated) + tables.stored_today(var)
                self.differs[var["id"]] = tables.differs
        self.terms.context = None

    # ------------------------------------------------------------------ the sections of a task page

    def base_form_section(self, task_id: str) -> str:
        """Return the section "Base form" of a task page, in Markdown.

        Parameters:
            task_id: The task.
        """
        base = self.files[task_id]["base_form"]
        parts = [
            "## Base form\n\n",
            "What every variation has. Each variation below is written in full.\n"
            '<span class="phase-same">A line in gray italics is the same as in the base form.</span>\n'
            "Where a variation differs, the answer of the base form is shown beside its own, and a\n"
            f"phase it adds is marked. {DEFAULT_LINE} Every term links to its definition in the\n"
            "[game vocabulary](vocabulary.md).\n\n",
        ]
        if base.get("does"):
            parts.append(f"**Does:** {' '.join(base['does'])}\n\n")
        if base.get("compares"):
            parts.append(f"**Compares:** {base['compares']}\n\n")
        parts.append(self._base[task_id] + "\n\n")
        for label, key in (("Varies", "varies"), ("Measures", "measures")):
            if base.get(key):
                parts.append(f"**{label}:** {'; '.join(base[key])}\n\n")
        return "".join(parts)

    def variations_intro(self, task_id: str) -> str:
        """Return the sentence under the heading "Variations" of a task page."""
        task_file = self.files[task_id]
        n = len(task_file["variations"])
        base = [p["phase"] for p in task_file["base_form"]["phases"]]
        adds = base and any(_added(base, [p["phase"] for p in v["phases"]]) for v in task_file["variations"])
        added = f"{ADDED_LINE}\n" if adds else ""
        if n == 1:
            return f"The one variation follows, written in full.\n{added}\n"
        return f"The {n} variations follow, each written in full, in the stored order and all on the same level.\n{added}\n"

    def variation_section(self, task_id: str, var: dict, level: int = 3, extra: list[str] | None = None) -> str:
        """Return the section of one variation of a task page, in Markdown.

        The anchor made from the variation's name (`variation_anchor`) stands just above the
        heading, so that every link to the variation lands on its section.

        Parameters:
            task_id: The task.
            var: The variation of the task file.
            level: The level of the heading.
            extra: Lines to end the section with, such as the processes the variation also engages.
        """
        parts = [
            f'<div id="{variation_anchor(var["name"])}" class="variation-anchor"></div>\n\n',
            f"{'#' * level} {var['name']}\n\n",
        ]
        if var.get("description"):
            parts.append(f"{var['description']}\n\n")
        if var.get("comparison"):
            parts.append(f"**Compares:** {var['comparison']}\n\n")
        if var.get("gaps"):
            gaps = " ".join(esc(g) for g in var["gaps"])
            parts.append(f'<div class="phase-gaps"><b>Not written yet.</b> {gaps}</div>\n\n')
        parts.append(self._forms[var["id"]] + "\n\n")
        parts.extend(line + "\n\n" for line in extra or [])
        return "".join(parts)

    # ------------------------------------------------------------------ counts

    def phase_links(self, phases: list[dict], game: str, prefix: str = "") -> str:
        """Return the names of the phases of a form as links, in order; "none stated" for a base form with none.

        One phase is its name alone; several are a list of bullet points, one phase on a line.
        """
        if not phases:
            return "none stated"
        out = []
        for phase in phases:
            if phase["phase"] is None:
                out.append(f"{html.escape(phase.get('label') or 'a phase')} (no phase name)")
            else:
                out.append(self.terms.link(game, "phase", phase["phase"], prefix))
        if len(out) == 1:
            return out[0]
        return '<ul class="phase-list">' + "".join(f"<li>{name}</li>" for name in out) + "</ul>"

    def variation_link(self, task_id: str, var: dict, prefix: str = "") -> str:
        """Return a link to the section of a variation on its task page."""
        return f'<a href="{prefix}{task_id}.html#{variation_anchor(var["name"])}">{html.escape(var["name"])}</a>'

    def games_in_use(self) -> list[dict]:
        """Return the game types that have a task, in the order of the vocabulary."""
        used = {f["base_form"]["game"] for f in self.files.values()}
        return [g for g in self.game_defs["game_types"] if g["game_type"] in used]

    def asks(self, task_file: dict) -> str | None:
        """Return what the rule asks as the base form of a task states it, if it states it."""
        for phase in task_file["base_form"]["phases"]:
            if "asks" in phase["rules"]:
                return phase["rules"]["asks"]
        return None


# ---------------------------------------------------------------------------
# The pages in the large
# ---------------------------------------------------------------------------


def generate(docs_dir: Path, phase: PhasePages) -> int:
    """Write the index of base tasks, the catalog in phase form, the pages by game and what is not written.

    Parameters:
        docs_dir: The docs/source/ root.
        phase: The rendered phase form of the catalog.

    Returns:
        The number of files written.
    """
    tasks_dir = docs_dir / "tasks"
    write_page(tasks_dir / "by_base_task.md", _base_tasks(phase))
    write_page(tasks_dir / "phase_form.md", _catalog(phase))
    games = phase.games_in_use()
    for game in games:
        write_page(tasks_dir / "games" / f"{game['game_type']}.md", _game_page(phase, game))
    write_page(tasks_dir / "not_written.md", _not_written(phase))
    return 3 + len(games)


def _short(name: str) -> str:
    return name[: -len(" Task")] if name.endswith(" Task") else name


def other_phases(task_file: dict) -> int:
    """Return the number of variations of a task whose phases are not exactly the phases of its base form.

    Parameters:
        task_file: One task file.
    """
    return sum(1 for kind in base_fit(task_file).values() if kind != "exactly")


def _gaps(task_file: dict) -> int:
    return sum(1 for v in task_file["variations"] if v.get("gaps"))


def _base_tasks(phase: PhasePages) -> str:
    """Return the Markdown of by_base_task.md, the index "Tasks by base task"."""
    files = sorted(phase.files.values(), key=lambda f: f["name"].casefold())
    game_names = phase.terms.game_names
    parts = [
        "# Tasks by base task\n\n",
        f"The {len(files)} base tasks of the catalog in name order. Each name links to the page of the\n"
        "task, which gives its base form and then each of its variations in a section of its own.\n"
        "The game links to the page of that game, and each phase to its definition in the\n"
        "[game vocabulary](vocabulary.md). [Tasks alphabetically](tasks_alphabetically.md) lists the\n"
        "variations by name as well.\n\n",
        'The base phases are the phases that every variation of the task has. The column "Other phases"\n'
        "counts the variations whose phases are not exactly those: a variation that adds a phase or has\n"
        "other phases. Where a base form states no phases, every variation is counted. The page of the\n"
        "task shows the phases of each variation.\n\n",
        PROVISIONAL_LINE + "\n\n",
    ]
    letter, rows = "", []

    def close() -> None:
        if rows:
            parts.append(table(["Task", "Game", "Base phases", "Variations", "Other phases", "With gaps"], rows) + "\n\n")
            rows.clear()

    for task_file in files:
        initial = task_file["name"][0].upper() if task_file["name"][0].isalpha() else "0-9"
        if initial != letter:
            close()
            parts.append(f"## {initial}\n\n")
            letter = initial
        game = task_file["base_form"]["game"]
        rows.append(
            [
                f"[{_short(task_file['name'])}]({task_file['id']}.md)",
                f"[{game_names[game]}](games/{game}.md)",
                phase.phase_links(task_file["base_form"]["phases"], game),
                str(len(task_file["variations"])),
                str(other_phases(task_file)) if other_phases(task_file) else "-",
                str(_gaps(task_file)) if _gaps(task_file) else "-",
            ]
        )
    close()
    return "".join(parts).rstrip("\n") + "\n"


def _catalog(phase: PhasePages) -> str:
    """Return the Markdown of phase_form.md: the catalog in phase form, one row for each game."""
    files = list(phase.files.values())
    forms = [v for f in files for v in f["variations"]]
    in_use = {g["game_type"] for g in phase.games_in_use()}
    parts = [
        "# Catalog in phase form\n\n",
        PROVISIONAL_LINE + "\n\n",
        f"The catalog holds {len(files)} tasks and {len(forms)} variations. Each form is written as a\n"
        "list of phases: for each phase the game information (the game and its rules) and the\n"
        "additional information (what is presented, what the player responds with, how the phase\n"
        "is run).\n\n",
        "- [Tasks by base task](by_base_task.md) lists every task with its base phases.\n",
        "- The page of a game, linked in the table below, lists its tasks and the variations that\n"
        "  depart from their base form.\n",
        f'- The <a href="vocabulary.html#{WORKING_SECTION}">working names of the phase form</a> are defined\n'
        "  in the game vocabulary, which also says how much each term is in use.\n",
        "- [What is not written](not_written.md) counts the gaps by kind.\n\n",
        "## Games\n\n",
    ]
    rows = []
    for game in phase.game_defs["game_types"]:
        gt = game["game_type"]
        mine = [f for f in files if f["base_form"]["game"] == gt]
        mine_forms = [v for f in mine for v in f["variations"]]
        rows.append(
            [
                f"[{game['name']}](games/{gt}.md)" if gt in in_use else game["name"],
                str(len(mine)),
                str(len(mine_forms)),
                str(sum(1 for v in mine_forms if len(v["phases"]) == 1)),
                str(sum(1 for v in mine_forms if len(v["phases"]) > 1)),
                str(sum(1 for v in mine_forms if v.get("gaps"))),
            ]
        )
    rows.append(
        [
            "All games",
            str(len(files)),
            str(len(forms)),
            str(sum(1 for v in forms if len(v["phases"]) == 1)),
            str(sum(1 for v in forms if len(v["phases"]) > 1)),
            str(sum(1 for v in forms if v.get("gaps"))),
        ]
    )
    parts.append(table(["Game", "Tasks", "Variations", "One phase", "Several phases", "With gaps"], rows) + "\n\n")
    parts.append("```{toctree}\n:hidden:\n:maxdepth: 1\n\n")
    parts.extend(f"{g['name']} <games/{g['game_type']}>\n" for g in phase.games_in_use())
    parts.append("```\n")
    return "".join(parts)


def _added(base: list[str | None], names: list[str | None]) -> list[str | None]:
    """Return the phases of a form that are beyond the phases of its base form."""
    left = list(base)
    out = []
    for name in names:
        if name in left:
            left.remove(name)
        else:
            out.append(name)
    return out


def _game_page(phase: PhasePages, game: dict) -> str:
    """Return the Markdown of the page of one game: its tasks, then the variations that depart from their base form."""
    gt = game["game_type"]
    terms = phase.terms
    files = sorted((f for f in phase.files.values() if f["base_form"]["game"] == gt), key=lambda f: f["name"].casefold())
    forms = sum(len(f["variations"]) for f in files)
    with_asks = any(phase.asks(f) for f in files)
    parts = [
        f"# {game['name']}\n\n",
        PROVISIONAL_LINE + "\n\n",
        f"{game['what_the_player_does']} Game type {terms.link(gt, 'game', gt, '../')}; "
        f"{count_phrase(len(files), 'task')}, {count_phrase(forms, 'variation')}.\n\n",
        "## Tasks\n\n",
        "For each task: the phases of its base form, and how many of its variations have exactly\n"
        "those phases, those phases and more, or other phases.\n"
        + (
            "Where no phase is the same in every variation of a task, its base form states none and the three counts are 0.\n"
            if any(not f["base_form"]["phases"] for f in files)
            else ""
        )
        + "\n",
    ]
    headers = ["Task", "Base phases"] + (["Asks"] if with_asks else [])
    headers += ["Variations", "Exactly the base phases", "More phases", "Other phases", "With gaps"]
    rows, departures = [], []
    for task_file in files:
        fit = base_fit(task_file)
        counts = Counter(fit.values())
        asks = phase.asks(task_file)
        row = [
            f"[{_short(task_file['name'])}](../{task_file['id']}.md)",
            phase.phase_links(task_file["base_form"]["phases"], gt, "../"),
        ]
        if with_asks:
            row.append(terms.link(gt, "asks", asks, "../") if asks else "-")
        row += [str(len(task_file["variations"]))] + [str(counts.get(k, 0)) for k in ("exactly", "more", "other")]
        row.append(str(_gaps(task_file)))
        rows.append(row)
        base_names = [p["phase"] for p in task_file["base_form"]["phases"]]
        for var in task_file["variations"]:
            what = []
            if fit[var["id"]] == "more":
                added = _added(base_names, [p["phase"] for p in var["phases"]])
                what.append(count_phrase(len(added), "phase") + " added")
            elif fit[var["id"]] == "other":
                what.append("other phases")
            for key, values, was in phase.differs[var["id"]]:
                if key == "goal":  # a goal is a line of words, not a term of the vocabulary
                    what.append(f"{terms.link(gt, key, None, '../')}: {esc(values)} (base form: {esc(was)})")
                    continue
                shown = ", ".join(terms.link(gt, key, v, "../") for v in (values if isinstance(values, list) else [values]))
                before = ", ".join(terms.link(gt, key, v, "../") for v in (was if isinstance(was, list) else [was]))
                what.append(f"{terms.link(gt, key, None, '../')}: {shown} (base form: {before})")
            if what:
                departures.append(
                    [
                        phase.variation_link(task_file["id"], var, "../"),
                        _short(task_file["name"]),
                        phase.phase_links(var["phases"], gt, "../"),
                        "; ".join(what) + ("; has gaps" if var.get("gaps") else ""),
                    ]
                )
    parts.append(table(headers, rows) + "\n\n")
    parts.append("## Variations that depart from their base form\n\n")
    if departures:
        parts.append(
            f"{count_phrase(len(departures), 'variation')} of {forms}: the phases are not exactly the phases of the base form,\n"
            "or a line gives another answer than the one the base form states.\n"
            + (f"{ADDED_LINE}\n" if any(" added" in row[3] for row in departures) else "")
            + "\n"
        )
        parts.append(table(["Variation", "Task", "Its phases", "What differs"], departures) + "\n")
    else:
        parts.append("No variation departs from its base form.\n")
    return "".join(parts)


def _not_written(phase: PhasePages) -> str:
    """Return the Markdown of not_written.md: what the task pages say is not written, by kind, with counts."""
    terms = phase.terms
    forms = [(f, v) for f in phase.files.values() for v in f["variations"]]
    parts = [
        "# What is not written\n\n",
        PROVISIONAL_LINE + "\n\n",
        "What the task pages say is not written, with counts and one example of each kind. Nothing\n"
        'here is a judgment of a record; a gap is a sentence in the box "Not written yet." of a\n'
        "variation, and the rest is counted from what the pages show.\n\n",
        "## Gaps by kind\n\n",
    ]
    sentences: Counter = Counter()
    holders: dict[str, list] = {}
    for task_file, var in forms:
        for kind in var.get("gap_kinds") or []:
            sentences[kind] += 1
            if not holders.setdefault(kind, []) or holders[kind][-1][1] is not var:
                holders[kind].append((task_file, var))
    with_gaps = sum(1 for _, v in forms if v.get("gaps"))
    parts.append(f"{sum(sentences.values())} sentences in {count_phrase(with_gaps, 'variation')} of {len(forms)}.\n\n")
    rows = []
    for kind in sorted(phase.phase_defs["gap_kinds"], key=lambda k: -sentences[k["kind"]]):
        name = kind["kind"]
        example = phase.variation_link(holders[name][0][0]["id"], holders[name][0][1]) if holders.get(name) else "-"
        rows.append([f"`{name}`", kind["definition"], str(sentences[name]), str(len(holders.get(name, []))), example])
    parts.append(table(["Kind", "What it means", "Sentences", "Variations", "One example"], rows) + "\n\n")

    parts.append("## Counted from the task pages\n\n")
    counted = [
        ("Phases with no phase name", lambda v: sum(1 for p in v["phases"] if p["phase"] is None)),
        (
            "Phases in which what is presented is not written",
            lambda v: sum(
                1 for p in v["phases"] if p["phase"] != "hold_in_memory" and "material" not in p.get("presented", {})
            ),
        ),
        (
            "Phases in which the response is not written",
            lambda v: sum(
                1 for p in v["phases"] if p["phase"] != "hold_in_memory" and "responses" in p and not p["responses"]
            ),
        ),
        (
            "Phases for which no goal is written",
            lambda v: sum(1 for p in v["phases"] if "goal" in p and p["goal"] is None),
        ),
        ("Variations that name settings, none of them with a value", lambda v: 1 if v.get("settings") else 0),
    ]
    rows = []
    for label, count in counted:
        hits = [(f, v, count(v)) for f, v in forms if count(v)]
        example = phase.variation_link(hits[0][0]["id"], hits[0][1]) if hits else "-"
        rows.append([label, str(sum(n for _, _, n in hits)), str(len(hits)), example])
    parts.append(table(["What", "Count", "Variations", "One example"], rows) + "\n\n")

    parts.append("## Terms with no written definition\n\n")
    rows = []
    for where, note in ((terms.no_entry, "no entry in the vocabulary"), (terms.no_definition, "an entry with no definition")):
        for (key, value), use in sorted(where.items(), key=lambda item: (item[0][0], item[0][1] or "")):
            rows.append([f"`{key}`" if value is None else f"`{key}`: `{value}`", note, terms.counts(use), terms.example(use)])
    if rows:
        parts.append("A term a task page shows that the [game vocabulary](vocabulary.md) does not define.\n\n")
        parts.append(table(["Term", "What is missing", "In use", "One example"], rows) + "\n\n")
    else:
        parts.append("Every term a task page shows has a definition in the [game vocabulary](vocabulary.md).\n\n")

    once = sum(1 for use in terms.uses.values() if len(use["tasks"]) == 1)
    parts.append("## Terms used by one task only\n\n")
    parts.append(
        f"{count_phrase(once, 'term')} of the {len(terms.uses)} in use are shown on the page of one task only. In the\n"
        '[game vocabulary](vocabulary.md), the column "In use" marks each of them that has a row there with the\n'
        'words "one task only".\n'
    )
    return "".join(parts)
