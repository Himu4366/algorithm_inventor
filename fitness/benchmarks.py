# fitness/benchmarks.py

"""
Benchmark suite for sorting algorithm evaluation.
Generates test cases across many input types and sizes.
"""

import random
from typing import List, Tuple

# ------------------------------------------------------------
# Type Alias
# ------------------------------------------------------------

TestCase = Tuple[List[int], List[int]]
# (input_array, expected_sorted_output)


# ------------------------------------------------------------
# Benchmark Generators
# ------------------------------------------------------------

def generate_random(
    size: int,
    lo: int = 0,
    hi: int = 100
) -> TestCase:
    """Uniform random integers."""

    arr = [random.randint(lo, hi) for _ in range(size)]

    return arr, sorted(arr)


def generate_nearly_sorted(
    size: int,
    swaps: int = 2
) -> TestCase:
    """Start sorted and perform a few random swaps."""

    arr = list(range(size))

    for _ in range(swaps):
        i = random.randrange(size)
        j = random.randrange(size)

        arr[i], arr[j] = arr[j], arr[i]

    return arr, sorted(arr)


def generate_reverse_sorted(size: int) -> TestCase:
    """Worst case for many sorting algorithms."""

    arr = list(range(size, 0, -1))

    return arr, sorted(arr)


def generate_all_equal(size: int) -> TestCase:
    """All values identical."""

    value = random.randint(0, 50)

    arr = [value] * size

    return arr, arr[:]


def generate_two_values(size: int) -> TestCase:
    """Only two distinct values."""

    arr = [
        random.choice([0, 1])
        for _ in range(size)
    ]

    return arr, sorted(arr)


# ------------------------------------------------------------
# Benchmark Suite Builder
# ------------------------------------------------------------

def generate_benchmark_suite(
    sizes: List[int] | None = None,
    n_random: int = 10,
    seed: int = 42
) -> List[TestCase]:
    """
    Build a deterministic benchmark suite.

    Returns:
        List[(input, expected_output)]
    """

    if sizes is None:
        sizes = [4, 6, 8, 10]

    rng = random.Random(seed)

    cases: List[TestCase] = []

    for size in sizes:

        old_state = random.getstate()

        random.setstate(rng.getstate())

        for _ in range(n_random):

            cases.append(generate_random(size))
            cases.append(generate_reverse_sorted(size))
            cases.append(generate_nearly_sorted(size))
            cases.append(generate_all_equal(size))
            cases.append(generate_two_values(size))

        rng.setstate(random.getstate())

        random.setstate(old_state)

    return cases


# ------------------------------------------------------------
# Standard Evaluation Suite
# ------------------------------------------------------------

STANDARD_SUITE: List[TestCase] = generate_benchmark_suite(
    sizes=[4, 6, 8, 10],
    n_random=8,
    seed=2024
)


# ------------------------------------------------------------
# Hard Validation Suite
# ------------------------------------------------------------

HARD_SUITE: List[TestCase] = generate_benchmark_suite(
    sizes=[12, 16, 20, 32],
    n_random=5,
    seed=9999
)


# ------------------------------------------------------------
# Quick Test
# ------------------------------------------------------------

if __name__ == "__main__":

    print("Standard Suite Cases:", len(STANDARD_SUITE))
    print("Hard Suite Cases:", len(HARD_SUITE))

    sample_input, sample_expected = STANDARD_SUITE[0]

    print("\nExample Input:")
    print(sample_input)

    print("\nExpected Output:")
    print(sample_expected)
