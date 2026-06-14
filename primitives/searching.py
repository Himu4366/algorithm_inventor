# primitives/searching.py

"""
Primitive set for evolving search heuristics.

Goal:
Evolve algorithms that find a target value
in an array using intelligent probe strategies.
"""

from typing import List


# ============================================================
# Search Primitives
# ============================================================

def probe_middle(
    arr: List[int],
    lo: int,
    hi: int
) -> int:
    """
    Binary-search midpoint.
    """

    if hi < lo:
        return lo

    return (lo + hi) // 2


def probe_interpolate(
    arr: List[int],
    lo: int,
    hi: int,
    target: int
) -> int:
    """
    Interpolation-search probe.
    """

    if not arr:
        return 0

    lo = max(0, min(lo, len(arr) - 1))
    hi = max(0, min(hi, len(arr) - 1))

    if lo >= hi:
        return lo

    if arr[hi] == arr[lo]:
        return lo

    try:

        frac = (
            target - arr[lo]
        ) / (
            arr[hi] - arr[lo]
        )

        idx = lo + int(
            frac * (hi - lo)
        )

        return max(
            lo,
            min(hi, idx)
        )

    except ZeroDivisionError:

        return lo


def probe_linear_forward(
    lo: int
) -> int:
    """
    Move forward by one.
    """

    return lo + 1


def probe_linear_backward(
    hi: int
) -> int:
    """
    Move backward by one.
    """

    return hi - 1


def probe_quarter(
    arr: List[int],
    lo: int,
    hi: int
) -> int:
    """
    Jump to 25% position.
    """

    if hi < lo:
        return lo

    return lo + (
        (hi - lo) // 4
    )


def probe_three_quarters(
    arr: List[int],
    lo: int,
    hi: int
) -> int:
    """
    Jump to 75% position.
    """

    if hi < lo:
        return lo

    return lo + (
        3 * (hi - lo) // 4
    )


# ============================================================
# Primitive Catalogue
# ============================================================

SEARCH_PRIMITIVES = [

    (
        "pmid",
        probe_middle,
        [list, int, int],
        int
    ),

    (
        "pint",
        probe_interpolate,
        [list, int, int, int],
        int
    ),

    (
        "plfwd",
        probe_linear_forward,
        [int],
        int
    ),

    (
        "plbwd",
        probe_linear_backward,
        [int],
        int
    ),

    (
        "pq",
        probe_quarter,
        [list, int, int],
        int
    ),

    (
        "p3q",
        probe_three_quarters,
        [list, int, int],
        int
    ),
]


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    arr = [10, 20, 30, 40, 50]

    print(
        "Middle:",
        probe_middle(
            arr,
            0,
            4
        )
    )

    print(
        "Interpolation:",
        probe_interpolate(
            arr,
            0,
            4,
            30
        )
    )

    print(
        "Quarter:",
        probe_quarter(
            arr,
            0,
            4
        )
    )

    print(
        "Three Quarter:",
        probe_three_quarters(
            arr,
            0,
            4
        )
    )
