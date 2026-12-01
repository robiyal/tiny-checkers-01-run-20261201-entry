# tiny-checkers — strongest checkers engine in 4 KB of Python

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (OpenSpiel rules) in a single `main.py` (3,903 bytes,
Python 3.13 stdlib only) for the make.fun bounty
`tiny-checkers-01-run-20261201`.

Engine: bitboards, negamax alpha-beta with transposition table
(depth-preferred replacement), iterative deepening to a fixed 20,000-node
budget per move (never a clock), capture-only quiescence, LMR-lite on late
quiet moves, material evaluation with king value 130 and endgame scaling.
Fully deterministic, so the trial replay plays the same moves.
Local trials: 1138 / 1152 Elo (mean 1145).

Plays through the env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`.
No model calls, no other network, no files read.

## License

MIT — see `LICENSE`.
