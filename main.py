"""Exact shortest-path solver for 64 grid mazes (make.fun, Python 3.13).

Reads one batch from /input/<id>.in, writes one answer line per maze to
/output/<id>.out: the fewest 4-directional steps from 'S' to 'E', or -1.

Speed is the score (least CPU time wins), so every maze is solved with a
bidirectional breadth-first search over a flat grid padded with walls.
Each side expands layer by layer and the smaller frontier first; the
first meeting of the two sides is the true shortest distance, because
both sides expand in increasing depth order.  One bytearray carries the
grid and both sides' marks (1 = open, 2 = reached from S, 3 = reached
from E) beside a single depth list, so a neighbour costs one indexed
byte read and no tuples, dicts or sets.  A maze with no walls at all is
answered at once with the Manhattan distance.
"""

import os

# '.' 'S' 'E' -> 1 (open); every other byte, '#' included, -> 0 (wall).
_TABLE = bytes(bytearray(1 if c in (46, 83, 69) else 0 for c in range(256)))


def _solve_maze(grid, w, s, e):
    """Bidirectional BFS on a flat (w-wide) grid padded with walls.

    grid: bytearray, 1 where open.  s, e: flat indices of S and E.
    Returns the shortest distance, or -1.
    """
    if s + 1 == e or s - 1 == e or s + w == e or s - w == e:
        return 1
    g = grid
    n = len(grid)
    dep = [0] * n
    g[s] = 2
    g[e] = 3
    fa = [s]
    fb = [e]
    da = 0
    db = 0
    while fa and fb:
        if len(fa) <= len(fb):
            da += 1
            nxt = []
            ap = nxt.append
            for u in fa:
                v = u - 1
                gv = g[v]
                if gv == 1:
                    g[v] = 2
                    dep[v] = da
                    ap(v)
                elif gv == 3:
                    return da + dep[v]
                v = u + 1
                gv = g[v]
                if gv == 1:
                    g[v] = 2
                    dep[v] = da
                    ap(v)
                elif gv == 3:
                    return da + dep[v]
                v = u - w
                gv = g[v]
                if gv == 1:
                    g[v] = 2
                    dep[v] = da
                    ap(v)
                elif gv == 3:
                    return da + dep[v]
                v = u + w
                gv = g[v]
                if gv == 1:
                    g[v] = 2
                    dep[v] = da
                    ap(v)
                elif gv == 3:
                    return da + dep[v]
            fa = nxt
        else:
            db += 1
            nxt = []
            ap = nxt.append
            for u in fb:
                v = u - 1
                gv = g[v]
                if gv == 1:
                    g[v] = 3
                    dep[v] = db
                    ap(v)
                elif gv == 2:
                    return db + dep[v]
                v = u + 1
                gv = g[v]
                if gv == 1:
                    g[v] = 3
                    dep[v] = db
                    ap(v)
                elif gv == 2:
                    return db + dep[v]
                v = u - w
                gv = g[v]
                if gv == 1:
                    g[v] = 3
                    dep[v] = db
                    ap(v)
                elif gv == 2:
                    return db + dep[v]
                v = u + w
                gv = g[v]
                if gv == 1:
                    g[v] = 3
                    dep[v] = db
                    ap(v)
                elif gv == 2:
                    return db + dep[v]
            fb = nxt
    return -1


def main():
    # The local grader's process driver stands in for the /input and
    # /output mounts with these variables (the house's own null entry
    # reads them the same way); on the server they are real mounts.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = os.listdir(in_dir)[0]
    with open(os.path.join(in_dir, name), "rb") as f:
        data = f.read()
    lines = data.split(b"\n")
    t = int(lines[0])
    pos = 1
    out = []
    ap = out.append
    for _ in range(t):
        rc = lines[pos].split(b" ")
        pos += 1
        r = int(rc[0])
        c = int(rc[1])
        w = c + 2
        grid = bytearray((r + 2) * w)
        s = -1
        e = -1
        sr = sc = er = ec = -1
        walls = 0
        for row in range(r):
            line = lines[pos]
            pos += 1
            base = (row + 1) * w + 1
            grid[base:base + c] = line.translate(_TABLE)
            walls += line.count(b"#")
            j = line.find(b"S")
            if j >= 0:
                s = base + j
                sr = row
                sc = j
            j = line.find(b"E")
            if j >= 0:
                e = base + j
                er = row
                ec = j
        if walls == 0:
            # No wall anywhere: the shortest path is the Manhattan distance.
            ap(str(abs(sr - er) + abs(sc - ec)))
        else:
            ap(str(_solve_maze(grid, w, s, e)))
    with open(os.path.join(out_dir, name.rsplit(".in", 1)[0] + ".out"),
              "wb") as f:
        f.write("\n".join(out).encode())
        f.write(b"\n")


if __name__ == "__main__":
    main()
