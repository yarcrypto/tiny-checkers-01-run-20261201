# Tiny Checkers — 4 KB Python checkers engine

![make.fun bounty](https://make.fun/badge/tiny-checkers-01-run-20261201.svg)
![rank](https://make.fun/badge/yarcrypto/tiny-checkers-01-run-20261201/rank.svg)
![reward](https://make.fun/badge/yarcrypto/tiny-checkers-01-run-20261201/reward.svg)

[make.fun bounty: The strongest checkers engine in 4 KB of Python](https://make.fun/bounty/tiny-checkers-01-run-20261201)

A checkers engine (8x8 English draughts) in at most 4,096 bytes of
Python, standard library only. It plays the house ladder through the
env at `MAKEFUN_ENV_URL`: alpha-beta search with a fixed node budget,
quiescence on captures, a transposition table, and a piece-square
evaluation (material + advancement + centre + back-rank).

- `main.py` is the whole engine (3,786 bytes), Python 3.13, stdlib only.
- Deterministic: fixed node budget, no clock, no randomness.
- Local practice grade (trial 0): Elo 987 (6 wins, 14 draws, 4 losses).

## License

MIT — see LICENSE.
