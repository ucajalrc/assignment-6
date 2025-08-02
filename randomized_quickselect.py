"""
randomized_quickselect.py
Randomized Quickselect to find the k-th smallest element in expected O(n) time.
"""
import random

def partition(arr, pivot):
    low = [x for x in arr if x < pivot]
    high = [x for x in arr if x > pivot]
    equal = [x for x in arr if x == pivot]
    return low, equal, high

def quickselect(arr, k):
    """
    Returns the k-th smallest element (0-based index) in arr using randomized Quickselect.
    """
    if len(arr) == 1:
        return arr[0]
    pivot = random.choice(arr)
    low, equal, high = partition(arr, pivot)
    if k < len(low):
        return quickselect(low, k)
    elif k < len(low) + len(equal):
        return pivot
    else:
        return quickselect(high, k - len(low) - len(equal))

# --- Uncomment to run a demo ---
# if __name__ == "__main__":
#     arr = [10, 3, 5, 2, 8, 6, 1, 4, 9, 7]
#     k = 4
#     print(f"Array: {arr}")
#     result = quickselect(arr, k)
#     print(f"{k+1}-th smallest element (Randomized Quickselect): {result}")