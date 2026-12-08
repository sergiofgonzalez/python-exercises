"""Warm-up sets1: set operations.

Implement the functions with set operations. `has_duplicates` must be fast
(O(n)).
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import time


def common_friends(a: list[str], b: list[str]) -> list[str]:
    """Names in both lists, sorted."""
    return sorted(set(a) & set(b))


def only_in_first(a: list[str], b: list[str]) -> list[str]:
    """Names in a but not in b, sorted, without duplicates."""
    return sorted(set(a) - set(b))


def has_duplicates(items: list[int]) -> bool:
    """True if any item appears more than once."""
    return len(set(items)) < len(items)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_common_friends() -> None:
    """Test the common_friends() function."""
    assert common_friends(["ann", "bob", "cid"], ["cid", "ann", "dan"]) == [
        "ann",
        "cid",
    ]


def test_only_in_first() -> None:
    """Test the only_in_first() function."""
    assert only_in_first(["ann", "bob", "ann"], ["bob"]) == ["ann"]


def test_has_duplicates() -> None:
    """Test the has_duplicates() function."""
    assert has_duplicates([1, 2, 1])
    assert not has_duplicates([1, 2, 3])
    assert not has_duplicates([])


def test_has_duplicates_is_fast() -> None:
    """Test that has_duplicates() implementation is fast."""
    t0 = time.perf_counter()
    assert not has_duplicates(list(range(200_000)))
    assert time.perf_counter() - t0 < 1.0
