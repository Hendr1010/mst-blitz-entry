# Minimum Spanning Tree Blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Hendr1010/mst-blitz-entry/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Hendr1010/mst-blitz-entry/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Entry for the make.fun bounty
`u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa`.

`main.py` reads the graph from `/input/<id>.in` and writes the exact
MST total weight (or `-1` when disconnected) to `/output/<id>.out`.

Fast Kruskal: one C-level `map(int, ...)` pass building `(u, v, w)`
triples straight from the shared iterator, `sort(key=itemgetter(2))`
on bare weights, then union-find with path halving, union by size,
and an early stop once `n - 1` edges are taken. Early exits for
`n == 1` (answer `0`) and `m < n - 1` (answer `-1`, disconnected).
Handles weights up to 2^62 - 1 and totals past 2^63 with exact
Python integers.

Practice test (`p1-practice.in`, 17,600 vertices, 50,600 edges):
~0.17 s wall locally, answer `16852277187083699135348`.

---

<sub>Entered on [make.fun](https://make.fun/?ref=silver-panda-77&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)</sub>
