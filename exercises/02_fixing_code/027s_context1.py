"""Warm-up context1: writing a context-manager class.

Fix Timer and implement Tag.
"""

import time
from typing import Self
lazy from types import TracebackType

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


class Timer:
    """with Timer() as t: ...

    Afterwards t.elapsed is the number of seconds the block took.
    Exceptions inside the block must propagate.
    """

    # Declare instance variables (as there's no __init__)
    start: float
    elapsed: float

    def __enter__(self) -> Self:
        """Start the timer."""
        self.start = time.perf_counter()
        return self

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Stop the timer and bubble-up exceptions by returning None.

        Note:
            When returning True, you indicate the __exit__ method will handle
            the exception and swallow it. By returning a "falsy" you indicate
            __exit__ doesn't suppress exceptions, and it's a better practice
            than returning False to inform the type checker it always
            propagates (returning a bool means it may suppress/propagate).
        """
        self.elapsed = time.perf_counter() - self.start


class Tag:
    """with Tag(out, "b"): out.append("hi")  ->  out == ["<b>", "hi", "</b>"].

    The closing tag is written even if the block raises.

    Attributes:
        out: The list in which the output will be appended to.
        name: The tag name (e.g., 'b' for <b>, 'div' for <div>', ...).
    """

    def __init__(self, out: list[str], name: str) -> None:
        """Initialize a Tag instance."""
        self.out = out
        self.name = name

    def __enter__(self) -> list[str]:
        """Write the opening tag and return the underlying list."""
        self.out.append(f"<{self.name}>")
        return self.out

    def __exit__(
        self,
        exception_type: type[BaseException] | None,
        exception_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> None:
        """Write closing tag and bubble up exceptions.

        Note:
            When returning True, you indicate the __exit__ method will handle
            the exception and swallow it. By returning a "falsy" you indicate
            __exit__ doesn't suppress exceptions, and it's a better practice
            than returning False to inform the type checker it always
            propagates (returning a bool means it may suppress/propagate).
        """
        self.out.append(f"</{self.name}>")


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_timer_measures() -> None:
    """Test Timer() time measuring capabilities."""
    with Timer() as t:
        time.sleep(0.02)
    assert t.elapsed >= 0.015  # noqa: PLR2004


def test_timer_lets_exceptions_through() -> None:
    """Test Timer() bubbles up exceptions instead of swallowing them."""
    with pytest.raises(KeyError), Timer():
        raise KeyError("x")  # noqa: EM101


def test_tag() -> None:
    """Test Tag() basic functionality."""
    out = []
    with Tag(out, "b"):
        out.append("hi")
    assert out == ["<b>", "hi", "</b>"]


def test_tag_nested_and_on_error() -> None:
    """Test Tag() when nesting context managers and on errors."""
    out = []
    with pytest.raises(ValueError), Tag(out, "p"):  # noqa: PT011, SIM117
        with Tag(out, "i"):
            raise ValueError
    assert out == ["<p>", "<i>", "</i>", "</p>"]
