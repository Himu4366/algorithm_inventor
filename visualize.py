# visualize.py

"""
Visualisation tools for Algorithm Inventor.

Includes:
- Evolution curves
- Program trees
- Population diversity plots
"""

import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import networkx as nx

from deap import gp
from deap import tools


# ============================================================
# Evolution Progress
# ============================================================

def plot_evolution(
    logbook: tools.Logbook,
    save_path: str = None
):
    """
    Plot fitness evolution.
    """

    gens = logbook.select("gen")
    maxes = logbook.select("max")
    avgs = logbook.select("avg")

    fig, ax = plt.subplots(
        figsize=(10, 5)
    )

    ax.plot(
        gens,
        maxes,
        linewidth=2,
        label="Best Fitness"
    )

    ax.plot(
        gens,
        avgs,
        linestyle="--",
        linewidth=1.5,
        label="Average Fitness"
    )

    ax.axhline(
        1.0,
        linestyle=":",
        label="Perfect Fitness"
    )

    ax.set_xlabel("Generation")
    ax.set_ylabel("Fitness")
    ax.set_title(
        "Fitness over Generations"
    )

    ax.legend()
    ax.grid(True)

    plt.tight_layout()

    if save_path:

        plt.savefig(
            save_path,
            dpi=150
        )

        print(
            f"Saved: {save_path}"
        )

    else:

        plt.show()

    plt.close()


# ============================================================
# Program Tree Visualisation
# ============================================================

def draw_program_tree(
    individual,
    title="Evolved Program",
    save_path=None
):
    """
    Draw a GP tree.
    """

    graph = nx.DiGraph()

    labels = {}

    node_colours = []

    def add_nodes(
        tree,
        idx,
        parent=None
    ):

        if idx >= len(tree):
            return idx

        node = tree[idx]

        graph.add_node(idx)

        if parent is not None:
            graph.add_edge(
                parent,
                idx
            )

        if isinstance(
            node,
            gp.Primitive
        ):

            labels[idx] = node.name

            node_colours.append(
                "#4A90D9"
            )

        else:

            labels[idx] = getattr(
                node,
                "name",
                str(node)
            )

            node_colours.append(
                "#F5A623"
            )

        next_idx = idx + 1

        if isinstance(
            node,
            gp.Primitive
        ):

            for _ in range(
                node.arity
            ):

                next_idx = add_nodes(
                    tree,
                    next_idx,
                    idx
                )

        return next_idx

    add_nodes(
        individual,
        0
    )

    if len(graph.nodes) == 0:
        return

    try:

        pos = nx.nx_agraph.graphviz_layout(
            graph,
            prog="dot"
        )

    except Exception:

        pos = nx.spring_layout(
            graph,
            seed=42
        )

    fig, ax = plt.subplots(
        figsize=(10, 6)
    )

    nx.draw(
        graph,
        pos,
        labels=labels,
        node_color=node_colours,
        node_size=1200,
        font_size=9,
        font_weight="bold",
        arrows=True,
        ax=ax
    )

    op_patch = mpatches.Patch(
        label="Primitive"
    )

    term_patch = mpatches.Patch(
        label="Terminal"
    )

    ax.legend(
        handles=[
            op_patch,
            term_patch
        ]
    )

    ax.set_title(title)

    plt.tight_layout()

    if save_path:

        plt.savefig(
            save_path,
            dpi=150
        )

        print(
            f"Saved: {save_path}"
        )

    else:

        plt.show()

    plt.close()


# ============================================================
# Population Diversity
# ============================================================

def plot_diversity(
    population,
    save_path=None
):
    """
    Plot fitness and size distributions.
    """

    fitnesses = [
        ind.fitness.values[0]
        for ind in population
        if ind.fitness.valid
    ]

    sizes = [
        len(ind)
        for ind in population
    ]

    fig, (ax1, ax2) = plt.subplots(
        1,
        2,
        figsize=(12, 4)
    )

    ax1.hist(
        fitnesses,
        bins=20
    )

    ax1.set_title(
        "Fitness Distribution"
    )

    ax1.set_xlabel(
        "Fitness"
    )

    ax1.set_ylabel(
        "Count"
    )

    ax2.hist(
        sizes,
        bins=20
    )

    ax2.set_title(
        "Program Size Distribution"
    )

    ax2.set_xlabel(
        "Nodes"
    )

    ax2.set_ylabel(
        "Count"
    )

    plt.tight_layout()

    if save_path:

        plt.savefig(
            save_path,
            dpi=150
        )

        print(
            f"Saved: {save_path}"
        )

    else:

        plt.show()

    plt.close()


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    print(
        "Visualisation module loaded."
    )

    print(
        "Available functions:"
    )

    print("- plot_evolution")
    print("- draw_program_tree")
    print("- plot_diversity")
