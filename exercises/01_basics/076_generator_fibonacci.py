"""Illustrates how to generate the fibonacci sequence using a generator."""

from itertools import islice
lazy from collections.abc import Generator


def fib_v0() -> Generator[int]:
    """Fibonacci sequence as a generator function: 0, 1, 1, 2, 3, 5, 8, 13."""
    yield 0
    yield 1
    a = 0
    b = 1
    while True:
        cur = a + b
        yield cur
        a, b = b, cur


def fib_v1() -> Generator[int]:
    """Simplified version: yield `a` first, then advance the pair."""
    a, b = 0, 1
    while True:
        yield a
        a, b = b, a + b


def main() -> None:
    """Application entry point."""
    fib_nums = list(islice(fib_v0(), 8))
    print(f"{fib_nums = }")
    assert fib_nums == [0, 1, 1, 2, 3, 5, 8, 13]
    print("-" * 35)

    fib_v1_nums = list(islice(fib_v1(), 8))
    print(f"{fib_v1_nums = }")
    assert fib_v1_nums == fib_nums
    print("=" * 50)


if __name__ == "__main__":
    main()
