# discovery/novelty_detector.py

"""
Detect genuinely novel algorithms.

Novelty is measured behaviourally:
two algorithms are equivalent if they produce
the same outputs on a fixed probe set.
"""

from typing import List
from typing import Callable
from typing import Dict
from typing import Any


# ============================================================
# Behaviour Fingerprint
# ============================================================

class BehaviourFingerprint:
    """
    Characterises an algorithm by its behaviour.
    """

    def __init__(
        self,
        func: Callable,
        probe_inputs: List[list]
    ):

        self.outputs = []

        for inp in probe_inputs:

            try:

                out = func(
                    list(inp),
                    len(inp)
                )

                if isinstance(out, list):
                    self.outputs.append(
                        tuple(out)
                    )
                else:
                    self.outputs.append(
                        ()
                    )

            except Exception:

                self.outputs.append(
                    ()
                )

        self.fingerprint = hash(
            tuple(self.outputs)
        )

    def distance_to(
        self,
        other: "BehaviourFingerprint"
    ) -> float:
        """
        Behavioural distance.

        0.0 = identical
        1.0 = completely different
        """

        if (
            len(self.outputs) == 0
            or len(other.outputs) == 0
        ):
            return 1.0

        matches = sum(
            a == b
            for a, b in zip(
                self.outputs,
                other.outputs
            )
        )

        return (
            1.0
            - matches /
            max(
                len(self.outputs),
                len(other.outputs)
            )
        )


# ============================================================
# Probe Inputs
# ============================================================

PROBE_INPUTS = [
    [3, 1, 2],
    [5, 4, 3, 2, 1],
    [1, 2, 3, 4, 5],
    [3, 3, 1, 1, 2],
    [7, 2, 8, 1, 9, 3],
    [10, 9, 8, 7, 6, 5, 4, 3, 2, 1],
]


# ============================================================
# Reference Algorithms
# ============================================================

def _bubble_sort(arr):

    n = len(arr)

    for i in range(n):

        for j in range(
            n - i - 1
        ):

            if arr[j] > arr[j + 1]:

                arr[j], arr[j + 1] = (
                    arr[j + 1],
                    arr[j]
                )

    return arr


def _insertion_sort(arr):

    for i in range(
        1,
        len(arr)
    ):

        key = arr[i]

        j = i - 1

        while (
            j >= 0
            and arr[j] > key
        ):

            arr[j + 1] = arr[j]

            j -= 1

        arr[j + 1] = key

    return arr


def _selection_sort(arr):

    for i in range(len(arr)):

        m = min(
            range(i, len(arr)),
            key=lambda k: arr[k]
        )

        arr[i], arr[m] = (
            arr[m],
            arr[i]
        )

    return arr


def _merge_sort(arr):

    if len(arr) <= 1:
        return arr

    mid = len(arr) // 2

    left = _merge_sort(
        arr[:mid]
    )

    right = _merge_sort(
        arr[mid:]
    )

    result = []

    i = 0
    j = 0

    while (
        i < len(left)
        and j < len(right)
    ):

        if left[i] <= right[j]:

            result.append(
                left[i]
            )

            i += 1

        else:

            result.append(
                right[j]
            )

            j += 1

    result.extend(
        left[i:]
    )

    result.extend(
        right[j:]
    )

    return result


# ============================================================
# Known Algorithm Database
# ============================================================

KNOWN_ALGORITHM_FINGERPRINTS = {}


def _init_known_algorithms():

    known = {

        "bubble_sort":
            lambda arr, n:
            _bubble_sort(
                list(arr)
            ),

        "insertion_sort":
            lambda arr, n:
            _insertion_sort(
                list(arr)
            ),

        "selection_sort":
            lambda arr, n:
            _selection_sort(
                list(arr)
            ),

        "merge_sort":
            lambda arr, n:
            _merge_sort(
                list(arr)
            ),

        "python_sorted":
            lambda arr, n:
            sorted(arr),
    }

    for name, func in known.items():

        KNOWN_ALGORITHM_FINGERPRINTS[
            name
        ] = BehaviourFingerprint(
            func,
            PROBE_INPUTS
        )


# Initialise database
_init_known_algorithms()


# ============================================================
# Novelty Detection
# ============================================================

def is_novel(
    func: Callable,
    threshold: float = 0.15
) -> Dict[str, Any]:

    """
    Compare algorithm against
    known sorting algorithms.
    """

    fp = BehaviourFingerprint(
        func,
        PROBE_INPUTS
    )

    distances = {

        name:
        fp.distance_to(
            known_fp
        )

        for (
            name,
            known_fp
        )

        in KNOWN_ALGORITHM_FINGERPRINTS.items()
    }

    nearest = min(
        distances,
        key=distances.get
    )

    nearest_distance = (
        distances[nearest]
    )

    return {

        "is_novel":
            nearest_distance > threshold,

        "min_distance":
            nearest_distance,

        "nearest_known":
            nearest,

        "distances":
            distances,
    }


# ============================================================
# Self Test
# ============================================================

if __name__ == "__main__":

    result = is_novel(
        lambda arr, n: sorted(arr)
    )

    print(
        "Novel:",
        result["is_novel"]
    )

    print(
        "Nearest:",
        result["nearest_known"]
    )

    print(
        "Distance:",
        result["min_distance"]
    )