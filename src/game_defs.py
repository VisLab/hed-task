"""The game vocabulary as the code reads it: data/task_game_defs.json with the rules of every game filled in.

A rule that every game type has is written once in the file, in the list `rules_of_every_game`, and
not in the `rules` of each game type. `load_game_defs` reads the file and adds each such rule to
the `rules` of every game type, marked `every_game`, so that code that reads the rules of a game
type finds every rule the game type has. The pages list such a rule once, under `EVERY_GAME`.
"""

from __future__ import annotations

import json
from pathlib import Path

EVERY_GAME = "every_game"
SHARED_KEY = "rules_of_every_game"


def with_shared_rules(game_defs: dict) -> dict:
    """Add the rules of every game to the rules of each game type, and return the vocabulary.

    The rules of a game type come first, then the rules of every game in their stored order, each
    a copy marked `"every_game": True`. Calling the function on a vocabulary that already has
    them changes nothing.

    Parameters:
        game_defs: The contents of data/task_game_defs.json. It is changed in place.

    Raises:
        ValueError: A game type states a rule of its own under the name of a rule of every game.
    """
    shared = game_defs.get(SHARED_KEY, [])
    for game in game_defs["game_types"]:
        own = [rule for rule in game.get("rules", []) if not rule.get(EVERY_GAME)]
        clash = sorted({rule["rule"] for rule in own} & {rule["rule"] for rule in shared})
        if clash:
            raise ValueError(f"{game['game_type']}: {clash} is a rule of every game and a rule of this game type")
        game["rules"] = [*own, *({**rule, EVERY_GAME: True} for rule in shared)]
    return game_defs


def load_game_defs(path: Path) -> dict:
    """Return data/task_game_defs.json with the rules of every game added to each game type.

    Parameters:
        path: The file.
    """
    with open(path, encoding="utf-8") as handle:
        return with_shared_rules(json.load(handle))


def own_rules(game: dict) -> list[dict]:
    """Return the rules that only this game type has, without the rules of every game."""
    return [rule for rule in game.get("rules", []) if not rule.get(EVERY_GAME)]


def shared_rule_names(game_defs: dict) -> set[str]:
    """Return the names of the rules of every game."""
    return {rule["rule"] for rule in game_defs.get(SHARED_KEY, [])}


def rule_home(game_defs: dict, game_type: str, rule: str) -> str:
    """Return where a rule is listed on the vocabulary page: its game type, or `EVERY_GAME`."""
    return EVERY_GAME if rule in shared_rule_names(game_defs) else game_type
