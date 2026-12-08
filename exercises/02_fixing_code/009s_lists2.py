"""Warm-up lists2: mutating while iterating, order-preserving dedupe.

Fix both functions.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def remove_negatives_v0(nums: list[int]) -> None:
    """Remove negative numbers IN PLACE.

    The caller's list object is changed, nothing is returned.
    v0: first implementation
    """
    negatives = [n for n in nums if n < 0]
    for n in negatives:
        nums.remove(n)


def remove_negatives_v1(nums: list[int]) -> None:
    """Remove negative numbers IN PLACE.

    The caller's list object is changed, nothing is returned.
    v1: deleting by index from the back of the list to prevent skipping numbers
    """
    for i in reversed(range(len(nums))):
        if nums[i] < 0:
            del nums[i]


def remove_negatives_v2(nums: list[int]) -> None:
    """Remove negative numbers IN PLACE.

    The caller's list object is changed, nothing is returned.
    v2: idiomatic solution using slice assignment
    """
    # Slice assignment replaces the contents of the caller's list object
    # instead of rebinding the name.
    nums[:] = [n for n in nums if n >= 0]


def dedupe_keep_order_v0[T](items: list[T]) -> list[T]:
    """[3, 1, 3, 2, 1] -> [3, 1, 2] (first occurrence wins, order kept).

    v0: first imperative approach.
    """
    seen = set()
    deduped_items = []
    for item in items:
        if item not in seen:
            seen.add(item)
            deduped_items.append(item)
    return deduped_items


def dedupe_keep_order_v1[T](items: list[T]) -> list[T]:
    """[3, 1, 3, 2, 1] -> [3, 1, 2] (first occurrence wins, order kept).

    v1: using a dict, as it preserves order when re-converted to list.
    """
    return list(dict.fromkeys(items))


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_remove_negatives_in_place() -> None:
    """Test remove_negatives() ensuring the list is mutated (in place)."""
    # v0 tests
    nums = [-1, -2, 3, -4, -5, 6]
    same = nums
    assert remove_negatives_v0(nums) is None
    assert nums == [3, 6]
    assert nums is same

    # v1 tests
    nums = [-1, -2, 3, -4, -5, 6]
    same = nums
    assert remove_negatives_v1(nums) is None
    assert nums == [3, 6]
    assert nums is same

    # v2 tests
    nums = [-1, -2, 3, -4, -5, 6]
    same = nums
    assert remove_negatives_v2(nums) is None
    assert nums == [3, 6]
    assert nums is same


def test_dedupe_keep_order() -> None:
    """Test dedupe_keep_order() function."""
    # v0 tests
    assert dedupe_keep_order_v0([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe_keep_order_v0(["b", "a", "b"]) == ["b", "a"]
    assert dedupe_keep_order_v0([]) == []

    # v1 tests
    assert dedupe_keep_order_v1([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert dedupe_keep_order_v1(["b", "a", "b"]) == ["b", "a"]
    assert dedupe_keep_order_v1([]) == []
