import random
import time
from sorting import bubble_sort

for size in [100, 1000, 3000]:
    data = [random.randint(1, 10000) for _ in range(size)]

    start = time.perf_counter()
    bubble_sort(data)
    bubble_time = time.perf_counter() - start

    start = time.perf_counter()
    sorted(data)
    builtin_time = time.perf_counter() - start

    print(size, "items: bubble", round(bubble_time, 4), "s | built-in", round(builtin_time, 4), "s")