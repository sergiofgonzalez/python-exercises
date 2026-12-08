"""Warm-up truthiness1: truthy / falsy values and None.

Fix the functions. Careful: 0, '' and [] are all falsy, but they are not
None.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

from collections.abc import Sized


def get_port(config: dict[str, int]) -> int:
    """config["port"] if present (0 is a valid port!), else 8080."""
    return config.get("port", 8080)


def has_items(cart: list | None) -> bool:
    """True if cart (a list, or None) has at least one item."""
    if isinstance(cart, list):
        return len(cart) > 0
    return False


def describe(value: object) -> str:
    """'none' for None, 'empty' for an empty string/container, else 'value'."""
    if value is None:
        return "none"
    if isinstance(value, Sized) and not value:
        return "empty"
    return "value"


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_get_port() -> None:
    """Test the get_port() function."""
    assert get_port({"port": 5432}) == 5432  # noqa: PLR2004
    assert get_port({"port": 0}) == 0
    assert get_port({}) == 8080  # noqa: PLR2004


def test_has_items() -> None:
    """Test the has_items() function."""
    assert not has_items(None)
    assert not has_items([])
    assert has_items([0])


def test_describe() -> None:
    """Test the describe function."""
    assert describe(None) == "none"
    assert describe("") == "empty"
    assert describe([]) == "empty"
    assert describe([0]) == "value"
    assert describe("x") == "value"
    assert describe(0) == "value"
