"""A least-recently-used (LRU) cache with O(1) get and put.

Design: a hash map gives O(1) lookup of a key's node; a doubly linked list keeps
nodes in recency order so the least recently used entry (the tail) can be
evicted in O(1). Sentinel head/tail nodes remove all edge cases for empty lists.
"""
from __future__ import annotations

from dataclasses import dataclass, field
from typing import Any, Dict, Hashable, Optional


@dataclass
class _Node:
    key: Hashable = None
    value: Any = None
    prev: Optional["_Node"] = field(default=None, repr=False)
    next: Optional["_Node"] = field(default=None, repr=False)


class LRUCache:
    def __init__(self, capacity: int) -> None:
        if capacity <= 0:
            raise ValueError("capacity must be a positive integer")
        self.capacity = capacity
        self._map: Dict[Hashable, _Node] = {}
        self._head, self._tail = _Node(), _Node()     # sentinels
        self._head.next, self._tail.prev = self._tail, self._head
        self.hits = self.misses = 0

    # -- linked-list helpers (all O(1)) --
    def _unlink(self, node: _Node) -> None:
        node.prev.next, node.next.prev = node.next, node.prev

    def _push_front(self, node: _Node) -> None:
        node.prev, node.next = self._head, self._head.next
        self._head.next.prev = node
        self._head.next = node

    # -- public API --
    def get(self, key: Hashable, default: Any = None) -> Any:
        node = self._map.get(key)
        if node is None:
            self.misses += 1
            return default
        self.hits += 1
        self._unlink(node)
        self._push_front(node)            # mark as most recently used
        return node.value

    def put(self, key: Hashable, value: Any) -> None:
        node = self._map.get(key)
        if node is not None:
            node.value = value
            self._unlink(node)
            self._push_front(node)
            return
        if len(self._map) == self.capacity:
            lru = self._tail.prev          # least recently used
            self._unlink(lru)
            del self._map[lru.key]
        node = _Node(key, value)
        self._map[key] = node
        self._push_front(node)

    def __len__(self) -> int:
        return len(self._map)

    def __contains__(self, key: Hashable) -> bool:   # does not affect recency
        return key in self._map

    def keys(self):
        """Keys from most to least recently used."""
        node = self._head.next
        while node is not self._tail:
            yield node.key
            node = node.next

    @property
    def hit_rate(self) -> float:
        total = self.hits + self.misses
        return self.hits / total if total else 0.0
