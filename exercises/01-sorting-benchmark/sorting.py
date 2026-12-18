"""Classic comparison sorts implemented from scratch.

Each function returns a new sorted list and leaves its input unchanged, so the
benchmark can feed identical data to every algorithm.
"""
from __future__ import annotations

from typing import List, Sequence, TypeVar

T = TypeVar("T")


def insertion_sort(items: Sequence[T]) -> List[T]:
    """O(n^2) worst/average, O(n) on nearly sorted input. Stable."""
    result = list(items)
    for i in range(1, len(result)):
        key = result[i]
        j = i - 1
        while j >= 0 and result[j] > key:
            result[j + 1] = result[j]
            j -= 1
        result[j + 1] = key
    return result


def merge_sort(items: Sequence[T]) -> List[T]:
    """O(n log n) in every case, O(n) extra memory. Stable."""
    if len(items) <= 1:
        return list(items)
    mid = len(items) // 2
    left, right = merge_sort(items[:mid]), merge_sort(items[mid:])
    merged: List[T] = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:          # '<=' keeps equal keys in order (stability)
            merged.append(left[i]); i += 1
        else:
            merged.append(right[j]); j += 1
    merged.extend(left[i:])
    merged.extend(right[j:])
    return merged


def quick_sort(items: Sequence[T]) -> List[T]:
    """Average O(n log n). Median-of-three pivot avoids the O(n^2) case on sorted input.

    Three-way partitioning handles many duplicate keys efficiently. Not stable.
    """
    if len(items) <= 1:
        return list(items)
    first, middle, last = items[0], items[len(items) // 2], items[-1]
    pivot = sorted((first, middle, last))[1]
    less = [x for x in items if x < pivot]
    equal = [x for x in items if x == pivot]
    greater = [x for x in items if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)


ALGORITHMS = {
    "insertion": insertion_sort,
    "merge": merge_sort,
    "quick": quick_sort,
}
