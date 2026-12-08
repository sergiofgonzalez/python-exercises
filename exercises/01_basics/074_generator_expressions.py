"""Introduces the generator expressions (aka generator comprehensions)."""


def main() -> None:
    """Application entry point."""
    squares = (n * n for n in range(10))
    print(f"{squares = }")
    lst = list(squares)
    assert len(lst) == 10  # noqa: PLR2004
    assert lst == [0, 1, 4, 9, 16, 25, 36, 49, 64, 81]

    # once materialized, the generator expression is exhausted and you can't
    # invoke it again
    print(f"{list(squares) = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
