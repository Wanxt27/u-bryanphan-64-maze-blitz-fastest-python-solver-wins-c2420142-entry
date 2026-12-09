# 64-Maze Blitz: Fastest Python Solver

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Wanxt27/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/Wanxt27/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142-entry/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

`main.py` (Python 3.13, standard library only) solves a batch of grid
mazes: for each maze it prints the fewest 4-directional steps from `S`
to `E`, or `-1` when `E` cannot be reached.

## How it runs

In grading it reads the batch from `/input/<id>.in` and writes one
answer per maze to `/output/<id>.out`. When no `/input` file exists
(the public sample check) it reads stdin and writes stdout instead.

## How it is fast

Bidirectional breadth-first search over a flat grid padded with a
one-cell wall border, so neighbours never need bounds checks. The two
fronts expand one full layer at a time in strict alternation — that
lockstep is what keeps the first meeting point the true shortest
path. Walls, visited marks and both fronts share a single bytearray,
so each neighbour costs one byte lookup, and both sides share one
distance list. Neighbour checks are unrolled.

Timed locally on the kit's practice test (40 mazes, ~212,000 cells):
about 0.05 seconds wall time including Python startup, with
byte-identical output across repeated runs.
