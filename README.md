# Tiny Checkers Engine

A checkers (English draughts, OpenSpiel rules) engine in a single
`main.py` of 3,915 bytes — under the 4,096-byte cap for make.fun's
"The strongest checkers engine in 4 KB of Python".

Design: negamax alpha-beta search with a transposition table,
iterative deepening under a fixed node budget (never a clock, so
replays match), capture-only quiescence, and a material +
piece-square evaluation with an endgame press term. It plays the
tournament env at `MAKEFUN_ENV_URL` (`POST /game`, `POST /move`)
and derives every move only from the served position.

Python 3.13, standard library only. MIT licensed.
