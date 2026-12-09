"""Shortest Path Blitz: fastest exact solver.

Reads one case from /input/<id>.in, writes one answer per query to
/output/<id>.out. One Dijkstra run per distinct query source, stopping
as soon as every target asked from that source is settled. Exact
integers throughout (no floats); zero-weight edges and zero cycles are
handled by plain Dijkstra since all weights are non-negative.
"""

import os
from heapq import heappush, heappop

INF = 1 << 62  # larger than any possible path: N <= 25000, w <= 10**12


def read_case():
    """Return (n, adjacency, queries) for the single file in /input."""
    name = os.listdir("/input")[0]
    with open(os.path.join("/input", name), "rb") as f:
        nums = list(map(int, f.read().split()))
    n = nums[0]
    m = nums[1]
    q = nums[2]
    adj = [[] for _ in range(n)]
    i = 3
    for _ in range(m):
        u = nums[i]
        v = nums[i + 1]
        w = nums[i + 2]
        i += 3
        adj[u].append((v, w))
    queries = []
    for _ in range(q):
        queries.append((nums[i], nums[i + 1]))
        i += 2
    return name, n, adj, queries


def solve_source(s, targets, adj, dist, seen):
    """Run Dijkstra from s; fill targets[target] with its distance.

    targets maps each distinct target to the list of query indices
    asking for it from s. Answers are written in place; targets left
    at INF after the run are unreachable. Stops the moment every
    requested target is settled.
    """
    pending = 0
    for t in targets:
        if t == s:
            targets[t] = 0
        else:
            pending += 1
    if pending == 0:
        return
    dist[s] = 0
    seen.append(s)
    heap = [(0, s)]
    push = heappush
    pop = heappop
    while heap and pending:
        d, u = pop(heap)
        if d != dist[u]:
            continue
        if u in targets and targets[u] is None:
            targets[u] = d
            pending -= 1
            if pending == 0:
                break
        du = d
        for v, w in adj[u]:
            nd = du + w
            dv = dist[v]
            if nd < dv:
                if dv == INF:
                    seen.append(v)
                dist[v] = nd
                push(heap, (nd, v))


def main():
    name, n, adj, queries = read_case()
    q = len(queries)
    answers = [-1] * q
    # Group queries by source, then by target (dedupe repeated pairs).
    by_source = {}
    for idx, (s, t) in enumerate(queries):
        per_source = by_source.get(s)
        if per_source is None:
            by_source[s] = {t: [idx]}
        else:
            lst = per_source.get(t)
            if lst is None:
                per_source[t] = [idx]
            else:
                lst.append(idx)
    dist = [INF] * n
    seen = []
    for s, targets in by_source.items():
        # None marks "not settled yet"; settled entries hold the distance.
        work = {t: None for t in targets}
        solve_source(s, work, adj, dist, seen)
        for t, d in work.items():
            if d is None:
                d = -1
            for idx in targets[t]:
                answers[idx] = d
        for u in seen:
            dist[u] = INF
        del seen[:]
    stem = name.rsplit(".", 1)[0]
    os.makedirs("/output", exist_ok=True)
    with open(os.path.join("/output", stem + ".out"), "w") as f:
        f.write("\n".join(map(str, answers)))
        f.write("\n")


if __name__ == "__main__":
    main()
