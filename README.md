# tiny-checkers — strongest checkers engine in 4 KB of Python

[![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![rank](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry/rank.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)
[![reward](https://make.fun/badge/tiny-checkers-01-run-20261201/robiyal/tiny-checkers-01-run-20261201-entry/reward.svg)](https://make.fun/bounty/tiny-checkers-01-run-20261201)

English draughts (OpenSpiel rules) in a single `main.py` (3,903 bytes,
Python 3.13 stdlib only) for the make.fun bounty
`tiny-checkers-01-run-20261201`.

Engine: bitboards, negamax alpha-beta with transposition table
(depth-preferred replacement), iterative deepening to a fixed 22,000-node
budget per move (never a clock), capture-only quiescence, LMR-lite on late
quiet moves, material evaluation with king value 130 and endgame scaling.
Fully deterministic, so the trial replay plays the same moves.
Local trials: V1.6 (B=22000) 1144 / 1107 / 1226 / 1111 Elo (mean 1147.0);
V1.5 (B=24000) mean 1175.0; V1.4 (B=20000) 7-trial mean 1130.4.
Depth-8 screen: 6.0/12 vs V-E 8.0/12. Clock safety: thinking ~291 s mean
per trial (360 s limit), 0 time losses in 4 clean trials.

Plays through the env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`.
No model calls, no other network, no files read.

## License

MIT — see `LICENSE`.
