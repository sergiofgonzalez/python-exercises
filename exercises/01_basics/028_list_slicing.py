"""Illustrates the basics of list slicing."""


def main() -> None:
    """Application entry point."""
    lst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    # 1. Elements from the 2nd to the 5th (included)
    sublist = lst[1:5]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [2, 3, 4, 5]
    print("-" * 35)

    # 2. Elements from the 2nd to the one before last (included)
    sublist = lst[1:-1]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [2, 3, 4, 5, 6, 7, 8, 9]

    sublist = lst[1:9]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [2, 3, 4, 5, 6, 7, 8, 9]
    print("-" * 35)

    # 3. Elements from the 2nd to the last
    sublist = lst[1:]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [2, 3, 4, 5, 6, 7, 8, 9, 10]

    sublist = lst[1 : len(lst)]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [2, 3, 4, 5, 6, 7, 8, 9, 10]
    print("-" * 35)

    # 4. Elements from the first to the one before last
    sublist = lst[:-1]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [1, 2, 3, 4, 5, 6, 7, 8, 9]

    sublist = lst[0 : len(lst) - 1]
    print(f"{sublist = }; {len(sublist) = }")
    assert sublist == [1, 2, 3, 4, 5, 6, 7, 8, 9]
    print("-" * 35)


if __name__ == "__main__":
    main()
