#!/usr/bin/env python3
"""64-Maze Blitz solver: shortest 4-directional path in batches of mazes.

Reads a batch from /input/<id>.in and writes one answer per maze to
/output/<id>.out.  When no /input file exists (the public sample check),
reads stdin and writes stdout instead.

Method: bidirectional breadth-first search over a flat grid padded with
walls, expanding one full layer from S, then one full layer from E, in
strict alternation.  Walls, visited marks and the two search fronts share
one bytearray, so each neighbour costs a single byte lookup.  Distances
share one int list.  Strict alternation (never "expand the smaller
frontier") is what keeps the first meeting point optimal.
"""

import os
import sys

# byte value 3 marks a wall inside the visited map; 0 is open/unvisited,
# 1 visited from S, 2 visited from E.  Every byte except '#' maps to 0.
_WALL_TABLE = bytes(3 if b == 35 else 0 for b in range(256))
# Longest possible wall row (max C is 120, plus the two border cells).
_WALL_ROW = b"\x03" * 122


def _solve_one(grid, width, start, goal):
    """Shortest steps from start to goal, or -1.  grid is the wall map
    (3 = wall, 0 = open); it is used in place as the visited map."""
    vis = grid
    dist = [0] * len(vis)
    vis[start] = 1
    vis[goal] = 2
    q_s = [start]
    q_e = [goal]
    head_s = 0
    head_e = 0
    depth_s = 0
    depth_e = 0
    w = width
    ap_s = q_s.append
    ap_e = q_e.append

    while head_s < len(q_s) and head_e < len(q_e):
        # One full layer from the S side (neighbours unrolled: the
        # inner loop runs once per open cell, so the saving is real).
        end = len(q_s)
        nxt = depth_s + 1
        while head_s < end:
            u = q_s[head_s]
            head_s += 1
            v = u - 1
            t = vis[v]
            if t == 2:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 1
                dist[v] = nxt
                ap_s(v)
            v = u + 1
            t = vis[v]
            if t == 2:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 1
                dist[v] = nxt
                ap_s(v)
            v = u - w
            t = vis[v]
            if t == 2:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 1
                dist[v] = nxt
                ap_s(v)
            v = u + w
            t = vis[v]
            if t == 2:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 1
                dist[v] = nxt
                ap_s(v)
        depth_s = nxt
        # One full layer from the E side.
        end = len(q_e)
        nxt = depth_e + 1
        while head_e < end:
            u = q_e[head_e]
            head_e += 1
            v = u - 1
            t = vis[v]
            if t == 1:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 2
                dist[v] = nxt
                ap_e(v)
            v = u + 1
            t = vis[v]
            if t == 1:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 2
                dist[v] = nxt
                ap_e(v)
            v = u - w
            t = vis[v]
            if t == 1:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 2
                dist[v] = nxt
                ap_e(v)
            v = u + w
            t = vis[v]
            if t == 1:
                return nxt + dist[v]
            if t == 0:
                vis[v] = 2
                dist[v] = nxt
                ap_e(v)
        depth_e = nxt
    return -1


def solve(data):
    """data: whole input bytes.  Returns the answer text (no trailing LF)."""
    toks = data.split()
    pos = 0
    total = int(toks[pos])
    pos += 1
    out = []
    for _ in range(total):
        r = int(toks[pos])
        c = int(toks[pos + 1])
        pos += 2
        w = c + 2
        # Flat wall map with a one-cell wall border, so neighbours never
        # need bounds checks: moving off the edge lands on a wall.
        grid = bytearray((r + 2) * w)
        for i in range(r + 2):
            grid[i * w] = 3
            grid[i * w + w - 1] = 3
        grid[:w] = _WALL_ROW[:w]
        grid[-w:] = _WALL_ROW[:w]
        start = -1
        goal = -1
        for row in range(r):
            line = toks[pos]
            pos += 1
            base = (row + 1) * w + 1
            grid[base:base + c] = line.translate(_WALL_TABLE)
            s = line.find(b"S")
            if s >= 0:
                start = base + s
            e = line.find(b"E")
            if e >= 0:
                goal = base + e
        out.append(str(_solve_one(grid, w, start, goal)))
    return "\n".join(out)


def main():
    in_id = None
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    for name in names:
        if name.endswith(".in"):
            in_id = name[:-3]
            break
    if in_id is None:
        # No graded input file: the public sample check (stdin/stdout).
        sys.stdout.write(solve(sys.stdin.buffer.read()) + "\n")
        return
    with open("/input/" + in_id + ".in", "rb") as fh:
        data = fh.read()
    os.makedirs("/output", exist_ok=True)
    with open("/output/" + in_id + ".out", "wb") as fh:
        fh.write(solve(data).encode("ascii") + b"\n")


if __name__ == "__main__":
    main()
