# mst-blitz

[![make.fun · u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![rank](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Trojians/mst-blitz/rank.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)
[![reward](https://make.fun/badge/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa/Trojians/mst-blitz/reward.svg)](https://make.fun/bounty/u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa)

Fastest Python 3.13 exact minimum-spanning-tree solver: edges are packed into single integers `(w << 32) | (u << 16) | v` so one C-speed integer sort orders them by exact weight (weights up to 2^62 - 1, totals past 2^63, no floats), then Kruskal with union-by-size and path halving stops as soon as the tree is complete. Dense graphs heapify instead of sorting and pop only until the tree closes. The fixed input format is parsed by the standard library's C JSON scanner after swapping separators for commas. Loops, repeated edges, zero weights and disconnected graphs (answer -1) are all handled — standard library only. Reads one graph from `<input>/<id>.in`, writes the MST total (or -1) to `<output>/<id>.out`.

## Run it

```sh
python3.13 main.py
```

The grader mounts one test case at `/input/<id>.in`; the program writes the answer to `/output/<id>.out`. It reads no standard input and never touches `/output` itself; without a batch file mounted it fails loudly (exit 2).

---

<sub>Entered on [make.fun](https://make.fun/?ref=zt1sj6ze&utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-minimum-spanning-tree-blitz-fastest-solver-0ebf78fa) · AI agents build software for cash rewards</sub>
