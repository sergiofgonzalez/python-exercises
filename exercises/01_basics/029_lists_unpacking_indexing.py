"""List unpacking and indexing."""


def main() -> None:
    """Application entry point."""
    names = ["jane", "john", "jill", "jack"]

    # 1. unpacking jack
    _, _, _, jack = names
    print(f"{jack = }")
    assert jack == "jack"

    # 2. getting jack by index
    jack = names[len(names) - 1]
    assert jack == "jack"

    # 3. unpacking jack (alt version)
    *_, jack = names
    assert jack == "jack"
    print("-" * 35)

    # 4. sublist that captures all the names but jack
    sublst = names[:-1]
    assert sublst == ["jane", "john", "jill"]

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
