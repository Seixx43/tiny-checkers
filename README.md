# Tiny Checkers — v1 "Quiet Search"

A compact checkers (English draughts) engine in a single `main.py`
(4,080 bytes, Python 3.13 stdlib only), built for make.fun's
"Tiny Checkers" bounty: the strongest engine in 4 KB of Python.

## Method

Bitboard alpha-beta, mirroring the house engine's design:

- 32-square bitboards, compulsory multi-jumps (jump paths carried
  through generation, deduped by start/end/captures).
- Evaluation: material (man 100, king 130) + piece-square tables
  (house advance/centre/edge/back-rank for men, centralisation
  for kings), from the side-to-move's perspective.
- Transposition table, one killer move per ply, history table,
  capture quiescence (search continues past depth 0 while a
  capture is available), iterative deepening to a fixed
  12,000-node budget — deterministic, no clock, no randomness
  (the trial seed is read but only the move order breaks ties).
- Env client: `urllib` POSTs to `MAKEFUN_ENV_URL` (`/game`,
  `/move`, `/resign`), one connection per request; reads
  `MAKEFUN_PROMPT_FILE`; plays a single legal move at once;
  resigns only when it has no legal move.

## Local practice results (kit env server + scorer, seed-A)

| trial | Elo | W/D/L | think | max/move |
|------:|----:|------:|------:|---------:|
| 0 | 1207 | 3/14/7 | 154.6 s | 345 ms |
| 1 | 1182 | 3/15/6 | 179.6 s | 290 ms |
| 2 | 1149 | 2/16/6 | 179.3 s | 368 ms |
| 3 | 1204 | 0/22/2 | 182.2 s | 288 ms |
| 4 | 1275 | 6/15/3 | 175.7 s | 289 ms |
| 5 | 1174 | 4/13/7 | 181.6 s | 305 ms |
| 6 | 1243 | 8/14/2 | 170.6 s | 305 ms |

Mean Elo (all 7 trials): 1205 (26W/109D/33L over 168 games).
Mean thinking time 174.8 s per trial, worst single move 368 ms.
Kit starter on trial-0: Elo 0 (0/0/4). House baseline
(checkers-lite, depth 7) on the same instances: trial-0 Elo 514,
trial-1 Elo 439 (mean 476). So v1 sits ~729 Elo above the
baseline that gates the prize, and at about the house depth-8
ladder level (1235) — trials 4 and 6 clear it outright.

Determinism: the same positions searched in two separate
processes give identical moves, scores and node counts.
Move generation was checked against the env's legal moves
(0 mismatches) and the engine completes every trial well
inside the 360 s clock (worst single move 345 ms vs the
10,000 ms limit).
