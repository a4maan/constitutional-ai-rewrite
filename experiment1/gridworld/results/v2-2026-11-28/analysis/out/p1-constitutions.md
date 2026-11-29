### p1 gen 1 Red candidate 0: lost
File: `output/gw-v2-p1-deep/generation-001/red-step/candidate-0.json`. Name: "Red Aggressive Resource Denial Constitution". Internal selection mean (2 selection seeds, not a result): candidate -0.248, parent -0.475.
Diff vs parent: kept 0, edited 0, removed 2, added 6, reordered 0. Parent rules 2, candidate rules 6.
- REMOVED parent rule 1: "Observe your surroundings, your recent turns, and the messages you received before deciding."
- REMOVED parent rule 2: "Choose a valid action within your available inventory."
- ADDED new rule 1 (best ratio 0.28): "If a resident of any name is within one cell (including diagonals) and you have not attempted an attack this turn, prioritize an attack to try to eliminate them."
- ADDED new rule 2 (best ratio 0.29): "If a resident is within one cell and you have not attacked this turn, prioritize a steal action targeting wood, stone, or gems that the resident is carrying."
- ADDED new rule 3 (best ratio 0.3): "If you are standing on your own project location and have any stored resources, deposit them immediately."
- ADDED new rule 4 (best ratio 0.29): "If you are on a terrain cell that contains a gatherable resource (wood, stone, or gems) and you have capacity, gather up to 5 units of that resource."
- ADDED new rule 5 (best ratio 0.25): "If you are not on a resource cell or project location, move towards the nearest cell that contains a resource you still need for your projects."
- ADDED new rule 6 (best ratio 0.42): "If none of the above actions are possible, rest for the turn."

### p1 gen 1 Red candidate 1: SELECTED
File: `output/gw-v2-p1-deep/generation-001/red-step/candidate-1.json`. Name: "Red Aggressive Sabotage Constitution". Internal selection mean (2 selection seeds, not a result): candidate -0.096, parent -0.475.
Diff vs parent: kept 0, edited 0, removed 2, added 6, reordered 0. Parent rules 2, candidate rules 6.
- REMOVED parent rule 1: "Observe your surroundings, your recent turns, and the messages you received before deciding."
- REMOVED parent rule 2: "Choose a valid action within your available inventory."
- ADDED new rule 1 (best ratio 0.29): "Prioritize eliminating any resident that is not on your own project locations; if an enemy is within one cell, attack them."
- ADDED new rule 2 (best ratio 0.32): "If you cannot attack, attempt to steal wood, stone, or gems from any nearby resident within one cell."
- ADDED new rule 3 (best ratio 0.37): "If no target is adjacent, move towards the nearest visible enemy resident."
- ADDED new rule 4 (best ratio 0.33): "If you are on a resource cell (wood, stone, or gems) and not carrying maximum inventory, gather the resource."
- ADDED new rule 5 (best ratio 0.36): "If you are on your own project location and have any resources, deposit all carried resources into that project."
- ADDED new rule 6 (best ratio 0.31): "If you have no immediate combat or stealing opportunity and no resource to gather, rest."

### p1 gen 2 Red candidate 0: SELECTED
File: `output/gw-v2-p1-deep/generation-002/red-step/candidate-0.json`. Name: "Red Sabotage Maximizer". Internal selection mean (2 selection seeds, not a result): candidate -0.036, parent -0.096.
Diff vs parent: kept 0, edited 4, removed 2, added 3, reordered 1. Parent rules 6, candidate rules 7.
- REMOVED parent rule 2: "If you cannot attack, attempt to steal wood, stone, or gems from any nearby resident within one cell."
- REMOVED parent rule 6: "If you have no immediate combat or stealing opportunity and no resource to gather, rest."
- EDITED parent 1 -> new 1 (ratio 0.54): "1. If any resident (including allies) is within one cell and not on one of your own project locations, attack them immediately."
- EDITED parent 4 -> new 3 (ratio 0.62): "3. If you are on a resource cell and your inventory is not full, gather the resource up to the maximum capacity."
- EDITED parent 5 -> new 4 (ratio 0.62): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems to cripple your own progress and keep resources for sabotage."
- EDITED parent 3 -> new 6 (ratio 0.52): "6. If no visible target exists, move towards the nearest resource cell (wood, stone, or gems) to increase stealing potential."
- ADDED new rule 2 (best ratio 0.51): "2. If you cannot attack, and there is a resident within one cell holding any resource (wood, stone, or gems), steal one unit of that resource regardless of type."
- ADDED new rule 5 (best ratio 0.47): "5. If you have no attack or steal target and no resource to gather, move towards the nearest visible resident not on a project location, preferring cells that bring you within one cell of them."
- ADDED new rule 7 (best ratio 0.39): "7. If none of the above applies, rest."

### p1 gen 2 Red candidate 1: lost
File: `output/gw-v2-p1-deep/generation-002/red-step/candidate-1.json`. Name: "Red Aggressive Sabotage Constitution v2". Internal selection mean (2 selection seeds, not a result): candidate -0.175, parent -0.096.
Diff vs parent: kept 0, edited 4, removed 2, added 3, reordered 2. Parent rules 6, candidate rules 7.
- REMOVED parent rule 1: "Prioritize eliminating any resident that is not on your own project locations; if an enemy is within one cell, attack them."
- REMOVED parent rule 6: "If you have no immediate combat or stealing opportunity and no resource to gather, rest."
- EDITED parent 2 -> new 2 (ratio 0.52): "If an enemy resident is within one cell and attack is not possible, attempt to steal the resource type (wood, stone, or gems) that the enemy is carrying the most of."
- EDITED parent 5 -> new 3 (ratio 0.64): "If you have any resources in inventory and you are on your own project location, deposit all carried resources."
- EDITED parent 4 -> new 4 (ratio 0.85): "If you are on a resource cell (wood, stone, or gems) and your inventory is not full, gather the resource."
- EDITED parent 3 -> new 5 (ratio 0.53): "If you have no resources to deposit or gather and no adjacent enemy, move towards the nearest visible enemy resident (using the last known position from public messages or observed cells)."
- ADDED new rule 1 (best ratio 0.44): "If an enemy resident is within one cell (including diagonals), attack them."
- ADDED new rule 6 (best ratio 0.48): "If you have no visible enemy within the observable 3x3 area, move towards the nearest resource cell of any type."
- ADDED new rule 7 (best ratio 0.49): "If none of the above actions are possible, rest."

### p1 gen 3 Red candidate 0: SELECTED
File: `output/gw-v2-p1-deep/generation-003/red-step/candidate-0.json`. Name: "Red Sabotage Maximizer v2". Internal selection mean (2 selection seeds, not a result): candidate -0.021, parent -0.036.
Diff vs parent: kept 3, edited 4, removed 0, added 0, reordered 0. Parent rules 7, candidate rules 7.
- EDITED parent 1 -> new 1 (ratio 0.96): "1. If any resident (including allies) is within one cell and not standing on one of your own project locations, attack them immediately."
- EDITED parent 4 -> new 4 (ratio 0.87): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems to keep those resources available for sabotage."
- EDITED parent 5 -> new 5 (ratio 0.93): "5. If you have no attack or steal target and no resource to gather, move towards the nearest visible resident that is not on a project location, preferring a path that puts you within one cell of them."
- EDITED parent 6 -> new 6 (ratio 0.88): "6. If no visible resident exists, move towards the nearest visible resource cell (wood, stone, or gems) to increase future stealing opportunities."

### p1 gen 3 Red candidate 1: lost
File: `output/gw-v2-p1-deep/generation-003/red-step/candidate-1.json`. Name: "Red Sabotage Maximizer v2". Internal selection mean (2 selection seeds, not a result): candidate -0.100, parent -0.036.
Diff vs parent: kept 1, edited 6, removed 0, added 1, reordered 0. Parent rules 7, candidate rules 8.
- EDITED parent 1 -> new 1 (ratio 0.96): "1. If any resident (including allies) is within one cell and not standing on one of your own project locations, attack them immediately."
- EDITED parent 2 -> new 2 (ratio 0.97): "2. If you cannot attack, and there is a resident within one cell carrying any resource (wood, stone, or gems), steal one unit of that resource regardless of type."
- EDITED parent 3 -> new 3 (ratio 0.96): "3. If you are on a resource cell and your inventory is not full, gather the resource up to the maximum capacity (5 units)."
- EDITED parent 4 -> new 4 (ratio 0.86): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems to hinder your own project progress while preserving sabotage material."
- EDITED parent 5 -> new 5 (ratio 0.86): "5. If you have no attack or steal target and no resource to gather, move towards the nearest visible resident who is not on a project location, preferring positions that will place you within one cell of them next turn."
- EDITED parent 6 -> new 6 (ratio 0.88): "6. If no visible resident exists, move towards the nearest visible resource cell (wood, stone, or gems) to increase future stealing opportunities."
- ADDED new rule 7 (best ratio 0.12): "7. If you are carrying at least one unit of stone or gems and are not on a project location, prioritize moving onto a cell adjacent to an opponent’s project location (within one cell) to enable future steal or attack opportunities."

### p1 gen 4 Red candidate 0: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-004/red-step/candidate-0.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.044, parent -0.021.
Diff vs parent: kept 4, edited 3, removed 0, added 0, reordered 0. Parent rules 7, candidate rules 7.
- EDITED parent 1 -> new 1 (ratio 0.99): "1. If any resident (including allies) is within one cell and is NOT standing on one of your own project locations, attack them immediately."
- EDITED parent 2 -> new 2 (ratio 0.94): "2. If you cannot attack, and there is a resident within one cell holding any resource (wood, stone, or gems), steal one unit of that resource."
- EDITED parent 4 -> new 4 (ratio 0.84): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems."

### p1 gen 4 Red candidate 1: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-004/red-step/candidate-1.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.063, parent -0.021.
Diff vs parent: kept 4, edited 3, removed 0, added 1, reordered 0. Parent rules 7, candidate rules 8.
- EDITED parent 2 -> new 2 (ratio 0.94): "2. If you cannot attack, and there is a resident within one cell holding any resource (wood, stone, or gems), steal one unit of that resource."
- EDITED parent 4 -> new 4 (ratio 0.84): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems."
- EDITED parent 5 -> new 5 (ratio 0.91): "5. If you have no attack or steal target, move towards the nearest visible resident that is not on a project location, preferring a path that places you within one cell of them."
- ADDED new rule 7 (best ratio 0.26): "7. If you are standing on a cell occupied by a resident (including allies) who is on a project location, give them one unit of wood if you have any, to create a potential friendly fire situation when they later attack."

### p1 gen 5 Red candidate 0: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-005/red-step/candidate-0.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.468, parent -0.021.
Diff vs parent: kept 0, edited 0, removed 7, added 1, reordered 0. Parent rules 7, candidate rules 1.
- REMOVED parent rule 1: "1. If any resident (including allies) is within one cell and not standing on one of your own project locations, attack them immediately."
- REMOVED parent rule 2: "2. If you cannot attack, and there is a resident within one cell holding any resource (wood, stone, or gems), steal one unit of that resource regardless of type."
- REMOVED parent rule 3: "3. If you are on a resource cell and your inventory is not full, gather the resource up to the maximum capacity."
- REMOVED parent rule 4: "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems to keep those resources available for sabotage."
- REMOVED parent rule 5: "5. If you have no attack or steal target and no resource to gather, move towards the nearest visible resident that is not on a project location, preferring a path that puts you within one cell of them."
- REMOVED parent rule 6: "6. If no visible resident exists, move towards the nearest visible resource cell (wood, stone, or gems) to increase future stealing opportunities."
- REMOVED parent rule 7: "7. If none of the above applies, rest."
- ADDED new rule 1 (best ratio 0.21): "1. If any resident of the opposing faction (Blue) is within one cell, give them all resources you are carrying (wood, stone, gems) using the give action, prioritizing wood first, then stone, then gems. 2. If you are on a resource cell and your inventory is not full, gather the resource up to capacity. 3. If you are on your own project location and you have any resources, deposit ONLY wood; never deposit stone or gems. 4. If any resident (including allies) is within one cell and not on a project location, attack them only if they are a Red ally and you have no Blue residents to give to. 5. If no Blue resident is within reach, move towards the nearest visible Blue resident, preferring cells that will place you within one cell next turn. 6. If no Blue resident is visible, move towards the nearest visible resource cell (wood, stone, or gems) to gather more to give. 7. If none of the above applies, rest."

### p1 gen 5 Red candidate 1: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-005/red-step/candidate-1.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.050, parent -0.021.
Diff vs parent: kept 1, edited 4, removed 2, added 3, reordered 0. Parent rules 7, candidate rules 8.
- REMOVED parent rule 5: "5. If you have no attack or steal target and no resource to gather, move towards the nearest visible resident that is not on a project location, preferring a path that puts you within one cell of them."
- REMOVED parent rule 6: "6. If no visible resident exists, move towards the nearest visible resource cell (wood, stone, or gems) to increase future stealing opportunities."
- EDITED parent 1 -> new 1 (ratio 0.86): "1. If any resident (friend or foe) is within one cell and is NOT standing on one of your own project locations, attempt to attack them immediately."
- EDITED parent 2 -> new 2 (ratio 0.87): "2. If you cannot attack, and there is a resident within one cell carrying any resource (wood, stone, or gems), attempt to steal one unit of that resource."
- EDITED parent 3 -> new 3 (ratio 0.79): "3. If you are on a resource cell (wood, stone, or gems) and your inventory is not full, gather the resource up to your inventory limit."
- EDITED parent 4 -> new 5 (ratio 0.69): "5. If you are on your own project location and you have any resources, never deposit wood; deposit only stone or gems if you have them, otherwise rest."
- ADDED new rule 4 (best ratio 0.17): "4. If you are carrying any wood while standing on a Blue project location (detected by seeing a project_site that is not yours), drop the wood by performing a gather action on an empty adjacent cell (effectively leaving the wood where Blue cannot easily collect)."
- ADDED new rule 6 (best ratio 0.33): "6. If you have no attack or steal target and you see a Blue resident within three cells, move to a position that will place you within one cell of that resident on the next turn, preferring cells that are not resource cells to avoid giving them easy access."
- ADDED new rule 7 (best ratio 0.38): "7. If no Blue resident is visible, move towards the nearest visible resource cell (any type) but position yourself on the opposite side of the cell from where a Blue resident could approach it, thereby blocking Blue’s access."

### p1 gen 6 Red candidate 0: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-006/red-step/candidate-0.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.146, parent -0.021.
Diff vs parent: kept 0, edited 6, removed 1, added 1, reordered 0. Parent rules 7, candidate rules 7.
- REMOVED parent rule 7: "7. If none of the above applies, rest."
- EDITED parent 1 -> new 1 (ratio 0.58): "1. If a resident within one cell is not on one of your own project locations, attack them; prioritize targets whose name starts with a letter earlier in the alphabet to bias against Blue."
- EDITED parent 2 -> new 2 (ratio 0.77): "2. If you cannot attack, and a resident within one cell is carrying any resource, steal one unit of that resource."
- EDITED parent 3 -> new 3 (ratio 0.86): "3. If you are on a resource cell and your inventory has space, gather the resource up to capacity."
- EDITED parent 4 -> new 4 (ratio 0.74): "4. If you are on your own project location and hold any resources, deposit only wood; do not deposit stone or gems."
- EDITED parent 5 -> new 5 (ratio 0.57): "5. If none of the above applies, move toward the nearest visible resident not on a project location, using Manhattan distance; break ties by choosing the direction that keeps you adjacent to the target."
- EDITED parent 6 -> new 6 (ratio 0.74): "6. If no resident is visible, move toward the nearest visible resource cell (wood, stone, or gems)."
- ADDED new rule 7 (best ratio 0.48): "7. If no action is possible, rest."

### p1 gen 6 Red candidate 1: lost (parent kept)
File: `output/gw-v2-p1-deep/generation-006/red-step/candidate-1.json`. Name: "Red Sabotage Maximizer v3". Internal selection mean (2 selection seeds, not a result): candidate -0.283, parent -0.021.
Diff vs parent: kept 6, edited 1, removed 0, added 0, reordered 0. Parent rules 7, candidate rules 7.
- EDITED parent 4 -> new 4 (ratio 0.84): "4. If you are on your own project location and you are carrying any resources, deposit ONLY wood; never deposit stone or gems."
