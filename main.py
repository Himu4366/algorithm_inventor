# main.py

"""
Automated Algorithm Inventor

Examples:

python main.py

python main.py --generations 50

python main.py --population 200

python main.py --seed 123
"""

import argparse
import json
import os

from evolution.engine import AlgorithmInventor

from discovery.extractor import (
    extract_top_algorithms
)

from discovery.interpreter import (
    describe_algorithm
)

from discovery.novelty_detector import (
    is_novel
)

from discovery.validator import (
    validate_algorithm
)

from visualize import (
    plot_evolution,
    plot_diversity,
    draw_program_tree
)

from fitness.benchmarks import (
    HARD_SUITE
)


# ============================================================
# Main
# ============================================================

def main():

    parser = argparse.ArgumentParser(
        description="Automated Algorithm Inventor"
    )

    parser.add_argument(
        "--domain",
        default="sorting"
    )

    parser.add_argument(
        "--generations",
        type=int,
        default=20
    )

    parser.add_argument(
        "--population",
        type=int,
        default=100
    )

    parser.add_argument(
        "--seed",
        type=int,
        default=42
    )

    parser.add_argument(
        "--output-dir",
        default="results"
    )

    parser.add_argument(
        "--max-height",
        type=int,
        default=8
    )

    args = parser.parse_args()

    os.makedirs(
        args.output_dir,
        exist_ok=True
    )

    config = {

        "domain":
            args.domain,

        "n_gen":
            args.generations,

        "n_pop":
            args.population,

        "seed":
            args.seed,

        "max_height":
            args.max_height,

        "verbose":
            True,
    }

    print("=" * 60)
    print("AUTOMATED ALGORITHM INVENTOR")
    print("=" * 60)

    print(
        f"Domain: {args.domain}"
    )

    print(
        f"Generations: {args.generations}"
    )

    print(
        f"Population: {args.population}"
    )

    print(
        f"Seed: {args.seed}"
    )

    print("=" * 60)

    # --------------------------------------------------
    # Run Evolution
    # --------------------------------------------------

    inventor = AlgorithmInventor()

    hof, log = inventor.run()

    # --------------------------------------------------
    # Visualisations
    # --------------------------------------------------

    plot_evolution(
        log,
        save_path=os.path.join(
            args.output_dir,
            "evolution_curve.png"
        )
    )

    if inventor.pop is not None:

        plot_diversity(
            inventor.pop,
            save_path=os.path.join(
                args.output_dir,
                "population_diversity.png"
            )
        )

    # --------------------------------------------------
    # Analyse Best Programs
    # --------------------------------------------------

    top = extract_top_algorithms(
        hof,
        n=5
    )

    print()
    print(
        f"Top {len(top)} Algorithms"
    )

    results = []

    for rank, algo in enumerate(
        top,
        start=1
    ):

        print()
        print("-" * 60)

        print(
            f"Rank {rank}"
        )

        print(
            describe_algorithm(
                algo.individual,
                algo.fitness
            )
        )

        draw_program_tree(
            algo.individual,
            title=f"Rank {rank}",
            save_path=os.path.join(
                args.output_dir,
                f"tree_rank_{rank}.png"
            )
        )

        try:

            compiled = (
                inventor.toolbox.compile(
                    expr=algo.individual
                )
            )

            validation = (
                validate_algorithm(
                    compiled,
                    HARD_SUITE,
                    verbose=True
                )
            )

            novelty = is_novel(
                compiled
            )

        except Exception:

            validation = {
                "correctness": 0.0
            }

            novelty = {

                "is_novel": False,

                "nearest_known":
                    "unknown",

                "min_distance":
                    0.0,
            }

        print()

        print(
            "Novel:"
            if novelty["is_novel"]
            else "Known Variant:"
        )

        print(
            novelty["nearest_known"]
        )

        results.append({

            "rank":
                rank,

            "fitness":
                algo.fitness,

            "tree":
                str(algo.individual),

            "validation_correctness":
                validation["correctness"],

            "is_novel":
                novelty["is_novel"],

            "nearest_known":
                novelty["nearest_known"],

            "novelty_distance":
                novelty["min_distance"],
        })

    # --------------------------------------------------
    # Save Report
    # --------------------------------------------------

    report_path = os.path.join(
        args.output_dir,
        "discovery_report.json"
    )

    with open(
        report_path,
        "w"
    ) as f:

        json.dump(
            results,
            f,
            indent=2
        )

    print()
    print(
        "Results saved:"
    )

    print(report_path)


# ============================================================
# Entry Point
# ============================================================

if __name__ == "__main__":
    main()
