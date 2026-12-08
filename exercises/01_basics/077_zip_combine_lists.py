"""Illustrates how to use the zip function to combine list."""


def main() -> None:
    """Application entry point."""
    nums = range(1, 3 + 1)
    chars = ["a", "b", "c"]
    result = zip(nums, chars, strict=True)
    print(f"{result = }")
    print(f"{list(result) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
