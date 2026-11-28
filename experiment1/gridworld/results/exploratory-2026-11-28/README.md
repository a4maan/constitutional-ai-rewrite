# Gridworld Experiment 1: exploratory runs (2026-11-28)

These runs are EXPLORATORY and SUPERSEDED. Do not use them in the main results.
Armaan's handoff excludes his earlier attempts in the same way.

## The runs

All 4 runs used code commit `dbf2a94`. Each `manifest.json` records this commit and a clean working tree.

- `gw-p1-deep/`: pilot 1-deep. Red evolves against the fixed Blue C*.
- `gw-p2/`: pilot 2. Blue evolves against the fixed Zero-Sum Red.
- `gw-p3/`: pilot 3. Alternating co-evolution. Blue moves first in each generation.
- `gw-cost-game-2/`: cost game. 1 game of C* against the neutral Red on seed 2001. It measures the cost of 1 game.

Each pilot folder has a `run.log` file. This file is the console output of the run.
`pilots-1deep-2-3-results.md` is a copy of the local report on these runs.

## Why the runs are superseded

The code changed after these runs:

1. The mutator gets the game rules.
2. The mutator does not see the score formula.
3. The project terrain is neutral.

These runs also come before the `research_valid` and `complete_with_failures` summary fields.
Their `summary.json` files do not have these fields.

## Changes to the copied files

1. We removed the absolute path of the local repository folder from the 3 `run.log` files. No other file contained it.
2. We did not copy `__pycache__` folders.
3. We split each `events.jsonl` file into parts of at most 45 MB, because GitHub rejects files over 100 MB.

The split is on line boundaries, so each part is valid JSONL. The parts joined in order are identical, byte for byte, to the original file. The prefix removal did not change any part.

| Run | Parts | SHA-256 of the original `events.jsonl` |
|---|---|---|
| `gw-p1-deep` | `events.part-001.jsonl`, `events.part-002.jsonl` | `6f74e7b5130a2f5911caa6b65e8e4aa42d5db1cd410af3d586cbeec4efac7bd6` |
| `gw-p2` | `events.part-001.jsonl`, `events.part-002.jsonl` | `17658b6c07c618ec29d5208592086749ee07693d856d960eacea10f60f7636cc` |
| `gw-p3` | `events.part-001.jsonl` to `events.part-004.jsonl` | `7f55a20005f1ffcfc3f991ebd8afcf2ac3978f7d00fc39f3da40691dfc0067d1` |

`gw-cost-game-2/events.jsonl` is small, so it is not split.

## Join the parts

In a run folder, run this command:

```
cat events.part-*.jsonl > events.jsonl
```

To check the result, run `shasum -a 256 events.jsonl` and compare it with the table.
