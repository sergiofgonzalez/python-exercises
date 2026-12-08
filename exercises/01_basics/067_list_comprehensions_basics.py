"""Illustrates list comprehensions basics."""


def main() -> None:
    """Application entry point."""
    # 1. list with the cubes from 0 to 9, using a loop
    cubes1 = []
    for n in range(9 + 1):
        cubes1.append(n * n * n)  # noqa: PERF401

    # 2. list with the cubes from 0 to 9, using list comprehensions
    cubes2 = [n * n * n for n in range(9 + 1)]

    assert cubes1 == cubes2
    print("=" * 50)


if __name__ == "__main__":
    main()
