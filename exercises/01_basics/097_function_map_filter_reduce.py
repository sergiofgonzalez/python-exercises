"""Illustrate the higher order functions: map, filter, and reduce."""

from functools import reduce


def main() -> None:
    """Application entry point."""
    # 1. using map() to create a list of squares
    nums = [1, 2, 3, 4, 5]
    squares = map(lambda n: n * n, nums)  # noqa: C417
    assert list(squares) == [1, 4, 9, 16, 25]
    print("-" * 35)

    # 2. using filter() to get only the even numbers
    nums = [1, 2, 3, 4, 5]
    evens = filter(lambda n: n % 2 == 0, nums)
    assert list(evens) == [2, 4]
    print("-" * 35)

    # 3. using reduce() to get the sum of a given list of nums
    nums = range(9 + 1)
    total = reduce(lambda acc, item: acc + item, nums)
    assert total == 45  # noqa: PLR2004
    print("=" * 50)


if __name__ == "__main__":
    main()
