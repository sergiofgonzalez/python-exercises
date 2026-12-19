"""Illustrates how to use any."""

from random import choice
from typing import Any


def foo() -> Any:  # noqa: ANN401
    """Return a random result."""
    results = ["one", 1, 1.23, False, [1, "a"], "hello"]
    return choice(results)  # noqa: S311


def main() -> None:
    """Application entry point."""
    for _ in range(5):
        result = foo()
        print(f"foo() = {result} ({type(result).__name__})")
    print("=" * 50)


if __name__ == "__main__":
    main()
