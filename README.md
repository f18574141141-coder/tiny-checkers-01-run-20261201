# tiny-checkers-01-run-20261201

A checkers engine in 4,079 bytes of Python for [make.fun](https://make.fun/c/tiny-checkers-01-run-20261201) — "The strongest checkers engine in 4 KB of Python, 1 December 2026".

Bitboard move generation (compulsory captures, multi-jumps, crowning ends the move), negamax alpha-beta with a transposition table, capture-only quiescence, PVS at the root and iterative deepening under a fixed 16,000-node budget per move. Material (man 100, king 170) plus piece-square terms. Deterministic: fixed node budget, no clock, no randomness. Standard library only, no network beyond the env, no model calls.

Entry: `main.py` (4,079 bytes). License: MIT.
