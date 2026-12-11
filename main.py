# Minimum Spanning Tree Blitz — fastest exact solver.
# Kruskal over one packed integer key per edge: key = (w << 34) | (u << 17) | v.
# Vertices are < 50000 < 2**17 and weights < 2**62, so the key orders edges
# exactly by (weight, u, v) while sorting plain ints instead of tuples.
# Union-find is iterative with path halving and union by size, all inlined.
# Reads the single /input/<id>.in file, writes the MST total (or -1)
# to /output/<id>.out. Exact Python ints throughout; no floats.

import os
from itertools import repeat
from operator import lshift, or_


def main():
    # The process driver hands the mounts over as env vars; the docker
    # sandbox mounts them literally at /input and /output. Same pattern
    # as the house null entry.
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    in_name = os.listdir(in_dir)[0]
    with open(in_dir + "/" + in_name, "rb") as f:
        data = f.read()
    out_path = out_dir + "/" + in_name[:-3] + ".out"
    nums = list(map(int, data.split()))
    n = nums[0]
    m = nums[1]
    if n == 1:
        with open(out_path, "wb") as f:
            f.write(b"0\n")
        return
    if m == 0:
        with open(out_path, "wb") as f:
            f.write(b"-1\n")
        return
    # Pack (w, u, v) triples into single ints with C-level map calls, then
    # sort the ints: far cheaper than sorting 3-tuples.
    keys = sorted(
        map(
            or_,
            map(
                or_,
                map(lshift, nums[4::3], repeat(34)),
                map(lshift, nums[2::3], repeat(17)),
            ),
            nums[3::3],
        )
    )
    par = list(range(n))
    sz = [1] * n
    total = 0
    taken = 0
    need = n - 1
    for k in keys:
        w = k >> 34
        u = (k >> 17) & 131071
        v = k & 131071
        if u == v:
            continue
        while par[u] != u:
            par[u] = par[par[u]]
            u = par[u]
        ru = u
        while par[v] != v:
            par[v] = par[par[v]]
            v = par[v]
        rv = v
        if ru != rv:
            if sz[ru] < sz[rv]:
                ru, rv = rv, ru
            par[rv] = ru
            sz[ru] += sz[rv]
            total += w
            taken += 1
            if taken == need:
                break
    ans = total if taken == need else -1
    with open(out_path, "wb") as f:
        f.write(str(ans).encode() + b"\n")


main()
