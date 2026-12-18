import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from lru_cache import LRUCache  # noqa: E402


def test_get_missing_returns_default():
    cache = LRUCache(2)
    assert cache.get("x") is None
    assert cache.get("x", 0) == 0


def test_evicts_least_recently_used():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.get("a")            # 'b' is now least recently used
    cache.put("c", 3)
    assert "b" not in cache
    assert list(cache.keys()) == ["c", "a"]


def test_update_existing_key_refreshes_recency():
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    cache.put("a", 10)
    cache.put("c", 3)
    assert cache.get("a") == 10
    assert "b" not in cache
    assert len(cache) == 2


def test_hit_rate():
    cache = LRUCache(1)
    cache.put(1, "one")
    cache.get(1)
    cache.get(2)
    assert cache.hit_rate == 0.5


@pytest.mark.parametrize("capacity", [0, -1])
def test_invalid_capacity(capacity):
    with pytest.raises(ValueError):
        LRUCache(capacity)


def test_capacity_never_exceeded():
    cache = LRUCache(3)
    for i in range(100):
        cache.put(i, i)
        assert len(cache) <= 3
    assert list(cache.keys()) == [99, 98, 97]
