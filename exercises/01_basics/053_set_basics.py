"""Illustrates the basics of sets: creating and accessing them."""


def main() -> None:
    """Application entry point."""
    nums = {0, 1, 2, 3, 4, 5}
    print(f"{nums =}; (type={type(nums).__name__})")


if __name__ == "__main__":
    main()
