# Minimum Spanning Tree Blitz — solver

`main.py` (Python 3.13, stdlib only) reads the single graph file in
`/input/<id>.in` and writes the exact MST total — or `-1` when the graph
is disconnected — to `/output/<id>.out`.

Method: Kruskal. Each edge is packed into one integer,
`key = (w << 34) | (u << 17) | v` (vertices < 2**17, weights < 2**62),
so sorting plain ints orders edges by (weight, u, v). Union-find is
iterative with path halving and union by size, fully inlined. All
arithmetic is exact Python int; no floats anywhere. Loops and repeated
edges are handled; `n == 1` answers `0`.
