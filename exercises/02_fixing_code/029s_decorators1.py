"""Warm-up decorators1: writing a decorator with functools.wraps.

Fix count_calls: the wrapped function must work normally and keep its name
and docstring.
"""

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import functools
from typing import Protocol, cast
lazy from collections.abc import Callable


def count_calls[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Decorator. wrapper.calls is the number of calls so far.

    The decorated function keeps its __name__ and __doc__.
    """

    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Increment the number of calls using a variable of the function."""
        # Type checker don't see wrapper.calls, because it models functions as
        # FunctionType with a fixed set of attributes and `calls` is not in
        # there
        # pyrefly: ignore[missing-attribute]
        wrapper.calls += 1
        return fn(*args, **kwargs)

    # Type checker don't see wrapper.calls, because it models functions as
    # FunctionType with a fixed set of attributes and `calls` is not in
    # there
    # pyrefly: ignore[missing-attribute]
    wrapper.calls = 0
    return wrapper


# A way to avoid the type checker errors is to reimplement the decorator as a
# class
# Note that this requires taking a step back and understanding that a decorator
# is a function that surrounds another one adding extra functionality (in this
# case, keeping track of the number of calls).
# When using a class, we just need to make the class callable implementing
# __call__ .
# Note that:
# - the class __init__ will be invoked when applying the decorator to a
# function
# - the class __call__ will be invoked when the decorated function is called.
class count_calls_v2[**P, R]:  # noqa: N801
    """Class-based decorator that keeps track of the number of calls.

    Attributes:
        calls: The number of times the decorated function has been called.
    """

    # Declaring the __name__ attribute that functools.update_wrapper will set
    __name__: str

    def __init__(self, fn: Callable[P, R]) -> None:
        """Initialize an instance with calls = 0."""
        self.fn = fn
        functools.update_wrapper(self, self.fn)
        self.calls = 0

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R:
        """Increment the number of calls and invoke the function."""
        self.calls += 1
        return self.fn(*args, **kwargs)


# An alternative way to a class-based decorator makes use of Protocol, keeping
# the usual, wrapper function-based decorator.
# A Protocol describes a type by its members (attributes and methods).
# (think of it as a sort of a fancy duck-typing)


class CountedCallable[**P, R](Protocol):
    """A callable type to keep track of the number of calls and a __name__.

    Attributes:
        calls: The number of times the decorated function has been called.
        __name__: The name of the decorated function.
    """

    calls: int
    __name__: str

    def __call__(self, *args: P.args, **kwargs: P.kwargs) -> R:
        """Make the instance callable."""


def count_calls_v3[**P, R](fn: Callable[P, R]) -> CountedCallable[P, R]:
    """Count the calls to the decorated function in its calls attribute.

    The decorated function keeps its __name__ and __doc__.
    """

    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Increment the number of calls using a variable of the function."""
        counted_wrapper.calls += 1
        return fn(*args, **kwargs)

    counted_wrapper = cast("CountedCallable[P, R]", wrapper)
    counted_wrapper.calls = 0
    return counted_wrapper


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_counts_and_passes_arguments() -> None:
    """Test @count_calls tracks the number of calls in calls attribute."""

    @count_calls
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add(1, 2) == 3  # noqa: PLR2004
    assert add(1, b=5) == 6  # noqa: PLR2004
    # pyrefly: ignore[missing-attribute]
    assert add.calls == 2  # noqa: PLR2004


def test_keeps_metadata() -> None:
    """Test @count_calls preserves the function metadata."""

    @count_calls
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."


# --- v2 tests ---


def test_counts_and_passes_arguments_v2() -> None:
    """Test @count_calls_v2 tracks the number of calls in calls attribute."""

    @count_calls_v2
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add(1, 2) == 3  # noqa: PLR2004
    assert add(1, b=5) == 6  # noqa: PLR2004
    assert add.calls == 2  # noqa: PLR2004


def test_keeps_metadata_v2() -> None:
    """Test @count_calls_v2 preserves the function metadata."""

    @count_calls_v2
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."


# --- v3 tests ---


def test_counts_and_passes_arguments_v3() -> None:
    """Test @count_calls_v3 tracks the number of calls in calls attribute."""

    @count_calls_v3
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add(1, 2) == 3  # noqa: PLR2004
    assert add(1, b=5) == 6  # noqa: PLR2004
    assert add.calls == 2  # noqa: PLR2004


def test_keeps_metadata_v3() -> None:
    """Test @count_calls_v3 preserves the function metadata."""

    @count_calls_v3
    def add(a: int, b: int = 0) -> int:
        """Add two numbers."""
        return a + b

    assert add.__name__ == "add"
    assert add.__doc__ == "Add two numbers."
