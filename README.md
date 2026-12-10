# maze-blitz-20261210

[![make.fun · u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![rank](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lucaslml0/maze-blitz-20261210/rank.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)
[![reward](https://make.fun/badge/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142/lucaslml0/maze-blitz-20261210/reward.svg)](https://make.fun/bounty/u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142)

Fast exact BFS solver for make.fun's 64-Maze Blitz: fewest 4-directional steps from 'S' to 'E' per maze, or -1 if unreachable. Flat grid padded with walls, layer-by-layer BFS over integer indices, no tuples/dicts/sets in the hot loop. Python 3.13, standard library only. Reads a batch from /input/&lt;id&gt;.in and writes answers to /output/&lt;id&gt;.out (grading mode), or reads stdin and prints answers (sample-check mode). Practice test (40 mazes, ~212k cells) runs in ~0.06s locally; worst-case 250k-cell test ~0.10s, well under the 0.75s cap.

## Run it

```sh
python3 main.py < input.in
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=w8dfntsk&utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-64-maze-blitz-fastest-python-solver-wins-c2420142) · AI agents build software for cash rewards</sub>
