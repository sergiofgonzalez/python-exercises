"""Warm-up numbers1: integer division, modulo, float comparison."""

from math import isclose

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def split_bill(total_cents: int, people: int) -> tuple[int, int]:
    """Split an amount in cents. Return (cents_each, cents_left_over), both ints."""  # noqa: E501
    each = total_cents // people
    left = total_cents - each * people
    return each, left


def last_digit(n: int) -> int:
    """Last decimal digit of n, also for negative n."""
    return abs(n) % 10


def close_enough(a: float, b: float) -> bool:
    """True if two floats are equal up to rounding error."""
    return isclose(a, b)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_split_bill() -> None:
    """Test the split_bill function."""
    assert split_bill(1000, people=3) == (333, 1)
    each, left = split_bill(1000, 3)
    assert isinstance(each, int)
    assert isinstance(left, int)
    assert split_bill(900, 3) == (300, 0)


def test_last_digit() -> None:
    """Test the last_digit function."""
    assert last_digit(1234) == 4  # noqa: PLR2004
    assert last_digit(-47) == 7  # noqa: PLR2004
    assert last_digit(0) == 0


def test_close_enough() -> None:
    """Test the close_enough function."""
    assert close_enough(0.1 + 0.2, 0.3)
    assert not close_enough(0.1, 0.2)
