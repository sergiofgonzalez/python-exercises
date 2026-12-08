"""Illustrates the use of 'in' to check if an item belongs to a list."""


def main() -> None:
    """Application entry point."""
    lst = ["one", 2, "a", False]
    assert "foo" not in lst
    assert "a" in lst
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
