# 02 · LRU cache with O(1) get and put

**Goal:** build the data structure behind browser caches and `functools.lru_cache`,
with constant-time operations.

## Design

```
 map: key ──► node            recency list (most recent first)
                              head ⇄ [c] ⇄ [a] ⇄ [b] ⇄ tail
                                                  ▲ evicted next
```

* A **dictionary** finds a key's node in O(1).
* A **doubly linked list** keeps nodes in order of use. Moving a node to the front and
  removing the tail are O(1) pointer changes.
* **Sentinel** head and tail nodes mean the code never checks for an empty list.

A plain list would make "move to front" O(n). `collections.OrderedDict` would do the
job in one line; I wrote the linked list myself to show how it works.

## Run

```bash
python demo.py     # hit rate on a skewed workload
pytest tests       # 7 tests
```

## Result: hit rate on 100,000 Zipf-distributed requests over 1,000 keys

| Capacity (% of keys) | Hit rate |
|---|---|
| 10 (1%) | 30.6% |
| 50 (5%) | 56.9% |
| 100 (10%) | 67.5% |
| 250 (25%) | 80.8% |

Because real traffic is skewed, a small cache absorbs a large share of requests, but
the returns diminish: doubling capacity from 50 to 100 adds about 11 points.

## Limitations

Not thread-safe. Values never expire by time (no TTL).
