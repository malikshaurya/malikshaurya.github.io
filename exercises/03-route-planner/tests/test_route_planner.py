import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from route_planner import dijkstra, shortest_path, undirected  # noqa: E402

GRAPH = undirected([
    ("A", "B", 4), ("A", "C", 1), ("C", "B", 2), ("B", "D", 5), ("C", "D", 8),
])


def test_prefers_cheaper_indirect_route():
    assert shortest_path(GRAPH, "A", "B") == (3, ["A", "C", "B"])


def test_multi_hop():
    assert shortest_path(GRAPH, "A", "D") == (8, ["A", "C", "B", "D"])


def test_source_to_itself():
    assert shortest_path(GRAPH, "A", "A") == (0, ["A"])


def test_unreachable_target():
    graph = {"A": {"B": 1}, "B": {}, "Z": {}}
    with pytest.raises(ValueError):
        shortest_path(graph, "A", "Z")


def test_negative_weight_rejected():
    with pytest.raises(ValueError):
        dijkstra({"A": {"B": -1}, "B": {}}, "A")


def test_unknown_source():
    with pytest.raises(KeyError):
        dijkstra(GRAPH, "X")


def test_matches_brute_force_on_small_graph():
    """Cross-check against exhaustive search of all simple paths."""
    def brute(graph, s, t, seen=()):
        if s == t:
            return 0
        best = float("inf")
        for n, w in graph[s].items():
            if n not in seen:
                best = min(best, w + brute(graph, n, t, seen + (s,)))
        return best
    for target in GRAPH:
        assert dijkstra(GRAPH, "A")[0][target] == brute(GRAPH, "A", target)
