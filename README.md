[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/dengjunqian2/tiny-checkers-engine/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
# Tiny Checkers Engine

A tiny checkers engine in a single Python file (standard library only), written
for the make.fun bounty "The strongest checkers engine in 4 KB of Python".
It plays checkers against the trial server: it polls the server for the game
state and posts one legal move at a time until the game is done.

## How it plays

The board is the 32 dark squares, numbered 0 to 31. A square's name is its
file letter (a-h) plus its rank (1-8). Men move one square diagonally forward
(black toward rank 8, white toward rank 1); kings move one square diagonally
in any direction. Captures jump over an adjacent enemy piece onto the empty
square beyond, must be taken when available, and the same piece keeps jumping
while further captures exist. A man reaching the far rank becomes a king.

## Search

Negamax with alpha-beta pruning and iterative deepening from depth 1 to 11.
There is a fixed budget of 40,000 nodes per move, shared by the main search
and the quiescence search; when the budget runs out, the current depth is
abandoned and the best move of the last fully finished depth is played. A
captures-only quiescence search runs at depth zero with stand-pat scoring.
Moves are ordered with the transposition table's best move first, then
captures that take a king before captures that take a man, then quiet moves
with a positive positional gain first. The transposition table is keyed by
board plus side to move and stores depth, score, bound flag and best move;
an entry is only overwritten when the new search is at least as deep as the
stored one, so a shallow search never erases a deeper result.

## Evaluation

From the side to move's point of view. A man is worth 100 points plus a
positional bonus; a king is worth 200 points plus a positional bonus; enemy
pieces count against with the board mirrored. The pawn bonus is 6 points per
rank advanced, 6 for the four central squares, 8 for the back rank and 2 for
the edge files. The king bonus is 4 points for the central region. The total
is scaled up as pieces leave the board, so endgame scores grow.

## How to run it

Set the `MAKEFUN_ENV_URL` environment variable to the game server's base URL
and run:

```
MAKEFUN_ENV_URL=http://127.0.0.1:8200 python3 main.py
```

The engine needs no arguments and no third-party packages. It is
deterministic: the same position always produces the same move.

## Notes

The client talks to two endpoints: it polls the game endpoint for the current
position and posts each chosen move to the move endpoint with the game id.
If a request fails, the client prints the endpoint, the status code, and the
response body, then exits instead of guessing a move.
You can also import the engine as a module and call choose on a board string
to get a move without a server, which is handy for local testing.
Local tests cover the opening moves, forced captures, multi-jump chains,
promotion, and king movement in both directions.
A single legal move is returned at once without searching, and a position
with no legal move is a loss for the side to move.
