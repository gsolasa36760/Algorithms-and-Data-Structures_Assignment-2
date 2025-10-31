"""Performing merge sort by recursively dividing datasets into halves and merging sorted parts for efficient arrangement.
Measuring execution time and peak memory usage through the tracemalloc module for evaluating performance. Generating random,
sorted, and reverse datasets of varying sizes for comparing sorting efficiency across different input conditions.
"""

# Import needed modules
import time
import random
import tracemalloc

# Defining a function to perform merge sort
def merge_sort(arr):
    if len(arr) <= 1:
        return arr
    mid = len(arr) // 2
    left = merge_sort(arr[:mid])
    right = merge_sort(arr[mid:])
    return merge(left, right)

# Defining a function to join two sorted parts
def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result

# Defining a function to check speed and memory usage
def benchmark_merge_sort(data):
    tracemalloc.start()
    start_time = time.perf_counter()
    merge_sort(list(data))
    end_time = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return end_time - start_time, peak / 1024.0

# Defining a function to make sample datasets
def create_datasets(size, seed=200):
    random.seed(seed)
    base = [random.randint(0, 10**6) for _ in range(size)]
    return {
        "Random": list(base),
        "Sorted": sorted(base),
        "Reverse": sorted(base, reverse=True)
    }

# Defining a function to run and show results
def main():
    sizes = [5000, 20000]
    print(f"{'Size':>8} {'Dataset':>10} {'Time (s)':>12} {'Memory (KB)':>14}")
    print("-" * 48)
    for n in sizes:
        datasets = create_datasets(n, seed=n)
        for name, data in datasets.items():
            time_taken, mem_used = benchmark_merge_sort(data)
            print(f"{n:8d} {name:>10} {time_taken:12.6f} {mem_used:14.2f}")

# Calling the main function
if __name__ == "__main__":
    main()
