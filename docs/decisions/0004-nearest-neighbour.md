# 0004 - Nearest-neighbour route sequencing

## Status
Accepted

## Decision
Order stops with a greedy nearest-neighbour heuristic over haversine distances
rather than solving TSP exactly.

## Consequences
O(n^2) and fast; not optimal but good for last-mile runs. A 2-opt pass can be
added later behind the same interface.
