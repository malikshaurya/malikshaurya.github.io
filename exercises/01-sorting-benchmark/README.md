# 01 · Sorting algorithms and benchmark

**Goal:** implement three classic sorts, prove they are correct, and check whether
measured running times follow the textbook complexity.

| Algorithm | Best | Average | Worst | Extra memory | Stable |
|---|---|---|---|---|---|
| Insertion sort | O(n) | O(n²) | O(n²) | O(1) | Yes |
| Merge sort | O(n log n) | O(n log n) | O(n log n) | O(n) | Yes |
| Quick sort (median of three, 3-way) | O(n log n) | O(n log n) | O(n²) | O(n) here | No |

## Run

```bash
python benchmark.py        # prints a Markdown table of timings
pytest tests               # 29 tests
```

## Results (best of 5 runs, milliseconds, measured on my PC)

| Algorithm | Input | n=100 | n=1,000 | n=5,000 |
|---|---|---|---|---|
| insertion | random | 0.19 | 14.39 | 415.33 |
| merge | random | 0.11 | 1.50 | 9.07 |
| quick | random | 0.09 | 1.29 | 7.62 |
| built-in sorted | random | 0.00 | 0.08 | 0.66 |
| insertion | sorted | 0.01 | 0.10 | 0.55 |
| merge | sorted | 0.11 | 1.06 | 5.99 |
| quick | sorted | 0.07 | 0.91 | 5.55 |
| built-in sorted | sorted | 0.00 | 0.00 | 0.02 |

## What the numbers show

* **Insertion sort is quadratic on random data.** Going from n=1,000 to n=5,000 (5×)
  costs about 29× more time, close to the 25× that O(n²) predicts.
* **Merge and quick sort grow as n log n.** The same 5× step costs about 6×.
* **Insertion sort wins on already-sorted input**, because its inner loop never runs.
  This is why hybrid sorts such as Timsort use it for short runs.
* **The median-of-three pivot works.** A naive first-element pivot would be O(n²) on
  sorted input; here quick sort on sorted data is as fast as merge sort.
* **The built-in `sorted()` is more than 10× faster still**, because it is Timsort
  written in C. My versions are for understanding, not for production use.

## Limitations

Timings depend on the machine; only the ratios are meaningful. Quick sort here builds
new lists rather than partitioning in place, which is clearer but uses O(n) memory.
