"""Warm-up tuples1: tuples and unpacking.

Implement the functions (replace `raise NotImplementedError`). Use tuple
unpacking.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def min_max(nums: list[int]) -> tuple[int, int]:
    """Return (smallest, largest) as a tuple."""
    return min(nums), max(nums)


def head_tail[T](items: list[T]) -> tuple[T, list[T]]:
    """[1, 2, 3, 4] -> (1, [2, 3, 4]). Use star unpacking: first, *rest."""
    first, *rest = items
    return first, rest


def swap_pairs_v0(pairs: list[tuple[int, str]]) -> list[tuple[str, int]]:
    """[(1, "a"), (2, "b")] -> [("a", 1), ("b", 2)]."""
    # v0: is mostly imperative and not very idiomatic
    result = []
    for pair in pairs:
        result.append((pair[1], pair[0]))  # noqa: PERF401
    return result


def swap_pairs_v1(pairs: list[tuple[int, str]]) -> list[tuple[str, int]]:
    """[(1, "a"), (2, "b")] -> [("a", 1), ("b", 2)]."""
    # v1: is a bit more idiomatic
    return [(second, first) for first, second in pairs]


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_min_max() -> None:
    """Test the min_max() function."""
    assert min_max([3, 1, 4, 1, 5]) == (1, 5)
    assert isinstance(min_max([2]), tuple)


def test_head_tail() -> None:
    """Test the head_tail() function."""
    assert head_tail([1, 2, 3, 4]) == (1, [2, 3, 4])
    assert head_tail(["only"]) == ("only", [])


def test_swap_pairs_v0() -> None:
    """Test the swap_pairs_v0() function."""
    assert swap_pairs_v0([(1, "a"), (2, "b")]) == [("a", 1), ("b", 2)]
    assert swap_pairs_v0([]) == []


def test_swap_pairs_v1() -> None:
    """Test the swap_pairs_v1() function."""
    assert swap_pairs_v1([(1, "a"), (2, "b")]) == [("a", 1), ("b", 2)]
    assert swap_pairs_v1([]) == []
