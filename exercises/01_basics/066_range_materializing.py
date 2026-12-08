"""Illustrates how to materialize ranges."""


def main() -> None:
    """Application entry point."""
    odds = range(5, 15 + 1, 2)
    print(f"{odds = }")
    print(f"{list(odds) = }")

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
