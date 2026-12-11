"""Warm-up defaults1: mutable and time-dependent default arguments.

Fix the default arguments. Defaults are evaluated ONCE, when `def` runs.
"""

import time

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


def add_item(item: str, basket: list[str] | None = None) -> list[str]:
    """Append item to basket and return it. A call without basket starts a new, empty one."""  # noqa: E501
    # if you use [] as default value, the list is created once, when `def`
    # runs, so every call without basket shares it and sees the items added
    # by previous calls.
    # This is general: Any function call that's used as a parameter default
    # will only be performed once, at definition time. The returned value will
    # then be reused by all calls to the function, which can lead to unexpected
    #  behaviour.
    if basket is None:
        basket = []
    basket.append(item)
    return basket


def log_event(name: str, when: float | None = None) -> tuple[str, float]:
    """Return (name, timestamp). Without `when`, use the time of the CALL."""
    # if you use time.time() as default value for when, it is called once,
    # when `def` runs, so every call without when gets that same timestamp
    # instead of the time of the call.
    # This is general: Any function call that's used as a parameter default
    # will only be performed once, at definition time. The returned value will
    # then be reused by all calls to the function, which can lead to unexpected
    #  behaviour.
    if when is None:
        when = time.time()
    return (name, when)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_new_basket_each_call() -> None:
    """Test add_item() function ensuring you get a new basket in each call."""
    assert add_item("apple") == ["apple"]
    assert add_item("pear") == ["pear"]


def test_existing_basket() -> None:
    """Test add_item() function ensuring you can pass an existing basket."""
    basket = ["milk"]
    assert add_item("egg", basket) == basket  # test inline replacement
    assert basket == ["milk", "egg"]  # test contents of the basket


def test_timestamp_is_call_time() -> None:
    """Test the log_event() function ensuring it reports the calling time."""
    _, t1 = log_event("a")
    time.sleep(0.05)
    _, t2 = log_event("b")
    assert t2 - t1 >= 0.04  # noqa: PLR2004


def test_explicit_time() -> None:
    """Test the log_event() function ensuring it reports the time you pass."""
    assert log_event("x", when=123.0) == ("x", 123.0)
