# discovery/validator.py

"""
Final validation of discovered algorithms
against harder benchmark suites.
"""

from fitness.benchmarks import (
    HARD_SUITE,
    STANDARD_SUITE,
)


# ============================================================
# Validation
# ============================================================

def validate_algorithm(
    func,
    suite=None,
    verbose: bool = True
):
    """
    Validate a compiled algorithm.

    Parameters
    ----------
    func:
        Compiled GP function:
        func(arr, n) -> list

    suite:
        Benchmark suite to evaluate on.
        Defaults to HARD_SUITE.

    verbose:
        Whether to print results.

    Returns
    -------
    dict
    """

    if suite is None:
        suite = HARD_SUITE

    n_correct = 0
    n_total = len(suite)

    failures = []

    for inp, expected in suite:

        try:

            result = func(
                list(inp),
                len(inp)
            )

            if result == expected:

                n_correct += 1

            else:

                failures.append(
                    {
                        "input": inp,
                        "expected": expected,
                        "got": result,
                    }
                )

        except Exception as e:

            failures.append(
                {
                    "input": inp,
                    "error": str(e),
                }
            )

    correctness = (
        n_correct / n_total
        if n_total > 0
        else 0.0
    )

    if verbose:

        print(
            f"Validation: "
            f"{n_correct}/{n_total} "
            f"({correctness * 100:.1f}%)"
        )

        if failures:

            first = failures[0]

            print(
                "First failure:"
            )

            print(
                f"  input    = {first.get('input')}"
            )

            print(
                f"  expected = {first.get('expected')}"
            )

            print(
                f"  got      = "
                f"{first.get('got', 'ERROR')}"
            )

    return {
        "n_correct": n_correct,
        "n_total": n_total,
        "correctness": correctness,
        "failures": failures[:5],
    }


# ============================================================
# Quick Test
# ============================================================

if __name__ == "__main__":

    print(
        "Validator module loaded."
    )

    print(
        f"STANDARD_SUITE cases: "
        f"{len(STANDARD_SUITE)}"
    )

    print(
        f"HARD_SUITE cases: "
        f"{len(HARD_SUITE)}"
    )
