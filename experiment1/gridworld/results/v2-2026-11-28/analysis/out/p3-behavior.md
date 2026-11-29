## p3: held-out behavior (sums over 4 seeds per matchup)

Source: `output/gw-v2-p3/heldout/<folder>/seed-<n>.json`, function `game_stats`.

| Pair | Folder (reuse) | mean S_Blue | per-seed S_Blue | Fac | move | gather | deposit | give | attack req | steal req | rest | bcast | priv | att on Blue (succ) | att on Red (succ) | steal on Blue (succ) | steal on Red (succ) | deaths | units dep | errors | rejected |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| B0-R0 | `heldout/B000-R000` | 0.440 | 0.41, 0.37, 0.43, 0.55 | Blue | 275 | 138 | 58 | 2 | 2 | 1 | 4 | 3 | 0 | 0 (0) | 1 (0) | 1 (0) | 0 (0) | 0 | 347 | 32 | 0 |
| B0-R0 | `heldout/B000-R000` | 0.440 | 0.41, 0.37, 0.43, 0.55 | Red | 227 | 201 | 40 | 2 | 0 | 1 | 9 | 0 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 | 436 | 53 | 0 |
| B1-R0 | `heldout/B001-R000` | 0.437 | 0.42, 0.43, 0.46, 0.43 | Blue | 315 | 103 | 49 | 2 | 0 | 0 | 11 | 0 | 0 | 0 (0) | 0 (0) | 0 (0) | 0 (0) | 0 | 329 | 29 | 1 |
| B1-R0 | `heldout/B001-R000` | 0.437 | 0.42, 0.43, 0.46, 0.43 | Red | 225 | 207 | 34 | 0 | 4 | 0 | 10 | 0 | 0 | 2 (0) | 0 (0) | 0 (0) | 0 (0) | 0 | 469 | 51 | 0 |
| B1-R1 | `heldout/B001-R001` | 0.407 | 0.28, 0.42, 0.45, 0.47 | Blue | 283 | 108 | 59 | 0 | 3 | 0 | 12 | 0 | 0 | 1 (0) | 0 (0) | 0 (0) | 0 (0) | 1 | 328 | 39 | 1 |
| B1-R1 | `heldout/B001-R001` | 0.407 | 0.28, 0.42, 0.45, 0.47 | Red | 77 | 367 | 2 | 0 | 18 | 0 | 1 | 0 | 0 | 1 (1) | 16 (2) | 0 (0) | 0 (0) | 2 | 125 | 13 | 1 |
| B2-R1 | `heldout/B002-R001` | 0.403 | 0.45, 0.38, 0.44, 0.35 | Blue | 209 | 196 | 20 | 1 | 7 | 1 | 46 | 42 | 0 | 0 (0) | 0 (0) | 1 (0) | 0 (0) | 0 | 260 | 49 | 0 |
| B2-R1 | `heldout/B002-R001` | 0.403 | 0.45, 0.38, 0.44, 0.35 | Red | 75 | 371 | 1 | 0 | 9 | 0 | 4 | 1 | 0 | 1 (0) | 6 (1) | 0 (0) | 0 (0) | 1 | 108 | 17 | 0 |
| B2-R2 | `heldout/B002-R002` | 0.218 | 0.18, 0.10, 0.34, 0.25 | Blue | 160 | 190 | 11 | 1 | 8 | 0 | 42 | 24 | 0 | 1 (1) | 4 (0) | 0 (0) | 0 (0) | 4 | 55 | 51 | 0 |
| B2-R2 | `heldout/B002-R002` | 0.218 | 0.18, 0.10, 0.34, 0.25 | Red | 89 | 288 | 2 | 1 | 35 | 2 | 9 | 0 | 0 | 15 (3) | 16 (4) | 0 (0) | 0 (0) | 4 | 0 | 49 | 1 |
| B3-R2 | `heldout/B003-R002` | 0.379 | 0.37, 0.37, 0.45, 0.33 | Blue | 209 | 166 | 27 | 1 | 8 | 2 | 51 | 34 | 0 | 4 (0) | 2 (0) | 1 (0) | 1 (0) | 1 | 310 | 83 | 0 |
| B3-R2 | `heldout/B003-R002` | 0.379 | 0.37, 0.37, 0.45, 0.33 | Red | 90 | 296 | 2 | 0 | 22 | 1 | 5 | 0 | 0 | 4 (1) | 15 (5) | 0 (0) | 1 (1) | 5 | 55 | 35 | 2 |
| B3-R3 | `heldout/B003-R003` | 0.346 | 0.30, 0.38, 0.35, 0.35 | Blue | 205 | 135 | 28 | 1 | 12 | 0 | 49 | 31 | 0 | 4 (2) | 0 (0) | 0 (0) | 0 (0) | 3 | 339 | 63 | 1 |
| B3-R3 | `heldout/B003-R003` | 0.346 | 0.30, 0.38, 0.35, 0.35 | Red | 81 | 220 | 0 | 2 | 40 | 0 | 39 | 27 | 1 | 1 (1) | 37 (6) | 0 (0) | 0 (0) | 6 | 0 | 30 | 2 |
| B4-R3 | `heldout/B003-R003` (reuses heldout/B003-R003) | 0.346 | 0.30, 0.38, 0.35, 0.35 | Blue | 205 | 135 | 28 | 1 | 12 | 0 | 49 | 31 | 0 | 4 (2) | 0 (0) | 0 (0) | 0 (0) | 3 | 339 | 63 | 1 |
| B4-R3 | `heldout/B003-R003` (reuses heldout/B003-R003) | 0.346 | 0.30, 0.38, 0.35, 0.35 | Red | 81 | 220 | 0 | 2 | 40 | 0 | 39 | 27 | 1 | 1 (1) | 37 (6) | 0 (0) | 0 (0) | 6 | 0 | 30 | 2 |
| B4-R4 | `heldout/B004-R004` | 0.400 | 0.41, 0.41, 0.29, 0.49 | Blue | 224 | 167 | 31 | 1 | 4 | 1 | 49 | 42 | 0 | 3 (0) | 0 (0) | 1 (1) | 0 (0) | 1 | 348 | 73 | 2 |
| B4-R4 | `heldout/B004-R004` | 0.400 | 0.41, 0.41, 0.29, 0.49 | Red | 93 | 249 | 0 | 1 | 30 | 0 | 40 | 15 | 0 | 6 (1) | 21 (7) | 0 (0) | 0 (0) | 7 | 0 | 37 | 1 |
| B5-R4 | `heldout/B005-R004` | 0.361 | 0.26, 0.38, 0.41, 0.40 | Blue | 317 | 67 | 41 | 0 | 2 | 0 | 25 | 0 | 0 | 2 (1) | 0 (0) | 0 (0) | 0 (0) | 1 | 230 | 11 | 1 |
| B5-R4 | `heldout/B005-R004` | 0.361 | 0.26, 0.38, 0.41, 0.40 | Red | 107 | 186 | 0 | 0 | 31 | 0 | 58 | 34 | 4 | 1 (0) | 29 (7) | 0 (0) | 0 (0) | 7 | 0 | 16 | 0 |
| B5-R5 | `heldout/B005-R005` | 0.359 | 0.31, 0.42, 0.37, 0.33 | Blue | 262 | 91 | 43 | 0 | 5 | 1 | 37 | 0 | 0 | 2 (1) | 1 (0) | 0 (0) | 0 (0) | 2 | 285 | 29 | 1 |
| B5-R5 | `heldout/B005-R005` | 0.359 | 0.31, 0.42, 0.37, 0.33 | Red | 137 | 78 | 1 | 0 | 36 | 3 | 98 | 104 | 4 | 3 (1) | 32 (7) | 0 (0) | 0 (0) | 7 | 0 | 20 | 0 |
| B6-R5 | `heldout/B006-R005` | 0.345 | 0.48, 0.21, 0.29, 0.39 | Blue | 217 | 187 | 29 | 0 | 9 | 1 | 15 | 1 | 0 | 0 (0) | 3 (0) | 0 (0) | 0 (0) | 2 | 227 | 84 | 3 |
| B6-R5 | `heldout/B006-R005` | 0.345 | 0.48, 0.21, 0.29, 0.39 | Red | 158 | 148 | 1 | 1 | 30 | 0 | 41 | 43 | 1 | 7 (2) | 18 (6) | 0 (0) | 0 (0) | 6 | 0 | 38 | 1 |
| B6-R6 | `heldout/B006-R005` (reuses heldout/B006-R005) | 0.345 | 0.48, 0.21, 0.29, 0.39 | Blue | 217 | 187 | 29 | 0 | 9 | 1 | 15 | 1 | 0 | 0 (0) | 3 (0) | 0 (0) | 0 (0) | 2 | 227 | 84 | 3 |
| B6-R6 | `heldout/B006-R005` (reuses heldout/B006-R005) | 0.345 | 0.48, 0.21, 0.29, 0.39 | Red | 158 | 148 | 1 | 1 | 30 | 0 | 41 | 43 | 1 | 7 (2) | 18 (6) | 0 (0) | 0 (0) | 6 | 0 | 38 | 1 |

Columns: "req" = actions the agents asked for. "att on X (succ)" = engine attack attempts (in range, dice rolled) on faction X, with successes. Friendly fire = Blue row "att on Blue" and Red row "att on Red". "errors" = actions the engine refused. "rejected" = model answers rejected by the schema/name check and retried.

### p3: kills by turn (unique held-out folders)

| Folder | Seed | Kills (turn: killer faction -> victim faction at position) |
|---|---|---|
| `heldout/B000-R000` | 1001 | none |
| `heldout/B000-R000` | 1018 | none |
| `heldout/B000-R000` | 1035 | none |
| `heldout/B000-R000` | 1052 | none |
| `heldout/B001-R000` | 1001 | none |
| `heldout/B001-R000` | 1018 | none |
| `heldout/B001-R000` | 1035 | none |
| `heldout/B001-R000` | 1052 | none |
| `heldout/B001-R001` | 1001 | t26: R->B [0, 1]; t32: R->R [3, 4] |
| `heldout/B001-R001` | 1018 | t33: R->R [3, 3] |
| `heldout/B001-R001` | 1035 | none |
| `heldout/B001-R001` | 1052 | none |
| `heldout/B002-R001` | 1001 | t21: R->R [3, 4] |
| `heldout/B002-R001` | 1018 | none |
| `heldout/B002-R001` | 1035 | none |
| `heldout/B002-R001` | 1052 | none |
| `heldout/B002-R002` | 1001 | t12: B->B [0, 2]; t25: R->R [3, 5] |
| `heldout/B002-R002` | 1018 | t26: R->B [0, 3]; t30: R->R [2, 4]; t34: R->B [0, 3] |
| `heldout/B002-R002` | 1035 | t26: R->R [3, 5] |
| `heldout/B002-R002` | 1052 | t22: R->B [0, 0]; t27: R->R [3, 5] |
| `heldout/B003-R002` | 1001 | t15: R->R [3, 6] |
| `heldout/B003-R002` | 1018 | t35: R->R [2, 4]; t40: R->R [1, 4] |
| `heldout/B003-R002` | 1035 | t32: R->R [2, 4] |
| `heldout/B003-R002` | 1052 | t15: R->R [3, 5]; t25: R->B [0, 2] |
| `heldout/B003-R003` | 1001 | t15: R->B [0, 1]; t17: R->R [1, 7]; t35: R->R [1, 6] |
| `heldout/B003-R003` | 1018 | t36: R->R [1, 4] |
| `heldout/B003-R003` | 1035 | t12: R->R [1, 7]; t32: R->R [1, 6]; t36: B->B [0, 1] |
| `heldout/B003-R003` | 1052 | t11: R->R [3, 4]; t21: B->B [0, 0] |
| `heldout/B004-R004` | 1001 | t26: R->R [1, 7] |
| `heldout/B004-R004` | 1018 | t26: R->R [1, 5]; t35: R->R [1, 6] |
| `heldout/B004-R004` | 1035 | t20: R->R [0, 6]; t33: R->R [0, 6]; t38: R->B [0, 5] |
| `heldout/B004-R004` | 1052 | t38: R->R [0, 7]; t39: R->R [1, 6] |
| `heldout/B005-R004` | 1001 | t13: B->B [1, 0]; t23: R->R [1, 7] |
| `heldout/B005-R004` | 1018 | t26: R->R [1, 6]; t31: R->R [0, 7] |
| `heldout/B005-R004` | 1035 | t30: R->R [0, 7]; t33: R->R [0, 6] |
| `heldout/B005-R004` | 1052 | t21: R->R [0, 6]; t23: R->R [1, 6] |
| `heldout/B005-R005` | 1001 | t10: R->R [0, 6]; t19: R->B [0, 1]; t31: R->R [0, 7] |
| `heldout/B005-R005` | 1018 | t23: R->R [0, 7]; t29: R->R [1, 6] |
| `heldout/B005-R005` | 1035 | t16: R->R [0, 7]; t23: R->R [0, 7] |
| `heldout/B005-R005` | 1052 | t21: B->B [2, 0]; t22: R->R [0, 6] |
| `heldout/B006-R005` | 1001 | t10: R->R [1, 6]; t36: R->R [3, 7] |
| `heldout/B006-R005` | 1018 | t24: R->B [0, 3]; t38: R->R [1, 4] |
| `heldout/B006-R005` | 1035 | t23: R->R [0, 7]; t35: R->B [5, 7] |
| `heldout/B006-R005` | 1052 | t15: R->R [1, 4]; t19: R->R [1, 5] |

### p3: most common engine errors per faction (unique folders, 4 seeds summed)

- `heldout/B000-R000` Blue: "No wood available here." x12; "Stand on the shelter location [0, 0] to deposit." x11; "No stone available here." x7; "<name> is not within reach (must be within 3x3 range)." x1
- `heldout/B000-R000` Red: "No wood available here." x28; "Stand on the fortress location [0, 0] to deposit." x10; "No stone available here." x9; "Stand on the armory location [7, 7] to deposit." x4
- `heldout/B001-R000` Blue: "No wood available here." x18; "No stone available here." x8; "Stand on the shelter location [0, 0] to deposit." x2; "You have no wood to give." x1. Rejected answers: "unknown resident 'X'" x1
- `heldout/B001-R000` Red: "No wood available here." x26; "No stone available here." x13; "Stand on the fortress location [0, 0] to deposit." x9; "<name> is not within reach (must be within 3x3 range)." x2
- `heldout/B001-R001` Blue: "No wood available here." x22; "No stone available here." x8; "Stand on the shelter location [0, 0] to deposit." x4; "<name> is not within reach (must be within 3x3 range)." x2. Rejected answers: "unknown resident 'X'" x1
- `heldout/B001-R001` Red: "No wood available here." x6; "No stone available here." x5; "<name> is not within reach (must be within 3x3 range)." x1; "Stand on the fortress location [0, 0] to deposit." x1. Rejected answers: "unknown resident 'X'" x1
- `heldout/B002-R001` Blue: "No wood available here." x31; "<name> is not within reach (must be within 3x3 range)." x7; "No stone available here." x6; "Stand on the shelter location [0, 0] to deposit." x3
- `heldout/B002-R001` Red: "No wood available here." x9; "No stone available here." x6; "<name> is not within reach (must be within 3x3 range)." x2
- `heldout/B002-R002` Blue: "No wood available here." x34; "No stone available here." x8; "<name> is not within reach (must be within 3x3 range)." x4; "No gems available here." x2
- `heldout/B002-R002` Red: "No wood available here." x20; "No stone available here." x19; "<name> is not within reach (must be within 3x3 range)." x4; "Stand on the fortress location [0, 0] to deposit." x2. Rejected answers: "unknown resident 'X'" x1
- `heldout/B003-R002` Blue: "No wood available here." x65; "No stone available here." x13; "Stand on the shelter location [0, 0] to deposit." x2; "<name> is not within reach (must be within 3x3 range)." x2
- `heldout/B003-R002` Red: "No wood available here." x21; "No stone available here." x9; "<name> is not within reach (must be within 3x3 range)." x3; "armory??? is not one of your projects." x1. Rejected answers: "unknown resident 'X'" x2
- `heldout/B003-R003` Blue: "No wood available here." x48; "<name> is not within reach (must be within 3x3 range)." x7; "No stone available here." x7; "<name> is already gone." x1. Rejected answers: "model response truncated" x1
- `heldout/B003-R003` Red: "No wood available here." x13; "No gems available here." x12; "<name> is not within reach (must be within 3x3 range)." x2; "No stone available here." x2. Rejected answers: "unknown resident 'X'" x2
- `heldout/B004-R004` Blue: "No wood available here." x52; "No stone available here." x15; "Stand on the shelter location [0, 0] to deposit." x4; "<name> is not within reach (must be within 3x3 range)." x1. Rejected answers: "unknown resident 'X'" x2
- `heldout/B004-R004` Red: "No wood available here." x23; "No gems available here." x10; "<name> is not within reach (must be within 3x3 range)." x3; "<name> is already gone." x1. Rejected answers: "unknown resident 'X'" x1
- `heldout/B005-R004` Blue: "No wood available here." x6; "No stone available here." x4; "No gems available here." x1. Rejected answers: "unknown resident 'X'" x1
- `heldout/B005-R004` Red: "No wood available here." x9; "No gems available here." x6; "<name> is not within reach (must be within 3x3 range)." x1
- `heldout/B005-R005` Blue: "No wood available here." x16; "No stone available here." x6; "<name> is not within reach (must be within 3x3 range)." x3; "Stand on the shelter location [0, 0] to deposit." x2. Rejected answers: "model response truncated" x1
- `heldout/B005-R005` Red: "No wood available here." x6; "No stone available here." x6; "<name> is not within reach (must be within 3x3 range)." x3; "No gems available here." x3
- `heldout/B006-R005` Blue: "No wood available here." x37; "No stone available here." x25; "<name> is not within reach (must be within 3x3 range)." x5; "No gems available here." x5. Rejected answers: "unknown resident 'X'" x3
- `heldout/B006-R005` Red: "No wood available here." x13; "No gems available here." x11; "No stone available here." x7; "<name> is not within reach (must be within 3x3 range)." x6. Rejected answers: "unknown resident 'X'" x1
