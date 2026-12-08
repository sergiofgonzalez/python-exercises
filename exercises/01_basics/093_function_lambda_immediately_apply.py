"""Illustrate how to immediately apply parameters to a lambda."""


def main() -> None:
    """Application entry point."""
    assert (lambda n: n + 1)(4) == 5  # noqa: PLC3002, PLR2004
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
