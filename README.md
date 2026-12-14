# Minimum Vertex Cover: Fast Exact Graph Kernel

Exact minimum vertex cover for batches of up to 64 graphs of up to 40
vertices, written for the make.fun bounty
https://make.fun/bounty/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd

![bounty](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd.svg)
![rank](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/freysiatiara/minimum-vertex-cover-20261214/rank.svg)
![reward](https://make.fun/badge/u-bryanphan-minimum-vertex-cover-fast-exact-graph-b785c0fd/freysiatiara/minimum-vertex-cover-20261214/reward.svg)

## Approach

Minimum vertex cover = N - maximum independent set. Each graph is split
into connected components over adjacency bitmasks (duplicate edges fold
away in the OR). Sparse or irregular components use leaf reduction plus
branching on a maximum-degree vertex; denser or regular components use
bitset branch and bound for a maximum clique of the complement graph,
pruned by a greedy colouring bound and seeded by a greedy independent
set. The program reads the single batch file in the input directory and
writes one answer per line to the matching output file.

Run as `python3 -P -s main.py` (Python 3.13, standard library only).
