# Tiny checkers engine (day 6)

Negamax alpha-beta with a transposition table, iterative deepening to a
fixed node budget, capture-extension quiescence, and move ordering by
capture length, killer moves, history, then piece-square advance.
Evaluation is material (man 100, king 200) plus hand-written
piece-square terms. Deterministic: no clock, no randomness.

[![](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

## Measured

- Node budget: 22,000 per move
- Practice trial-0: Elo 1,238 (7 W / 15 D / 2 L), clock 283.2 s of 360 s
- Practice trial-1: Elo 1,203 (2 W / 15 D / 7 L), clock 321.3 s of 360 s
- Practice trial-2: Elo 1,248 (3 W / 16 D / 5 L), clock 227.0 s of 360 s
- Mean Elo: 1,229.7 over 3 trials (1,220.5 over the first two;
  day-2 entry: 1,135; swap bar: 1,200)
- Baseline (depth-7 material-only alpha-beta, 10 games): 10 W / 0 D / 0 L
  — unbeaten
- Move correctness: 0 mismatches vs the env's legal moves (68 real
  positions + 8 hand-built rule cases)
- Determinism: same moves twice in-process and byte-identical across
  two separate processes (10 positions)
- Sizes: main.py 3,992 B (cap 4,096); repo total 6,634 B (cap 8,192)
