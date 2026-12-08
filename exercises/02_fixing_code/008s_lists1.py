"""Warm-up lists1: aliasing, shallow and deep copies.

Fix the functions so they never change the caller's data by accident.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

from copy import deepcopy


def add_default_tags(tags: list[str]) -> list[str]:
    """Return a NEW list: tags + ["new"]. The caller's list must not change."""
    return [*tags, "new"]


def make_board_v0(n: int) -> list[list[str]]:
    """An n x n board of ".".

    Changing one cell must not change any other cell.
    v0: first implementation, mostly imperative, not idiomatic at all.
    """
    board = []
    for _ in range(n):
        row = []
        for _ in range(n):
            row.append(".")  # noqa: PERF401
        board.append(row)
    return board


def make_board_v1(n: int) -> list[list[str]]:
    """An n x n board of ".".

    Changing one cell must not change any other cell.
    v1: second implementation, with a list comprehension on the inner loop.
    """
    board = []
    for _ in range(n):
        row = ["." for _ in range(n)]
        board.append(row)
    return board


def make_board_v2(n: int) -> list[list[str]]:
    """An n x n board of ".".

    Changing one cell must not change any other cell.
    v2: third implementation, using list comprehensions.
    """
    return [["." for _ in range(n)] for _ in range(n)]


def make_board_v3(n: int) -> list[list[str]]:
    """An n x n board of ".".

    Changing one cell must not change any other cell.
    v3: fourth implementation, using single list comprehension and ["."] * n
    """
    # ["."] * n is safe because strings are immutable
    return [["."] * n for _ in range(n)]


def copy_grid[T](grid: list[list[T]]) -> list[list[T]]:
    """A copy of a list of lists that is completely independent of the original."""  # noqa: E501
    return deepcopy(grid)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_add_default_tags_returns_new_list() -> None:
    """Test the add_default_tags() function ensuring a new list is returned."""
    tags = ["a"]
    result = add_default_tags(tags)
    assert result == ["a", "new"]
    assert tags == ["a"]
    assert result is not tags  # is not check identity, not contents


def test_board_cells_are_independent() -> None:
    """Test the make_board() function ensuring cells are independent."""
    # v0 tests
    board = make_board_v0(3)
    board[0][0] = "X"
    assert board == [["X", ".", "."], [".", ".", "."], [".", ".", "."]]

    # v1 tests
    board = make_board_v1(3)
    board[0][0] = "X"
    assert board == [["X", ".", "."], [".", ".", "."], [".", ".", "."]]

    # v2 tests
    board = make_board_v2(3)
    board[0][0] = "X"
    assert board == [["X", ".", "."], [".", ".", "."], [".", ".", "."]]

    # v3 tests
    board = make_board_v3(3)
    board[0][0] = "X"
    assert board == [["X", ".", "."], [".", ".", "."], [".", ".", "."]]


def test_copy_grid_is_deep() -> None:
    """Test the copy_grid() function ensuring it's a deep copy."""
    grid = [[1, 2], [3, 4]]
    copy = copy_grid(grid)
    copy[0][0] = 99
    assert grid == [[1, 2], [3, 4]]
