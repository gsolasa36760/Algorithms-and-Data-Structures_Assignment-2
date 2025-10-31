"""Performing quick sort using random pivot selection for efficiently arranging numerical datasets. Measuring execution
time and peak memory usage through the tracemalloc module for performance evaluation. Generating random, sorted, and reverse
datasets of different sizes for comparing sorting efficiency under varying conditions.
"""

# Import needed modules
import random
import time
import tracemalloc

# Defining a function to divide the array around a pivot
def partition(arr, low, high):
    pivot = arr[high]
    i = low - 1
    for j in range(low, high):
        if arr[j] <= pivot:
            i += 1
            arr[i], arr[j] = arr[j], arr[i]
    arr[i + 1], arr[high] = arr[high], arr[i + 1]
    return i + 1

# Defining a function to perform quick sort
def quick_sort(arr, low, high):
    if low < high:
        p = random.randint(low, high)
        arr[p], arr[high] = arr[high], arr[p]
        q = partition(arr, low, high)
        quick_sort(arr, low, q - 1)
        quick_sort(arr, q + 1, high)

# Defining a function to check speed and memory usage
def benchmark_quick_sort(data):
    arr = list(data)
    tracemalloc.start()
    start_time = time.perf_counter()
    quick_sort(arr, 0, len(arr) - 1)
    end_time = time.perf_counter()
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return end_time - start_time, peak / 1024.0

# Defining a function to make sample datasets
def create_datasets(size, seed=100):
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
            time_taken, mem_used = benchmark_quick_sort(data)
            print(f"{n:8d} {name:>10} {time_taken:12.6f} {mem_used:14.2f}")

# Calling the main function
if __name__ == "__main__":
    main()
