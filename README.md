# Minimum Vertex Cover Kernel

![Python](https://img.shields.io/badge/python-3.13-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Exact](https://img.shields.io/badge/solver-exact-orange)

Exact minimum vertex cover for batches of up to 64 undirected graphs
(N <= 40), pure Python standard library.

Sparse graphs use a memoized branch-and-bound kernel: isolated vertices
drop out, a leaf forces its neighbour into some minimum cover, and the
search branches on a maximum-degree vertex (take it, or take all its
neighbours). Dense graphs switch to the complement: a minimum vertex
cover is N minus a maximum independent set, found with a greedy-colouring
branch-and-bound maximum-clique search on the sparse complement.

Reads the single `.in` file in `MAKEFUN_INPUT_DIR` (default `/input`) and
writes one exact integer per graph to the matching `.out` file in
`MAKEFUN_OUTPUT_DIR` (default `/output`).
