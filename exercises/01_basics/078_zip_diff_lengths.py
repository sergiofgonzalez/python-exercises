"""Illustrates how to use zip with iterables of different lengths."""


def main() -> None:
    """Application entry point."""
    nums = range(3)
    chars = ["a", "b", "c", "d"]

    # 1. zip() stops when the shortest iterable is exhausted when strict=False
    result = list(zip(nums, chars, strict=False))
    assert len(result) == 3  # noqa: PLR2004
    assert result == [(0, "a"), (1, "b"), (2, "c")]

    # 2. zip() stops when the shortest iterable is exhausted when no value for
    # strict is given
    result = list(zip(nums, chars, strict=False))
    assert len(result) == 3  # noqa: PLR2004
    assert result == [(0, "a"), (1, "b"), (2, "c")]

    # 3. zip() when using `strict=False` zip() raises ValueError when using
    # iterables of different size
    try:
        zip(nums, chars, strict=True)
    except ValueError as e:
        print(f"Expected error found: {e}")

    print(f"{' done ':=^50}")


if __name__ == "__main__":
    main()
