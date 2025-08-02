"""
Deterministic Median of Medians selection for k-th smallest.
Always O(n) time. Good for worst-case scenarios.
"""

def partition(arr, pivot):
    # Split arr into elements <, ==, and > the pivot
    low = [x for x in arr if x < pivot]
    high = [x for x in arr if x > pivot]
    equal = [x for x in arr if x == pivot]
    return low, equal, high

def select(arr, k):
    """
    Returns the k-th smallest element (0-based) in arr using Median of Medians.
    Handles arrays with duplicates.
    """
    if len(arr) <= 5:
        # For tiny arrays, just sort and return the k-th element
        return sorted(arr)[k]
    # Step 1: Split into groups of 5 and get their medians
    groups = [arr[i:i+5] for i in range(0, len(arr), 5)]
    medians = [sorted(group)[len(group)//2] for group in groups]
    # Step 2: Find the median of medians (recursive call)
    mom = select(medians, len(medians)//2)
    # Step 3: Partition arr with the selected pivot
    low, equal, high = partition(arr, mom)
    if k < len(low):
        return select(low, k)
    elif k < len(low) + len(equal):
        return mom
    else:
        return select(high, k - len(low) - len(equal))

# --- Uncomment to run a demo ---
# if __name__ == "__main__":
    # arr = [10, 3, 5, 2, 8, 6, 1, 4, 9, 7]
    # k = 4
    # print(f"Array: {arr}")
    # result = select(arr, k)
    # print(f"{k+1}-th smallest element (Median of Medians): {result}")