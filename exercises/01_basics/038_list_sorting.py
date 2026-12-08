"""Illustrates how to sort a list using sorted()."""

from random import randint


def main() -> None:
    """Application entry point."""
    # 1. sorted() is used to get a sorted list from a given one
    lst = [randint(0, 100) for _ in range(11)]  # noqa: S311
    print(f"{lst =}")
    sorted_lst = sorted(lst)
    print(f"{sorted_lst =}")
    print("-" * 35)

    # 2. sort() method sorts a list inline
    lst.sort()
    print(f"{lst = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
