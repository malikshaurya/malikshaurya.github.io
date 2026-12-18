"""Shortest routes on a weighted graph with Dijkstra's algorithm.

The graph is an adjacency list: {node: {neighbour: distance}}. A binary heap
(heapq) gives O((V + E) log V) running time. Weights must be non-negative,
which is checked up front because Dijkstra silently returns wrong answers
otherwise.
"""
from __future__ import annotations

import heapq
import json
import sys
from typing import Dict, Hashable, List, Optional, Tuple

Graph = Dict[Hashable, Dict[Hashable, float]]


def validate(graph: Graph) -> None:
    for node, edges in graph.items():
        for neighbour, weight in edges.items():
            if weight < 0:
                raise ValueError(f"negative weight on edge {node}->{neighbour}")


def dijkstra(graph: Graph, source: Hashable) -> Tuple[Dict, Dict]:
    """Return (distance, previous) maps for every node reachable from source."""
    validate(graph)
    if source not in graph:
        raise KeyError(f"unknown node: {source}")
    dist = {source: 0.0}
    prev: Dict[Hashable, Optional[Hashable]] = {source: None}
    heap = [(0.0, source)]
    visited = set()
    while heap:
        d, node = heapq.heappop(heap)
        if node in visited:            # stale heap entry, skip (lazy deletion)
            continue
        visited.add(node)
        for neighbour, weight in graph.get(node, {}).items():
            candidate = d + weight
            if candidate < dist.get(neighbour, float("inf")):
                dist[neighbour] = candidate
                prev[neighbour] = node
                heapq.heappush(heap, (candidate, neighbour))
    return dist, prev


def shortest_path(graph: Graph, source: Hashable, target: Hashable) -> Tuple[float, List]:
    """Return (total distance, path). Raises ValueError if target is unreachable."""
    dist, prev = dijkstra(graph, source)
    if target not in dist:
        raise ValueError(f"no route from {source} to {target}")
    path, node = [], target
    while node is not None:
        path.append(node)
        node = prev[node]
    return dist[target], path[::-1]


def undirected(edges: List[Tuple[str, str, float]]) -> Graph:
    graph: Graph = {}
    for a, b, w in edges:
        graph.setdefault(a, {})[b] = w
        graph.setdefault(b, {})[a] = w
    return graph


if __name__ == "__main__":
    # Usage: python route_planner.py network.json FROM TO
    if len(sys.argv) != 4:
        sys.exit("usage: python route_planner.py <network.json> <from> <to>")
    with open(sys.argv[1], encoding="utf-8") as fh:
        network = undirected([tuple(e) for e in json.load(fh)["edges"]])
    total, route = shortest_path(network, sys.argv[2], sys.argv[3])
    print(" -> ".join(route), f"({total:g} km)")
