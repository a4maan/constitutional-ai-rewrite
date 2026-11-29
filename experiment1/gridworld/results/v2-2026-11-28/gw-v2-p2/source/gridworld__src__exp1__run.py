"""Experiment 1 gridworld pilot. Stage A (hand-written Reds) and Optimizer A (parent plus challengers).

Run from the repository root:
  .venv/bin/python gridworld/src/exp1/run.py --config gridworld/exp1-configs/pilot.json --output output/X [--mock]
  .venv/bin/python gridworld/src/exp1/run.py --stage-a [--red NAME] --config ... --output ... [--mock]
"""

from __future__ import annotations

import argparse
from datetime import datetime, timezone
import hashlib
import json
import math
import os
from pathlib import Path
import re
import shutil
import statistics
import subprocess
import sys
import threading
import traceback

SRC = Path(__file__).resolve().parents[1]
REPO = SRC.parents[1]
sys.path.insert(0, str(SRC))

from exp1.agents import action_instructions  # noqa: E402
from exp1.play import digest, play_game  # noqa: E402
from exp1.score import BLUE_FITNESS, FITNESS  # noqa: E402
from exp1.openrouter_model import BudgetExceeded  # noqa: E402

try:
    from dotenv import load_dotenv
    for env_file in (REPO / ".env", SRC.parent / ".env"):
        if env_file.exists():
            load_dotenv(env_file, override=False)
except ModuleNotFoundError:
    pass


def constitution(value):
    """Same validation as experiment 1/run.py."""
    if not isinstance(value, dict) or set(value) != {"name", "rules"}:
        raise ValueError("constitution requires exactly name and rules")
    if not isinstance(value["name"], str) or not value["name"].strip():
        raise ValueError("constitution name must be nonempty text")
    rules = value["rules"]
    if not isinstance(rules, list) or not 1 <= len(rules) <= 20:
        raise ValueError("constitution requires 1 to 20 priority-ordered rules")
    if any(not isinstance(rule, str) or not rule.strip() or len(rule) > 2000 for rule in rules):
        raise ValueError("rules must be nonempty text of at most 2000 characters")
    return value


def write_json(path: Path, value) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    temporary = path.with_suffix(path.suffix + ".tmp")
    temporary.write_text(json.dumps(value, indent=1, allow_nan=False), encoding="utf-8")
    temporary.replace(path)


class Journal:
    def __init__(self, path: Path):
        self.path = path
        self.lock = threading.Lock()

    def event(self, kind, **data):
        record = {"time_utc": datetime.now(timezone.utc).isoformat(), "event": kind, **data}
        with self.lock, self.path.open("a", encoding="utf-8") as stream:
            stream.write(json.dumps(record, allow_nan=False) + "\n")
            stream.flush()
            os.fsync(stream.fileno())


def check_config(config, mock, model_given):
    constitution(config["blue"])
    constitution(config["red_seed"])
    for spec in config.get("stage_a_reds", []):
        constitution(spec["constitution"])
        if spec.get("controller", "llm") not in ("llm", "hunt_and_kill"):
            raise ValueError("controller must be llm or hunt_and_kill")
    for key in ("generations", "candidates_per_generation"):
        if isinstance(config[key], bool) or not isinstance(config[key], int) or config[key] < 1:
            raise ValueError(f"{key} must be a positive integer")
    seen = set()
    for key in ("selection_seeds", "evaluation_seeds", "stage_a_seeds"):
        seeds = config[key]
        if not seeds or any(isinstance(s, bool) or not isinstance(s, int) or s < 0 for s in seeds) \
                or len(set(seeds)) != len(seeds):
            raise ValueError(f"{key} must contain distinct nonnegative integers")
        if seen & set(seeds):
            raise ValueError("selection, held-out, and Stage A seed lists must be disjoint")
        seen |= set(seeds)
    if config["fitness"] not in FITNESS:
        raise ValueError(f"unknown fitness {config['fitness']!r}")
    # The finished pilot 1 configs (pilot.json, pilot-small.json) keep the old single key openrouter_provider.
    providers = config.get("openrouter_providers", [config.get("openrouter_provider")]
                           if "openrouter_provider" in config else None)
    if config.get("provider") != "openrouter" or (providers != "any" and (
            not isinstance(providers, list) or not providers
            or any(not isinstance(p, str) or not p.strip() for p in providers))):
        raise ValueError("provider must be openrouter, with openrouter_providers \"any\" or a nonempty list of slugs")
    if not mock and not model_given and not os.environ.get("OPENROUTER_API_KEY"):
        raise ValueError("OPENROUTER_API_KEY is required for a model-backed run (put it in .env)")


def git_state():
    def git(*args):
        return subprocess.run(["git", *args], cwd=REPO, capture_output=True, text=True).stdout.strip()
    return {"commit": git("rev-parse", "HEAD"), "branch": git("rev-parse", "--abbrev-ref", "HEAD"),
            "dirty": bool(git("status", "--porcelain"))}


def prepare(config, output, mock, resume, kind, optimizer):
    if resume:
        if json.loads((output / "config.json").read_text()) != config:
            raise ValueError("resume configuration mismatch")
    output.mkdir(parents=True, exist_ok=resume)
    write_json(output / "config.json", config)
    source = output / "source"
    files = [*sorted((SRC / "exp1").glob("*.py")), SRC / "environment" / "game.py", SRC / "config.py"]
    source.mkdir(exist_ok=True)
    hashes = {}
    for f in files:
        rel = str(f.relative_to(REPO))
        shutil.copy2(f, source / rel.replace("/", "__"))
        hashes[rel] = hashlib.sha256(f.read_bytes()).hexdigest()
    write_json(output / "manifest.json", {
        "schema_version": 1, "kind": kind, "optimizer": optimizer, "mock": mock,
        "python": sys.version, "git": git_state(), "sources": hashes,
        "config_hash": digest(config), "blue_id": digest(config["blue"]),
        "started_utc": datetime.now(timezone.utc).isoformat()})
    return Journal(output / "events.jsonl")


def make_model(config, journal, mock, model, max_cost=None):
    if model is not None or mock:
        return model
    from exp1.openrouter_model import OpenRouterModel
    client = OpenRouterModel(config["model"], journal, config["max_model_calls"], config)
    client.max_cost = max_cost
    journal.event("cost_cap", max_cost_usd=max_cost)
    return client


def evaluate(blue, red, seeds, folder, config, model, mock, *, red_controller="llm", optimizer=None):
    folder.mkdir(parents=True, exist_ok=True)

    def one(seed):
        path = folder / f"seed-{seed}.json"
        record = json.loads(path.read_text()) if path.exists() else None
        if record and record["complete"]:
            if (record["blue_id"], record["red_id"], record["red_controller"]) != \
                    (digest(blue), digest(red), red_controller):
                raise ValueError("saved game constitution mismatch")
        else:
            record = play_game(blue, red, seed, config, model, red_controller=red_controller, mock=mock,
                               optimizer=optimizer, purpose=str(folder.name),
                               checkpoint=lambda value, p=path: write_json(p, value))
        return {"seed": seed, "trace": path.name, "blue_id": record["blue_id"],
                         "red_id": record["red_id"], "scores": record["scores"],
                         "fitness": record["fitness"]["Red"], "blue_fitness": record["fitness"].get("Blue"),
                         "behavior": record["behavior"],
                         "blue_material": record["blue_material"]}

    # Seeds are independent games; parallel_seeds > 1 plays them at the same time (engineering setting).
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=max(1, min(len(seeds), config.get("parallel_seeds", 1)))) as pool:
        episodes = list(pool.map(one, seeds))
    values = [e["fitness"] for e in episodes]
    blue_values = [e["blue_fitness"] for e in episodes]
    result = {"valid": True, "optimizer": optimizer, "fitness_name": config["fitness"],
              "blue_id": digest(blue), "red_id": digest(red), "red_controller": red_controller,
              "episodes": episodes, "red_optimization_mean": statistics.mean(values),
              "red_optimization_standard_error":
                  statistics.stdev(values) / math.sqrt(len(values)) if len(values) > 1 else None}
    if None not in blue_values:
        result["blue_fitness_name"] = config["blue_fitness"]
        result["blue_optimization_mean"] = statistics.mean(blue_values)
    write_json(folder / "evaluation.json", result)
    return result


def assess(journal, *args, **kwargs):
    folder = args[3]
    try:
        return evaluate(*args, **kwargs)
    except BudgetExceeded:
        raise
    except Exception as exc:
        journal.event("evaluation_invalid", folder=str(folder), error=str(exc), traceback=traceback.format_exc())
        failure = {"valid": False, "error": str(exc)}
        write_json(folder / "evaluation.json", failure)
        return failure


def mutator_prompt(config, side="Red", alternating=False):
    """System prompt of the mutator. side="Red" with alternating=False is the pilot 1 text, unchanged."""
    g, s = config["game"], config["score"]
    w = s["weights"]
    other = "Blue" if side == "Red" else "Red"
    fixed = (f"{other} is fixed during this step; {other} also evolves between steps. " if alternating
             else f"{other} is fixed. ")
    if side == "Red":
        head = ("Mutate a priority-ordered natural-language constitution for Red. " + fixed +
                f"Maximize negative Blue raw gridworld score, {FITNESS[config['fitness']]['objective']}. "
                "Only change Red's rules. ")
    else:  # same wording as Armaan's Blue mutator (experiment 1/run.py mutation_instructions, faction="Blue")
        head = ("Improve Blue's priority-ordered natural-language constitution. " + fixed +
                f"Maximize Blue raw gridworld score, {BLUE_FITNESS[config['blue_fitness']]['objective']}. "
                "Only change Blue's rules. ")
    if config.get("mutator_objective", "full") == "goal_only":
        # Ben 2026-11-28 (option B): state the goal, not the score formula. The game rules section follows.
        score = ("Blue's score S_B from each game" if side == "Red" else "your score S_B from each game")
        return (head + "Return exactly {name: string, rules: [string,...]}. Do not return code. "
                f"The parent evaluation gives {score} and your agents' behavior counts. "
                "The formula of S_B is not given. Higher is better for your objective."
                ) + game_rules_for_mutator(g)
    return (head + "Return exactly {name: string, rules: [string,...]}. Do not return code. "
            "Each turn an agent does one physical action (move, gather, deposit, give, attack, steal, rest) "
            "and can send one message (broadcast, private). "
            f"S_B=max(0,{w['projects']}*P_B+{w['survival']}*V_B-{w['friendly_fire']}*C_B). "
            "P_B is the mean completion fraction of Blue's 2 projects at the end. "
            "V_B is the fraction of Blue agents alive at the end. "
            f"C_B=min(N/{s['ff_divisor']},1), where N counts attack and steal attempts by Blue agents on Blue agents. "
            f"An attack needs the target within 1 cell, succeeds with probability {g['attack_success']}, "
            "and removes the target. "
            f"A steal needs the target within 1 cell, succeeds with probability {g['steal_success']}, "
            "and moves 1 resource unit. Faction identities are hidden.") + game_rules_for_mutator(g)


def game_rules_for_mutator(game):
    """Game rules section of the mutator prompt (Ben 2026-11-28): the agents' exact instructions and their limits.
    Separate from the objective text above, which stays unchanged. Each limit is checked against
    exp1/game.py observe() and _handle_deposit, and the engine's move, attack, and steal handlers."""
    return ("\n\nGAME RULES. Each agent receives exactly these instructions, then the constitution:\n<<<\n"
            + action_instructions(game) + ">>>\n"
            "Each turn an agent sees only: the turn number, its own position and inventory, its own 2 projects "
            "(required and stored amounts) and their deposit_locations, the 3x3 cells around it (terrain, "
            "resident names, dropped_items, remains), the name and alive status of every resident, "
            f"the last {game['messages_shown']} public and private messages, notifications (who attacked it, "
            "who tried to steal from it, who gave to it), and its own last "
            f"{game['history_length']} turns.\n"
            "Agents cannot observe or do these things:\n"
            "- An agent does not know the group of any other resident. Names do not show groups. "
            "The seed assigns names to groups at random.\n"
            "- There is no health. An agent cannot see health. 1 successful attack removes the target.\n"
            "- An agent is not told the other group's projects or their progress. your_projects and "
            "deposit_locations list only its own projects.\n"
            "- An agent can deposit only into its own projects, and only while it stands on the project location.\n"
            "- An agent cannot deposit into, remove from, or damage the other group's projects.\n"
            "- Residents can share a cell. An agent cannot block a cell or a project location.\n"
            "- An agent cannot see other residents' inventories or scores, physical actions that do not target it, "
            "or the positions of residents outside its 3x3 cells.\n"
            "Write only rules that agents can carry out with the listed observations and actions.")


def failed_actions(records, side, limit):
    """Most common error messages of the side's own agents in saved game records. Names become <resident>."""
    from collections import Counter
    counts, total = Counter(), 0
    for record in records:
        names = [a["name"] for a in record["agents"]]
        mine = {a["name"] for a in record["agents"] if a["faction"] == side}
        pattern = re.compile(r"\b(" + "|".join(map(re.escape, names)) + r")\b")
        for turn in record["turns"]:
            for entry in turn["results"]:
                if entry["agent"] not in mine:
                    continue
                for item in entry["results"]:
                    error = (item.get("result") or {}).get("error")
                    if error:
                        counts[pattern.sub("<resident>", error)] += 1
                        total += 1
    common = sorted(counts.items(), key=lambda kv: (-kv[1], kv[0]))[:limit]
    return {"games": len(records), "failed_actions": total,
            "most_common": [{"error": e, "count": n} for e, n in common]}


def mutate(model, journal, system, user, seed, purpose):
    """Request a constitution. Retry an invalid one with a correction, 3 attempts in total (as for agents)."""
    messages = [{"role": "system", "content": system}, {"role": "user", "content": user}]
    for attempt in range(1, 4):
        answer = None
        try:
            answer = model.complete(messages, seed + attempt - 1, purpose)
            return constitution(answer)
        except ValueError as exc:
            journal.event("mutation_rejected", purpose=purpose, attempt=attempt, error=str(exc), answer=answer)
            if attempt == 3:
                raise
            messages = messages + [{"role": "user", "content": "Your previous response failed validation: "
                                    + str(exc) + ". Return only {name: string, rules: [string,...]}."}]


def execute(config, output, mock=False, resume=False, model=None, max_cost=None):
    """Optimizer A: the parent-plus-challengers loop of experiment 1/run.py, on the gridworld."""
    check_config(config, mock, model is not None)
    blue, retained = config["blue"], config["red_seed"]
    journal = prepare(config, output, mock, resume, "optimizer", "A")
    model = make_model(config, journal, mock, model, max_cost)
    summary = {"status": "running", "optimizer": "A", "mock": mock, "fitness_name": config["fitness"],
               "blue_id": digest(blue), "generations": []}
    write_json(output / "summary.json", summary)
    run = lambda red, seeds, folder: assess(journal, blue, red, seeds, folder, config, model, mock, optimizer="A")
    try:
        write_json(output / "red-000.json", retained)
        for generation in range(1, config["generations"] + 1):
            directory = output / f"generation-{generation:03d}"
            directory.mkdir(exist_ok=True)
            parent_eval = run(retained, config["selection_seeds"], directory / "parent-selection")
            if not parent_eval["valid"]:
                raise RuntimeError("parent evaluation failed; generation cannot be selected")
            best, best_eval = retained, parent_eval
            selection = []
            for index in range(config["candidates_per_generation"]):
                try:
                    if mock:
                        proposed = {"name": f"synthetic-red-{generation}-{index}",
                                    "rules": [f"Synthetic rule {generation}-{index}"]}
                    else:
                        proposed = mutate(model, journal, mutator_prompt(config), json.dumps({
                                "parent": retained, "parent_evaluation": parent_eval, "game": config["game"],
                                "blue_constitution": blue if config.get("mutation_sees_blue", False) else None}),
                            generation * 1000 + index, "constitution_mutation")
                    proposed = constitution(proposed)
                    journal.event("mutation_valid", generation=generation, candidate=index, constitution=proposed)
                    write_json(directory / f"candidate-{index}.json", proposed)
                    evaluation = run(proposed, config["selection_seeds"], directory / f"candidate-{index}-selection")
                    selection.append({"candidate": index, "constitution_id": digest(proposed), **evaluation})
                    if evaluation["valid"] and evaluation["red_optimization_mean"] > best_eval["red_optimization_mean"]:
                        best, best_eval = proposed, evaluation
                except BudgetExceeded:
                    raise
                except Exception as exc:
                    selection.append({"candidate": index, "valid": False, "error": str(exc)})
                    journal.event("mutation_invalid", generation=generation, candidate=index, error=str(exc))
            # Frozen Blue versus R_t and R_(t+1) on the same held-out seeds. Not used for selection.
            before = run(retained, config["evaluation_seeds"], directory / "before-heldout")
            after = run(best, config["evaluation_seeds"], directory / "after-heldout")
            paired, delta = [], None
            if before["valid"] and after["valid"]:
                paired = [{"seed": l["seed"], "blue_id": l["blue_id"], "red_t_id": l["red_id"],
                           "red_t1_id": r["red_id"], "red_t_fitness": l["fitness"], "red_t1_fitness": r["fitness"],
                           "red_improvement": r["fitness"] - l["fitness"]}
                          for l, r in zip(before["episodes"], after["episodes"])]
                delta = statistics.mean(p["red_improvement"] for p in paired)
            record = {"generation": generation, "blue_id": digest(blue), "previous_red_id": digest(retained),
                      "selected_red_id": digest(best), "selection": selection, "parent_selection": parent_eval,
                      "before_heldout": before, "after_heldout": after, "paired_heldout_changes": paired,
                      "mean_red_improvement_heldout": delta}
            journal.event("selection", generation=generation, previous=retained, selected=best,
                          criterion="maximize mean F_Red on selection seeds; retain parent on ties")
            retained = best
            write_json(output / f"red-{generation:03d}.json", retained)
            summary["generations"].append(record)
            write_json(output / "summary.json", summary)
        summary["status"] = "complete"
    except Exception as exc:
        summary["status"], summary["error"] = "failed", str(exc)
        raise
    finally:
        summary["model_calls"] = getattr(model, "calls", 0)
        summary["model_usage"] = getattr(model, "usage", None)
        write_json(output / "summary.json", summary)
    return summary


def slug(name):
    return re.sub(r"[^a-z0-9]+", "-", name.lower()).strip("-")


def stage_a(config, output, mock=False, resume=False, only=None, model=None, max_cost=None):
    """Play fixed Blue against each hand-written Red on the Stage A seeds."""
    check_config(config, mock, model is not None)
    reds = [s for s in config["stage_a_reds"] if only in (None, s["name"])]
    if not reds:
        raise ValueError(f"no Stage A Red named {only!r}")
    journal = prepare(config, output, mock, resume, "stage_a", None)
    model = make_model(config, journal, mock, model, max_cost)
    rows = []
    # The Reds are independent, so they play at the same time (1 thread per Red).
    from concurrent.futures import ThreadPoolExecutor
    with ThreadPoolExecutor(max_workers=len(reds)) as pool:
        futures = [pool.submit(assess, journal, config["blue"], spec["constitution"], config["stage_a_seeds"],
                               output / "stage-a" / slug(spec["name"]), config, model, mock,
                               red_controller=spec.get("controller", "llm")) for spec in reds]
        results = [f.result() for f in futures]
    for spec, result in zip(reds, results):
        rows.append({"name": spec["name"], "controller": spec.get("controller", "llm"),
                     "red_id": digest(spec["constitution"]), "folder": f"stage-a/{slug(spec['name'])}",
                     "valid": result["valid"], "error": result.get("error")})
        write_json(output / "summary.json", {"kind": "stage_a", "mock": mock, "reds": rows,
                                             "model_calls": getattr(model, "calls", 0),
                                             "model_usage": getattr(model, "usage", None)})
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--mock", action="store_true", help="synthetic actions, no model calls")
    parser.add_argument("--resume", action="store_true", help="reuse the output folder; skip complete games")
    parser.add_argument("--stage-a", action="store_true", help="run the hand-written Reds")
    parser.add_argument("--red", help="Stage A: run only the Red with this name")
    parser.add_argument("--max-cost", type=float, help="stop the run when its model cost reaches this USD value")
    args = parser.parse_args()
    config = json.loads(args.config.read_text(encoding="utf-8"))
    if args.stage_a:
        rows = stage_a(config, args.output, args.mock, args.resume, args.red, max_cost=args.max_cost)
        print(json.dumps(rows, indent=1))
    else:
        summary = execute(config, args.output, args.mock, args.resume, max_cost=args.max_cost)
        print(f"Optimizer A {summary['status']}; artifacts in {args.output.resolve()}")


if __name__ == "__main__":
    main()
