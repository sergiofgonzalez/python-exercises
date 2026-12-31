"""Warm-up context2: contextlib.contextmanager and suppress.

Fix temp_attr so it always restores the value, and implement
first_line_or_default.
"""

from contextlib import contextmanager, suppress
from pathlib import Path
lazy from collections.abc import Generator

import pytest

# ---------------------------------------------------------------------------
# Your code: make the tests below pass.
# ---------------------------------------------------------------------------


@contextmanager
def temp_attr(obj: object, name: str, value: object) -> Generator[None]:
    """Set obj.<name> = value inside the block; restore the old value
    afterwards, even if the block raises.
    """  # noqa: D205
    old = getattr(obj, name)
    setattr(obj, name, value)
    try:
        yield
    finally:
        setattr(obj, name, old)


def first_line_or_default(path: Path | str, default: str) -> str:
    """First line of the file (without newline), or default if the file doesn't exist.

    Use contextlib.suppress instead of try/except.
    """  # noqa: E501
    with suppress(FileNotFoundError), Path(path).open() as f:
        return f.readline().rstrip("\n")
    return default


# ---------------------------------------------------------------------------
# Tests: don't change anything below this line.
# ---------------------------------------------------------------------------


class Config:
    """Holder of config properties, that define a debug variable."""

    debug = False


def test_temp_attr() -> None:
    """Test temp_attr context manager basic functionality."""
    cfg = Config()
    with temp_attr(cfg, "debug", True):  # noqa: FBT003
        assert cfg.debug
    assert not cfg.debug


def test_temp_attr_restores_on_error() -> None:
    """Test temp_attr behavior when exceptions are raised."""
    cfg = Config()
    with pytest.raises(ValueError), temp_attr(cfg, "debug", True):  # noqa: FBT003, PT011
        raise ValueError
    assert not cfg.debug


def test_first_line_or_default(tmp_path: Path) -> None:
    """Test first_line_or_default functionality."""
    path = tmp_path / "a.txt"
    with path.open("w") as f:
        f.write("hello\nworld\n")
    assert first_line_or_default(path, "x") == "hello"
    assert first_line_or_default(tmp_path / "missing.txt", "x") == "x"
