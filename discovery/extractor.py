# discovery/extractor.py

"""
Extract and canonicalise discovered algorithms
from a GP run.
"""

import hashlib

from typing import List
from typing import Dict
from typing import Any


# ============================================================
# Discovered Algorithm
# ============================================================

class DiscoveredAlgorithm:
    """
    Wrap a GP individual together with metadata.
    """

    def __init__(
        self,
        individual,
        fitness: float,
        generation: int,
        domain: str = "sorting"
    ):

        self.individual = individual

        self.fitness = fitness

        self.generation = generation

        self.domain = domain

        self.tree_str = str(individual)

        self.size = len(individual)

        self.height = getattr(
            individual,
            "height",
            0
        )

        # Stable fingerprint
        self.fingerprint = hashlib.md5(
            self.tree_str.encode("utf-8")
        ).hexdigest()

    def to_dict(self) -> Dict[str, Any]:

        return {
            "fingerprint": self.fingerprint,
            "fitness": self.fitness,
            "generation": self.generation,
            "domain": self.domain,
            "size": self.size,
            "height": self.height,
            "tree": self.tree_str,
        }

    def __repr__(self):

        return (
            f"DiscoveredAlgorithm("
            f"fitness={self.fitness:.4f}, "
            f"size={self.size}, "
            f"generation={self.generation})"
        )


# ============================================================
# Hall Of Fame Extraction
# ============================================================

def extract_top_algorithms(
    hof,
    n: int = 5
) -> List[DiscoveredAlgorithm]:
    """
    Extract top unique algorithms
    from a Hall of Fame.
    """

    seen = set()

    results = []

    for ind in hof:

        fitness = (
            ind.fitness.values[0]
            if ind.fitness.valid
            else 0.0
        )

        algo = DiscoveredAlgorithm(
            individual=ind,
            fitness=fitness,
            generation=-1
        )

        if algo.fingerprint in seen:
            continue

        seen.add(
            algo.fingerprint
        )

        results.append(algo)

        if len(results) >= n:
            break

    return results


# ============================================================
# Population Deduplication
# ============================================================

def dedup_population(
    population
):
    """
    Remove duplicate trees
    from a population.
    """

    seen = set()

    unique = []

    for individual in population:

        tree = str(individual)

        if tree in seen:
            continue

        seen.add(tree)

        unique.append(individual)

    return unique


# ============================================================
# Quick Test
# ============================================================

if __name__ == "__main__":

    print(
        "Extractor module loaded."
    )

    print(
        "Functions:"
    )

    print("- extract_top_algorithms")
    print("- dedup_population")