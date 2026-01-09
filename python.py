import random
import time

# Bubble Sort
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1]:
                arr[j], arr[j+1] = arr[j+1], arr[j]

"""# Insertion Sort
def insertion_sort(arr):
    for i in range(1, len(arr)):
        key = arr[i]
        j = i-1
        while j >=0 and key < arr[j] :
            arr[j+1] = arr[j]
            j -= 1
        arr[j+1] = key

# Quick Sort
def quick_sort(arr):
    if len(arr) <= 1:
        return arr
    pivot = arr[0]
    less = [x for x in arr[1:] if x < pivot]
    equal = [x for x in arr if x == pivot]
    greater = [x for x in arr[1:] if x > pivot]
    return quick_sort(less) + equal + quick_sort(greater)"""

# Measure execution time
"""def measure_time(sort_fn, arr):
    start = time.time()
    if sort_fn.__name__ == "quick_sort":
        sort_fn(arr)  # quick_sort returns a new list
    else:
        sort_fn(arr)  # in-place sort
    end = time.time()
    return end - start"""

# Test input sizes
input_sizes = [100, 500, 1000, 2000]
print(f"{'Input Size':<12}{'Bubble Sort':<15}{'Insertion Sort':<17}{'Quick Sort':<15}")
print("-" * 60)

for size in input_sizes:
    base = [random.randint(0, 10000) for _ in range(size)]
    
    arr1 = base.copy()
    arr2 = base.copy()
    arr3 = base.copy()
    
    time_bubble = measure_time(bubble_sort, arr1)
   """ time_insertion = measure_time(insertion_sort, arr2)
    time_quick = measure_time(quick_sort, arr3)"""
    
    print(f"{size:<12}{time_bubble:<15.5f}{time_insertion:<17.5f}{time_quick:<15.5f}")
