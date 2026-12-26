# tiny-checkers

A compact checkers (English draughts) engine in a single `main.py` (4,080 bytes, Python 3.13 stdlib only): bitboard alpha-beta with transposition table, killer/history ordering, capture quiescence and iterative deepening to a fixed 12,000-node budget — deterministic, no clock, no randomness. It talks to the trial env over HTTP and plays the house ladder.

## Run it

```sh
python3 main.py
```

## Local practice results (kit env server + scorer)

Mean Elo 1205 over all 7 practice trials (26W/109D/33L, 168 games). The house baseline (checkers-lite, depth 7) scores 476 on the same instances, so v1 sits ~729 Elo above the prize gate. Mean thinking 174.8 s per trial (limit 360 s); worst single move 368 ms (limit 10,000 ms). Deterministic: identical moves across processes; move generation matches the env's legal moves exactly.

| trial | Elo | W/D/L | think | max/move |
|------:|----:|------:|------:|---------:|
| 0 | 1207 | 3/14/7 | 154.6 s | 345 ms |
| 1 | 1182 | 3/15/6 | 179.6 s | 290 ms |
| 2 | 1149 | 2/16/6 | 179.3 s | 368 ms |
| 3 | 1204 | 0/22/2 | 182.2 s | 288 ms |
| 4 | 1275 | 6/15/3 | 175.7 s | 289 ms |
| 5 | 1174 | 4/13/7 | 181.6 s | 305 ms |
| 6 | 1243 | 8/14/2 | 170.6 s | 305 ms |

Trials 4 and 6 clear the house depth-8 ladder level (1235) outright.

---
