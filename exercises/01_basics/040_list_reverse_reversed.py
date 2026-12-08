"""Illustrates how to reverse a list of elements with reverse()/reversed()."""


def main() -> None:
    """Application entry point."""
    lst = [1, 2, 3, 4, 5]
    print(f"before: {lst =}")

    # 1. reversed() returns a new list with the elements reversed
    reversed_lst = reversed(lst)
    print(f"reversed(): {reversed_lst =}")
    print(f"reversed(): {list(reversed_lst) =}")

    # 2. reverse() reverse the elements of a list inline
    lst.reverse()
    print(f"after: {lst}")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
