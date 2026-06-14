# primitives/__init__.py

"""
Constructs DEAP PrimitiveSetTyped objects from primitive catalogues.
"""

from deap import gp

from .sorting import (
    SORTING_PRIMITIVES,
    SORTING_TERMINALS,
)


def build_sorting_pset() -> gp.PrimitiveSetTyped:
    """
    Build a typed primitive set for sorting algorithm evolution.

    Signature:
        sort(arr, n) -> list
    """

    pset = gp.PrimitiveSetTyped(
        "SORT",
        [list, int],   # inputs
        list,          # output
        "ARG"
    )

    # Rename arguments
    pset.renameArguments(
        ARG0="arr",
        ARG1="n"
    )

    # --------------------------------------------------
    # Register primitives
    # --------------------------------------------------

    for name, func, input_types, output_type in SORTING_PRIMITIVES:

        pset.addPrimitive(
            func,
            input_types,
            output_type,
            name=name
        )

    # --------------------------------------------------
    # Register terminals
    # --------------------------------------------------

    for name, value, typ in SORTING_TERMINALS:

        pset.addTerminal(
            value,
            typ,
            name=name
        )

    return pset


# ------------------------------------------------------
# Quick test
# ------------------------------------------------------

if __name__ == "__main__":

    pset = build_sorting_pset()

    print("Primitive Set Created")

    print(
        "List primitives:",
        len(pset.primitives[list])
    )

    print(
        "Int primitives:",
        len(pset.primitives[int])
    )

    print(
        "List terminals:",
        len(pset.terminals[list])
    )

    print(
        "Int terminals:",
        len(pset.terminals[int])
    )