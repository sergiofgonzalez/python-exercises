"""Warm-up itertools1: groupby, pairwise, product, count + islice.

Implement each function with the `itertools` module.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import itertools
from math.integer import isqrt


def runs(text: str) -> list[tuple[str, int]]:
    """'aaabcc' -> [('a', 3), ('b', 1), ('c', 2)]   (itertools.groupby)."""
    return [(c, len(list(group))) for c, group in itertools.groupby(text)]


def neighbours[T](items: list[T]) -> list[tuple[T, T]]:
    """[1, 2, 3] -> [(1, 2), (2, 3)]   (itertools.pairwise)."""
    return list(itertools.pairwise(items))


def all_variants(colors: list[str], sizes: list[str]) -> list[tuple[str, str]]:
    """(['red', 'blue'], ['S', 'M']) -> [('red', 'S'), ('red', 'M'), ('blue', 'S'), ('blue', 'M')]."""  # noqa: E501
    return list(itertools.product(colors, sizes))


def squares_over_v0(limit: int, n: int) -> list[int]:
    """The first n squares (1, 4, 9, ...) greater than limit.

    The imperative, less idiomatic approach using loops.
    """
    result = []
    i = 1
    while i * i <= limit:
        i += 1
    for _ in range(n):
        result.append(i * i)
        i += 1
    return result


def squares_over_v1(limit: int, n: int) -> list[int]:
    """The first n squares (1, 4, 9, ...) greater than limit.

    Using itertools.count and islice, but using a Math trick for start/stop.
    """
    nums_iterator = itertools.count(1, 1)
    squares_iterator = (i * i for i in nums_iterator)
    start = isqrt(limit)
    stop = start + n
    return list(itertools.islice(squares_iterator, start, stop))


def squares_over_v2(limit: int, n: int) -> list[int]:
    """The first n squares (1, 4, 9, ...) greater than limit.

    Using itertools.count and islice and generators across the board. It's by
    far the more idiomatic solution.
    """
    num_iterator = itertools.count(1)
    squares_iterator = (i * i for i in num_iterator)
    return list(
        itertools.islice((s for s in squares_iterator if s > limit), n)
    )


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_runs() -> None:
    """Test the runs() function."""
    assert runs("aaabcc") == [("a", 3), ("b", 1), ("c", 2)]
    assert runs("abca") == [("a", 1), ("b", 1), ("c", 1), ("a", 1)]


def test_neighbours() -> None:
    """Test the neighbours() function."""
    assert neighbours([1, 2, 3]) == [(1, 2), (2, 3)]
    assert neighbours([1]) == []


def test_all_variants() -> None:
    """Test the all_variants() function."""
    assert all_variants(["red", "blue"], ["S", "M"]) == [
        ("red", "S"),
        ("red", "M"),
        ("blue", "S"),
        ("blue", "M"),
    ]


def test_squares_over() -> None:
    """Test squares_over() function."""
    assert squares_over_v0(10, 3) == [16, 25, 36]
    assert squares_over_v1(10, 3) == [16, 25, 36]
    assert squares_over_v2(10, 3) == [16, 25, 36]
