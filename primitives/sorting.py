# primitives/sorting.py

from __future__ import annotations

import operator
from typing import List


# ============================================================
# Helpers
# ============================================================

def _safe_idx(n: int, i: int) -> int:

    if n == 0:
        return 0

    return abs(i) % n


def _safe_idx2(
    n: int,
    i: int,
    j: int
):

    return (
        _safe_idx(n, i),
        _safe_idx(n, j)
    )


# ============================================================
# Array Primitives
# ============================================================

def swap_if_greater(
    arr: List[int],
    i: int,
    j: int
) -> List[int]:

    arr = list(arr)

    if len(arr) < 2:
        return arr

    i, j = _safe_idx2(
        len(arr),
        i,
        j
    )

    if arr[i] > arr[j]:

        arr[i], arr[j] = (
            arr[j],
            arr[i]
        )

    return arr


def swap_always(
    arr: List[int],
    i: int,
    j: int
) -> List[int]:

    arr = list(arr)

    if len(arr) < 2:
        return arr

    i, j = _safe_idx2(
        len(arr),
        i,
        j
    )

    arr[i], arr[j] = (
        arr[j],
        arr[i]
    )

    return arr


def bubble_pass(
    arr: List[int]
) -> List[int]:

    arr = list(arr)

    for i in range(
        len(arr) - 1
    ):

        if arr[i] > arr[i + 1]:

            arr[i], arr[i + 1] = (
                arr[i + 1],
                arr[i]
            )

    return arr


def reverse_bubble_pass(
    arr: List[int]
) -> List[int]:

    arr = list(arr)

    for i in range(
        len(arr) - 1,
        0,
        -1
    ):

        if arr[i] < arr[i - 1]:

            arr[i], arr[i - 1] = (
                arr[i - 1],
                arr[i]
            )

    return arr


def merge_halves(
    arr: List[int]
) -> List[int]:

    arr = list(arr)

    if len(arr) < 2:
        return arr

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    result = []

    i = 0
    j = 0

    while (
        i < len(left)
        and j < len(right)
    ):

        if left[i] <= right[j]:

            result.append(
                left[i]
            )

            i += 1

        else:

            result.append(
                right[j]
            )

            j += 1

    result.extend(left[i:])
    result.extend(right[j:])

    return result


def partition_pivot(
    arr: List[int]
) -> List[int]:

    arr = list(arr)

    if len(arr) < 2:
        return arr

    pivot = arr[-1]

    less = [
        x
        for x in arr[:-1]
        if x <= pivot
    ]

    greater = [
        x
        for x in arr[:-1]
        if x > pivot
    ]

    return (
        less
        + [pivot]
        + greater
    )


def rotate_left(
    arr: List[int],
    k: int
) -> List[int]:

    arr = list(arr)

    if len(arr) == 0:
        return arr

    k = abs(k) % len(arr)

    return (
        arr[k:]
        + arr[:k]
    )


def rotate_right(
    arr: List[int],
    k: int
) -> List[int]:

    arr = list(arr)

    if len(arr) == 0:
        return arr

    k = abs(k) % len(arr)

    return (
        arr[-k:]
        + arr[:-k]
    )


def reverse_array(
    arr: List[int]
) -> List[int]:

    return list(
        reversed(arr)
    )


def sort_left_half(
    arr: List[int]
) -> List[int]:

    mid = len(arr) // 2

    return (
        sorted(arr[:mid])
        + arr[mid:]
    )


def sort_right_half(
    arr: List[int]
) -> List[int]:

    mid = len(arr) // 2

    return (
        arr[:mid]
        + sorted(arr[mid:])
    )


def interleave_halves(
    arr: List[int]
) -> List[int]:

    mid = len(arr) // 2

    left = arr[:mid]
    right = arr[mid:]

    result = []

    for a, b in zip(
        left,
        right
    ):

        result.extend([a, b])

    result.extend(
        left[len(right):]
    )

    result.extend(
        right[len(left):]
    )

    return result


def deinterleave(
    arr: List[int]
) -> List[int]:

    return (
        arr[::2]
        + arr[1::2]
    )


def min_to_front(
    arr: List[int]
) -> List[int]:

    if not arr:
        return arr

    arr = list(arr)

    idx = arr.index(
        min(arr)
    )

    arr[0], arr[idx] = (
        arr[idx],
        arr[0]
    )

    return arr


def max_to_back(
    arr: List[int]
) -> List[int]:

    if not arr:
        return arr

    arr = list(arr)

    idx = arr.index(
        max(arr)
    )

    arr[-1], arr[idx] = (
        arr[idx],
        arr[-1]
    )

    return arr


def insert_min(
    arr: List[int]
) -> List[int]:

    if len(arr) < 2:
        return arr

    arr = list(arr)

    value = arr.pop(0)

    i = 0

    while (
        i < len(arr)
        and arr[i] < value
    ):
        i += 1

    arr.insert(i, value)

    return arr


# ============================================================
# Integer Primitives
# ============================================================

def prot_mod(
    a: int,
    b: int
) -> int:

    return a % b if b != 0 else 0


def prot_div(
    a: int,
    b: int
) -> int:

    return a // b if b != 0 else 0


def array_len(
    arr: List[int]
) -> int:

    return len(arr)


def half_len(
    arr: List[int]
) -> int:

    return len(arr) // 2


# ============================================================
# Typed GP Primitive Catalogue
# ============================================================

SORTING_PRIMITIVES = [

    ("sifg", swap_if_greater,
     [list, int, int], list),

    ("swap", swap_always,
     [list, int, int], list),

    ("bpass", bubble_pass,
     [list], list),

    ("rbpass", reverse_bubble_pass,
     [list], list),

    ("merge", merge_halves,
     [list], list),

    ("part", partition_pivot,
     [list], list),

    ("rotl", rotate_left,
     [list, int], list),

    ("rotr", rotate_right,
     [list, int], list),

    ("rev", reverse_array,
     [list], list),

    ("slh", sort_left_half,
     [list], list),

    ("srh", sort_right_half,
     [list], list),

    ("ilv", interleave_halves,
     [list], list),

    ("deilv", deinterleave,
     [list], list),

    ("mtf", min_to_front,
     [list], list),

    ("mtb", max_to_back,
     [list], list),

    ("ins", insert_min,
     [list], list),

    ("add", operator.add,
     [int, int], int),

    ("sub", operator.sub,
     [int, int], int),

    ("mul", operator.mul,
     [int, int], int),

    ("mod", prot_mod,
     [int, int], int),

    ("div", prot_div,
     [int, int], int),

    ("alen", array_len,
     [list], int),

    ("hlen", half_len,
     [list], int),
]


SORTING_TERMINALS = [

    ("zero", 0, int),

    ("one", 1, int),

    ("two", 2, int),

    ("three", 3, int),
]


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    data = [5, 3, 1, 8, 2]

    print("Original:", data)
    print("Bubble:", bubble_pass(data))
    print("Reverse:", reverse_array(data))
    print("MinFront:", min_to_front(data))
    print("MaxBack:", max_to_back(data))
