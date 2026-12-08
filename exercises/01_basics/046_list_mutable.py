"""Demonstrate that lists are mutable."""


def main() -> None:
    """Application entry point."""
    lst = ["one", 2, "a", False]

    # 1. Make the 2nd element 14
    lst[1] = 14

    # 2. Append an element to the list
    # pyrefly: ignore[bad-argument-type]
    lst.append(123.45)

    # 3. Remove the first element
    lst.remove("one")

    assert lst == [14, "a", False, 123.45]

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
