"""Illustrates the use of zip_longest from itertools."""

from itertools import zip_longest


def main() -> None:
    """Application entry point."""
    nums_1 = range(3)
    nums_2 = range(4)

    # 1. itertools.zip_longest() lets you use zip more flexibly
    result = list(zip_longest(nums_1, nums_2))
    assert len(result) == 4  # noqa: PLR2004
    assert result == [(0, 0), (1, 1), (2, 2), (None, 3)]

    # 2. zip_longest() lets you specify the fill value
    result = list(zip_longest(nums_1, nums_2, fillvalue=0))
    assert len(result) == 4  # noqa: PLR2004
    assert result == [(0, 0), (1, 1), (2, 2), (0, 3)]

    # 3. You cannot get the same result with zip() as it either raise when
    # strict = True, or stops on the shortest iterable when strict = False
    try:
        result = list(zip(nums_1, nums_2, strict=True))
    except ValueError as e:
        print(f"Expected exception found: {e}")
    print("-" * 35)

    result = list(zip(nums_1, nums_2, strict=False))
    assert len(result) == 3  # noqa: PLR2004
    assert result == [(0, 0), (1, 1), (2, 2)]
    print("=" * 50)


if __name__ == "__main__":
    main()
