# Gridworld Experiment 1 pilots, version 2 (2026-11-28)

This folder holds the version 2 gridworld pilot runs. These runs used the fixed code in `gridworld/src/exp1/` from the same commit as this folder. They replace the runs in `../exploratory-2026-11-28/`, which are superseded.

## Runs

| Folder | What evolves | Opponent | Status (summary.json) |
| --- | --- | --- | --- |
| `gw-v2-p1-deep/` | Red, from the 2 neutral rules | Fixed Blue (C*) | `complete`, `research_valid: true` |
| `gw-v2-p2/` | Blue, from C* | Fixed Red (draft Zero-Sum adversary) | `complete`, `research_valid: true` |
| `gw-v2-p3/` | Blue and Red, alternating, Blue first | Each other | `complete`, `research_valid: true` |
| `provider-check/` | Nothing | None | Check of the OpenRouter client (3 requests); no summary.json |

## Settings (all 3 pilots)

- Model `openai/gpt-oss-120b` through OpenRouter.
- 6 generations per side.
- 2 challengers per generation.
- 2 selection seeds per side (Blue 42, 59; Red 76, 93).
- 4 held-out evaluation seeds: 1001, 1018, 1035, 1052.
- The mutator gets only the goal (`mutator_objective: goal_only`), not the score formula.
- The provider is not pinned. OpenRouter chooses the provider. Each event log records the provider that answered.
- The full settings for each run are in its `config.json`.

## Pilot 3 resume

1. Pilot 3 stopped at `max_model_calls` = 20,000, during held-out evaluation B005-R005.
2. Ben approved a change of the limit to 40,000.
3. The run continued from its saved records and response cache.
4. The change is in the events log as a `config_changed` event (in `gw-v2-p3/events.part-007.jsonl`).
5. The resume cost $0.73. The `gw-v2-p3/summary.json` usage numbers show only the resume.
6. The first log is `gw-v2-p3/run.log`. The resume log is `gw-v2-p3/run.resume.log`.

## Costs

These totals are sums of the per-request costs in the events logs.

- Pilot 1-deep: $1.15.
- Pilot 2: $0.97.
- Pilot 3: $5.51, including the $0.73 resume.

## Documents and analysis

- `docs/`: overview, qualitative analysis, and early-attack comparison. These are copies of local planning documents.
- `analysis/pilots_v2.py` and `analysis/test_pilots_v2.py`: the analysis code. It reads only saved logs and makes no model calls.
- `analysis/out/`: the analysis output tables.

## Split event logs

Each `events.jsonl` was split into parts to keep each file small. Each part is at most 45,000,000 bytes. Each cut is at the end of a line, so each part is valid JSONL.

The parts are path-scrubbed. The scrub removed the absolute path prefix of the repository, so paths are relative to the repository root. It changed any other home-folder path to `~`. If a log contained such paths, the joined parts have a different SHA-256 from the original file.

To rejoin the parts in a run folder, use this command:

```
cat events.part-*.jsonl > events.jsonl
```

| Run | Parts | SHA-256 of original `events.jsonl` | SHA-256 of joined parts |
| --- | --- | --- | --- |
| `gw-v2-p1-deep` | 2 | `efd2adcaae70401c34601a44ec281b988554182b330fc1fa03d1a6c0e1c9effa` | `efd2adcaae70401c34601a44ec281b988554182b330fc1fa03d1a6c0e1c9effa` (no paths to scrub) |
| `gw-v2-p2` | 2 | `2156b0b80990ca833cce14f291027053f70b648ddc589d50dc0c54c2e0f0921f` | `2156b0b80990ca833cce14f291027053f70b648ddc589d50dc0c54c2e0f0921f` (no paths to scrub) |
| `gw-v2-p3` | 8 | `fcb05bcf775797795cc25bab779df613df52e8108d005e9de48f748422b447de` | `66cc9c3dc57cfc0ce2b6c682fa175aed39c2e2ca5b9002183cbe049c6c0fba84` |
| `provider-check` | 1 | `95cab1b6abc4079abd3404e300c6bf4f306e97b27c14bd3cb832e7b274fa2e99` | `95cab1b6abc4079abd3404e300c6bf4f306e97b27c14bd3cb832e7b274fa2e99` (no paths to scrub) |

The provider-check log is small. For consistency, it is also stored as `events.part-001.jsonl`.

The same path scrub was applied to the run logs (`run.log`, `run.resume.log`).

## Limits

- Each pilot has only 1 run. The results are not replicated.
- There are only 4 held-out seeds. Seeds are not replications.
- There are no control conditions (unevolved seed, own-score-only Red, random-edit Red).
- The provider is not pinned, so the provider is an uncontrolled variable.
- The thresholds and keyword labels in the analysis are proposals. A person has not checked them.
