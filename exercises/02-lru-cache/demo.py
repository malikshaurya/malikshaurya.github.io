"""Empirical check: hit rate of the cache on a skewed (Zipf-like) access pattern.

Real workloads (web pages, database rows) are skewed: a few keys are requested
far more often than others. This demo shows how the hit rate grows with capacity.
"""
import random

from lru_cache import LRUCache

KEYS = 1_000
REQUESTS = 100_000


def zipf_stream(n_keys: int, n_requests: int, s: float = 1.1, seed: int = 7):
    rng = random.Random(seed)
    weights = [1 / (rank ** s) for rank in range(1, n_keys + 1)]
    return rng.choices(range(n_keys), weights=weights, k=n_requests)


if __name__ == "__main__":
    stream = zipf_stream(KEYS, REQUESTS)
    print("| Capacity (% of keys) | Hit rate |")
    print("|---|---|")
    for capacity in (10, 50, 100, 250):
        cache = LRUCache(capacity)
        for key in stream:
            if cache.get(key) is None:
                cache.put(key, f"value-{key}")
        print(f"| {capacity} ({capacity / KEYS:.0%}) | {cache.hit_rate:.1%} |")
