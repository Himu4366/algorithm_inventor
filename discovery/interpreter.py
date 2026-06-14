# discovery/interpreter.py

"""
Convert evolved GP trees into human-readable pseudocode
and algorithm descriptions.
"""

from deap import gp


# ============================================================
# Primitive Descriptions
# ============================================================

PRIMITIVE_DESCRIPTIONS = {
    "sifg": "compare-and-swap(arr, i, j)",
    "swap": "unconditional-swap(arr, i, j)",
    "bpass": "bubble-pass(arr)",
    "rbpass": "reverse-bubble-pass(arr)",
    "merge": "merge-halves(arr)",
    "part": "partition-around-pivot(arr)",
    "rotl": "rotate-left(arr, k)",
    "rotr": "rotate-right(arr, k)",
    "rev": "reverse(arr)",
    "slh": "sort-left-half(arr)",
    "srh": "sort-right-half(arr)",
    "ilv": "interleave-halves(arr)",
    "deilv": "deinterleave(arr)",
    "mtf": "move-min-to-front(arr)",
    "mtb": "move-max-to-back(arr)",
    "ins": "insert-first-element(arr)",
    "add": "+",
    "sub": "-",
    "mul": "×",
    "mod": "%",
    "alen": "length(arr)",
    "hlen": "half-length(arr)",
}


# ============================================================
# Pattern Detection
# ============================================================

KNOWN_PATTERNS = {
    "bpass(bpass(bpass": "Multi-pass Bubble Sort",
    "merge(slh": "Sort-Half then Merge",
    "merge(srh": "Sort-Half then Merge (Right)",
    "part(merge": "Partition then Merge",
    "mtf(ins": "Selection-Insertion Hybrid",
    "rbpass(bpass": "Cocktail Shaker Sort",
}


# ============================================================
# Tree → Pseudocode
# ============================================================

def tree_to_pseudocode(
    individual,
    indent: int = 0
) -> str:

    if len(individual) == 0:
        return "(empty)"

    lines = []

    _tree_to_lines(
        individual,
        0,
        indent,
        lines
    )

    return "\n".join(lines)


def _tree_to_lines(
    individual,
    idx: int,
    indent: int,
    lines: list
) -> int:

    node = individual[idx]

    prefix = " " * indent

    if isinstance(node, gp.Primitive):

        name = PRIMITIVE_DESCRIPTIONS.get(
            node.name,
            node.name
        )

        if node.arity == 0:

            lines.append(
                f"{prefix}{name}"
            )

            return idx + 1

        lines.append(
            f"{prefix}{name.split('(')[0]}("
        )

        next_idx = idx + 1

        for _ in range(node.arity):

            next_idx = _tree_to_lines(
                individual,
                next_idx,
                indent + 4,
                lines
            )

        lines.append(
            f"{prefix})"
        )

        return next_idx

    # Terminal node

    terminal_name = getattr(
        node,
        "name",
        str(node)
    )

    lines.append(
        f"{prefix}{terminal_name}"
    )

    return idx + 1


# ============================================================
# Algorithm Family Detection
# ============================================================

def detect_algorithm_family(
    individual
) -> str:

    tree_str = str(individual)

    for pattern, family in KNOWN_PATTERNS.items():

        if pattern in tree_str:
            return family

    counts = {}

    for node in individual:

        if isinstance(node, gp.Primitive):

            counts[node.name] = (
                counts.get(node.name, 0) + 1
            )

    dominant = (
        max(counts, key=counts.get)
        if counts
        else None
    )

    labels = {
        "bpass": "Bubble-sort Variant",
        "rbpass": "Reverse-Bubble Variant",
        "merge": "Merge-sort Variant",
        "part": "Quicksort Variant",
        "ins": "Insertion-sort Variant",
        "sifg": "Comparison Network",
        "rotl": "Rotation-Based Sort",
    }

    return labels.get(
        dominant,
        "Novel / Unclassified"
    )


# ============================================================
# Full Description Generator
# ============================================================

def describe_algorithm(
    individual,
    fitness: float
) -> str:

    family = detect_algorithm_family(
        individual
    )

    pseudocode = tree_to_pseudocode(
        individual
    )

    primitive_counts = {}

    for node in individual:

        if isinstance(node, gp.Primitive):

            primitive_counts[node.name] = (
                primitive_counts.get(
                    node.name,
                    0
                )
                + 1
            )

    top_primitives = sorted(
        primitive_counts.items(),
        key=lambda x: -x[1]
    )[:5]

    primitive_summary = ", ".join(
        f"{PRIMITIVE_DESCRIPTIONS.get(name, name)} ×{count}"
        for name, count in top_primitives
    )

    lines = [
        "=" * 60,
        "DISCOVERED ALGORITHM",
        f"Family: {family}",
        f"Fitness: {fitness:.4f}",
        f"Size: {len(individual)} nodes",
        f"Height: {individual.height}",
        "=" * 60,
        "",
        "PSEUDOCODE:",
        pseudocode,
        "",
        "PRIMITIVE USAGE:",
        primitive_summary,
        "",
        "TREE EXPRESSION:",
        str(individual),
        "",
        "=" * 60,
    ]

    return "\n".join(lines)


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    print(
        "Interpreter module loaded."
    )

    print(
        "Functions:"
    )

    print("- tree_to_pseudocode")
    print("- detect_algorithm_family")
    print("- describe_algorithm")
