"""Warm-up args1: *args, **kwargs, keyword-only parameters.

Implement `total` and `make_url`, and make `timeout` keyword-only in
`connect`.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import pytest


def total(*nums: int) -> int:
    """total(1, 2, 3) == 6; total() == 0."""  # noqa: D402
    return sum(nums)


def make_url(base: str, *parts: str | int, **query: str | int) -> str:
    """make_url("https://x.com", "users", 42, page=2, sort="name")
    -> "https://x.com/users/42?page=2&sort=name"   (no "?" when there is no query).
    """  # noqa: D205, D402, E501
    path_str = "/" + "/".join(map(str, parts)) if parts else ""
    query_str = (
        "?"
        + "&".join(
            [
                f"{query_key}={query_value}"
                for query_key, query_value in query.items()
            ]
        )
        if query
        else ""
    )
    return f"{base}{path_str}{query_str}"


def connect(
    host: str, port: int = 5432, *, timeout: int = 10
) -> tuple[str, int, int]:
    """`timeout` must be keyword-only: connect("db", 5432, 3) must raise TypeError."""  # noqa: D402, E501
    return (host, port, timeout)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_total() -> None:
    """Test the total() function."""
    assert total(1, 2, 3) == 6  # noqa: PLR2004
    assert total() == 0


def test_make_url() -> None:
    """Test the make_url() function."""
    assert (
        make_url("https://x.com", "users", 42, page=2, sort="name")
        == "https://x.com/users/42?page=2&sort=name"
    )
    assert make_url("https://x.com") == "https://x.com"
    assert make_url("https://x.com", "a") == "https://x.com/a"


def test_connect_timeout_keyword_only() -> None:
    """Test the connect() function, ensuring timeout is keyword only."""
    assert connect("db") == ("db", 5432, 10)
    assert connect("db", timeout=3) == ("db", 5432, 3)
    with pytest.raises(TypeError, match="positional arguments"):
        # pyrefly: ignore[bad-argument-count]
        connect("db", 5432, 3)
