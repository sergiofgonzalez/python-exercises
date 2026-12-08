"""Generators and list comprehensions."""

lazy from collections.abc import Generator


def count(start: int, end: int) -> Generator[int]:
    """Generator that produces the numbers from start to end (excluded)."""
    yield from range(start, end)


def main() -> None:
    """Application entry point."""
    nums = list(count(10, 15))
    assert nums == [10, 11, 12, 13, 14]
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
