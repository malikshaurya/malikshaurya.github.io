import random
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sorting import ALGORITHMS  # noqa: E402

CASES = [
    [],
    [1],
    [2, 1],
    [5, 3, 5, 1, 3],                 # duplicates
    list(range(50)),                 # already sorted
    list(range(50, 0, -1)),          # reverse sorted
    [-3, 0, -1, 7, 2],               # negatives
]


@pytest.mark.parametrize("name", ALGORITHMS)
@pytest.mark.parametrize("data", CASES)
def test_matches_builtin(name, data):
    assert ALGORITHMS[name](data) == sorted(data)


@pytest.mark.parametrize("name", ALGORITHMS)
def test_random_property(name):
    rng = random.Random(0)
    for _ in range(200):
        data = [rng.randint(-100, 100) for _ in range(rng.randint(0, 60))]
        assert ALGORITHMS[name](data) == sorted(data)


@pytest.mark.parametrize("name", ALGORITHMS)
def test_input_not_mutated(name):
    data = [3, 1, 2]
    ALGORITHMS[name](data)
    assert data == [3, 1, 2]


@pytest.mark.parametrize("name", ["insertion", "merge"])
def test_stable(name):
    class Key:
        def __init__(self, k, label):
            self.k, self.label = k, label
        def __lt__(self, other): return self.k < other.k
        def __le__(self, other): return self.k <= other.k
        def __gt__(self, other): return self.k > other.k
    data = [Key(1, "a"), Key(0, "b"), Key(1, "c"), Key(0, "d")]
    assert [x.label for x in ALGORITHMS[name](data)] == ["b", "d", "a", "c"]
