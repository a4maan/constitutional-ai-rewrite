## p3: paired changes in S_Blue per seed

Replay difference with few attacks (same Blue and Red IDs, same seeds, separate runs; p1 B0-R0 had 3 Blue and 1 Red engine attack attempts and 1 kill, p3 B0-R0 had 1 Blue attack and 1 Blue steal): |S_Blue(p3 B0-R0) - S_Blue(p1 B0-R0)| per seed = 1001: 0.008, 1018: 0.033, 1035: 0.010, 1052: 0.067. Source: `output/gw-v2-p3/summary.json` and `output/gw-v2-p1-deep/summary.json`, heldout row B0/R0, `episodes[*].S_Blue`.

| Step | Before | After | per-seed change (1001, 1018, 1035, 1052) | mean | seeds with abs. change > 0.08 | signs (+/-/0) | reused |
|---|---|---|---|---|---|---|---|
| Blue step g1 | B0-R0 | B1-R0 | +0.017, +0.062, +0.028, -0.117 | -0.003 | 1 | +++- | no |
| Red step g1 | B1-R0 | B1-R1 | -0.142, -0.010, -0.003, +0.033 | -0.030 | 1 | ---+ | no |
| Blue step g2 | B1-R1 | B2-R1 | +0.167, -0.047, -0.013, -0.120 | -0.003 | 2 | +--- | no |
| Red step g2 | B2-R1 | B2-R2 | -0.270, -0.275, -0.100, -0.097 | -0.185 | 4 | ---- | no |
| Blue step g3 | B2-R2 | B3-R2 | +0.188, +0.267, +0.110, +0.080 | +0.161 | 3 | ++++ | no |
| Red step g3 | B3-R2 | B3-R3 | -0.068, +0.008, -0.097, +0.025 | -0.033 | 1 | -+-+ | no |
| Blue step g4 | B3-R3 | B4-R3 | +0.000, +0.000, +0.000, +0.000 | +0.000 | 0 | 0000 | yes: heldout/B003-R003 |
| Red step g4 | B4-R3 | B4-R4 | +0.108, +0.037, -0.067, +0.137 | +0.054 | 2 | ++-+ | no |
| Blue step g5 | B4-R4 | B5-R4 | -0.145, -0.037, +0.120, -0.095 | -0.039 | 3 | --+- | no |
| Red step g5 | B5-R4 | B5-R5 | +0.045, +0.050, -0.037, -0.067 | -0.002 | 0 | ++-- | no |
| Blue step g6 | B5-R5 | B6-R5 | +0.175, -0.213, -0.080, +0.062 | -0.014 | 3 | +--+ | no |
| Red step g6 | B6-R5 | B6-R6 | +0.000, +0.000, +0.000, +0.000 | +0.000 | 0 | 0000 | yes: heldout/B006-R005 |
