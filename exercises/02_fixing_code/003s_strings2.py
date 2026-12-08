"""Warm-up strings2: f-string formatting.

Make each function return exactly the string the tests expect. Use f-string
format specs.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def format_price(amount: float) -> str:
    """1234.5 -> '$1,234.50'."""
    return f"${amount:,.2f}"


def format_row(name: str, qty: int) -> str:
    """Name left-aligned in 10 chars, qty right-aligned in 5: 'apple     |    3'."""  # noqa: E501
    return f"{name:<10}|{qty:>5}"


def debug_line(user_id: int, ok: bool) -> str:  # noqa: FBT001
    """Exactly: 'user_id=42 ok=True'."""
    return f"{user_id=} {ok=}"


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_format_price() -> None:
    """Test the format_price() function."""
    assert format_price(1234.5) == "$1,234.50"
    assert format_price(0) == "$0.00"
    assert format_price(1000000) == "$1,000,000.00"


def test_format_row() -> None:
    """Test the format_row() function."""
    assert format_row("apple", 3) == "apple     |    3"
    assert format_row("kiwi", 120) == "kiwi      |  120"


def test_debug_line() -> None:
    """Test the debug_line() function."""
    assert debug_line(42, True) == "user_id=42 ok=True"  # noqa: FBT003
