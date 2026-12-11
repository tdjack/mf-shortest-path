#!/usr/bin/env python3
"""Shortest Path Blitz: a grouped-source Dijkstra solver.

Fresh architecture: queries grouped by source. Each distinct source
gets exactly one Dijkstra run (binary heap, adjacency lists built
once); answers are looked up per query, -1 when unreachable. Fast
input via a single buffered read. Pure stdlib, no network, no clock
in the output path, deterministic.
"""

import heapq
import sys

INF = 10 ** 30


def dijkstra(adj, src, n):
    dist = [INF] * n
    dist[src] = 0
    heap = [(0, src)]
    while heap:
        d, u = heapq.heappop(heap)
        if d != dist[u]:
            continue
        for v, w in adj[u]:
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(heap, (nd, v))
    return dist


def solve(data):
    nums = list(map(int, data.split()))
    if not nums:
        return ""
    it = iter(nums)
    n = next(it)
    m = next(it)
    q = next(it)
    adj = [[] for _ in range(n)]
    best_edge = {}
    for _ in range(m):
        u = next(it)
        v = next(it)
        w = next(it)
        if 0 <= u < n and 0 <= v < n:
            key = (u, v)
            if key not in best_edge or w < best_edge[key]:
                best_edge[key] = w
    for (u, v), w in best_edge.items():
        adj[u].append((v, w))
    queries = [(next(it), next(it)) for _ in range(q)]
    by_source = {}
    for idx, (s, t) in enumerate(queries):
        by_source.setdefault(s, []).append((idx, t))
    out = [""] * q
    for s, items in by_source.items():
        if not (0 <= s < n):
            for idx, _ in items:
                out[idx] = "-1"
            continue
        dist = dijkstra(adj, s, n)
        for idx, t in items:
            out[idx] = str(dist[t] if 0 <= t < n and dist[t] != INF else -1)
    return "\n".join(out) + "\n"


def main():
    sys.stdout.write(solve(sys.stdin.buffer.read().decode()))


if __name__ == "__main__":
    main()
