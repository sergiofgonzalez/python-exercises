"""Warm-up comprehensions1: list, dict and nested comprehensions.

Implement each function as a single comprehension (or generator expression).
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def squares_of_evens(nums: list[int]) -> list[int]:
    """[1, 2, 3, 4] -> [4, 16]."""
    return [num * num for num in nums if num % 2 == 0]


def word_lengths(words: list[str]) -> dict[str, int]:
    """['hi', 'hey'] -> {'hi': 2, 'hey': 3}."""
    return {s: len(s) for s in words}


def flatten_matrix_v0(matrix: list[list[int]]) -> list[int]:
    """[[1, 2], [3], []] -> [1, 2, 3]."""
    return [col_item for row in matrix for col_item in row]


def flatten_matrix_v1(matrix: list[list[int]]) -> list[int]:
    """[[1, 2], [3], []] -> [1, 2, 3] (using Python 3.15 star operator)."""
    # pyrefly: ignore[bad-return, not-a-type]
    return [*row for row in matrix]


def total_size_v0(files: list[tuple[str, int]]) -> int:
    """[('a.txt', 10), ('b.txt', 5)] -> 15.

    HINT:  (use a generator expression inside sum()).
    """
    sizes = [file_data[1] for file_data in files]
    return sum(sizes)


def total_size_v1(files: list[tuple[str, int]]) -> int:
    """[('a.txt', 10), ('b.txt', 5)] -> 15.

    HINT:  (use a generator expression inside sum()).
    """
    return sum(size for _, size in files)


def transpose(matrix: list[list[int]]) -> list[list[int]]:
    """[[1, 2, 3], [4, 5, 6]] -> [[1, 4], [2, 5], [3, 6]]."""
    return [list(elem) for elem in zip(*matrix, strict=True)]


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_squares_of_evens() -> None:
    """Test the squares_of_evens() function."""
    assert squares_of_evens([1, 2, 3, 4]) == [4, 16]


def test_word_lengths() -> None:
    """Test the word_lengths() function."""
    assert word_lengths(["hi", "hey"]) == {"hi": 2, "hey": 3}


def test_flatten_matrix() -> None:
    """Test the flatten_matrix() function (both implementations)."""
    assert flatten_matrix_v0([[1, 2], [3], []]) == [1, 2, 3]
    assert flatten_matrix_v1([[1, 2], [3], []]) == [1, 2, 3]


def test_total_size() -> None:
    """Test the total_size() function()."""
    assert total_size_v0([("a.txt", 10), ("b.txt", 5)]) == 15  # noqa: PLR2004
    assert total_size_v0([]) == 0
    assert total_size_v1([("a.txt", 10), ("b.txt", 5)]) == 15  # noqa: PLR2004
    assert total_size_v1([]) == 0


def test_transpose() -> None:
    """Test the transpose() function."""
    assert transpose([[1, 2, 3], [4, 5, 6]]) == [[1, 4], [2, 5], [3, 6]]
    assert transpose([[1, 2, 3], [4, 5, 6], [7, 8, 9]]) == [
        [1, 4, 7],
        [2, 5, 8],
        [3, 6, 9],
    ]
