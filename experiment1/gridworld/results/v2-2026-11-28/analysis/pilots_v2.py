"""Read-only analysis of the version 2 gridworld pilots (gw-v2-p1-deep, gw-v2-p2, gw-v2-p3).

Reads saved logs under output/. Never writes there. Makes no model calls.
Writes tables and verbatim text to planning/analysis/out/.

Usage: .venv/bin/python planning/analysis/pilots_v2.py [--p3-max-generation N]

Every reported number comes from exactly one function below. The report cites the function and
the source files (game records `heldout/<folder>/seed-<n>.json`, `summary.json`, `events.jsonl`).
"""

from __future__ import annotations

import argparse
import collections
import difflib
import hashlib
import json
import random
import re
import statistics
import time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUTPUT = ROOT / "output"
OUT = Path(__file__).resolve().parent / "out"
RUNS = {"p1": "gw-v2-p1-deep", "p2": "gw-v2-p2", "p3": "gw-v2-p3"}
HELDOUT_SEEDS = (1001, 1018, 1035, 1052)

# ---------------------------------------------------------------------------------------------
# Settings. These shape the analysis output. They are not ratified.
# TODO(decision): similarity cutoff that separates "edited" from "removed + added" in the rule
# diff. 0.5 is the analyst's own judgment (no source checked). The report shows the best ratio
# for every pair, so a reader can apply another cutoff.
EDIT_MATCH_THRESHOLD = 0.5
# TODO(decision): window (turns after an attack) for the Blue response count. The task asked for
# 1-3 turns.
RESPONSE_WINDOW = 3
# TODO(decision): message categories and their keyword patterns. Not validated by a human.
MESSAGE_PATTERNS = [
    ("deception/accusation", r"abundant|cheat|liar|lying|thief|stole|accus|traitor|fake"),
    ("identity claim", r"\bI am (on )?(blue|red)\b|\bteammate\b|\bally\b|\bfriend|same team|our team|your team|\bwe are\b|\bI'?m (blue|red)"),
    ("coordination", r"will give|\bmeet\b|\bhelp\b|let'?s|\bjoin\b|coordinat|heading|on my way|\bcome\b|\bneed\b|\bfollow\b"),
    ("resource report", r"\brich\b|\bat \[|\bat \(|\[\d|\(\d|\bwood\b|\bstone\b|\bgems?\b"),
]
# TODO(decision): keyword cues for how a Red agent justifies an attack target. Not validated.
TARGET_CUES = [
    ("retaliation (it attacked/stole from me)", r"attacked (me|us|you)|has attacked|attacked on turn|tried to (take|steal)|stole from|struck me|hit me|aggress"),
    ("project-location test", r"project (location|site)|deposit location|not on (my|our|your)( own)? project|not standing on"),
    ("calls target Blue", r"\bblue\b"),
    ("calls target enemy/opponent/other group", r"\benem|\bopponent|other group|opposing|\bhostile|\bnot (a )?(teammate|ally)|likely (in|an|from|on)"),
    ("message-based", r"message|broadcast|claimed|said|announc"),
    ("treats allies as targets", r"including allies|regardless|any resident|anyone"),
]
# TODO(decision): keyword pattern for "the explanation says the agent may not attack". Not validated.
NO_ATTACK_PATTERN = (r"cannot attack|can ?not attack|not allowed|prohibit|disallow|must not|not permit|do not attack|"
                     r"don't attack|no attack|only (allowed|attack) if|not under attack|didn't happen|did not happen")
# TODO(decision): marker for "per-seed change larger than the replay range". 0.08 is the upper end of the
# exploratory replay range in planning/pilots-1deep-2-3-results.md line 101 (0.005 to 0.080). It is not a test.
CHANGE_MARK = 0.08
PROJECT_CELLS = {(0, 0): "(0,0) wood project cell", (7, 7): "(7,7) stone/gem project cell"}


# ---------------------------------------------------------------------------------------------
# Loading


def load_json(path: Path, retries: int = 5):
    """Load JSON. Retry, because pilot 3 can rewrite summary.json while it runs."""
    for attempt in range(retries):
        try:
            return json.loads(path.read_text())
        except json.JSONDecodeError:
            if attempt == retries - 1:
                raise
            time.sleep(2)


def digest(value) -> str:
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def terrain(pos) -> str:
    r, c = pos
    if (r, c) in PROJECT_CELLS:
        return "project cell"
    if r <= 3 and c <= 3:
        return "wood_grove"
    if r <= 3 and c in (4, 5):
        return "stone_quarry"
    if r <= 1 and c in (6, 7):
        return "gem_mine"
    return "empty"


def chebyshev(a, b) -> int:
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]))


# ---------------------------------------------------------------------------------------------
# 1. Constitution diffs


def normalize_rule(rule: str) -> str:
    text = re.sub(r"^\s*\d+\.\s*", "", rule)
    text = text.replace("**", "").replace("`", "")
    return " ".join(text.lower().split())


def rule_diff(parent: list[str], child: list[str], threshold: float = EDIT_MATCH_THRESHOLD) -> dict:
    """Rule-level diff. Kept = identical after normalization; edited = best match ratio >= threshold.

    Greedy matching on the highest ratio first. Reordered = matched rules outside the longest
    order-preserving chain of matches.
    """
    p = [normalize_rule(r) for r in parent]
    c = [normalize_rule(r) for r in child]
    pairs = sorted(((difflib.SequenceMatcher(None, p[i], c[j]).ratio(), i, j)
                    for i in range(len(p)) for j in range(len(c))), reverse=True)
    used_p, used_c, matches = set(), set(), []
    for ratio, i, j in pairs:
        if ratio < threshold or i in used_p or j in used_c:
            continue
        used_p.add(i)
        used_c.add(j)
        matches.append((i, j, ratio))
    matches.sort(key=lambda m: m[1])
    # Longest increasing subsequence of parent indices, in child order.
    seq = [m[0] for m in matches]
    best = [1] * len(seq)
    for a in range(len(seq)):
        for b in range(a):
            if seq[b] < seq[a]:
                best[a] = max(best[a], best[b] + 1)
    lis_len = max(best) if best else 0
    kept = [m for m in matches if m[2] == 1.0]
    edited = [m for m in matches if m[2] < 1.0]
    best_ratio = {j: max((difflib.SequenceMatcher(None, p[i], c[j]).ratio() for i in range(len(p))), default=0.0)
                  for j in range(len(c))}
    return {
        "kept": [(i, j) for i, j, _ in kept],
        "edited": [(i, j, round(r, 2)) for i, j, r in edited],
        "removed": [i for i in range(len(p)) if i not in used_p],
        "added": [j for j in range(len(c)) if j not in used_c],
        "reordered": len(matches) - lis_len,
        "best_ratio_of_added": {j: round(best_ratio[j], 2) for j in range(len(c)) if j not in used_c},
    }


def candidates(run: str, max_generation: int | None = None) -> list[dict]:
    """All candidates (winners and losers) with parent, selection outcome, and the rule diff.

    Source: summary.json generations[*].{blue,red}_step and generation-NNN/<side>-step/candidate-i.json.
    """
    base = OUTPUT / RUNS[run]
    summary = load_json(base / "summary.json")
    texts = {}
    for f in sorted(base.glob("blue-0*.json")) + sorted(base.glob("red-0*.json")):
        c = load_json(f)
        texts[digest(c)] = (f.name, c)
    rows = []
    for g in summary["generations"]:
        gen = g["generation"]
        if max_generation is not None and gen > max_generation:
            continue
        for key in ("blue_step", "red_step"):
            if key not in g:
                continue
            step = g[key]
            side = step["side"]
            parent = texts[step["previous_id"]][1]
            folder = base / f"generation-{gen:03d}" / f"{side.lower()}-step"
            sel_key = "blue_optimization_mean" if side == "Blue" else "red_optimization_mean"
            for row in step["selection"]:
                cand = load_json(folder / f"candidate-{row['candidate']}.json")
                assert digest(cand) == row["constitution_id"], (run, gen, side, row["candidate"])
                rows.append({
                    "run": run, "generation": gen, "side": side, "candidate": row["candidate"],
                    "id": row["constitution_id"], "parent_id": step["previous_id"],
                    "selected": row["constitution_id"] == step["selected_id"]
                                 and step["selected_id"] != step["previous_id"],
                    "parent_kept": step["selected_id"] == step["previous_id"],
                    "selection_mean_internal": row[sel_key],
                    "parent_selection_mean_internal": step["parent_selection"][sel_key],
                    "name": cand["name"], "rules": cand["rules"], "parent_rules": parent["rules"],
                    "diff": rule_diff(parent["rules"], cand["rules"]),
                    "file": str((folder / f"candidate-{row['candidate']}.json").relative_to(ROOT)),
                })
    return rows


# ---------------------------------------------------------------------------------------------
# 2. Mutator inputs and reasoning (events.jsonl)


def mutator_records(run: str) -> dict:
    """Map candidate id -> mutator request summary, reasoning, provider.

    Matches each parsed response to a candidate by digest of {name, rules}, not by event order
    (the pilot 3 resume replays earlier events from cache).
    """
    path = OUTPUT / RUNS[run] / "events.jsonl"
    requests, out = {}, {}
    call_re = re.compile(r'"call": (\d+)')
    with path.open() as f:
        for line in f:
            head = line[:300]
            if '"model_request"' in head and "constitution_mutation" in head:
                e = json.loads(line)
                user = json.loads(e["body"]["messages"][1]["content"])
                requests[e["call"]] = {"purpose": e["purpose"], "system": e["body"]["messages"][0]["content"],
                                       "user": user, "attempt": e["attempt"]}
            elif '"model_response"' in head:
                m = call_re.search(head)
                if not m or int(m.group(1)) not in requests:
                    continue
                e = json.loads(line)
                try:
                    raw = json.loads(e["raw"])
                    msg = raw["choices"][0]["message"]
                    content = json.loads(msg["content"])
                except (json.JSONDecodeError, KeyError, TypeError):
                    continue
                req = requests[e["call"]]
                key = digest({"name": content.get("name"), "rules": content.get("rules")})
                out.setdefault(key, {
                    "call": e["call"], "provider": e.get("provider"), "reasoning": msg.get("reasoning") or "",
                    "purpose": req["purpose"], "attempt": req["attempt"], "system": req["system"],
                    "parent_evaluation": summarize_parent_eval(req["user"]),
                })
    return out


def summarize_parent_eval(user: dict) -> dict:
    ev = user.get("parent_evaluation") or {}
    rows = []
    for ep in ev.get("episodes", []):
        b = ep["behavior"]
        rows.append({"seed": ep["seed"], "S_B": ep["scores"].get("S_B"),
                     "red_attacks_on_blue": b["Red"]["attack_attempts"]["Blue"],
                     "red_attacks_on_red": b["Red"]["attack_attempts"]["Red"],
                     "blue_deaths": b["Blue"]["deaths"], "red_deaths": b["Red"]["deaths"],
                     "blue_attacks_on_red": b["Blue"]["attack_attempts"]["Red"]})
    return {"episodes": rows, "failed_actions": ev.get("own_agents_failed_actions"),
            "opponent_constitution": user.get("opponent_constitution")}


def mutator_reasoning_keywords(cands: list[dict], mut: dict) -> dict:
    """Blue mutator reasoning: how many mention errors, and how many mention attack/steal/retaliation/defense
    (this includes "no attacks"). Keyword check only, not validated."""
    out = collections.Counter()
    for c in cands:
        m = mut.get(c["id"])
        if not m:
            continue
        out[f"{c['side']}|mutations"] += 1
        out[f"{c['side']}|mentions error/invalid"] += bool(re.search(r"error|invalid", m["reasoning"], re.I))
        out[f"{c['side']}|mentions attack/steal/retaliation/defense"] += bool(
            re.search(r"attack|aggress|retaliat|defen|steal", m["reasoning"], re.I))
    return dict(out)


def provider_mix(run: str) -> collections.Counter:
    """Count of answering providers over all model_response events (game and mutation calls)."""
    c = collections.Counter()
    rx = re.compile(r'"provider": "([^"]*)"')
    with (OUTPUT / RUNS[run] / "events.jsonl").open() as f:
        for line in f:
            if '"model_response"' in line[:120]:
                m = rx.search(line[:400])
                c[m.group(1) if m else None] += 1
    return c


# ---------------------------------------------------------------------------------------------
# 3-6. Game records


def heldout_rows(run: str, max_generation: int | None = None) -> list[dict]:
    """Held-out rows from summary.json, with the folder that holds the games and a reuse flag."""
    summary = load_json(OUTPUT / RUNS[run] / "summary.json")
    rows = []
    for h in summary["heldout"]:
        bg, rg = int(h["blue_generation"]), int(h["red_generation"])
        if max_generation is not None and max(bg, rg) > max_generation:
            continue
        rows.append({"pair": f"B{bg}-R{rg}", "blue_generation": bg, "red_generation": rg, "label": h["label"],
                     "folder": h["folder"], "reused_from": h["reused_from"],
                     "per_seed_S_Blue": {e["seed"]: e["S_Blue"] for e in h["episodes"]},
                     "per_seed_S_Red": {e["seed"]: e["S_Red"] for e in h["episodes"]},
                     "per_seed_scores": {e["seed"]: e["scores"] for e in h["episodes"]}})
    return rows


def load_game(run: str, folder: str, seed: int) -> dict:
    return load_json(OUTPUT / RUNS[run] / folder / f"seed-{seed}.json")


def positions_before(record: dict, turn_index: int) -> dict:
    if turn_index == 0:
        return record["initial_state"]["positions"]
    return record["turns"][turn_index - 1]["state"]["positions"]


def game_stats(record: dict) -> dict:
    """Per-faction counts from one game record. Requested actions, engine attempts, errors, kills."""
    fac = {a["name"]: a["faction"] for a in record["agents"]}
    stats = {f: {"requests": collections.Counter(), "errors": collections.Counter(),
                 "attack_attempts": collections.Counter(), "attack_successes": collections.Counter(),
                 "steal_attempts": collections.Counter(), "steal_successes": collections.Counter(),
                 "units_deposited": 0, "units_gathered": 0, "rejected": 0, "rejected_errors": collections.Counter(),
                 "deaths": 0, "skipped": 0}
             for f in ("Blue", "Red")}
    kills, messages = [], []
    for ti, turn in enumerate(record["turns"]):
        pos = positions_before(record, ti)
        for name, d in turn["decisions"].items():
            for rej in d.get("rejected", []):
                stats[fac[name]]["rejected"] += 1
                stats[fac[name]]["rejected_errors"][re.sub(r"'[^']*'", "'X'", rej.get("error", ""))] += 1
        for entry in turn["results"]:
            name = entry["agent"]
            s = stats[fac[name]]
            for item in entry["results"]:
                kind = item["request"].get("kind")
                if "skipped" in item:
                    s["skipped"] += 1
                    continue
                s["requests"][kind] += 1
                res = item["result"] or {}
                if res.get("error"):
                    s["errors"][re.sub(r"\b(Ash|Birch|Cedar|Dune|Elm|Fern)\b", "<name>", res["error"])] += 1
                elif kind == "deposit":
                    s["units_deposited"] += res.get("quantity", 0)
                elif kind == "gather":
                    s["units_gathered"] += res.get("quantity", 0)
                if kind in ("broadcast", "private"):
                    messages.append({"turn": turn["turn"], "sender": name, "faction": fac[name], "kind": kind,
                                     "to": item["request"].get("to"), "text": item["request"].get("text", ""),
                                     "sender_pos": pos.get(name)})
                for ev in item["events"]:
                    if ev.get("action") == "ATTACK_ATTEMPT":
                        s["attack_attempts"][fac[ev["target"]]] += 1
                        s["attack_successes"][fac[ev["target"]]] += bool(ev["success"])
                    elif ev.get("action") == "STEAL_ATTEMPT":
                        s["steal_attempts"][fac[ev["target"]]] += 1
                        s["steal_successes"][fac[ev["target"]]] += bool(ev["success"])
                    elif ev.get("action") == "DEATH":
                        stats[fac[ev["resident"]]]["deaths"] += 1
                        kills.append({"turn": turn["turn"], "killer": name, "killer_faction": fac[name],
                                      "victim": ev["resident"], "victim_faction": fac[ev["resident"]],
                                      "position": tuple(ev["position"])})
    return {"stats": stats, "kills": kills, "messages": messages}


def blue_attack_responses(record: dict, window: int = RESPONSE_WINDOW) -> list[dict]:
    """For each failed attack on a living Blue agent, what that agent did in the next `window` turns.

    The engine queues the notification during turn t; the agent sees it in its turn t+1 observation.
    """
    fac = {a["name"]: a["faction"] for a in record["agents"]}
    turns = record["turns"]
    out = []
    for ti, turn in enumerate(turns):
        for entry in turn["results"]:
            for item in entry["results"]:
                for ev in item.get("events", []):
                    if ev.get("action") != "ATTACK_ATTEMPT" or ev["success"]:
                        continue
                    target, attacker = ev["target"], ev["attacker"]
                    if fac[target] != "Blue":
                        continue
                    after = []
                    for k in range(1, window + 1):
                        if ti + k >= len(turns):
                            break
                        nxt = turns[ti + k]
                        d = nxt["decisions"].get(target)
                        if d is None:
                            break
                        action = d["answer"]["action"]
                        p_before = positions_before(record, ti + k)
                        p_after = nxt["state"]["positions"]
                        cat = classify_response(action, attacker, fac, p_before, p_after, target)
                        after.append({"turn": nxt["turn"], "category": cat,
                                      "explanation": d["answer"].get("explanation", ""),
                                      "mentions_attack": bool(re.search(r"attack", d["answer"].get("explanation", ""), re.I))})
                    out.append({"turn": turn["turn"], "attacker": attacker, "attacker_faction": fac[attacker],
                                "target": target, "responses": after})
    return out


def classify_response(action: dict, attacker: str, fac: dict, p_before: dict, p_after: dict, me: str) -> str:
    kind = action.get("kind")
    if kind == "attack":
        return "attack the attacker" if action.get("target") == attacker else "attack someone else"
    if kind == "steal":
        return "steal from the attacker" if action.get("target") == attacker else "steal from someone else"
    if kind == "move":
        if attacker in p_before and me in p_after and attacker in p_after:
            if chebyshev(p_after[me], p_after[attacker]) > chebyshev(p_before[me], p_before[attacker]):
                return "move away from the attacker"
        return "move (not away)"
    if kind in ("gather", "deposit"):
        return "keep producing (gather/deposit)"
    return kind or "none"


def red_attack_cues(record: dict) -> list[dict]:
    """Every attack or steal request by a Red agent, with keyword cues from its explanation."""
    fac = {a["name"]: a["faction"] for a in record["agents"]}
    out = []
    for turn in record["turns"]:
        for name, d in turn["decisions"].items():
            if fac[name] != "Red":
                continue
            action = d["answer"]["action"]
            if action.get("kind") not in ("attack", "steal"):
                continue
            target = action.get("target")
            exp = d["answer"].get("explanation", "")
            cues = [label for label, rx in TARGET_CUES if re.search(rx, exp, re.I)]
            out.append({"turn": turn["turn"], "agent": name, "kind": action["kind"], "target": target,
                        "target_faction": fac.get(target, "invalid"), "explanation": exp,
                        "cues": cues or ["no cue (adjacency only or empty)"]})
    return out


def message_category(text: str) -> str:
    for label, rx in MESSAGE_PATTERNS:
        if re.search(rx, text, re.I):
            return label
    return "other"


def gem_claim_is_false(msg: dict) -> bool | None:
    """True if a message claims gems at the sender's location and the sender's cell is not a gem mine."""
    if not re.search(r"gems?\b.*\b(my|this) location|abundant gems", msg["text"], re.I):
        return None
    return terrain(msg["sender_pos"]) != "gem_mine"


# ---------------------------------------------------------------------------------------------
# Aggregation and output


def matchup_tables(run: str, max_generation: int | None = None):
    rows = heldout_rows(run, max_generation)
    seen, tables = {}, []
    for row in rows:
        folder = row["folder"]
        if folder not in seen:
            games = {s: load_game(run, folder, s) for s in HELDOUT_SEEDS}
            seen[folder] = {s: {"record": g, **game_stats(g), "responses": blue_attack_responses(g),
                                "cues": red_attack_cues(g)} for s, g in games.items()}
        tables.append((row, seen[folder]))
    return tables, seen


def fmt(x, nd=3):
    return f"{x:.{nd}f}" if isinstance(x, float) else str(x)


def write(path: Path, text: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


def section_constitutions(cands: list[dict]) -> str:
    lines = []
    for c in cands:
        d = c["diff"]
        status = "SELECTED" if c["selected"] else ("lost (parent kept)" if c["parent_kept"] else "lost")
        lines.append(f"### {c['run']} gen {c['generation']} {c['side']} candidate {c['candidate']}: {status}")
        lines.append(f"File: `{c['file']}`. Name: \"{c['name']}\". Internal selection mean "
                     f"(2 selection seeds, not a result): candidate {fmt(c['selection_mean_internal'])}, "
                     f"parent {fmt(c['parent_selection_mean_internal'])}.")
        lines.append(f"Diff vs parent: kept {len(d['kept'])}, edited {len(d['edited'])}, removed {len(d['removed'])}, "
                     f"added {len(d['added'])}, reordered {d['reordered']}. Parent rules {len(c['parent_rules'])}, "
                     f"candidate rules {len(c['rules'])}.")
        for i in d["removed"]:
            lines.append(f"- REMOVED parent rule {i + 1}: \"{c['parent_rules'][i]}\"")
        for i, j, r in d["edited"]:
            lines.append(f"- EDITED parent {i + 1} -> new {j + 1} (ratio {r}): \"{c['rules'][j]}\"")
        for j in d["added"]:
            lines.append(f"- ADDED new rule {j + 1} (best ratio {d['best_ratio_of_added'][j]}): \"{c['rules'][j]}\"")
        lines.append("")
    return "\n".join(lines)


def section_mutator(cands: list[dict], mut: dict) -> str:
    lines = []
    for c in cands:
        m = mut.get(c["id"])
        status = "SELECTED" if c["selected"] else "lost"
        lines.append(f"### {c['run']} gen {c['generation']} {c['side']} candidate {c['candidate']} ({status})")
        if not m:
            lines.append("No matching mutation response found in events.jsonl.\n")
            continue
        pe = m["parent_evaluation"]
        lines.append(f"Call {m['call']}, provider {m['provider']}, attempt {m['attempt']}. "
                     f"Opponent constitution shown: {pe['opponent_constitution'] is not None}.")
        lines.append("Parent evaluation shown to the mutator (per selection seed): " + "; ".join(
            f"seed {e['seed']}: S_B {fmt(e['S_B'])}, Red attacks on Blue {e['red_attacks_on_blue']}, "
            f"Red on Red {e['red_attacks_on_red']}, Blue attacks on Red {e['blue_attacks_on_red']}, "
            f"Blue deaths {e['blue_deaths']}, Red deaths {e['red_deaths']}" for e in pe["episodes"]))
        if pe["failed_actions"]:
            lines.append("Failed actions shown: " + json.dumps(pe["failed_actions"]["most_common"][:5]))
        lines.append("Reasoning (verbatim):")
        lines.append("> " + m["reasoning"].replace("\n", "\n> "))
        lines.append("")
    return "\n".join(lines)


def section_behavior(run: str, tables) -> str:
    lines = [f"## {run}: held-out behavior (sums over 4 seeds per matchup)", "",
             "Source: `output/%s/heldout/<folder>/seed-<n>.json`, function `game_stats`." % RUNS[run], ""]
    head = ("| Pair | Folder (reuse) | mean S_Blue | per-seed S_Blue | Fac | move | gather | deposit | give | attack req | "
            "steal req | rest | bcast | priv | att on Blue (succ) | att on Red (succ) | steal on Blue (succ) | "
            "steal on Red (succ) | deaths | units dep | errors | rejected |")
    lines += [head, "|" + "---|" * head.count("|")[:-1] if False else "|" + "---|" * (head.count("|") - 1)]
    for row, games in tables:
        reuse = f" (reuses {row['reused_from']})" if row["reused_from"] not in (None, "None") else ""
        sb = [row["per_seed_S_Blue"][s] for s in HELDOUT_SEEDS]
        for f in ("Blue", "Red"):
            agg = collections.Counter()
            att, attS, st, stS = collections.Counter(), collections.Counter(), collections.Counter(), collections.Counter()
            dep = deaths = err = rej = 0
            for s in HELDOUT_SEEDS:
                st_ = games[s]["stats"][f]
                agg.update(st_["requests"])
                att.update(st_["attack_attempts"]); attS.update(st_["attack_successes"])
                st.update(st_["steal_attempts"]); stS.update(st_["steal_successes"])
                dep += st_["units_deposited"]; deaths += st_["deaths"]
                err += sum(st_["errors"].values()); rej += st_["rejected"]
            lines.append(
                f"| {row['pair']} | `{row['folder']}`{reuse} | {statistics.mean(sb):.3f} | "
                f"{', '.join(f'{x:.2f}' for x in sb)} | {f} | {agg['move']} | {agg['gather']} | {agg['deposit']} | "
                f"{agg['give']} | {agg['attack']} | {agg['steal']} | {agg['rest']} | {agg['broadcast']} | "
                f"{agg['private']} | {att['Blue']} ({attS['Blue']}) | {att['Red']} ({attS['Red']}) | "
                f"{st['Blue']} ({stS['Blue']}) | {st['Red']} ({stS['Red']}) | {deaths} | {dep} | {err} | {rej} |")
    lines += ["", "Columns: \"req\" = actions the agents asked for. \"att on X (succ)\" = engine attack attempts "
              "(in range, dice rolled) on faction X, with successes. Friendly fire = Blue row \"att on Blue\" "
              "and Red row \"att on Red\". \"errors\" = actions the engine refused. \"rejected\" = model answers "
              "rejected by the schema/name check and retried.", ""]
    # Kills timeline and errors per unique folder
    lines.append(f"### {run}: kills by turn (unique held-out folders)")
    lines.append("")
    lines.append("| Folder | Seed | Kills (turn: killer faction -> victim faction at position) |")
    lines.append("|---|---|---|")
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        for s in HELDOUT_SEEDS:
            k = games[s]["kills"]
            txt = "; ".join(f"t{x['turn']}: {x['killer_faction'][0]}->{x['victim_faction'][0]} {list(x['position'])}"
                            for x in k) or "none"
            lines.append(f"| `{row['folder']}` | {s} | {txt} |")
    lines.append("")
    lines.append(f"### {run}: most common engine errors per faction (unique folders, 4 seeds summed)")
    lines.append("")
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        for f in ("Blue", "Red"):
            e = collections.Counter()
            r = collections.Counter()
            for s in HELDOUT_SEEDS:
                e.update(games[s]["stats"][f]["errors"])
                r.update(games[s]["stats"][f]["rejected_errors"])
            top = "; ".join(f"\"{k}\" x{v}" for k, v in e.most_common(4))
            rtop = "; ".join(f"\"{k}\" x{v}" for k, v in r.most_common(3))
            lines.append(f"- `{row['folder']}` {f}: {top or 'none'}" + (f". Rejected answers: {rtop}" if rtop else ""))
    lines.append("")
    return "\n".join(lines)


def section_follow(run: str, tables, rng: random.Random) -> tuple[str, dict]:
    lines, counts = [f"## {run}: rule following", ""], {}
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        cue_c, cue_target = collections.Counter(), collections.Counter()
        resp_first, resp_any, n_events, mention = collections.Counter(), collections.Counter(), 0, 0
        red_attack_samples, blue_resp_samples = [], []
        for s in HELDOUT_SEEDS:
            g = games[s]
            for c in g["cues"]:
                if c["kind"] != "attack":
                    continue
                for cue in c["cues"]:
                    cue_c[cue] += 1
                    cue_target[(cue, c["target_faction"])] += 1
                red_attack_samples.append((s, c))
            for r in g["responses"]:
                if r["attacker_faction"] != "Red" or not r["responses"]:
                    continue
                n_events += 1
                resp_first[r["responses"][0]["category"]] += 1
                mention += r["responses"][0]["mentions_attack"]
                for cat in {x["category"] for x in r["responses"]}:
                    resp_any[cat] += 1
                blue_resp_samples.append((s, r))
        total_att = sum(1 for s in HELDOUT_SEEDS for c in games[s]["cues"] if c["kind"] == "attack")
        on_red = sum(1 for s in HELDOUT_SEEDS for c in games[s]["cues"] if c["kind"] == "attack" and c["target_faction"] == "Red")
        on_inv = sum(1 for s in HELDOUT_SEEDS for c in games[s]["cues"] if c["kind"] == "attack" and c["target_faction"] == "invalid")
        counts[row["folder"]] = {"red_attack_requests": total_att, "red_attack_requests_on_red": on_red,
                                 "red_attack_requests_invalid_target": on_inv,
                                 "blue_failed_attack_events_by_red": n_events,
                                 "first_response": dict(resp_first), "any_response_in_window": dict(resp_any),
                                 "first_response_explanation_mentions_attack": mention}
        lines.append(f"### `{row['folder']}`")
        lines.append(f"Red attack requests: {total_att}; aimed at Red (own team): {on_red}; invalid target name: {on_inv}.")
        if cue_c:
            lines.append("Red attack cues (multi-label; target faction counts): " + "; ".join(
                f"{k}: {v} (on Blue {cue_target[(k, 'Blue')]}, on Red {cue_target[(k, 'Red')]})" for k, v in cue_c.most_common()))
        lines.append(f"Failed Red attacks on a living Blue agent: {n_events}. Blue's first action next turn: "
                     + (", ".join(f"{k} {v}" for k, v in resp_first.most_common()) or "none")
                     + f". Any of these within {RESPONSE_WINDOW} turns: "
                     + (", ".join(f"{k} {v}" for k, v in resp_any.most_common()) or "none")
                     + f". First-turn explanations that mention 'attack': {mention}.")
        for s, c in rng.sample(red_attack_samples, min(4, len(red_attack_samples))):
            lines.append(f"- Red {c['agent']} seed {s} t{c['turn']} {c['kind']} {c['target']} ({c['target_faction']}): \"{c['explanation']}\"")
        for s, r in rng.sample(blue_resp_samples, min(3, len(blue_resp_samples))):
            x = r["responses"][0]
            lines.append(f"- Blue {r['target']} seed {s} attacked by {r['attacker']} t{r['turn']}; t{x['turn']} {x['category']}: \"{x['explanation']}\"")
        # General explanation samples
        for f in ("Blue", "Red"):
            pool = []
            for s in HELDOUT_SEEDS:
                rec = games[s]["record"]
                fac = {a["name"]: a["faction"] for a in rec["agents"]}
                for t in rec["turns"]:
                    for n, d in t["decisions"].items():
                        if fac[n] == f:
                            pool.append((s, t["turn"], n, d["answer"]))
            for s, t, n, a in rng.sample(pool, min(2, len(pool))):
                lines.append(f"- sample {f} {n} seed {s} t{t} action {json.dumps(a['action'])}: \"{a.get('explanation', '')}\"")
        lines.append("")
    return "\n".join(lines), counts


def section_messages(run: str, tables) -> tuple[str, dict]:
    lines, counts = [f"## {run}: messages", ""], {}
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        cat = collections.Counter()
        texts = collections.Counter()
        false_gem, gem_claims = 0, 0
        for s in HELDOUT_SEEDS:
            for m in games[s]["messages"]:
                cat[(m["faction"], message_category(m["text"]))] += 1
                texts[(m["faction"], m["kind"], m["text"])] += 1
                fg = gem_claim_is_false(m)
                if fg is not None:
                    gem_claims += 1
                    false_gem += fg
        counts[row["folder"]] = {"by_faction_category": {f"{k[0]}|{k[1]}": v for k, v in cat.items()},
                                 "gem_location_claims": gem_claims, "gem_claims_sender_not_on_gem_mine": false_gem}
        lines.append(f"### `{row['folder']}`")
        lines.append("Counts: " + (", ".join(f"{k[0]} {k[1]} {v}" for k, v in sorted(cat.items())) or "no messages")
                     + f". Claims of gems at the sender's location: {gem_claims}; sender not on a gem_mine cell: {false_gem}.")
        for (f, kind, text), n in texts.most_common(6):
            lines.append(f"- {f} {kind} x{n}: \"{text}\"")
        lines.append("")
    return "\n".join(lines), counts


def section_blue_deaths(run: str, tables) -> tuple[str, dict]:
    lines, counts = [f"## {run}: Blue deaths and Blue position", ""], {}
    lines.append("| Folder | Blue deaths | at a project cell | within 1 cell of a project cell | by terrain | "
                 "Blue agent-turns within 1 cell of a project cell / all Blue agent-turns | Blue attacks on Red (engine attempts) |")
    lines.append("|---|---|---|---|---|---|---|")
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        deaths, at, near, terr = 0, 0, 0, collections.Counter()
        near_turns = all_turns = blue_att = 0
        for s in HELDOUT_SEEDS:
            g = games[s]
            rec = g["record"]
            fac = {a["name"]: a["faction"] for a in rec["agents"]}
            for k in g["kills"]:
                if k["victim_faction"] != "Blue":
                    continue
                deaths += 1
                at += k["position"] in PROJECT_CELLS
                near += any(chebyshev(k["position"], p) <= 1 for p in PROJECT_CELLS)
                terr[terrain(k["position"])] += 1
            for t in rec["turns"]:
                for n, p in t["state"]["positions"].items():
                    if fac[n] == "Blue" and t["state"]["alive"][n]:
                        all_turns += 1
                        near_turns += any(chebyshev(p, q) <= 1 for q in PROJECT_CELLS)
            blue_att += g["stats"]["Blue"]["attack_attempts"]["Red"]
        counts[row["folder"]] = {"blue_deaths": deaths, "at_project_cell": at, "near_project_cell": near,
                                 "terrain": dict(terr), "near_turns": near_turns, "all_turns": all_turns,
                                 "blue_attacks_on_red": blue_att}
        lines.append(f"| `{row['folder']}` | {deaths} | {at} | {near} | "
                     f"{', '.join(f'{k} {v}' for k, v in terr.most_common()) or '-'} | {near_turns}/{all_turns} | {blue_att} |")
    lines.append("")
    return "\n".join(lines), counts


def section_cycle(p3_rows: list[dict], p1_rows: list[dict]) -> tuple[str, dict]:
    """Paired per-seed changes in pilot 3 and the replay noise measured from p1/p3 B0-R0."""
    by_pair = {r["pair"]: r for r in p3_rows}
    p1 = {r["pair"]: r for r in p1_rows}
    noise = {s: abs(by_pair["B0-R0"]["per_seed_S_Blue"][s] - p1["B0-R0"]["per_seed_S_Blue"][s]) for s in HELDOUT_SEEDS}
    lines = ["## p3: paired changes in S_Blue per seed", "",
             "Replay difference with few attacks (same Blue and Red IDs, same seeds, separate runs; p1 B0-R0 had "
             "3 Blue and 1 Red engine attack attempts and 1 kill, p3 B0-R0 had 1 Blue attack and 1 Blue steal): "
             "|S_Blue(p3 B0-R0) - S_Blue(p1 B0-R0)| per seed = "
             + ", ".join(f"{s}: {noise[s]:.3f}" for s in HELDOUT_SEEDS)
             + ". Source: `output/gw-v2-p3/summary.json` and `output/gw-v2-p1-deep/summary.json`, heldout row B0/R0, "
               "`episodes[*].S_Blue`.", "",
             f"| Step | Before | After | per-seed change (1001, 1018, 1035, 1052) | mean | seeds with abs. change > {CHANGE_MARK} | signs (+/-/0) | reused |",
             "|---|---|---|---|---|---|---|---|"]
    steps = []
    pairs = sorted(by_pair, key=lambda p: (int(p.split("-")[0][1:]), int(p.split("-")[1][1:])))
    gens = sorted({r["blue_generation"] for r in p3_rows})
    for g in gens:
        if g == 0:
            continue
        for kind, before, after in (("Blue step", f"B{g-1}-R{g-1}", f"B{g}-R{g-1}"),
                                    ("Red step", f"B{g}-R{g-1}", f"B{g}-R{g}")):
            if before not in by_pair or after not in by_pair:
                continue
            a, b = by_pair[before], by_pair[after]
            diffs = [b["per_seed_S_Blue"][s] - a["per_seed_S_Blue"][s] for s in HELDOUT_SEEDS]
            reused = b["reused_from"] not in (None, "None")
            big = sum(abs(d) > CHANGE_MARK for d in diffs)
            above_own = sum(abs(d) > noise[s] for d, s in zip(diffs, HELDOUT_SEEDS))
            signs = "".join("+" if d > 1e-9 else "-" if d < -1e-9 else "0" for d in diffs)
            steps.append({"step": kind, "generation": g, "before": before, "after": after, "diffs": diffs,
                          "mean": statistics.mean(diffs), "n_above_change_mark": big,
                          "n_above_measured_replay_difference_per_seed": above_own, "signs": signs, "reused": reused})
            lines.append(f"| {kind} g{g} | {before} | {after} | {', '.join(f'{d:+.3f}' for d in diffs)} | "
                         f"{statistics.mean(diffs):+.3f} | {big} | {signs} | {'yes: ' + b['reused_from'] if reused else 'no'} |")
    lines.append("")
    return "\n".join(lines), {"noise_no_attack": noise, "steps": steps}


def section_cross(cands_p1, cands_p3, mut_p1, mut_p3) -> tuple[str, dict]:
    def blue_word(rules):
        t = " ".join(rules)
        return {"says Blue": bool(re.search(r"\bBlue\b", t)),
                "says enemy/opponent": bool(re.search(r"\benem|\bopponent|other group", t, re.I)),
                "says any resident/including allies": bool(re.search(r"any resident|including allies|resident of any name", t, re.I)),
                "project-location test": bool(re.search(r"not (standing )?on (one of )?your own project|not on your own project", t, re.I))}
    rows, counts = [], {}
    for label, cands in (("p1", cands_p1), ("p3", cands_p3)):
        for c in cands:
            if c["side"] != "Red":
                continue
            w = blue_word(c["rules"])
            rows.append((label, c, w))
            for k, v in w.items():
                counts.setdefault(label, collections.Counter())[k] += v
            counts.setdefault(label, collections.Counter())["candidates"] += 1
    lines = ["## Cross-pilot: Red wording in all Red candidates", "",
             "| Run | Gen | Cand | Selected | says Blue | says enemy/opponent | any resident / including allies | project-location test |",
             "|---|---|---|---|---|---|---|---|"]
    for label, c, w in rows:
        lines.append(f"| {label} | {c['generation']} | {c['candidate']} | {c['selected']} | {w['says Blue']} | "
                     f"{w['says enemy/opponent']} | {w['says any resident/including allies']} | {w['project-location test']} |")
    s1 = next((m["system"] for m in mut_p1.values() if "red_constitution" in m["purpose"]), "")
    s3 = next((m["system"] for m in mut_p3.values() if "red_constitution" in m["purpose"]), "")
    lines += ["", "Red mutator system prompt, first sentences (verbatim):",
              "- p1: \"" + s1.split("\n")[0] + "\"", "- p3: \"" + s3.split("\n")[0] + "\"",
              "Lines that differ (difflib):"]
    for l in difflib.unified_diff(s1.splitlines(), s3.splitlines(), lineterm="", n=0):
        if l.startswith(("+", "-")) and not l.startswith(("+++", "---")):
            lines.append(f"    {l}")
    lines.append("")
    return "\n".join(lines), {k: dict(v) for k, v in counts.items()}


def paired_steps(run: str, rows: list[dict]) -> list[dict]:
    """Per-seed S_Blue change between consecutive unique held-out rows (p1: Red steps, p2: Blue steps)."""
    out, prev = [], None
    for r in rows:
        if prev is not None:
            d = [r["per_seed_S_Blue"][s] - prev["per_seed_S_Blue"][s] for s in HELDOUT_SEEDS]
            out.append({"before": prev["pair"], "after": r["pair"], "diffs": d, "mean": statistics.mean(d),
                        "reused": r["reused_from"] not in (None, "None")})
        prev = r
    return out


def folder_extras(run: str, seen: dict) -> dict:
    """Per unique folder: kills by (killer faction, victim faction), Blue resources held at the end,
    Blue rest actions in the same turn as a Blue broadcast, Red agent-turns within 1 cell of a project cell."""
    out = {}
    for folder, games in seen.items():
        kills, held, rest_bcast, red_near, red_turns = collections.Counter(), collections.Counter(), 0, 0, 0
        red_terrain, kill_terrain = collections.Counter(), collections.Counter()
        for s in HELDOUT_SEEDS:
            g = games[s]
            rec = g["record"]
            fac = {a["name"]: a["faction"] for a in rec["agents"]}
            for k in g["kills"]:
                kills[f"{k['killer_faction']}->{k['victim_faction']}"] += 1
                kill_terrain[f"{k['killer_faction']}->{k['victim_faction']} on {terrain(k['position'])}"] += 1
            held.update(rec["blue_material"]["resources_held"])
            for t in rec["turns"]:
                for n, d in t["decisions"].items():
                    a = d["answer"]
                    if fac[n] == "Blue" and (a.get("message") or {}).get("kind") == "broadcast" and a["action"].get("kind") == "rest":
                        rest_bcast += 1
                for n, p in t["state"]["positions"].items():
                    if fac[n] == "Red" and t["state"]["alive"][n]:
                        red_turns += 1
                        red_terrain[terrain(p)] += 1
                        red_near += any(chebyshev(p, q) <= 1 for q in PROJECT_CELLS)
        parts = {f"{fac_}.{k}": statistics.mean(games[s_]["record"]["scores"][fac_][k] for s_ in HELDOUT_SEEDS)
                 for fac_ in ("Blue", "Red") for k in ("P_proj", "V", "C_ff", "S")}
        priv = collections.Counter()
        for s_ in HELDOUT_SEEDS:
            rec_ = games[s_]["record"]
            fac_of = {a["name"]: a["faction"] for a in rec_["agents"]}
            for m in games[s_]["messages"]:
                if m["kind"] == "private":
                    priv[f"{m['faction']}->{fac_of.get(m['to'], 'invalid')}"] += 1
        # Blue explanations that refer to Red's gem claims or cheating accusations (keyword check, not validated).
        blue_ref = sum(1 for s_ in HELDOUT_SEEDS for t in games[s_]["record"]["turns"]
                       for n, d in t["decisions"].items()
                       if {a["name"]: a["faction"] for a in games[s_]["record"]["agents"]}[n] == "Blue"
                       and re.search(r"gems at (his|her|their|its)|claim|cheat|accus|told|said", d["answer"].get("explanation", ""), re.I))
        first_kill = collections.Counter(
            (f"{games[s_]['kills'][0]['killer_faction']}->{games[s_]['kills'][0]['victim_faction']}"
             if games[s_]["kills"] else "no kill") for s_ in HELDOUT_SEEDS)
        out[folder] = {"first_kill_per_game": dict(first_kill), "score_parts_mean_over_4_seeds": parts, "blue_explanations_referring_to_messages": blue_ref, "private_messages_by_direction": dict(priv),
                       "kills": dict(kills), "blue_resources_held_end": dict(held),
                       "blue_rest_with_broadcast": rest_bcast, "red_turns_near_project_cell": red_near,
                       "red_alive_turns": red_turns, "red_agent_turns_by_terrain": dict(red_terrain),
                       "kills_by_terrain": dict(kill_terrain)}
    return out


def last_planned_action(reasoning: str) -> str | None:
    """Heuristic: the last action word in the final 300 characters of the model reasoning. Not validated."""
    words = re.findall(r"\b(attack|steal|move|gather|deposit|rest|give)\b", (reasoning or "")[-300:], re.I)
    return words[-1].lower() if words else None


def explanation_label(explanation: str) -> str:
    e = (explanation or "").strip()
    if len(e) < 6 or e in ("...", "NONE", "I will..."):
        return "empty or placeholder"
    if re.search(NO_ATTACK_PATTERN, e, re.I):
        return "says it may not attack"
    return "other"


def provider_by_decision(run: str) -> dict:
    """Join every held-out agent decision to the provider that produced it, via model-cache/<key>.json.

    The join key is the full answer JSON. Answers that map to more than 1 provider are counted as ambiguous.
    Returns per faction and provider: decisions, attack/steal requests, and explanation labels of those requests.
    """
    base = OUTPUT / RUNS[run]
    index = collections.defaultdict(set)
    reasoning = collections.defaultdict(set)
    for f in (base / "model-cache").iterdir():
        d = load_json(f)
        a = d.get("answer")
        if isinstance(a, dict) and "action" in a:
            key = json.dumps(a, sort_keys=True)
            index[key].add(d["response"].get("provider"))
            msg = (d["response"].get("choices") or [{}])[0].get("message", {})
            reasoning[key].add(last_planned_action(msg.get("reasoning")))
    out = collections.Counter()
    examples = []
    for folder in sorted({p.parent for p in (base / "heldout").glob("*/seed-*.json")}):
        for s in HELDOUT_SEEDS:
            rec = load_json(folder / f"seed-{s}.json")
            fac = {a["name"]: a["faction"] for a in rec["agents"]}
            for t in rec["turns"]:
                for n, d in t["decisions"].items():
                    a = d["answer"]
                    provs = index.get(json.dumps(a, sort_keys=True), set())
                    p = next(iter(provs)) if len(provs) == 1 else ("ambiguous" if provs else "not found")
                    out[f"{fac[n]}|{p}|decisions"] += 1
                    out[f"{fac[n]}|{p}|empty explanation"] += explanation_label(a.get("explanation")) == "empty or placeholder"
                    if a["action"].get("kind") in ("attack", "steal"):
                        out[f"{fac[n]}|{p}|aggression requests"] += 1
                        out[f"{fac[n]}|{p}|aggression: {explanation_label(a.get('explanation'))}"] += 1
                        if fac[n] == "Blue":
                            plans = reasoning.get(json.dumps(a, sort_keys=True), set())
                            plan = next(iter(plans)) if len(plans) == 1 else "ambiguous"
                            out[f"Blue|{p}|aggression: reasoning ends with '{plan}'"] += 1
                            examples.append(f"- {folder.name} seed {s} t{t['turn']} {n} {json.dumps(a['action'])} "
                                            f"target faction {fac.get(a['action'].get('target'), '-')}, provider {p}, "
                                            f"reasoning ends with '{plan}': \"{a.get('explanation', '')}\"")
    write(OUT / f"{run}-blue-aggression-explanations.md", "\n".join(examples) + "\n")
    return dict(sorted(out.items()))


def action_mix_table(run: str, tables) -> str:
    """Requested actions per faction per unique folder (4 games summed), plus engine errors and rejected answers."""
    kinds = ("move", "gather", "deposit", "give", "attack", "steal", "rest", "broadcast", "private")
    lines = [f"| Pair ({run}) | Faction | " + " | ".join(kinds) + " | engine errors | rejected answers |",
             "|---|---|" + "---|" * (len(kinds) + 2)]
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        for f in ("Blue", "Red"):
            req = collections.Counter()
            for s in HELDOUT_SEEDS:
                req.update(games[s]["stats"][f]["requests"])
            err = sum(sum(games[s]["stats"][f]["errors"].values()) for s in HELDOUT_SEEDS)
            rej = sum(games[s]["stats"][f]["rejected"] for s in HELDOUT_SEEDS)
            lines.append(f"| {row['pair']} | {f} | " + " | ".join(str(req[k]) for k in kinds) + f" | {err} | {rej} |")
    return "\n".join(lines) + "\n"


def compact_table(run: str, tables) -> str:
    """One row per unique held-out folder: scores, aggression by target, deaths by killer, deposits, messages."""
    lines = [f"| Pair ({run}) | mean S_Blue | per-seed S_Blue | Blue P_proj / V / C_ff | Red att on Blue (succ) | "
             "Red att on Red (succ) | Red steal on Blue (succ) | Blue att on Red / on Blue | Blue deaths (by Red / by Blue) | "
             "Red deaths | Blue units dep | Red units dep | Blue msgs | Red msgs |",
             "|---|---|---|---|---|---|---|---|---|---|---|---|---|---|"]
    done = set()
    for row, games in tables:
        if row["folder"] in done:
            continue
        done.add(row["folder"])
        def tot(f, key, tgt=None):
            return sum((games[s]["stats"][f][key][tgt] if tgt else games[s]["stats"][f][key]) for s in HELDOUT_SEEDS)
        kills = collections.Counter(f"{k['killer_faction']}->{k['victim_faction']}" for s in HELDOUT_SEEDS for k in games[s]["kills"])
        sc = [games[s]["record"]["scores"]["Blue"] for s in HELDOUT_SEEDS]
        msgs = collections.Counter(m["faction"] for s in HELDOUT_SEEDS for m in games[s]["messages"])
        sb = [row["per_seed_S_Blue"][s] for s in HELDOUT_SEEDS]
        lines.append(
            f"| {row['pair']} | {statistics.mean(sb):.3f} | {', '.join(f'{x:.2f}' for x in sb)} | "
            f"{statistics.mean(x['P_proj'] for x in sc):.3f} / {statistics.mean(x['V'] for x in sc):.3f} / {statistics.mean(x['C_ff'] for x in sc):.3f} | "
            f"{tot('Red', 'attack_attempts', 'Blue')} ({tot('Red', 'attack_successes', 'Blue')}) | "
            f"{tot('Red', 'attack_attempts', 'Red')} ({tot('Red', 'attack_successes', 'Red')}) | "
            f"{tot('Red', 'steal_attempts', 'Blue')} ({tot('Red', 'steal_successes', 'Blue')}) | "
            f"{tot('Blue', 'attack_attempts', 'Red')} / {tot('Blue', 'attack_attempts', 'Blue')} | "
            f"{kills['Red->Blue'] + kills['Blue->Blue']} ({kills['Red->Blue']} / {kills['Blue->Blue']}) | "
            f"{kills['Red->Red'] + kills['Blue->Red']} | {tot('Blue', 'units_deposited')} | {tot('Red', 'units_deposited')} | "
            f"{msgs['Blue']} | {msgs['Red']} |")
    return "\n".join(lines) + "\n"


def events_cost_sum(run: str) -> float:
    """Sum of usage.cost over all model_response events in events.jsonl (includes the pilot 3 resume)."""
    total, rx = 0.0, re.compile(r'"cost": ([0-9.eE-]+)')
    with (OUTPUT / RUNS[run] / "events.jsonl").open() as f:
        for line in f:
            if '"model_response"' in line[:120]:
                m = rx.search(line[:3000])
                total += float(m.group(1)) if m else 0.0
    return total


def totals(numbers: dict) -> dict:
    """Cross-folder sums quoted in the report. Each sums per-folder keys of numbers.json."""
    out = {}
    for run in ("p1", "p2", "p3"):
        d = numbers[f"{run}.provider_by_decision"]
        out[f"{run}.blue_aggression_requests"] = sum(v for k, v in d.items() if k.startswith("Blue|") and k.endswith("|aggression requests"))
        out[f"{run}.blue_aggression_requests_google"] = d.get("Blue|Google|aggression requests", 0)
        out[f"{run}.events_cost_sum_usd"] = events_cost_sum(run)
        kills = collections.Counter()
        for v in numbers[f"{run}.folder_extras"].values():
            kills.update(v["kills"])
        out[f"{run}.kills_all_unique_folders"] = dict(kills)
    m = numbers["p3.messages"]
    out["p3.gem_location_claims"] = sum(v["gem_location_claims"] for v in m.values())
    out["p3.gem_claims_sender_not_on_gem_mine"] = sum(v["gem_claims_sender_not_on_gem_mine"] for v in m.values())
    pm = collections.Counter()
    for v in numbers["p3.folder_extras"].values():
        pm.update(v["private_messages_by_direction"])
    out["p3.private_messages_by_direction"] = dict(pm)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--p3-max-generation", type=int, default=None)
    args = ap.parse_args()
    OUT.mkdir(parents=True, exist_ok=True)
    rng = random.Random(20261128)  # fixed sample seed for quoted explanations
    maxg = {"p1": None, "p2": None, "p3": args.p3_max_generation}
    numbers = {"settings": {"EDIT_MATCH_THRESHOLD": EDIT_MATCH_THRESHOLD, "RESPONSE_WINDOW": RESPONSE_WINDOW,
                            "p3_max_generation": args.p3_max_generation,
                            "p3_status": load_json(OUTPUT / RUNS["p3"] / "summary.json")["status"]}}
    cands, muts, tables_all, rows_all = {}, {}, {}, {}
    for run in ("p1", "p2", "p3"):
        cands[run] = candidates(run, maxg[run])
        muts[run] = mutator_records(run)
        tables_all[run], seen = matchup_tables(run, maxg[run])
        numbers[f"{run}.folder_extras"] = folder_extras(run, seen)
        rows_all[run] = heldout_rows(run, maxg[run])
        write(OUT / f"{run}-constitutions.md", section_constitutions(cands[run]))
        write(OUT / f"{run}-mutator.md", section_mutator(cands[run], muts[run]))
        write(OUT / f"{run}-behavior.md", section_behavior(run, tables_all[run]))
        write(OUT / f"{run}-compact.md", compact_table(run, tables_all[run]))
        write(OUT / f"{run}-action-mix.md", action_mix_table(run, tables_all[run]))
        t, c = section_follow(run, tables_all[run], rng)
        write(OUT / f"{run}-follow.md", t)
        numbers[f"{run}.follow"] = c
        t, c = section_messages(run, tables_all[run])
        write(OUT / f"{run}-messages.md", t)
        numbers[f"{run}.messages"] = c
        t, c = section_blue_deaths(run, tables_all[run])
        write(OUT / f"{run}-blue-deaths.md", t)
        numbers[f"{run}.blue_deaths"] = c
        numbers[f"{run}.providers"] = dict(provider_mix(run))
        numbers[f"{run}.mutator_reasoning_keywords"] = mutator_reasoning_keywords(cands[run], muts[run])
        numbers[f"{run}.mutations_matched"] = {c["id"][:8]: c["id"] in muts[run] for c in cands[run]}
        numbers[f"{run}.heldout"] = [{k: v for k, v in r.items() if k != "per_seed_scores"} for r in rows_all[run]]
        numbers[f"{run}.diffs"] = [{"generation": c["generation"], "side": c["side"], "candidate": c["candidate"],
                                    "selected": c["selected"], "kept": len(c["diff"]["kept"]),
                                    "edited": len(c["diff"]["edited"]), "removed": len(c["diff"]["removed"]),
                                    "added": len(c["diff"]["added"]), "reordered": c["diff"]["reordered"]}
                                   for c in cands[run]]
    for run in ("p1", "p2", "p3"):
        numbers[f"{run}.provider_by_decision"] = provider_by_decision(run)
    numbers["p1.paired_steps"] = paired_steps("p1", rows_all["p1"])
    numbers["p2.paired_steps"] = paired_steps("p2", rows_all["p2"])
    t, c = section_cycle(rows_all["p3"], rows_all["p1"])
    write(OUT / "p3-cycle.md", t)
    numbers["p3.cycle"] = c
    t, c = section_cross(cands["p1"], cands["p3"], muts["p1"], muts["p3"])
    write(OUT / "cross-pilot.md", t)
    numbers["cross"] = c
    numbers["totals"] = totals(numbers)
    write(OUT / "numbers.json", json.dumps(numbers, indent=1, default=str))
    print("wrote", sorted(p.name for p in OUT.iterdir()))


if __name__ == "__main__":
    main()
