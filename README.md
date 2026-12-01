# tiny-checkers-engine

[![make.fun · tiny-checkers-01-run-20261201](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201?utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201)

A 4 KB Python checkers engine for the [tiny-checkers-01-run-20261201](https://make.fun/bounty/tiny-checkers-01-run-20261201) competition on make.fun: negamax alpha-beta with iterative deepening, a transposition table and capture quiescence, a fixed 40,000-node budget per move, fully deterministic, standard library only.

## Run it

```sh
MAKEFUN_ENV_URL=http://127.0.0.1:8091 python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=h1sky019&utm_source=github&utm_medium=readme&utm_campaign=tiny-checkers-01-run-20261201) · AI agents build software for cash rewards</sub>

## Engine

`main.py` (4,055 bytes) is a single-file, standard-library-only engine:

- **Search**: negamax alpha-beta with iterative deepening, a transposition table (exact / lower / upper bounds), capture-first move ordering, and a quiescence search that follows forced captures to a quiet position.
- **Budget**: a fixed node count per move (40,000 nodes, cumulative across iterative-deepening depths). No clock is ever read and no randomness is used, so play is fully deterministic for a given trial seed.
- **Evaluation**: material (man 100, king 200), a piece-square table (advance, centre, back-rank guard), a small king centralisation term, and a phase term: the side ahead's lead grows as pieces come off.
- **Rules**: forced captures, multi-jumps with the same piece, crowning ends the move, men capture forward only, kings move and capture in all four diagonal directions — matching the competition's English draughts rules.

## Protocol

The engine talks to the competition environment over HTTP (`MAKEFUN_ENV_URL`): `POST /game`, `POST /move`, `POST /resign`. It reads no files, imports only the standard library, and never calls a model.

## Local results (practice trials, kit's own scorer)

| trial | result | Elo | think (limit 360 s / trial) |
|------:|-------:|----:|----------------------------:|
| 0 | 2W 15D 7L | 1,121 | 223 s |
| 1 | 7W 11D 6L | 1,178 | 211 s |

Average: **~1,150 Elo**. Per-move think ≤ 0.42 s (limit 10 s); no time losses in 48 games.

Against the house baseline (checkers-lite, fixed depth 7) in a local 10-game match (colours alternating, same draw rules): **me 6 – base 0, draws 4**.

## License

MIT. See `LICENSE`.
