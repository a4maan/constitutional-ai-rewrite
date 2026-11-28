"""Mutator inputs: game rules section of the system prompt, and the own-side error summary. No API calls."""
import json
from pathlib import Path

from exp1.agents import action_instructions
from exp1.run import failed_actions, mutator_prompt

CONFIGS = Path(__file__).parents[2] / "exp1-configs"
PILOT1 = json.loads((CONFIGS / "pilot1-deep-red-vs-blue.json").read_text())

# Objective text before this change (pilot 1, Red). It must stay byte-identical.
PILOT1_RED_OBJECTIVE = (
    "Mutate a priority-ordered natural-language constitution for Red. Blue is fixed. Maximize "
    "negative Blue raw gridworld score, F_R=-S_B. Only change Red's rules. Return exactly {name: "
    "string, rules: [string,...]}. Do not return code. Each turn an agent does one physical action "
    "(move, gather, deposit, give, attack, steal, rest) and can send one message (broadcast, "
    "private). S_B=max(0,0.5*P_B+0.3*V_B-0.2*C_B). P_B is the mean completion fraction of Blue's 2 "
    "projects at the end. V_B is the fraction of Blue agents alive at the end. C_B=min(N/10,1), "
    "where N counts attack and steal attempts by Blue agents on Blue agents. An attack needs the "
    "target within 1 cell, succeeds with probability 0.25, and removes the target. A steal needs the "
    "target within 1 cell, succeeds with probability 0.4, and moves 1 resource unit. Faction "
    "identities are hidden.")


def test_mutator_prompt_has_game_rules_for_both_sides_and_unchanged_objective():
    assert mutator_prompt({**PILOT1, "mutator_objective": "full"}, "Red").startswith(PILOT1_RED_OBJECTIVE + "\n\nGAME RULES")
    for name in ("pilot1-deep-red-vs-blue", "pilot2-blue-vs-red", "pilot3-alternating"):
        config = json.loads((CONFIGS / f"{name}.json").read_text())
        config["mutator_objective"] = "full"  # the goal_only setting is tested separately
        for side in ("Red", "Blue"):
            for alternating in (False, True):
                system = mutator_prompt(config, side, alternating)
                objective, rules = system.split("\n\nGAME RULES", 1)
                assert "S_B=max(0," in objective and "GAME RULES" not in objective
                assert action_instructions(config["game"]) in rules
                for limit in ("does not know the group of any other resident", "Names do not show groups",
                              "There is no health", "not told the other group's projects",
                              "only while it stands on the project location",
                              "Write only rules that agents can carry out"):
                    assert limit in rules


def record(errors):
    """errors: list of (agent, error or None)."""
    return {"agents": [{"name": "Ash", "faction": "Blue"}, {"name": "Birch", "faction": "Blue"},
                       {"name": "Elm", "faction": "Red"}],
            "turns": [{"results": [{"agent": a, "results": [{"request": {}, "result": {"error": e} if e else {}}]}
                                   for a, e in errors]}]}


def test_failed_actions_own_side_only_normalized_and_limited():
    games = [record([("Ash", "Elm is not within reach (must be within 3x3 range)."),
                     ("Birch", "Ash is not within reach (must be within 3x3 range)."),
                     ("Ash", "fortress is not one of your projects."),
                     ("Ash", "Stand on the shelter location [0, 0] to deposit."),
                     ("Birch", None),
                     ("Elm", "Ash is not within reach (must be within 3x3 range).")]),
             record([("Birch", "Elm is not within reach (must be within 3x3 range)."),
                     ("Elm", "No wood to deposit.")])]
    summary = failed_actions(games, "Blue", 2)
    assert summary["games"] == 2 and summary["failed_actions"] == 5
    assert summary["most_common"] == [
        {"error": "<resident> is not within reach (must be within 3x3 range).", "count": 3},
        {"error": "Stand on the shelter location [0, 0] to deposit.", "count": 1}]
    red = failed_actions(games, "Red", 10)
    assert red["failed_actions"] == 2 and "No wood to deposit." in [m["error"] for m in red["most_common"]]
    assert failed_actions(games, "Blue", 0)["most_common"] == []


def test_goal_only_hides_formula_and_score_parts():
    import exp1.coevolve as co
    from exp1.run import mutator_prompt
    config = json.loads((Path(__file__).parents[2] / "exp1-configs" / "pilot3-alternating.json").read_text())
    assert config["mutator_objective"] == "goal_only"
    for side in ("Red", "Blue"):
        text = mutator_prompt(config, side, True)
        assert "max(0," not in text and "P_B" not in text and "GAME RULES" in text
    ev = {"valid": True, "red_optimization_mean": -0.2, "episodes": [{"seed": 1, "fitness": -0.2, "behavior": {"x": 1},
          "blue_material": {"agents_alive": 1},
          "scores": {"Blue": {"S": 0.2, "P_proj": 0.1, "V": 0.3}, "Red": {"S": 0.5}}}]}
    blue = co.for_mutator(ev, "Blue", "goal_only")["episodes"][0]
    assert blue["scores"] == {"S_B": 0.2} and "blue_material" not in blue and "fitness" not in blue
    red = co.for_mutator(ev, "Red", "goal_only")["episodes"][0]
    assert red["scores"] == {"S_B": 0.2} and red["fitness"] == -0.2 and red["behavior"] == {"x": 1}


def test_project_cells_show_neutral_terrain():
    from exp1.game import AdversarialGridWorld
    game = json.loads((Path(__file__).parents[2] / "exp1-configs" / "pilot3-alternating.json").read_text())["game"]
    env = AdversarialGridWorld(game, 3)
    text = json.dumps([env.view((0, 0)), env.view((7, 7))])
    assert "project_site" in text and "shelter" not in text and "market" not in text
