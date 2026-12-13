"""Minimum Spanning Tree Blitz: fastest exact MST solver, Python 3.13,
standard library only.

Reads one graph from <input>/<id>.in (the only file in <input>) and
writes one line -- the exact MST total weight, or -1 when the graph is
not connected -- to <output>/<id>.out, where <input> and <output> are
MAKEFUN_INPUT_DIR / MAKEFUN_OUTPUT_DIR when the harness sets them (the
process driver's stand-ins for the mounts; the docker sandbox sets the
same vars) and /input / /output otherwise.  Standard input is closed
and standard output is not read, so this program does file I/O only;
it fails loudly (exit 2) when no batch file is mounted instead of
blocking on stdin.

Method.  Kruskal over edges packed into single integers
(w << 32) | (u << 16) | v: vertices fit in 16 bits (n <= 50,000), so
one C-speed integer sort orders every edge by exact weight (w < 2^62,
no float anywhere, totals past 2^63 stay exact), and the union-find
loop unpacks endpoints with shifts.  Union is by size with path
halving, so a long chain whose weights rise along the path cannot
degenerate the find walks.  The scan stops the moment n - 1 edges are
taken; running out of edges first means the graph is disconnected.
Loops (u == v) find the same root at both ends and are never taken.

When edges vastly outnumber vertices (a dense graph needs only n - 1
of them), the packed list is heapified instead of sorted and edges
are popped lightest-first until the tree is complete, so the bulk of
the list is never ordered at all.  Otherwise a full sort is cheaper
than m heap pops.

Parsing is the other half of the cost at 100,000 edges.  The input
format is fixed (plain decimal integers, one space between numbers,
LF line ends), so the bytes become a JSON array by swapping the two
separator bytes for commas, and the standard library's C JSON scanner
(_json.make_scanner, the same scanner json.loads uses, without the
json package's import cost) reads every integer exactly.  Any
surprise in that path falls back to map(int, data.split()).

The output file is written mode 0644; /output itself is never
chmod'ed.
"""

import gc
import os
import sys


def _parse(data):
    """Whole input file as bytes -> flat list of ints [n, m, u, v, w, ...]."""
    try:
        from _json import make_scanner

        class _Ctx:
            pass

        ctx = _Ctx()
        ctx.object_hook = None
        ctx.object_pairs_hook = None
        ctx.parse_int = int
        ctx.parse_float = float
        ctx.parse_constant = float
        ctx.strict = True
        ctx.memo = {}
        text = data.rstrip().replace(b"\n", b",").replace(b" ", b",")
        return make_scanner(ctx)("[" + text.decode() + "]", 0)[0]
    except Exception:
        return list(map(int, data.split()))


def solve(data):
    """data: the whole input file as bytes.  Returns the answer text."""
    if not data.strip():
        return ""
    # Header first: a graph with fewer than n - 1 edges, or a single
    # vertex, is settled without parsing the edge list at all.
    nl = data.find(b"\n")
    head = data if nl < 0 else data[:nl]
    parts = head.split()
    n = int(parts[0])
    m = int(parts[1]) if len(parts) > 1 else 0
    if n <= 1:
        return "0\n"
    if m < n - 1:
        return "-1\n"
    nums = _parse(data)
    edges = [(w << 32) | (u << 16) | v
             for u, v, w in zip(nums[2::3], nums[3::3], nums[4::3])]
    del nums
    parent = list(range(n))
    size = [1] * n
    total = 0
    taken = 0
    need = n - 1
    if m > 6 * n:
        # Dense: heapify (linear, in C) and pop only until the tree
        # is complete instead of sorting every edge.
        from heapq import heapify, heappop

        heapify(edges)
        while edges:
            e = heappop(edges)
            u = (e >> 16) & 65535
            v = e & 65535
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
    else:
        edges.sort()
        for e in edges:
            u = (e >> 16) & 65535
            v = e & 65535
            while parent[u] != u:
                parent[u] = parent[parent[u]]
                u = parent[u]
            while parent[v] != v:
                parent[v] = parent[parent[v]]
                v = parent[v]
            if u != v:
                if size[u] < size[v]:
                    u, v = v, u
                parent[v] = u
                size[u] += size[v]
                total += e >> 32
                taken += 1
                if taken == need:
                    break
    return (str(total) if taken == need else "-1") + "\n"


def main(argv=None):
    gc.disable()
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR") or "/input"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    if os.path.isfile(in_dir):
        in_path = in_dir
    else:
        try:
            names = os.listdir(in_dir)
        except OSError:
            names = []
        picked = None
        for name in names:
            if name.endswith(".in"):
                picked = name
                break
        if picked is None and len(names) == 1:
            picked = names[0]
        if picked is None:
            sys.stderr.write("mst-blitz: no batch file in %s\n" % in_dir)
            return 2
        in_path = os.path.join(in_dir, picked)
    with open(in_path, "rb") as fh:
        data = fh.read()
    out_text = solve(data)
    base = os.path.basename(in_path)
    if base.endswith(".in"):
        base = base[:-3]
    try:
        os.makedirs(out_dir, exist_ok=True)
    except OSError:
        pass
    out_path = os.path.join(out_dir, base + ".out")
    with open(out_path, "wb") as fh:
        fh.write(out_text.encode("ascii"))
    try:
        os.chmod(out_path, 0o644)
    except OSError:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main())
