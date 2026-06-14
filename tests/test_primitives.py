# tests/test_primitives.py

from primitives.sorting import (
    swap_if_greater,
    bubble_pass,
    merge_halves,
    partition_pivot,
    rotate_left,
    rotate_right,
    min_to_front,
)


def test_swap_if_greater():
    assert swap_if_greater([3, 1], 0, 1) == [1, 3]

    # already ordered
    assert swap_if_greater([1, 3], 0, 1) == [1, 3]

    # empty array safety
    assert swap_if_greater([], 0, 1) == []


def test_bubble_pass():
    result = bubble_pass([3, 2, 1])

    # largest element moves to end
    assert result == [2, 1, 3]


def test_merge_halves():
    arr = [1, 3, 2, 4]

    assert merge_halves(arr) == [1, 2, 3, 4]


def test_partition():
    arr = [3, 1, 4, 1, 5, 9, 2]

    result = partition_pivot(arr)

    pivot = arr[-1]

    idx = result.index(pivot)

    assert all(x <= pivot for x in result[:idx])
    assert all(x > pivot for x in result[idx + 1:])


def test_rotate():
    assert rotate_left(
        [1, 2, 3, 4],
        2
    ) == [3, 4, 1, 2]

    assert rotate_right(
        [1, 2, 3, 4],
        1
    ) == [4, 1, 2, 3]


def test_min_to_front():
    result = min_to_front([3, 1, 2])

    assert result[0] == 1


def test_safe_indices():
    result = swap_if_greater(
        [1, 2, 3],
        100,
        200
    )

    assert len(result) == 3


if __name__ == "__main__":

    test_swap_if_greater()
    test_bubble_pass()
    test_merge_halves()
    test_partition()
    test_rotate()
    test_min_to_front()
    test_safe_indices()

    print("All primitive tests passed!")
