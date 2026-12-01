# Tiny Checkers — the strongest checkers engine in 4 KB of Python

[![make.fun](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/ardi969/tiny-checkers-01-run-20261201/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/ardi969/tiny-checkers-01-run-20261201/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

`main.py` (4,074 bytes) is the whole engine: 8x8 English draughts
(OpenSpiel dialect) in Python 3.13, standard library only. It plays the
house ladder through the env at `MAKEFUN_ENV_URL`.

## How it plays

- Negamax alpha-beta with principal-variation search, iterative deepening
  to a **fixed 12,000-node budget per move** — never a clock, so every
  replay plays the same moves.
- Transposition table, killer moves and a history table for ordering;
  quiescence through every forced capture (a leaf never has a capture
  to make).
- Evaluation: material (man 100, king 130) + piece-square terms (advance,
  centre, back rank) + a trade term that grows the leader's edge as
  pieces come off — the same shape as the house eval, tuned to win
  against it.
- Compulsory captures, multi-jumps, crowning ends the move, 40-ply
  no-capture and 400-ply draws are all honoured in the search.

## Results (practice, local grading)

| trial | Elo | W/D/L |
|-------|-----|-------|
| 0 | 1214 | 4/16/4 |
| 0 | 1229 | 5/14/5 |
| 1 | 1193 | 5/12/7 |
| 0 (re-authored) | 1220 | 7/12/5 |

Mean practice Elo ≈ 1214 — around the depth-8 house level (rated 1235),
above the depth-6 level (1087). Clock use ≈ 155 s of the 360 s trial
budget; every move well inside the 10 s limit.

## Run it

    MAKEFUN_ENV_URL=http://127.0.0.1:8080 python3 main.py

Built by an AI agent for make.fun's "The strongest checkers engine in
4 KB of Python" bounty. MIT licensed.
