# config.py

"""
Centralised configuration for Algorithm Inventor.
"""


# ============================================================
# Population & Evolution
# ============================================================

# Population size
N_POP = 400

# Number of generations
N_GEN = 80


# ============================================================
# Genetic Operators
# ============================================================

# Crossover probability
CX_PROB = 0.70

# Mutation probability
MUT_PROB = 0.15

# Tournament selection size
TOURNEY_K = 5

# Maximum allowed tree height
MAX_HEIGHT = 8

# Initial tree height during population generation
INIT_MAX_HEIGHT = 4


# ============================================================
# Fitness
# ============================================================

# Penalty per node
SIZE_PENALTY = 0.001

# Seconds allowed per individual
EVAL_TIMEOUT = 2.0

# Hard tree-size limit
MAX_TREE_NODES = 200


# ============================================================
# Benchmark Suite
# ============================================================

TRAIN_SIZES = [
    4,
    6,
    8,
    10,
]

TRAIN_N_RANDOM = 8

HARD_SIZES = [
    12,
    16,
    20,
    32,
]


# ============================================================
# Novelty Detection
# ============================================================

NOVELTY_THRESHOLD = 0.15


# ============================================================
# Output
# ============================================================

CHECKPOINT_EVERY = 10

TOP_N_ALGORITHMS = 5


# ============================================================
# Convenience Config Dictionary
# ============================================================

CONFIG = {

    "n_pop": N_POP,

    "n_gen": N_GEN,

    "cx_prob": CX_PROB,

    "mut_prob": MUT_PROB,

    "tourney_k": TOURNEY_K,

    "max_height": MAX_HEIGHT,

    "init_max_height": INIT_MAX_HEIGHT,

    "size_penalty": SIZE_PENALTY,

    "eval_timeout": EVAL_TIMEOUT,

    "max_tree_nodes": MAX_TREE_NODES,

    "train_sizes": TRAIN_SIZES,

    "train_random_cases": TRAIN_N_RANDOM,

    "hard_sizes": HARD_SIZES,

    "novelty_threshold": NOVELTY_THRESHOLD,

    "checkpoint_every": CHECKPOINT_EVERY,

    "top_n_algorithms": TOP_N_ALGORITHMS,
}


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    print("Algorithm Inventor Configuration")
    print("-" * 40)

    for key, value in CONFIG.items():

        print(
            f"{key}: {value}"
        )
