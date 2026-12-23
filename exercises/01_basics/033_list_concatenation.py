"""Illustrates how to concatenate lists."""


def main() -> None:
    """Application entry point."""
    lst1 = [1, 2, 3, 4]
    lst2 = [5, 6]

    # 1. you can use + as it is overloaded for lists
    lst = lst1 + lst2
    assert lst == [1, 2, 3, 4, 5, 6]

    # 2. you can use the extend method
    lst = lst1
    lst.extend(lst2)
    assert lst == [1, 2, 3, 4, 5, 6]


if __name__ == "__main__":
    main()
