"""Introducing Python lambdas: unnamed inline functions."""

lazy from collections.abc import Callable


def compute(
    n1: float, n2: float, n3: float, op: Callable[[float, float, float], float]
) -> float:
    """Apply the given operation on the operands given."""
    return op(n1, n2, n3)


def main() -> None:
    """Application entry point."""
    assert compute(1, 2, 3, lambda x, y, z: x + y + z) == 6  # noqa: PLR2004
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
