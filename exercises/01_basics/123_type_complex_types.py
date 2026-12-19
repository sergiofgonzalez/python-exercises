"""Illustrates how to annotate complex types."""

lazy from collections.abc import Callable


def my_fun(nums: list[float]) -> Callable[[int], str]:
    """Return a function that takes an int and return a string."""

    def fn(n: int) -> str:
        """Convert the received arg to string."""
        return str(n)

    print(f"max int: {max(nums)}")
    return fn


def main() -> None:
    """Application entry point."""
    fn = my_fun([1, 2, 3])
    print(f"{fn(2) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
