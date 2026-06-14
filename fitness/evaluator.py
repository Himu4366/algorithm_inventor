# fitness/evaluator.py

"""
Core fitness evaluation.

Evaluates evolved sorting algorithms on the benchmark suite.
"""

import time

from fitness.benchmarks import STANDARD_SUITE

# ============================================================
# Configuration
# ============================================================

# Maximum time allowed for one individual's evaluation
EVAL_TIMEOUT = 2.0

# Penalise larger trees
SIZE_PENALTY_WEIGHT = 0.001

# Hard limit on GP tree size
MAX_TREE_NODES = 200


# ============================================================
# Single Objective Fitness
# ============================================================

def evaluate_sorting(
    individual,
    toolbox,
    benchmark_suite=None
):
    """
    Evaluate a GP individual.

    Returns:
        (fitness,)
    """

    if benchmark_suite is None:
        benchmark_suite = STANDARD_SUITE

    # Reject giant programs
    if len(individual) > MAX_TREE_NODES:
        return (0.0,)

    # Compile GP tree
    try:
        func = toolbox.compile(expr=individual)

    except Exception:
        return (0.0,)

    n_correct = 0
    n_total = len(benchmark_suite)

    start = time.perf_counter()

    for inp, expected in benchmark_suite:

        if time.perf_counter() - start > EVAL_TIMEOUT:
            break

        try:

            result = func(
                list(inp),
                len(inp)
            )

            if (
                isinstance(result, list)
                and result == expected
            ):
                n_correct += 1

        except Exception:
            pass

    correctness = n_correct / n_total

    size_penalty = (
        SIZE_PENALTY_WEIGHT
        * len(individual)
    )

    fitness = max(
        0.0,
        correctness - size_penalty
    )

    return (fitness,)


# ============================================================
# Multi Objective Fitness
# ============================================================

def evaluate_with_efficiency(
    individual,
    toolbox,
    benchmark_suite=None
):
    """
    Multi-objective evaluation.

    Returns:
        (
            correctness,
            -program_size
        )
    """

    if benchmark_suite is None:
        benchmark_suite = STANDARD_SUITE

    if len(individual) > MAX_TREE_NODES:
        return (
            0.0,
            -MAX_TREE_NODES
        )

    try:
        func = toolbox.compile(
            expr=individual
        )

    except Exception:
        return (
            0.0,
            -MAX_TREE_NODES
        )

    n_correct = 0
    n_total = len(benchmark_suite)

    start = time.perf_counter()

    for inp, expected in benchmark_suite:

        if time.perf_counter() - start > EVAL_TIMEOUT:
            break

        try:

            result = func(
                list(inp),
                len(inp)
            )

            if (
                isinstance(result, list)
                and result == expected
            ):
                n_correct += 1

        except Exception:
            pass

    correctness = n_correct / n_total

    size = len(individual)

    return (
        correctness,
        -size
    )


# ============================================================
# Quick Test
# ============================================================

if __name__ == "__main__":

    print("Fitness Evaluator Loaded")

    print(
        "Benchmark Cases:",
        len(STANDARD_SUITE)
    )

    print(
        "Max Tree Nodes:",
        MAX_TREE_NODES
    )
