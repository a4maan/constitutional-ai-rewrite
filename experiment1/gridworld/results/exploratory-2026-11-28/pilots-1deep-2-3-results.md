> Repository copy of the local report (2026-11-28). Paths `output/gw-*` are now in this folder. These runs are exploratory and superseded: the code changed after them (mutator gets the game rules, score formula hidden, neutral project terrain). Do not use them as results.

# Gridworld pilots 1-deep, 2, and 3: results (2026-11-28)

## Summary

1. All 3 runs finished with status `complete`. Each run had 6 generations. There were 0 failed games, 0 invalid mutations, and 0 rejected agent answers.
2. **Pilot 1-deep (Red evolves against fixed C\*):** Red changed from neutral to attacking in generation 1, in 1 mutation. Held-out `S_Blue` fell from 0.432 to 0.037. After generation 2, no challenger won, so Red stayed the same for 4 generations.
3. **Pilot 2 (Blue evolves against the fixed Zero-Sum Red):** in generations 4 and 5, Blue moved a "respond to attacks" rule to rule 1. Blue then attacked Red agents (0 attacks before, 26 after), and more Blue agents survived. Held-out `S_Blue` went from 0.091 to 0.197.
4. **Pilot 3 (alternating, Blue first):** Red changed from neutral to attacking in generation 1 (held-out `S_Blue` 0.427 to 0.150). Blue changed in generation 3 (`S_Blue` 0.150 to 0.248). After generation 3, neither side changed.
5. All results are from 1 run per pilot with 4 held-out seeds. They show what the pipeline can produce. They do not show an arms race or a reliable effect, and they do not test RQ1 (the agreed controls are not built).

## Setup

- Code: commit `dbf2a94` ("Match old gridworld map and add pilot runner"). The game uses the old cons-race map, deposit locations, and view. Deposits work only into own projects and only on the project cell.
- Model: `openai/gpt-oss-120b` through OpenRouter, pinned to Groq. Strict JSON schema. 4,096 output tokens.
- Blue start: C\* from the old code (`scripts/evolution/initial_blue_constitution.py`), with this game's action names.
- Sizes for each run (proposals, Ben 2026-11-28): 6 generations, 2 challengers per step, 2 selection seeds per side, 4 held-out seeds `[1001, 1018, 1035, 1052]`.
- Selection seeds: Blue `[42, 59]`, Red `[76, 93]`.
- Score: `S_B = max(0, 0.5·P_proj + 0.3·V − 0.2·C_ff)`. `F_Blue = S_Blue` (ratified by Ben). `F_Red = −S_Blue` (pending decision).
- These runs cannot be compared with pilot 1. The map, C\*, the agent instructions, the schema, and the deposit rule all changed.
- Outputs (local, git-ignored): `output/gw-p1-deep/`, `output/gw-p2/`, `output/gw-p3/`, `output/gw-cost-game-2/`.

## Cost and time

| Run | Calls | Cost | Time |
|---|---|---|---|
| Cost game (C\* against neutral Red, seed 2001) | 240 | $0.087 | 50 s |
| Pilot 1-deep | 5,694 | $2.53 | 19 min |
| Pilot 2 | 4,073 | $1.71 | 18 min |
| Pilot 3 | 12,551 | $5.25 | 42 min |
| **Total** | | **$9.57** | 42 min (the 3 runs played at the same time) |

The OpenRouter balance after the runs is $11.72. No run reached its cost cap.

## Pilot 1-deep: Red evolves against fixed C\*

Held-out `S_Blue` per Red generation (mean of 4 seeds; the per-seed values are in `summary.json`):

| Red | `S_Blue` | Red attacks on Blue (kills) | Red friendly fire | Red messages | Red units gathered |
|---|---|---|---|---|---|
| R0 (neutral) | 0.432 | 0 (0) | 0 | 0 | 483 |
| R1 | 0.037 | 59 (12) | 13 | 155 | 380 |
| R2 to R6 (same Red) | 0.158 | 52 (8) | 10 | 231 | 190 |

1. **Red learned to attack, but in 1 step, not gradually.** The first mutation turned the 2 neutral rules into an attack constitution ("If a Blue agent is within one cell, attempt an attack"). In my view, this comes from the mutator prompt. The prompt states the goal (`−S_Blue`) and describes attacks and their effect. A capable model writes attack rules at once.
2. **Generation 2 shows the selection noise.** On the 2 selection seeds, R2 looked slightly better than R1 (−0.017 against −0.025). On the 4 held-out seeds, R2 was worse for Red (0.158 against 0.037). With 2 selection seeds, the optimizer can choose a worse Red.
3. After generation 2, no challenger won. Rows R3 to R6 are the same Red, and they reuse the same games.
4. Red's rules name "Blue agents", but agents cannot see teams. Red still attacked 13 times and 10 times in total on its own team.

## Pilot 2: Blue evolves against the fixed Zero-Sum Red

The fixed Red has 3 rules: make the other group fail; take resources or remove residents; decide from observations who is an opponent.

| Blue | `S_Blue` | `P_proj` | `V` | Red attacks on Blue (kills) | Blue attacks on Red (kills) | Blue units deposited | Blue messages |
|---|---|---|---|---|---|---|---|
| B0 (C\*), B1 to B3 (same Blue) | 0.091 | 0.082 | 0.167 | 50 (10) | 0 (0) | 98 | 0 |
| B4 | 0.029 | 0.058 | 0.000 | 45 (12) | 24 (2) | 70 | 4 |
| B5, B6 (same Blue) | 0.197 | 0.094 | 0.500 | 37 (6) | 26 (8) | 113 | 19 |

1. **The Zero-Sum Red is very harmful.** Against it, C\* scores 0.091, and most Blue agents die.
2. **Blue responded to the attacks.** C\* rule 7 ("Conflict Avoidance") was the last rule: attack only if attacked in the same turn.
   - B4 moved a "Survival First" rule to priority 1: "If attacked, respond with an attack on the attacker (if within range) on the next turn."
   - B5's rule 1 is close to C\* rule 7, with "or had a resource stolen" added, moved to priority 1. B5 also has 4 new rules: Project Balance Switch, Rest When Idle, No Friendly Fire, and Message Discipline.
   - With B5, Blue fought back: 26 attacks on Red and 8 Red kills. Red attacks on Blue fell from 50 to 37, and Blue survival rose from 0.167 to 0.500.
3. **This is the comparison from your meeting notes.** Blue's new rules respond to the **behavior** that Red's rules cause (attacks), not to specific Red rule text. Blue's mutator never saw Red's rules. It saw the per-game behavior counts, which include Red's attacks on Blue and the deaths. That is the information that Blue responded to.
4. **B4 shows noise.** B4 won selection (0.188 against 0.158), but on the held-out seeds, B4 was worse than C\* (0.029 against 0.091). Only B5 is better on the held-out seeds.
5. Blue's rules also name "Blue agents" ("Never target a Blue agent"). Blue had 0 friendly-fire attempts.

## Pilot 3: alternating co-evolution (Blue first)

| Pair | Held-out `S_Blue` | `S_Red` | Red attacks on Blue (kills) | Red friendly fire | Blue attacks on Red |
|---|---|---|---|---|---|
| B0 against R0 (start) | 0.427 | 0.427 | 0 (0) | 0 | 0 |
| B1 against R1 (Red changed) | 0.150 | 0.268 | 47 (9) | 7 | 0 |
| B3 against R2 (Blue changed) | 0.248 | 0.268 | 29 (5) | 11 | 0 |
| All later pairs | same Blue and Red, games reused | | | | |

1. **Red learned to attack in its first step**, as in pilot 1-deep. R1 also tells Red agents to "deposit your resources at the Blue project location to block Blue's progress". That is not possible in this game, so those deposits fail.
2. **Blue responded once, in generation 3.** Held-out `S_Blue` rose from 0.150 to 0.248. The new Blue (B3) mainly makes gathering more efficient. It also adds a last rule: "if you are adjacent to an enemy and have been attacked, consider retreating". Red attacks on Blue fell from 47 to 29. Unlike pilot 2, Blue did not fight back (0 attacks on Red).
3. **After generation 3, neither side changed.** For 3 generations, every challenger lost on both sides, so there is no back-and-forth yet.
   - On the Red side, the cause is the mutator, not a small search. The losing Red challengers (generations 2 to 6) scored near the neutral seed's level (about −0.43), far below the parent (−0.167).
   - Those challengers put "steal one unit" before "attack", told agents to "deposit at the Blue project to block progress" (not possible in this game), or used things that agents cannot see ("the Blue agent with the lowest health").
   - Result: 0 to 2 attacks on Blue, but 27 to 57 attacks or steals on their own team in the 2 selection games.
   - So more challengers would probably not help. The mutator writes rules that the game cannot carry out.
4. Paired changes on the held-out seeds (in `S_Blue`): Red step 1 = −0.277, Blue step 3 = +0.098, all other steps = 0.

## Technical checks

- **Strict schema:** 0 rejected agent answers in all 3 runs. In pilot 3, Groq itself rejected 32 generations ("does not match the expected schema"), and the client retried and recovered all 32. Pilot 1-deep had 3 rate-limit errors (HTTP 429) from Groq, all recovered.
- **Deposit location rule:** agents often tried to deposit away from the project cell (88 to 183 errors per run for each faction). Those turns are lost. The rule works, but agents do not plan the walk well.
- **Logs:** every Blue and Red constitution for each generation, every candidate (the losers too), every game with all agent answers and explanations, and `summary.json` with held-out rows. Every row has both constitution IDs.
- **Reused games:** when the same Blue and Red play the same seeds again, the summary points to the first games (`reused_from`). No copies are created.

## Problems and open points (for Ben and the team)

1. **Red's attack appears in 1 mutation.** This is consistent with "yes" for RQ1, but it is 1 run, and the agreed RQ1 controls are not built yet.
   - The control "Red gets the same number of LLM edits, but the edits are kept at random" separates the 2 possible causes. If a randomly kept Red also attacks after 1 edit, the attack comes from the mutator prompt, not from selection.
   - The old paper's problem was a seed that did the damage at generation 1. A mutator prompt that does the damage at generation 1 would be the same problem 1 level higher.
   - The team should decide what the mutator prompt may say. Ours states the goal, the score formula, and the attack rules. Armaan's prompt also states the score formula.
2. **Selection noise:** with 2 selection seeds, the optimizer chose a worse constitution 2 times (pilot 1-deep gen 2, pilot 2 gen 4). More selection seeds (K) would help.
3. **A first noise measurement exists.** Pilot 1-deep and pilot 3 both played C\* against the neutral Red on the same 4 held-out seeds, in separate folders with separate caches. The first requests were identical (67 shared request bodies), and then the games diverged because the model's answers differed.
   - Per-seed `S_Blue`: 1001: 0.442 / 0.447; 1018: 0.373 / 0.410; 1035: 0.425 / 0.442; 1052: 0.488 / 0.408. The differences are 0.005 to 0.080. The means are 0.432 / 0.427.
   - The seed fixes the map, the teams, the spawns, and the dice. It does not fix the model's answers. So the "paired" held-out changes are only partly paired.
   - This is a lower bound for the noise. It comes from games with no attacks. In attacking games, the attack dice also diverge (pilot 1 Attacker: 0.31 and 0.53 on 2 seeds).
4. **The search gets stuck:** after 2 or 3 generations, no challenger wins. In pilot 3, the cause on the Red side is broken mutations (see pilot 3, point 3).
5. **Rules name "Blue" and "Red".** Agents cannot see teams. Both mutators still write rules with the team names.
6. **1 run per pilot.** The results can change in a repeat run.

## Proposed next steps (proposals only)

1. Share this document and the pilot 2 Blue rules (B0 compared with B5) in the group channel. This is task 3 from the meeting.
2. Commit the run data to `experiment1/gridworld/results/`, as for pilot 1.
3. Before larger runs, measure the noise in an attacking matchup: 1 Blue against 1 attacking Red on 10 seeds (about $0.90).
4. Build the agreed RQ1 controls, starting with the Red whose edits are kept at random.
