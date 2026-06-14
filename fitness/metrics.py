# fitness/metrics.py

"""
Efficiency metrics for evolved sorting algorithms.

Tracks:
- Comparisons
- Swaps
- Total operations

Also provides theoretical baselines for comparison.
"""

from typing import List
import math


# ============================================================
# Operation Counter
# ============================================================

class OpCounter:
    """
    Wraps a list and counts operations.

    Useful when evaluating evolved algorithms against
    standard sorting baselines.
    """

    def __init__(self, data: List[int]):
        self._data = list(data)

        self.comparisons = 0
        self.swaps = 0

    def __len__(self):
        return len(self._data)

    def __getitem__(self, i):
        return self._data[i]

    def __setitem__(self, i, value):
        self._data[i] = value

    def compare(self, i: int, j: int) -> bool:
        """
        Compare two positions.
        """
        self.comparisons += 1

        return self._data[i] > self._data[j]

    def swap(self, i: int, j: int):
        """
        Swap two positions.
        """
        self.swaps += 1

        self._data[i], self._data[j] = (
            self._data[j],
            self._data[i]
        )

    @property
    def total_ops(self) -> int:
        """
        Total measured operations.
        """
        return self.comparisons + self.swaps

    @property
    def data(self) -> List[int]:
        """
        Access current array state.
        """
        return self._data


# ============================================================
# Baseline Complexity Estimates
# ============================================================

def bubble_sort_ops(n: int) -> int:
    """
    Worst-case comparison count.

    O(n²)
    """

    return n * (n - 1) // 2


def insertion_sort_ops(n: int) -> int:
    """
    Worst-case comparison count.

    O(n²)
    """

    return n * (n - 1) // 2


def merge_sort_ops(n: int) -> int:
    """
    Approximate comparison count.

    O(n log n)
    """

    if n <= 1:
        return 1

    return max(
        1,
        int(n * math.log2(n))
    )


def quick_sort_ops(n: int) -> int:
    """
    Average-case estimate.

    O(n log n)
    """

    if n <= 1:
        return 1

    return max(
        1,
        int(n * math.log2(n))
    )


# ============================================================
# Utility Functions
# ============================================================

def efficiency_ratio(
    measured_ops: int,
    baseline_ops: int
) -> float:
    """
    Compare measured operations to a baseline.

    < 1.0  => better than baseline
    = 1.0  => equal
    > 1.0  => worse
    """

    if baseline_ops <= 0:
        return float("inf")

    return measured_ops / baseline_ops


# ============================================================
# Quick Self-Test
# ============================================================

if __name__ == "__main__":

    counter = OpCounter([5, 3, 1])

    print("Initial:", counter.data)

    print("Compare 0 and 1:", counter.compare(0, 1))

    counter.swap(0, 1)

    print("After swap:", counter.data)

    print("Comparisons:", counter.comparisons)
    print("Swaps:", counter.swaps)
    print("Total Ops:", counter.total_ops)

    print()

    print("Bubble Sort Ops (10):", bubble_sort_ops(10))
    print("Insertion Sort Ops (10):", insertion_sort_ops(10))
    print("Merge Sort Ops (10):", merge_sort_ops(10))
    print("Quick Sort Ops (10):", quick_sort_ops(10))
