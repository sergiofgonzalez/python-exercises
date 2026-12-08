"""Illustrates how to check if a set is a superset of other one."""


def main() -> None:
    """Application entry point."""
    set1 = {"Idris", "Jason", "Kenneth"}
    set2 = {"Jason"}
    print(f"{set1.issuperset(set2) = }")

    assert set1.issuperset(set2)
    assert set1 > set2


if __name__ == "__main__":
    main()
