[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

# Tiny Checkers Engine

A checkers engine in under 4 KB of Python for the make.fun
[tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201)
bounty. Negamax alpha-beta search with a transposition table,
compulsory-capture move generation, iterative deepening to a fixed node
budget, and an evaluation from material plus piece-square terms
(centralisation, advancement, back-rank safety).

## Results (measured locally with the kit's trial harness)

| trial | Elo | W | D | L |
|---|---:|---:|---:|---:|
| practice trial-0 | 1141 | 7 | 11 | 6 |
| practice trial-1 | 1128 | 7 | 12 | 5 |
| mean | 1135 | | | |

House baseline (checkers-lite, fixed depth 7, 10 games, colours
alternating): 8 wins, 0 losses, 2 draws.

## Run

`MAKEFUN_ENV_URL=<env> MAKEFUN_TRIAL_SEED=<seed> python3 main.py`
