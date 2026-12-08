"""Assorted exercises on list sorting."""


def main() -> None:
    """Application entry point."""
    lst = [1, 4, 2, 6, 3, 5]

    # 1. sort() mutates the list, sorted() returns a new list
    lst.sort()
    assert lst == [1, 2, 3, 4, 5, 6]
    print("-" * 35)

    # 2. sort() doesn't work with list[str | bool]
    lst = ["one", "two", "a", False]
    try:
        lst.sort()
    except TypeError as e:
        print(f"Expected exeception: {e} ({type(e).__name__})")
    print("-" * 35)

    # 3. sorted() returns a new list, sort() mutates the list
    lst = [1, 4, 2, 6, 3, 5]
    sorted_lst = sorted(lst)
    assert sorted_lst == [1, 2, 3, 4, 5, 6]
    assert lst == [1, 4, 2, 6, 3, 5]
    print("=" * 50)


if __name__ == "__main__":
    main()
