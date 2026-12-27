"""Illustrates how to use nonlocal when changing vars in nested functions."""

lazy from collections.abc import Callable


def count() -> Callable[[], int]:
    """Define and return an inc function."""
    count = 0

    def inc() -> int:
        """Increment the value of count."""
        nonlocal count
        count += 1
        return count

    return inc


def main() -> None:
    """Application entry point."""
    cnt = count()
    print(f"{cnt() = }")
    print(f"{cnt() = }")
    print(f"{cnt() = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
