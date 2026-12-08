"""Basics of tuples: creating and accessing its elements."""


def main() -> None:
    """Application entry point."""
    # 1. creating tuples
    tuple_1 = (1, 2)
    tuple_2 = ("a", "b", "c", "d")
    tuple_3 = 1, 2, 3, 4, 5

    print(f"{tuple_1 =}")
    print(f"{tuple_2 =}")
    print(f"{tuple_3 =}")
    print("-" * 35)

    # 2. accessing tuple elements
    # first and second elements of tuple_1
    first, second = tuple_1
    assert first == 1
    assert second == 2  # noqa: PLR2004

    # alternatively
    assert tuple_1[0] == 1
    assert tuple_1[1] == 2  # noqa: PLR2004

    # one before last and last element of tuple_2
    *_, penultimate, last = tuple_2
    assert penultimate == "c"
    assert last == "d"

    # alt version
    penultimate = tuple_2[-2]
    last = tuple_2[-1]
    assert penultimate == "c"
    assert last == "d"

    # alt version 2
    penultimate, last = tuple_2[-2:]
    assert penultimate == "c"
    assert last == "d"

    # 2nd thru 4th elements of tuple_3
    elems = tuple_3[1:4]
    assert elems == (2, 3, 4)
    print("=" * 50)


if __name__ == "__main__":
    main()
