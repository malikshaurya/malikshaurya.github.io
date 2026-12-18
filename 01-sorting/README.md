# Bubble Sort & Benchmark

I wrote a bubble sort in Python. It walks through a list and swaps
neighbouring numbers that are in the wrong order, until the list is sorted.

## How to run
- `py sorting.py` – the sorting function
- `py -m pytest` – runs my 3 tests (all pass)
- `py benchmark.py` – times my sort against Python's built-in sorted()

## My results
| Items | Bubble sort | Built-in sorted() |
|-------|-------------|-------------------|
| 100   | 0.0008 s    | 0.0000 s          |
| 1,000 | 0.0819 s    | 0.0001 s          |
| 3,000 | 0.7626 s    | 0.0004 s          |

## What I learned
When the list got 3 times bigger, bubble sort took about 9 times longer.
This is because it compares every number with every other number, so its
time grows with the square of the list size, called O(n²).
Python's built-in sort uses a faster method, so it stays almost instant.
