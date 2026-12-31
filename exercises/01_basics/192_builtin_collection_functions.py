"""Illustrate the usage of a few global functions for collections."""

from random import randint


def main() -> None:
    """Application entry point."""
    # 0. Set up
    nums = [randint(0, 25) for _ in range(10)]  # noqa: S311
    print(f"{nums = }")
    print("-" * 35)

    # 1. sum(): return the sum of the elements of a collection
    print(f"{sum(nums) = }")
    print("-" * 35)

    # 2. min()/max(): return the min and max element within the collection
    print(f"{min(nums) = }")
    print(f"{max(nums) = }")
    print("-" * 35)

    # 3. sorted(): return a sorted list from a given collection, leaving the
    # original one untouched
    # (The sort method sorts inline mutating the original collection)
    print(f"{sorted(nums) = }")
    print(f"{nums = }")
    print("-" * 35)

    # 4. reversed(): return a reversed order iterator from a given collection,
    # leaving the original one untouched.
    # (The reserve method reverses inline mutating the originalcollection)
    print(f"{list(reversed(nums)) = }")
    print(f"{nums = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
