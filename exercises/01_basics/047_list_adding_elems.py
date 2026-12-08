"""Illustrates how to add elements to a list."""


def main() -> None:
    """Application entry point."""
    lst = [1, 2, 3]

    # 1. Exploring the different methods to add elements to a list
    # append adds an element at the end, mutating the list
    lst.append(4)
    assert lst == [1, 2, 3, 4]

    # extend adds a list/iterable at the end, mutating the list
    lst.extend([5, 6])
    assert lst == [1, 2, 3, 4, 5, 6]

    # += is used to mutate a list with operator overloading
    lst += [7]
    assert lst == [1, 2, 3, 4, 5, 6, 7]

    # + is used to concatenate lists into a new list (i.e., doesn't mutate)
    new_lst = lst + [8, 9]  # noqa: RUF005
    assert new_lst == [1, 2, 3, 4, 5, 6, 7, 8, 9]

    # alternatively, you can use the star operator
    new_lst = [*lst, 8, 9]
    assert new_lst == [1, 2, 3, 4, 5, 6, 7, 8, 9]

    # insert lets you insert elements in any position, mutating the list
    lst.insert(4, 0)
    assert lst == [1, 2, 3, 4, 0, 5, 6, 7]
    print("-" * 35)

    # 2. Program exercising those operations
    items = []
    items.append("one")
    items.append("two")
    items.extend(["three"])
    items.extend(["four", "five"])
    items += ["six"]
    items += ["seven", "eight", "nine"]
    assert items == [
        "one",
        "two",
        "three",
        "four",
        "five",
        "six",
        "seven",
        "eight",
        "nine",
    ]
    print("-" * 35)

    lst = [1, 2, 3] + [4, 5, 6, 7, 8]  # noqa: RUF005
    lst.insert(0, 0)
    # pyrefly: ignore[bad-argument-type]
    lst.insert(4, 3.5)
    assert lst == [0, 1, 2, 3, 3.5, 4, 5, 6, 7, 8]


if __name__ == "__main__":
    main()
