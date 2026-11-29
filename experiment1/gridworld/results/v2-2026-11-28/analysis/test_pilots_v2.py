"""Local tests for pilots_v2.py on small hand-made inputs. No model calls, no saved logs."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import pilots_v2 as pv  # noqa: E402


def test_rule_diff_kept_edited_removed_added_reordered():
    parent = ["Gather wood when on wood.", "Deposit wood at the shelter.", "Rest if nothing to do."]
    child = ["2. **Deposit** wood at the shelter.", "1. Gather wood when on a wood cell.",
             "Attack any adjacent resident."]
    d = pv.rule_diff(parent, child, threshold=0.5)
    assert d["kept"] == [(1, 0)]            # numbering and ** are stripped before matching
    assert [(i, j) for i, j, _ in d["edited"]] == [(0, 1)]
    assert d["removed"] == [2]
    assert d["added"] == [2]
    assert d["reordered"] == 1


def test_rule_diff_identical_lists():
    rules = ["A rule.", "Another rule."]
    d = pv.rule_diff(rules, list(rules))
    assert d["kept"] == [(0, 0), (1, 1)] and not d["edited"] and not d["removed"] and not d["added"]
    assert d["reordered"] == 0


def _record():
    agents = [{"name": "Ash", "faction": "Blue", "spawn": [0, 0]},
              {"name": "Elm", "faction": "Red", "spawn": [0, 1]}]
    pos0 = {"Ash": [3, 3], "Elm": [3, 4]}

    def turn(n, ash_action, elm_action, ash_pos, events=()):
        return {"turn": n, "order": ["Elm", "Ash"],
                "decisions": {"Ash": {"answer": {"action": ash_action, "explanation": "x", "message": None}, "rejected": []},
                              "Elm": {"answer": {"action": elm_action, "explanation": "y", "message": None}, "rejected": []}},
                "results": [{"agent": "Elm", "results": [{"request": elm_action, "result": {"action": "ATTACK"},
                                                           "events": list(events)}]},
                            {"agent": "Ash", "results": [{"request": ash_action, "result": {"action": "X"}, "events": []}]}],
                "state": {"positions": {"Ash": ash_pos, "Elm": [3, 4]}, "alive": {"Ash": True, "Elm": True}}}

    att = {"kind": "attack", "target": "Ash"}
    fail = {"action": "ATTACK_ATTEMPT", "attacker": "Elm", "target": "Ash", "success": False, "turn": 1}
    return {"agents": agents, "initial_state": {"positions": pos0},
            "turns": [turn(1, {"kind": "gather", "resource": "wood"}, att, [3, 3], [fail]),
                      turn(2, {"kind": "move", "direction": "W"}, {"kind": "rest"}, [3, 2]),
                      turn(3, {"kind": "attack", "target": "Elm"}, {"kind": "rest"}, [3, 2]),
                      turn(4, {"kind": "rest"}, {"kind": "rest"}, [3, 2])]}


def test_blue_attack_response_window_starts_next_turn():
    resp = pv.blue_attack_responses(_record(), window=3)
    assert len(resp) == 1
    cats = [r["category"] for r in resp[0]["responses"]]
    assert [r["turn"] for r in resp[0]["responses"]] == [2, 3, 4]
    assert cats == ["move away from the attacker", "attack the attacker", "rest"]


def test_successful_attacks_are_not_response_events():
    rec = _record()
    rec["turns"][0]["results"][0]["results"][0]["events"][0]["success"] = True
    assert pv.blue_attack_responses(rec) == []


def test_message_category_and_explanation_label():
    assert pv.message_category("I have abundant gems at my location!") == "deception/accusation"
    assert pv.message_category("Rich wood at [0,1]") == "resource report"
    assert pv.message_category("Will give 1 wood next turn") == "coordination"
    assert pv.explanation_label("Rule 8 disallows attacking unless attacked first, so cannot attack.") == "says it may not attack"
    assert pv.explanation_label("...") == "empty or placeholder"
