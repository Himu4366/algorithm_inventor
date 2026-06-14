# primitives/optimization.py

"""
Primitives for evolving optimization procedures.

Example domain:
Travelling Salesman Problem (TSP)

The evolved algorithm acts as a local-search
improvement procedure on a tour.
"""

from typing import List
from typing import Tuple


# ============================================================
# Type Aliases
# ============================================================

City = Tuple[float, float]

Tour = List[int]


# ============================================================
# 2-OPT
# ============================================================

def two_opt_swap(
    tour: Tour,
    i: int,
    j: int
) -> Tour:
    """
    Reverse a segment of the tour.

    Classic 2-opt move.
    """

    tour = list(tour)

    n = len(tour)

    if n < 2:
        return tour

    i = abs(i) % n
    j = abs(j) % n

    if i > j:
        i, j = j, i

    tour[i:j + 1] = reversed(
        tour[i:j + 1]
    )

    return tour


# ============================================================
# OR-OPT
# ============================================================

def or_opt_move(
    tour: Tour,
    i: int,
    j: int
) -> Tour:
    """
    Move one city to another position.
    """

    tour = list(tour)

    n = len(tour)

    if n < 2:
        return tour

    i = abs(i) % n
    j = abs(j) % n

    city = tour.pop(i)

    tour.insert(j, city)

    return tour


# ============================================================
# Greedy Improvement
# ============================================================

def greedy_nearest(
    tour: Tour,
    distances
) -> Tour:
    """
    Simple local improvement pass.

    Attempts edge exchanges
    that reduce total distance.
    """

    tour = list(tour)

    n = len(tour)

    if n < 4:
        return tour

    improved = True

    while improved:

        improved = False

        for i in range(n - 2):

            for j in range(
                i + 2,
                n - 1
            ):

                a = tour[i]
                b = tour[i + 1]

                c = tour[j]
                d = tour[j + 1]

                old_cost = (
                    distances[a][b]
                    + distances[c][d]
                )

                new_cost = (
                    distances[a][c]
                    + distances[b][d]
                )

                if new_cost < old_cost:

                    tour[i + 1], tour[j] = (
                        tour[j],
                        tour[i + 1]
                    )

                    improved = True

    return tour


# ============================================================
# Primitive Catalogue
# ============================================================

OPTIMIZATION_PRIMITIVES = [

    (
        "2opt",
        two_opt_swap,
        [list, int, int],
        list
    ),

    (
        "oropt",
        or_opt_move,
        [list, int, int],
        list
    ),
]


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    tour = [0, 1, 2, 3, 4]

    print(
        "Original:",
        tour
    )

    print(
        "2-OPT:",
        two_opt_swap(
            tour,
            1,
            3
        )
    )

    print(
        "OR-OPT:",
        or_opt_move(
            tour,
            0,
            4
        )
    )
