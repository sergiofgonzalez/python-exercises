"""Illustrates the use of `in` operator in different scenarios."""


def main() -> None:
    """Application entry point."""
    # 1. lists
    lst = [1, 2, 3, 4, 5]
    assert 3 in lst  # noqa: PLR2004
    assert 0 not in lst
    print("-" * 35)

    # 2. in dicts to check for keys
    capitals = {"Madrid": "Spain", "Paris": "France"}
    assert "Madrid" in capitals
    assert "London" not in capitals
    print("-" * 35)

    # 3. in dict items
    assert ("Paris", "France") in capitals.items()
    print("=" * 50)


if __name__ == "__main__":
    main()
