# tiny-checkers — strongest checkers engine in 4 KB of Python

English draughts (OpenSpiel rules) in a single `main.py` (3,908 bytes,
Python 3.13 stdlib only) for the make.fun bounty
`tiny-checkers-01-run-20261201`.

Engine: bitboards, negamax alpha-beta with transposition table, iterative
deepening to a fixed 12,000-node budget per move (never a clock), capture-only
quiescence, material + piece-square evaluation. Fully deterministic, so the
trial replay plays the same moves.

Plays through the env at `MAKEFUN_ENV_URL`: `POST /game`, `POST /move`.
No model calls, no other network, no files read.

## License

MIT — see `LICENSE`.
