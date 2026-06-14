# evolution/engine.py

import random
import operator

import numpy as np

from deap import algorithms
from deap import base
from deap import creator
from deap import gp
from deap import tools

from primitives import build_sorting_pset
from fitness.evaluator import evaluate_sorting


# --------------------------------------------------
# DEAP Types
# --------------------------------------------------

if not hasattr(creator, "FitnessMax"):

    creator.create(
        "FitnessMax",
        base.Fitness,
        weights=(1.0,)
    )

if not hasattr(creator, "Individual"):

    creator.create(
        "Individual",
        gp.PrimitiveTree,
        fitness=creator.FitnessMax
    )


# --------------------------------------------------
# Algorithm Inventor
# --------------------------------------------------

class AlgorithmInventor:

    def __init__(self):

        self.pset = build_sorting_pset()

        self.toolbox = base.Toolbox()

        self.pop = None

        self._setup_toolbox()

    def _setup_toolbox(self):

        self.toolbox.register(
            "expr",
            gp.genHalfAndHalf,
            pset=self.pset,
            min_=1,
            max_=3
        )

        self.toolbox.register(
            "individual",
            tools.initIterate,
            creator.Individual,
            self.toolbox.expr
        )

        self.toolbox.register(
            "population",
            tools.initRepeat,
            list,
            self.toolbox.individual
        )

        self.toolbox.register(
            "compile",
            gp.compile,
            pset=self.pset
        )

        self.toolbox.register(
            "evaluate",
            evaluate_sorting,
            toolbox=self.toolbox
        )

        self.toolbox.register(
            "select",
            tools.selTournament,
            tournsize=3
        )

        self.toolbox.register(
            "mate",
            gp.cxOnePoint
        )

        self.toolbox.register(
            "expr_mut",
            gp.genFull,
            min_=0,
            max_=2
        )

        self.toolbox.register(
            "mutate",
            gp.mutUniform,
            expr=self.toolbox.expr_mut,
            pset=self.pset
        )

        self.toolbox.decorate(
            "mate",
            gp.staticLimit(
                key=operator.attrgetter("height"),
                max_value=8
            )
        )

        self.toolbox.decorate(
            "mutate",
            gp.staticLimit(
                key=operator.attrgetter("height"),
                max_value=8
            )
        )

    def run(self):

        random.seed(42)

        np.random.seed(42)

        self.pop = self.toolbox.population(
            n=100
        )

        hof = tools.HallOfFame(1)

        stats = tools.Statistics(
            lambda ind: ind.fitness.values[0]
        )

        stats.register(
            "avg",
            np.mean
        )

        stats.register(
            "max",
            np.max
        )

        self.pop, log = algorithms.eaSimple(
            self.pop,
            self.toolbox,
            cxpb=0.7,
            mutpb=0.2,
            ngen=20,
            stats=stats,
            halloffame=hof,
            verbose=True
        )

        return hof, log


if __name__ == "__main__":

    inventor = AlgorithmInventor()

    hof, log = inventor.run()

    print()

    print("Best Program:")
    print(hof[0])

    print()

    print("Fitness:")
    print(hof[0].fitness.values)