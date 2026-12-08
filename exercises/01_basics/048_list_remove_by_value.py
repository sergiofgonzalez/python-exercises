"""How to remove items from a list by passing the value to remove."""


def main() -> None:
    """Application entry point."""
    lst = ["one", "two", "three", "two"]
    lst.remove("two")
    assert lst == ["one", "three", "two"]
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
