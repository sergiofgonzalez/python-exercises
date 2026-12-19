"""Warm-up errors1: narrow except, closing files, finally.

Fix the three functions. Read each docstring carefully.
"""

import gc
import os
import tempfile
import warnings
from pathlib import Path
from typing import Never
lazy from collections.abc import Callable

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------

MIN_AGE = 0
MAX_AGE = 150


def parse_age(text: str) -> int | None:
    """Parse text as an age in whole years.

    Args:
        text: The age as a string, e.g., "42".

    Returns:
        The age as an int, or None if text is not a whole number from MIN_AGE
        to MAX_AGE (inclusive).

    Raises:
        TypeError: If text is None. That is a bug in the caller, not bad input,
            so it is not turned into None.
    """
    try:
        age = int(text)
    except ValueError:
        return None

    # same as: if age < 0 or age > 150 but less idiomatic
    if not MIN_AGE <= age <= MAX_AGE:
        return None
    return age


def read_first_line(path: str) -> str:
    """First line of the file without its newline ('' for an empty file).

    A missing file raises FileNotFoundError. The file must always be closed.
    """
    with Path(path).open(mode="r", encoding="utf-8") as f:
        return f.readline().rstrip("\n")


def run_steps(steps: list[Callable[[], object]], log: list[str]) -> None:
    """Call each step() in order and append "ok" to log after each success.

    ALWAYS append "done" at the end, even if a step raises; the exception must
    still propagate.
    """
    try:
        for step in steps:
            step()
            log.append("ok")
    finally:
        log.append("done")


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


def test_parse_age() -> None:
    """Test the parse_age() function."""
    assert parse_age("42") == 42  # noqa: PLR2004
    assert parse_age("abc") is None
    assert parse_age("-1") is None
    assert parse_age("151") is None
    with pytest.raises(TypeError):
        # pyrefly: ignore[bad-argument-type]
        parse_age(None)


def test_read_first_line_closes_file() -> None:
    """Test the read_first_line() function ensuring it closes the file."""
    with tempfile.TemporaryDirectory() as d:
        path = os.path.join(d, "f.txt")  # noqa: PTH118
        with open(path, "w", encoding="utf-8") as f:  # noqa: PTH123
            f.write("first\nsecond\n")
        with warnings.catch_warnings(record=True) as caught:
            warnings.simplefilter("always", ResourceWarning)
            assert read_first_line(path) == "first"
            gc.collect()
        leaks = [w for w in caught if issubclass(w.category, ResourceWarning)]
        assert leaks == [], "the file was not closed"
    with pytest.raises(FileNotFoundError):
        read_first_line("/definitely/missing/file.txt")


def test_run_steps_always_logs_done() -> None:
    """Test the run_steps() function making sure it logs done."""

    def boom() -> Never:
        msg = "step failed"
        raise RuntimeError(msg)

    log = []
    with pytest.raises(RuntimeError):
        run_steps([lambda: None, boom, lambda: None], log)
    assert log == ["ok", "done"]
    log = []
    run_steps([lambda: None], log)
    assert log == ["ok", "done"]
