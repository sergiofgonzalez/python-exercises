"""Warm-up iterators1: iterables vs iterators.

Make Countdown iterable more than once (and in nested loops).

Hint:
- Iterable: an object that can be looped over: its __iter__ method returns a
    new iterator each time a loop starts.
- Iterator: an object that returns the next value of a sequence on each next()
    call, remember its position, and raises StopIteration when it runs out.

Mental model:
- Iterable: a book being read by many members of a family.
- Iterator: the bookmark each family member uses to keep track where they
    stopped reading.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

lazy from collections.abc import Iterator


class Countdown:
    """Iterable from start down to 1.

    It can be iterated MANY times:
    list(c) == list(c) == [3, 2, 1].

    Attributes:
        start: The value the countdown should start from.
    """

    def __init__(self, start: int) -> None:
        """Initialize the Countdown instance."""
        self.start = start

    def __iter__(self) -> Iterator[int]:
        """Return the iterator: the object that does the walking.

        Each call to __iter__ creates a new generator, and that's why every
        loop starts from start, thus allowing restarting count from the same
        countdown instance and supporting nested countdowns.
        A generator provides __next__ because it's an iterator.
        """
        yield from range(self.start, 0, -1)


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_iterate_twice() -> None:
    """Test that you can invoke the same Iterable many times."""
    c = Countdown(3)
    assert list(c) == [3, 2, 1]
    assert list(c) == [3, 2, 1]


def test_nested_loops() -> None:
    """Test the countdown works in nested loops."""
    c = Countdown(2)
    assert [(a, b) for a in c for b in c] == [(2, 2), (2, 1), (1, 2), (1, 1)]
