# 03 · Route planner (Dijkstra's algorithm)

**Goal:** a small command-line tool that finds the shortest route between two cities.

## Run

```bash
python route_planner.py network.json Hamburg Munich
# Hamburg -> Hannover -> Frankfurt -> Nuremberg -> Munich (900 km)
pytest tests       # 7 tests
```

`network.json` holds approximate road distances between German cities (demo data).

## Design

* **Adjacency list** (`{node: {neighbour: km}}`): memory grows with the number of
  roads, not cities squared, which suits sparse road networks.
* **Binary heap** (`heapq`) as the priority queue: O((V + E) log V).
* **Lazy deletion:** instead of a decrease-key operation, which `heapq` does not have,
  a better distance is pushed again and stale entries are skipped when popped.
* **Input validation:** negative weights are rejected, because Dijkstra would return
  wrong answers silently. Unreachable targets raise a clear error.

## Testing

Besides hand-checked cases, one test compares Dijkstra with an exhaustive search over
all simple paths on a small graph, an independent oracle for correctness.

## Limitations

Distances only (no traffic or time). For a single target on large maps, A* with a
straight-line heuristic would explore fewer nodes.
