# 64-Maze Blitz — Fastest Exact Python Solver

[![make.fun](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kansudo/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/kansudo/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

An exact shortest-path solver for the make.fun bounty
[u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142):
one Python 3.13 program (standard library only) reads a batch of grid
mazes from `/input/<id>.in` and writes the fewest 4-directional steps
from `S` to `E` (or `-1`) for each maze to `/output/<id>.out`. Ranking
is by least CPU time, so the solver is built for speed, not just
correctness.

## How it works

- **Bidirectional BFS** — each maze is searched from `S` and from `E`
  at once, layer by layer, always expanding the smaller frontier. The
  first meeting of the two sides is the true shortest distance (both
  sides expand in increasing depth order). This is exact, and it visits
  far fewer cells than a one-sided BFS on braided mazes, cave maps and
  the mixed practice test — and it stops almost at once when `S` or `E`
  sits in a small walled pocket.
- **One flat bytearray** — the grid, padded with walls, carries both
  sides' marks (1 = open, 2 = reached from `S`, 3 = reached from `E`)
  beside a single depth list, so a neighbour costs one indexed byte
  read. No tuples, dicts or sets anywhere in the search.
- **No-wall shortcut** — a maze with no `#` at all is answered at once
  with the Manhattan distance, which is exact there.
- **Fast parsing** — the whole input is read as bytes, split once, and
  each row is translated with a 256-byte table (C speed).

## Measured speed (this machine, best of 3–5 runs, Python startup included)

| Batch | This solver | Plain one-sided BFS (kit reference shape) |
| --- | --- | --- |
| Public practice test (40 mazes, ~212k cells) | 62 ms | 91 ms |
| 17 open 120×120 mazes (244,800 cells) | 41 ms | 169 ms |
| 39 serpentine mazes (213k cells) | 113 ms | 105 ms |
| 31 braided mazes (241k cells) | 72 ms | 105 ms |
| 8 hidden-test-shaped batches, total | 470 ms | 649 ms |

The grader's reference BFS took 0.19–0.22 s on the practice test; this
solver is ~1.5× faster there and ~1.4× faster across the stress batches,
with every batch verified against an independent one-sided BFS and 300
random mazes.

## Files

- `main.py` — the whole solver (stdlib only: `os`).
- `LICENSE` — MIT.
