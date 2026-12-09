# Shortest Path Blitz: Fastest Solver Wins

[![Bounty](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Rank](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ahmed1813544/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/rank.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)
[![Reward](https://make.fun/badge/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/ahmed1813544/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6/reward.svg)](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6)

Entry for the [make.fun bounty](https://make.fun/bounty/u-hamsyh-shortest-path-blitz-fastest-solver-wins-2c8a95d6): the fastest exact single-source shortest path solver in Python 3.13 (standard library only, no network).

## How it works

`main.py` reads one case from `/input/<id>.in` and writes one answer per
query to `/output/<id>.out`. For each query `(s, t)` it writes the least
total weight of a directed path from `s` to `t`, or `-1` when `t` is
unreachable.

- **One Dijkstra run per distinct query source**, reusing the result for
  every query from that source, with repeated query pairs answered from
  the same run.
- **Early stop**: each search ends as soon as every target asked from
  that source is settled — it never explores past the last target.
- **Exact integers** throughout (no floats), so answers past 2^53 stay
  exact. Zero-weight edges and zero cycles are handled by plain Dijkstra
  since all weights are non-negative.
- **Fast parsing** with a single `map(int, data.split())` pass, and a
  flat distance array that is reset only over the nodes each search
  touched, so many-source cases pay no per-source O(N) setup.
- `s == t` answers `0` immediately; parallel edges, self-loops and
  unreachable targets are all handled.

## Testing

Verified byte-identical against all 4 public examples in the kit
(`ex1-brief`, `ex2-edges`, `ex3-single`, `p1-practice`), twice each,
and against a 25,000-node / 60,000-edge / 50,000-query synthetic case
checked with an independent Dijkstra implementation. The practice test
runs in ~0.17 s locally (cap 1.6 s); the max-size synthetic case in
~0.42 s (cap 1.65 s).
