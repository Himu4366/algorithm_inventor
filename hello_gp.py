import operator
import random
import math
import numpy as np
from deap import algorithms, base, creator, gp, tools

# ── Primitive set: operations available to the evolved programs ──────────────
pset = gp.PrimitiveSet("MAIN", 1) # 1 input variable (x)
pset.addPrimitive(operator.add, 2)
pset.addPrimitive(operator.sub, 2)
pset.addPrimitive(operator.mul, 2)
pset.addPrimitive(lambda x: x if x != 0 else 1, 1, name="protect_zero")
pset.addEphemeralConstant("rand_c", lambda: random.uniform(-5, 5))
pset.renameArguments(ARG0='x')

# ── Fitness and Individual types ─────────────────────────────────────────────
creator.create("FitnessMin", base.Fitness, weights=(-1.0,)) # minimise error
creator.create("Individual", gp.PrimitiveTree, fitness=creator.FitnessMin)
toolbox = base.Toolbox()
toolbox.register("expr", gp.genHalfAndHalf, pset=pset, min_=1, max_=2)
toolbox.register("individual", tools.initIterate, creator.Individual, toolbox.expr)
toolbox.register("population", tools.initRepeat, list, toolbox.individual)
toolbox.register("compile", gp.compile, pset=pset)

# ── Target function: x^4 + x^3 + x^2 + x ────────────────────────────────────
def target(x):
    return x**4 + x**3 + x**2 + x
X = np.linspace(-1, 1, 20)
Y = np.array([target(x) for x in X])

def evaluate(individual):
    func = toolbox.compile(expr=individual)
    predictions = np.array([func(x) for x in X])
    error = np.mean((predictions - Y) ** 2)
    return (error,)

toolbox.register("evaluate", evaluate)
toolbox.register("select", tools.selTournament, tournsize=3)
toolbox.register("mate", gp.cxOnePoint)
toolbox.register("expr_mut", gp.genFull, min_=0, max_=2)
toolbox.register("mutate", gp.mutUniform, expr=toolbox.expr_mut, pset=pset)

# ── Bloat control: penalise overly large programs ────────────────────────────
# ── Bloat control ────────────────────────────────────────────

toolbox.decorate(
    "mate",
    gp.staticLimit(key=operator.attrgetter("height"), max_value=17)
)

toolbox.decorate(
    "mutate",
    gp.staticLimit(key=operator.attrgetter("height"), max_value=17)
)

if __name__ == "__main__":

    random.seed(42)

    pop = toolbox.population(n=300)

    hof = tools.HallOfFame(1)

    stats = tools.Statistics(lambda ind: ind.fitness.values)
    stats.register("avg", np.mean)
    stats.register("min", np.min)

    pop, log = algorithms.eaSimple(
        pop,
        toolbox,
        cxpb=0.5,
        mutpb=0.1,
        ngen=40,
        stats=stats,
        halloffame=hof,
        verbose=True
    )

    best = hof[0]

    print(f"\nBest program found: {best}")
    print(f"Best fitness (MSE): {best.fitness.values[0]:.6f}")
    print(f"Program size: {len(best)} nodes")

from deap import gp
import graphviz

nodes, edges, labels = gp.graph(best)

dot = graphviz.Graph()

for node in nodes:
    dot.node(str(node), labels[node])

for edge in edges:
    dot.edge(str(edge[0]), str(edge[1]))

dot.render("best_program_tree", format="png", cleanup=True)

print("Tree saved as best_program_tree.png")