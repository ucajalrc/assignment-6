"""
Benchmarks and compares deterministic Median of Medians and randomized Quickselect
for the k-th smallest element problem. Handles edge cases, prints individual test results,
and summarizes everything in a table for easy inclusion in your report.
"""

from median_of_medians import select
from randomized_quickselect import quickselect
import random
import time

def run_benchmark():
    # Define test arrays of various types
    test_arrays = {
        "Random": [random.randint(0, 100000) for _ in range(1000)],
        "Sorted": list(range(1000)),
        "Reverse": list(range(999, -1, -1)),
        "Duplicates": [5]*500 + [10]*500,
        "Single": [42],
        "Empty": []
    }
    k = 500  # We'll test for the median position for 1000-element arrays

    # Store results for the summary table
    results = []

    for label, arr in test_arrays.items():
        print(f"\nTesting on {label} array (size {len(arr)})")
        if len(arr) == 0:
            print("Empty array: skipping test.")
            results.append([label, len(arr), "-", "-", "-", "-"])
            continue

        # Ensure k is valid for smaller arrays
        test_k = k if k < len(arr) else len(arr)-1

        # Deterministic Median of Medians
        t1 = time.perf_counter()
        dsel = select(arr, test_k)
        t2 = time.perf_counter()

        # Randomized Quickselect
        rsel = quickselect(arr, test_k)
        t3 = time.perf_counter()

        # Output and store results
        print(f"Deterministic select result: {dsel} (Time: {t2-t1:.5f}s)")
        print(f"Randomized Quickselect result: {rsel} (Time: {t3-t2:.5f}s)")
        print(f"Results match: {dsel == rsel}")
        results.append([
            label, len(arr), f"{t2-t1:.5f}", f"{t3-t2:.5f}", dsel == rsel, dsel
        ])

    # Print summary table
    print("\n=== Benchmark Summary Table ===")
    print(f"{'Type':>10} | {'Size':>5} | {'Deterministic (s)':>17} | {'Randomized (s)':>15} | {'Same?':>6} | {'Result':>8}")
    print('-'*70)
    for row in results:
        print(f"{row[0]:>10} | {row[1]:>5} | {row[2]:>17} | {row[3]:>15} | {str(row[4]):>6} | {str(row[5]):>8}")

if __name__ == "__main__":
    run_benchmark()
