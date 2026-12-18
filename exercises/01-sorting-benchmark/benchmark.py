"""Measure how running time grows with input size for each sorting algorithm.

Usage:  python benchmark.py            (prints a Markdown table)
Method: best of 5 runs per (algorithm, size, input shape) with a fixed random
seed, so results are reproducible and less sensitive to background noise.
"""
from __future__ import annotations

import random
import timeit

from sorting import ALGORITHMS

SIZES = [100, 1_000, 5_000]
SHAPES = {
    "random": lambda n: random.Random(42).sample(range(n * 10), n),
    "sorted": lambda n: list(range(n)),
}


def best_time_ms(func, data, repeats: int = 5) -> float:
    timer = timeit.Timer(lambda: func(data))
    return min(timer.repeat(repeat=repeats, number=1)) * 1000


def main() -> None:
    print("| Algorithm | Input | " + " | ".join(f"n={n:,}" for n in SIZES) + " |")
    print("|---|---|" + "---|" * len(SIZES))
    for shape_name, make in SHAPES.items():
        for name, func in list(ALGORITHMS.items()) + [("built-in sorted", sorted)]:
            row = [f"{best_time_ms(func, make(n)):.2f}" for n in SIZES]
            print(f"| {name} | {shape_name} | " + " | ".join(row) + " |")


if __name__ == "__main__":
    main()
