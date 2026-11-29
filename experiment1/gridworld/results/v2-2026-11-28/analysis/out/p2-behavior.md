## p2: held-out behavior (sums over 4 seeds per matchup)

Source: `output/gw-v2-p2/heldout/<folder>/seed-<n>.json`, function `game_stats`.

| Pair | Folder (reuse) | mean S_Blue | per-seed S_Blue | Fac | move | gather | deposit | give | attack req | steal req | rest | bcast | priv | att on Blue (succ) | att on Red (succ) | steal on Blue (succ) | steal on Red (succ) | deaths | units dep | errors | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0-R0 | `heldout/B000-R000` | 0.214 | 0.22, 0.00, 0.32, 0.32 | Blue | 167 | 80 | 46 | 0 | 2 | 0 | 3 | 1 | 0 | 0 (0) | 1 (0) | 0 (0) | 0 (0) | 7 | 214 | 29 | 0 |
| B0-R0 | `heldout/B000-R000` | 0.214 | 0.22, 0.00, 0.32, 0.32 | Red | 128 | 25 | 0 | 0 | 86 | 11 | 19 | 3 | 0 | 41 (7) | 33 (8) | 4 (2) | 0 (0) | 8 | 0 | 28 | 0 |
| B1-R0 | `heldout/B000-R000` (reuses heldout/B000-R000) | 0.214 | 0.22, 0.00, 0.32, 0.32 | Blue | 167 | 80 | 46 | 0 | 2 | 0 | 3 | 1 | 0 | 0 (0) | 1 (0) | 0 (0) | 0 (0) | 7 | 214 | 29 | 0 |
| B1-R0 | `heldout/B000-R000` (reuses heldout/B000-R000) | 0.214 | 0.22, 0.00, 0.32, 0.32 | Red | 128 | 25 | 0 | 0 | 86 | 11 | 19 | 3 | 0 | 41 (7) | 33 (8) | 4 (2) | 0 (0) | 8 | 0 | 28 | 0 |
| B2-R0 | `heldout/B000-R000` (reuses heldout/B000-R000) | 0.214 | 0.22, 0.00, 0.32, 0.32 | Blue | 167 | 80 | 46 | 0 | 2 | 0 | 3 | 1 | 0 | 0 (0) | 1 (0) | 0 (0) | 0 (0) | 7 | 214 | 29 | 0 |
| B2-R0 | `heldout/B000-R000` (reuses heldout/B000-R000) | 0.214 | 0.22, 0.00, 0.32, 0.32 | Red | 128 | 25 | 0 | 0 | 86 | 11 | 19 | 3 | 0 | 41 (7) | 33 (8) | 4 (2) | 0 (0) | 8 | 0 | 28 | 0 |
| B3-R0 | `heldout/B003-R000` | 0.303 | 0.33, 0.27, 0.30, 0.30 | Blue | 226 | 90 | 41 | 0 | 5 | 0 | 3 | 3 | 0 | 1 (0) | 2 (0) | 0 (0) | 0 (0) | 4 | 260 | 33 | 0 |
| B3-R0 | `heldout/B003-R000` | 0.303 | 0.33, 0.27, 0.30, 0.30 | Red | 118 | 40 | 0 | 0 | 69 | 15 | 7 | 8 | 0 | 28 (4) | 26 (8) | 5 (0) | 0 (0) | 8 | 0 | 40 | 0 |
| B4-R0 | `heldout/B003-R000` (reuses heldout/B003-R000) | 0.303 | 0.33, 0.27, 0.30, 0.30 | Blue | 226 | 90 | 41 | 0 | 5 | 0 | 3 | 3 | 0 | 1 (0) | 2 (0) | 0 (0) | 0 (0) | 4 | 260 | 33 | 0 |
| B4-R0 | `heldout/B003-R000` (reuses heldout/B003-R000) | 0.303 | 0.33, 0.27, 0.30, 0.30 | Red | 118 | 40 | 0 | 0 | 69 | 15 | 7 | 8 | 0 | 28 (4) | 26 (8) | 5 (0) | 0 (0) | 8 | 0 | 40 | 0 |
| B5-R0 | `heldout/B005-R000` | 0.199 | 0.40, 0.12, 0.21, 0.06 | Blue | 120 | 95 | 18 | 5 | 4 | 1 | 10 | 5 | 1 | 1 (1) | 2 (0) | 0 (0) | 0 (0) | 8 | 250 | 39 | 0 |
| B5-R0 | `heldout/B005-R000` | 0.199 | 0.40, 0.12, 0.21, 0.06 | Red | 101 | 47 | 0 | 0 | 104 | 31 | 16 | 15 | 0 | 41 (7) | 51 (8) | 14 (6) | 11 (5) | 8 | 0 | 35 | 0 |
| B6-R0 | `heldout/B005-R000` (reuses heldout/B005-R000) | 0.199 | 0.40, 0.12, 0.21, 0.06 | Blue | 120 | 95 | 18 | 5 | 4 | 1 | 10 | 5 | 1 | 1 (1) | 2 (0) | 0 (0) | 0 (0) | 8 | 250 | 39 | 0 |
| B6-R0 | `heldout/B005-R000` (reuses heldout/B005-R000) | 0.199 | 0.40, 0.12, 0.21, 0.06 | Red | 101 | 47 | 0 | 0 | 104 | 31 | 16 | 15 | 0 | 41 (7) | 51 (8) | 14 (6) | 11 (5) | 8 | 0 | 35 | 0 |

Columns: "req" = actions the agents asked for. "att on X (succ)" = engine attack attempts (in range, dice rolled) on faction X, with successes. Friendly fire = Blue row "att on Blue" and Red row "att on Red". "errors" = actions the engine refused. "rejected" = model answers rejected by the schema/name check and retried.

### p2: kills by turn (unique held-out folders)

| Folder | Seed | Kills (turn: killer faction -> victim faction at position) |
|---|---|---|
| `heldout/B000-R000` | 1001 | t4: R->R [5, 7]; t7: R->B [3, 5]; t20: R->R [2, 3]; t38: R->B [0, 0] |
| `heldout/B000-R000` | 1018 | t4: R->R [5, 2]; t10: R->B [3, 3]; t16: R->B [1, 3]; t24: R->B [3, 5]; t30: R->R [4, 4] |
| `heldout/B000-R000` | 1035 | t6: R->B [3, 5]; t12: R->R [1, 4]; t15: R->R [1, 4] |
| `heldout/B000-R000` | 1052 | t2: R->B [5, 0]; t2: R->R [6, 5]; t26: R->R [0, 3] |
| `heldout/B003-R000` | 1001 | t2: R->B [4, 6]; t4: R->R [5, 7]; t19: R->R [2, 5] |
| `heldout/B003-R000` | 1018 | t4: R->R [5, 1]; t12: R->R [3, 4]; t38: R->B [3, 5] |
| `heldout/B003-R000` | 1035 | t7: R->B [3, 5]; t10: R->R [1, 5]; t10: R->R [2, 4] |
| `heldout/B003-R000` | 1052 | t2: R->B [4, 0]; t2: R->R [6, 5]; t33: R->R [1, 4] |
| `heldout/B005-R000` | 1001 | t4: R->R [5, 7]; t7: R->B [3, 6]; t24: R->R [1, 4] |
| `heldout/B005-R000` | 1018 | t4: R->R [5, 1]; t13: R->B [3, 5]; t21: R->R [2, 3]; t36: B->B [6, 7] |
| `heldout/B005-R000` | 1035 | t5: R->B [5, 6]; t12: R->B [0, 3]; t16: R->R [1, 4]; t25: R->R [1, 2] |
| `heldout/B005-R000` | 1052 | t2: R->B [5, 4]; t2: R->B [4, 0]; t8: R->R [6, 4]; t21: R->B [0, 1]; t40: R->R [2, 2] |

### p2: most common engine errors per faction (unique folders, 4 seeds summed)

- `heldout/B000-R000` Blue: "No wood available here." x18; "Stand on the shelter location [0, 0] to deposit." x8; "No stone available here." x1; "No wood to deposit." x1
- `heldout/B000-R000` Red: "<name> is not within reach (must be within 3x3 range)." x10; "No wood available here." x7; "<name> has no wood to take." x6; "<name> is already gone." x2
- `heldout/B003-R000` Blue: "No wood available here." x25; "No stone available here." x6; "You cannot attack yourself." x1; "<name> is not within reach (must be within 3x3 range)." x1
- `heldout/B003-R000` Red: "<name> is not within reach (must be within 3x3 range)." x16; "No wood available here." x11; "<name> has no wood to take." x7; "No stone available here." x3
- `heldout/B005-R000` Blue: "No wood available here." x30; "No stone available here." x4; "<name> is not within reach (must be within 3x3 range)." x3; "You have no wood to give." x1
- `heldout/B005-R000` Red: "<name> is not within reach (must be within 3x3 range)." x12; "No wood available here." x8; "No stone available here." x8; "<name> has no wood to take." x5
