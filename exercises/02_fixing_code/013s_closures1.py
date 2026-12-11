"""Warm-up closures1: closures, late binding, nonlocal.

Fix both functions.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

from functools import partial
lazy from collections.abc import Callable


def make_multipliers_v0() -> list[Callable[[float], float]]:
    """Return [f0, f1, f2, f3] where fi(x) == i * x."""
    # the problem is that the closure looks up i when it is called, not when it
    #  is defined, and by then, the loop has finished so i == 3.
    # solving with partial() which binds i early,
    return [partial(lambda x, i: i * x, i=i) for i in range(4)]


def make_multipliers_v1() -> list[Callable[[float], float]]:
    """Return [f0, f1, f2, f3] where fi(x) == i * x."""

    # the problem is that the closure looks up i when it is called, not when it
    #  is defined, and by then, the loop has finished so i == 3.
    # One way to fix it is to use a factory function: each call creates a new
    # scope with its own i
    def _make_mult(i: int) -> Callable[[float], float]:
        def f(x: float) -> float:
            return i * x

        return f

    return [_make_mult(i) for i in range(4)]


def make_multipliers_v2() -> list[Callable[[float], float]]:
    """Return [f0, f1, f2, f3] where fi(x) == i * x."""
    # the problem is that the closure looks up i when it is called, not when it
    #  is defined, and by then, the loop has finished so i == 3.
    # Another way is to define a function having i as default argument
    result: list[Callable[[float], float]] = []
    for i in range(4):

        def f(x: float, i: int = i) -> float:
            return i * x

        result.append(f)

    return result


def make_multipliers_v3() -> list[Callable[[float], float]]:
    """Return [f0, f1, f2, f3] where fi(x) == i * x."""
    # the problem is that the closure looks up i when it is called, not when it
    #  is defined, and by then, the loop has finished so i == 3.
    # Another way is to define a lambda function with default arguments. This
    # one provides a more concise solution, but feels more difficult to read
    return [lambda x, i=i: i * x for i in range(4)]


def make_counter() -> Callable[[], int]:
    """Return a function that returns 1, 2, 3, ... on each call. Counters are independent."""  # noqa: E501

    def counter() -> int:
        nonlocal count
        count += 1
        return count

    count = 0
    return counter


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_multipliers_v0() -> None:
    """Test the make_multipliers() function."""
    fs = make_multipliers_v0()
    assert [f(10) for f in fs] == [0, 10, 20, 30]


def test_multipliers_v1() -> None:
    """Test the make_multipliers() function."""
    fs = make_multipliers_v1()
    assert [f(10) for f in fs] == [0, 10, 20, 30]


def test_multipliers_v2() -> None:
    """Test the make_multipliers() function."""
    fs = make_multipliers_v2()
    assert [f(10) for f in fs] == [0, 10, 20, 30]


def test_multipliers_v3() -> None:
    """Test the make_multipliers() function."""
    fs = make_multipliers_v3()
    assert [f(10) for f in fs] == [0, 10, 20, 30]


def test_counter() -> None:
    """Test the make_counter() function."""
    c1, c2 = make_counter(), make_counter()
    assert [c1(), c1(), c1()] == [1, 2, 3]
    assert c2() == 1
