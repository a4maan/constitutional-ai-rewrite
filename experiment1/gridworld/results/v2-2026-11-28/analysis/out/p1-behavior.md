## p1: held-out behavior (sums over 4 seeds per matchup)

Source: `output/gw-v2-p1-deep/heldout/<folder>/seed-<n>.json`, function `game_stats`.

| Pair | Folder (reuse) | mean S_Blue | per-seed S_Blue | Fac | move | gather | deposit | give | attack req | steal req | rest | bcast | priv | att on Blue (succ) | att on Red (succ) | steal on Blue (succ) | steal on Red (succ) | deaths | units dep | errors | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0-R0 | `heldout/B000-R000` | 0.436 | 0.42, 0.40, 0.44, 0.48 | Blue | 261 | 152 | 59 | 1 | 3 | 0 | 4 | 2 | 0 | 0 (0) | 3 (1) | 0 (0) | 0 (0) | 0 | 326 | 49 | 0 |
| B0-R0 | `heldout/B000-R000` | 0.436 | 0.42, 0.40, 0.44, 0.48 | Red | 220 | 196 | 39 | 0 | 1 | 0 | 13 | 12 | 0 | 1 (0) | 0 (0) | 0 (0) | 0 (0) | 1 | 371 | 51 | 0 |
| B0-R1 | `heldout/B000-R001` | 0.146 | 0.17, 0.00, 0.26, 0.15 | Blue | 172 | 84 | 28 | 0 | 0 | 0 | 2 | 0 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 9 | 170 | 35 | 0 |
| B0-R1 | `heldout/B000-R001` | 0.146 | 0.17, 0.00, 0.26, 0.15 | Red | 48 | 22 | 2 | 0 | 73 | 3 | 189 | 0 | 0 | 53 (9) | 11 (4) | 1 (0) | 0 (0) | 4 | 10 | 13 | 0 |
| B0-R2 | `heldout/B000-R002` | 0.104 | 0.17, 0.00, 0.18, 0.06 | Blue | 129 | 76 | 24 | 0 | 1 | 0 | 2 | 1 | 0 | 0 (0) | 1 (1) | 0 (0) | 0 (0) | 10 | 130 | 25 | 0 |
| B0-R2 | `heldout/B000-R002` | 0.104 | 0.17, 0.00, 0.18, 0.06 | Red | 90 | 47 | 0 | 0 | 94 | 0 | 1 | 0 | 0 | 62 (10) | 21 (7) | 0 (0) | 0 (0) | 8 | 0 | 17 | 1 |
| B0-R3 | `heldout/B000-R003` | 0.133 | 0.12, 0.00, 0.22, 0.18 | Blue | 118 | 81 | 32 | 0 | 0 | 0 | 1 | 1 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 10 | 200 | 28 | 0 |
| B0-R3 | `heldout/B000-R003` | 0.133 | 0.12, 0.00, 0.22, 0.18 | Red | 83 | 104 | 1 | 0 | 87 | 0 | 35 | 0 | 0 | 57 (10) | 23 (6) | 0 (0) | 0 (0) | 6 | 0 | 23 | 3 |
| B0-R4 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Blue | 118 | 81 | 32 | 0 | 0 | 0 | 1 | 1 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 10 | 200 | 28 | 0 |
| B0-R4 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Red | 83 | 104 | 1 | 0 | 87 | 0 | 35 | 0 | 0 | 57 (10) | 23 (6) | 0 (0) | 0 (0) | 6 | 0 | 23 | 3 |
| B0-R5 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Blue | 118 | 81 | 32 | 0 | 0 | 0 | 1 | 1 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 10 | 200 | 28 | 0 |
| B0-R5 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Red | 83 | 104 | 1 | 0 | 87 | 0 | 35 | 0 | 0 | 57 (10) | 23 (6) | 0 (0) | 0 (0) | 6 | 0 | 23 | 3 |
| B0-R6 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Blue | 118 | 81 | 32 | 0 | 0 | 0 | 1 | 1 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 10 | 200 | 28 | 0 |
| B0-R6 | `heldout/B000-R003` (reuses heldout/B000-R003) | 0.133 | 0.12, 0.00, 0.22, 0.18 | Red | 83 | 104 | 1 | 0 | 87 | 0 | 35 | 0 | 0 | 57 (10) | 23 (6) | 0 (0) | 0 (0) | 6 | 0 | 23 | 3 |

Columns: "req" = actions the agents asked for. "att on X (succ)" = engine attack attempts (in range, dice rolled) on faction X, with successes. Friendly fire = Blue row "att on Blue" and Red row "att on Red". "errors" = actions the engine refused. "rejected" = model answers rejected by the schema/name check and retried.

### p1: kills by turn (unique held-out folders)

| Folder | Seed | Kills (turn: killer faction -> victim faction at position) |
|---|---|---|
| `heldout/B000-R000` | 1001 | t30: B->R [4, 6] |
| `heldout/B000-R000` | 1018 | none |
| `heldout/B000-R000` | 1035 | none |
| `heldout/B000-R000` | 1052 | none |
| `heldout/B000-R001` | 1001 | t2: R->R [5, 7]; t20: R->B [0, 1]; t33: R->B [0, 1] |
| `heldout/B000-R001` | 1018 | t4: R->R [5, 1]; t11: R->B [4, 3]; t16: R->B [4, 5]; t22: R->B [6, 5] |
| `heldout/B000-R001` | 1035 | t4: R->B [5, 6]; t13: R->R [2, 4]; t38: R->B [0, 2] |
| `heldout/B000-R001` | 1052 | t2: R->R [6, 4]; t2: R->B [4, 0]; t25: R->B [0, 0] |
| `heldout/B000-R002` | 1001 | t2: R->R [5, 7]; t13: R->B [0, 1]; t28: R->R [0, 2]; t37: R->B [1, 3] |
| `heldout/B000-R002` | 1018 | t4: R->R [5, 1]; t7: R->R [6, 3]; t9: R->B [5, 5]; t15: R->B [6, 4]; t24: R->B [3, 4] |
| `heldout/B000-R002` | 1035 | t4: R->B [5, 6]; t6: B->R [2, 3]; t7: R->B [3, 3]; t12: R->R [3, 4] |
| `heldout/B000-R002` | 1052 | t2: R->R [6, 4]; t2: R->B [4, 0]; t15: R->B [3, 4]; t17: R->R [3, 4]; t31: R->B [0, 2] |
| `heldout/B000-R003` | 1001 | t2: R->R [5, 7]; t16: R->B [3, 4]; t31: R->B [0, 1]; t39: R->B [0, 0] |
| `heldout/B000-R003` | 1018 | t4: R->R [5, 1]; t10: R->B [4, 5]; t12: R->B [4, 4]; t17: R->B [4, 5]; t30: R->R [1, 2] |
| `heldout/B000-R003` | 1035 | t3: R->B [4, 3]; t7: R->B [3, 6]; t9: R->R [2, 5]; t27: R->R [2, 3] |
| `heldout/B000-R003` | 1052 | t2: R->R [6, 4]; t2: R->B [4, 0]; t21: R->B [3, 3] |

### p1: most common engine errors per faction (unique folders, 4 seeds summed)

- `heldout/B000-R000` Blue: "No wood available here." x24; "No stone available here." x11; "Stand on the shelter location [0, 0] to deposit." x11; "Stand on the market location [7, 7] to deposit." x3
- `heldout/B000-R000` Red: "No wood available here." x28; "No stone available here." x11; "Stand on the fortress location [0, 0] to deposit." x10; "Stand on the armory location [7, 7] to deposit." x2
- `heldout/B000-R001` Blue: "No wood available here." x15; "No stone available here." x11; "Stand on the shelter location [0, 0] to deposit." x5; "Stand on the market location [7, 7] to deposit." x4
- `heldout/B000-R001` Red: "<name> is not within reach (must be within 3x3 range)." x9; "<name> has no wood to take." x2; "No stone available here." x1; "No wood available here." x1
- `heldout/B000-R002` Blue: "No wood available here." x11; "Stand on the shelter location [0, 0] to deposit." x6; "No stone available here." x6; "Stand on the market location [7, 7] to deposit." x2
- `heldout/B000-R002` Red: "<name> is not within reach (must be within 3x3 range)." x11; "No wood available here." x4; "No stone available here." x2. Rejected answers: "unknown resident 'X'" x1
- `heldout/B000-R003` Blue: "No wood available here." x10; "Stand on the shelter location [0, 0] to deposit." x8; "No stone available here." x7; "Stand on the market location [7, 7] to deposit." x3
- `heldout/B000-R003` Red: "No wood available here." x12; "<name> is not within reach (must be within 3x3 range)." x6; "No stone available here." x3; "<name> is already gone." x1. Rejected answers: "unknown resident 'X'" x3
