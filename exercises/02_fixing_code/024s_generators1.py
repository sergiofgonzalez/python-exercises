"""Warm-up generators1: generator functions and laziness.

Implement the generators. read_records must be lazy.
"""


# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

import inspect
import itertools
lazy from collections.abc import Generator, Iterable


def countdown(n: int) -> Generator[int]:
    """Yield n, n-1, ..., 1."""
    yield from range(n, 0, -1)


def read_records(lines: Iterable[str]) -> Generator[dict[str, int | str]]:
    """Lazily yield {"name": ..., "age": int} for lines like "ann,31".

    Skip blank lines and lines starting with "#". Must be a generator.
    """
    for line in lines:
        if not line or line.startswith("#"):
            continue
        name, age = line.split(",")
        yield {"name": name, "age": int(age)}


def fibonacci() -> Generator[int]:
    """Infinite generator: 0, 1, 1, 2, 3, 5, 8, ..."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_countdown() -> None:
    """Test the countdown generator."""
    assert list(countdown(3)) == [3, 2, 1]
    assert list(countdown(0)) == []


def test_read_records() -> None:
    """Test read_records generator basic functionality."""
    lines = ["ann,31", "", "# comment", "bob,25"]
    assert list(read_records(lines)) == [
        {"name": "ann", "age": 31},
        {"name": "bob", "age": 25},
    ]


def test_read_records_is_lazy() -> None:
    """Test read_records() doesn't materialize the results: a generator."""
    assert inspect.isgenerator(read_records([]))
    # pyrefly: ignore[division-by-zero]
    exploding = itertools.chain(["ann,31"], (1 / 0 for _ in [1]))
    # pyrefly: ignore[bad-argument-type]
    assert next(read_records(exploding)) == {"name": "ann", "age": 31}


def test_fibonacci() -> None:
    """Test the fibonacci() generator."""
    assert list(itertools.islice(fibonacci(), 8)) == [0, 1, 1, 2, 3, 5, 8, 13]
