"""Basics of range."""


def main() -> None:
    """Application entry point."""
    nums = range(0, 100, 10)
    for num in nums:
        print(num)
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
