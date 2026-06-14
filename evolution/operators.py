# evolution/operators.py

"""
Custom GP operators.

Designed to reduce:
- Bloat
- Premature convergence
- Neutral mutations
"""

import random

from deap import gp


# ============================================================
# Leaf-Biased Crossover
# ============================================================

def cx_one_point_leaf_biased(
    ind1,
    ind2,
    termpb: float = 0.1
):
    """
    One-point crossover.

    Prefer internal nodes over terminals.
    """

    if len(ind1) < 2 or len(ind2) < 2:
        return ind1, ind2

    def get_candidates(individual, prefer_internal):

        candidates = []

        for i, node in enumerate(individual):

            is_terminal = isinstance(
                node,
                gp.Terminal
            )

            if prefer_internal and not is_terminal:
                candidates.append(i)

            elif not prefer_internal and is_terminal:
                candidates.append(i)

        return candidates

    use_internal = random.random() > termpb

    c1 = get_candidates(
        ind1,
        use_internal
    )

    c2 = get_candidates(
        ind2,
        use_internal
    )

    if not c1:
        c1 = list(range(len(ind1)))

    if not c2:
        c2 = list(range(len(ind2)))

    i1 = random.choice(c1)
    i2 = random.choice(c2)

    slice1 = ind1.searchSubtree(i1)
    slice2 = ind2.searchSubtree(i2)

    ind1[slice1], ind2[slice2] = (
        ind2[slice2],
        ind1[slice1]
    )

    return ind1, ind2


# ============================================================
# Shrink Mutation
# ============================================================

def mut_shrink(individual):
    """
    Replace a subtree with one of its children.
    """

    if len(individual) < 3:
        return (individual,)

    candidates = [
        i
        for i, node in enumerate(individual)
        if isinstance(node, gp.Primitive)
        and node.arity > 0
    ]

    if not candidates:
        return (individual,)

    idx = random.choice(candidates)

    subtree = individual.searchSubtree(idx)

    child_start = idx + 1

    child_slice = individual.searchSubtree(
        child_start
    )

    child = individual[child_slice]

    individual[subtree] = child

    return (individual,)


# ============================================================
# Hoist Mutation
# ============================================================

def mut_hoist(
    individual,
    pset
):
    """
    Replace the whole tree with a subtree.
    """

    if len(individual) < 4:
        return (individual,)

    candidates = [
        i
        for i in range(1, len(individual))
        if isinstance(
            individual[i],
            gp.Primitive
        )
    ]

    if not candidates:
        return (individual,)

    idx = random.choice(candidates)

    subtree = individual.searchSubtree(idx)

    if (
        hasattr(individual[idx], "ret")
        and individual[idx].ret == pset.ret
    ):
        individual[:] = individual[subtree]

    return (individual,)


# ============================================================
# Double Tournament Selection
# ============================================================

def sel_double_tournament(
    individuals,
    k,
    fitness_size,
    parsimony_size,
    fitness_first=True
):
    """
    Tournament selection with
    fitness + size pressure.
    """

    def tournament(pool, size, key):

        chosen = random.sample(
            pool,
            min(size, len(pool))
        )

        return max(
            chosen,
            key=key
        )

    selected = []

    for _ in range(k):

        if fitness_first:

            candidate = tournament(
                individuals,
                fitness_size,
                lambda x: x.fitness.values[0]
            )

            pool = [candidate]

            if len(individuals) > 1:
                pool.extend(
                    random.sample(
                        individuals,
                        min(
                            parsimony_size - 1,
                            len(individuals) - 1
                        )
                    )
                )

            winner = min(
                pool,
                key=len
            )

        else:

            candidate = tournament(
                individuals,
                parsimony_size,
                lambda x: -len(x)
            )

            pool = [candidate]

            if len(individuals) > 1:
                pool.extend(
                    random.sample(
                        individuals,
                        min(
                            fitness_size - 1,
                            len(individuals) - 1
                        )
                    )
                )

            winner = max(
                pool,
                key=lambda x: x.fitness.values[0]
            )

        selected.append(winner)

    return selected


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    print(
        "Custom GP operators loaded."
    )

    print(
        "Available:"
    )

    print("- cx_one_point_leaf_biased")
    print("- mut_shrink")
    print("- mut_hoist")
    print("- sel_double_tournament")
