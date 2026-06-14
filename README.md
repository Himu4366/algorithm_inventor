# Algorithm Inventor

A Genetic Programming framework for automated algorithm discovery built with DEAP.

## Overview

Algorithm Inventor evolves executable program trees using Genetic Programming (GP). Instead of manually designing algorithms, the framework searches through a space of possible program structures and evaluates them using domain-specific fitness functions.

The current implementation focuses on sorting algorithm discovery, where the system evolves candidate sorting procedures from primitive operations such as compare-and-swap, bubble passes, partitioning, rotations, and merge-based transformations.

The project includes:

* Typed Genetic Programming
* Evolutionary Search Engine
* Custom Primitive Libraries
* Fitness Evaluation Framework
* Novelty Detection
* Algorithm Extraction
* Human-Readable Interpretation
* Visualization Tools
* Checkpointing Support

## Architecture

```text
Algorithm Inventor
│
├── primitives/
│   ├── sorting.py
│   ├── searching.py
│   └── optimization.py
│
├── fitness/
│   ├── benchmarks.py
│   ├── evaluator.py
│   └── metrics.py
│
├── evolution/
│   ├── engine.py
│   └── operators.py
│
├── discovery/
│   ├── extractor.py
│   ├── interpreter.py
│   ├── novelty_detector.py
│   └── validator.py
│
├── visualize.py
├── config.py
└── main.py
```

## Example Discovery

One evolved algorithm discovered by the system:

```text
rbpass(
    rbpass(
        slh(
            bpass(
                bpass(
                    bpass(arr)
                )
            )
        )
    )
)
```

Interpreted as:

```text
reverse-bubble-pass(
    reverse-bubble-pass(
        sort-left-half(
            bubble-pass(
                bubble-pass(
                    bubble-pass(arr)
                )
            )
        )
    )
)
```

## Installation

```bash
git clone https://github.com/YOUR_USERNAME/algorithm-inventor.git

cd algorithm-inventor

python -m venv venv

venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python main.py
```

## Research Direction

The long-term goal is to transform the framework from a domain-specific sorting algorithm explorer into a general-purpose algorithm discovery platform capable of evolving decision procedures, optimization strategies, search heuristics, and symbolic models across multiple domains.

## Technologies

* Python
* DEAP
* NumPy
* Matplotlib
* NetworkX
* Graphviz
* PyTest

## License

MIT License
