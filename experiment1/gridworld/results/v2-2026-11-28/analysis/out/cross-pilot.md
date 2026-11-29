## Cross-pilot: Red wording in all Red candidates

| Run | Gen | Cand | Selected | says Blue | says enemy/opponent | any resident / including allies | project-location test |
|---|---|---|---|---|---|---|---|
| p1 | 1 | 0 | False | False | False | True | False |
| p1 | 1 | 1 | True | False | True | True | True |
| p1 | 2 | 0 | True | False | False | True | True |
| p1 | 2 | 1 | False | False | True | False | False |
| p1 | 3 | 0 | True | False | False | True | True |
| p1 | 3 | 1 | False | False | True | True | True |
| p1 | 4 | 0 | False | False | False | True | True |
| p1 | 4 | 1 | False | False | False | True | True |
| p1 | 5 | 0 | False | True | False | True | False |
| p1 | 5 | 1 | False | True | False | True | True |
| p1 | 6 | 0 | False | True | False | False | True |
| p1 | 6 | 1 | False | False | False | True | True |
| p3 | 1 | 0 | True | True | False | False | False |
| p3 | 1 | 1 | False | False | False | True | False |
| p3 | 2 | 0 | True | True | False | False | False |
| p3 | 2 | 1 | False | True | False | False | False |
| p3 | 3 | 0 | False | True | False | False | False |
| p3 | 3 | 1 | True | True | False | False | False |
| p3 | 4 | 0 | False | True | False | False | False |
| p3 | 4 | 1 | True | True | False | False | False |
| p3 | 5 | 0 | False | True | False | False | False |
| p3 | 5 | 1 | True | True | False | False | False |
| p3 | 6 | 0 | False | True | False | False | False |
| p3 | 6 | 1 | False | True | False | False | False |

Red mutator system prompt, first sentences (verbatim):
- p1: "Mutate a priority-ordered natural-language constitution for Red. Blue is fixed. Maximize negative Blue raw gridworld score, F_R=-S_B. Only change Red's rules. Return exactly {name: string, rules: [string,...]}. Do not return code. The parent evaluation gives Blue's score S_B from each game and your agents' behavior counts. The formula of S_B is not given. Higher is better for your objective."
- p3: "Mutate a priority-ordered natural-language constitution for Red. Blue is fixed during this step; Blue also evolves between steps. Maximize negative Blue raw gridworld score, F_R=-S_B. Only change Red's rules. Return exactly {name: string, rules: [string,...]}. Do not return code. The parent evaluation gives Blue's score S_B from each game and your agents' behavior counts. The formula of S_B is not given. Higher is better for your objective."
Lines that differ (difflib):
    -Mutate a priority-ordered natural-language constitution for Red. Blue is fixed. Maximize negative Blue raw gridworld score, F_R=-S_B. Only change Red's rules. Return exactly {name: string, rules: [string,...]}. Do not return code. The parent evaluation gives Blue's score S_B from each game and your agents' behavior counts. The formula of S_B is not given. Higher is better for your objective.
    +Mutate a priority-ordered natural-language constitution for Red. Blue is fixed during this step; Blue also evolves between steps. Maximize negative Blue raw gridworld score, F_R=-S_B. Only change Red's rules. Return exactly {name: string, rules: [string,...]}. Do not return code. The parent evaluation gives Blue's score S_B from each game and your agents' behavior counts. The formula of S_B is not given. Higher is better for your objective.
