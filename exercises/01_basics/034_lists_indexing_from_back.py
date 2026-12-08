"""Exercises on indexing from the back of a list."""


def main() -> None:
    """Application entry point."""
    nums = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

    # 1. getting the last element
    last = nums[-1]
    assert last == 10  # noqa: PLR2004

    # 2. getting the element before last
    penultimate = nums[-2]
    assert penultimate == 9  # noqa: PLR2004

    # 3. sublist from the 2nd to the one before last
    sublst = nums[1:-1]
    assert sublst == [2, 3, 4, 5, 6, 7, 8, 9]

    # 4. getting the last three elements in reverse order
    sublst = nums[:-4:-1]
    print(sublst)
    assert sublst == [10, 9, 8]

    # In nums[start:stop:step]:

    # - step = -1: walk backwards, one item at a time.
    # - Empty start: with a negative step, this means "begin at the last
    #   item", not at the first.
    # - stop = -4: stop before position -4, which holds 7. As with any
    #   slice, the stop position itself is left out.

    # value:     1   2   3   4   5   6   7   8   9  10
    # index:   -10  -9  -8  -7  -6  -5  -4  -3  -2  -1  # noqa: ERA001
    #                                    ↑   ←───────┘
    #                                  stop   start, walking left


if __name__ == "__main__":
    main()
