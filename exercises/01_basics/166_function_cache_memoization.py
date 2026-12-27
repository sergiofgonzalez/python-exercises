"""Illustrate the basics of @cache for memoization."""

import time
from functools import cache


def fibonacci(n: int) -> list[int]:
    """Return the list of the first n numbers of the Fibonacci sequence."""
    a, b = 0, 1
    result = []
    for _ in range(n):
        result.append(a)
        a, b = b, a + b
    return result


def fib_recursive(n: int) -> int:
    """Return the nth element of the Fibonacci sequence."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_recursive(n - 2) + fib_recursive(n - 1)


@cache
def fib_recursive_cached(n: int) -> int:
    """Return the nth element of the Fibonacci sequence with memoization."""
    if n == 0:
        return 0
    if n == 1:
        return 1
    return fib_recursive_cached(n - 2) + fib_recursive_cached(n - 1)


def main() -> None:
    """Application entry point."""
    # 1. basic tests for the iterative version
    print(fibonacci(9))
    assert fibonacci(9) == [0, 1, 1, 2, 3, 5, 8, 13, 21]
    print("-" * 35)

    # 2. Checking the time it takes to generate the first 40 fib numbers,
    # no caching or memoization, using the iterative version.
    start = time.perf_counter()
    fibonacci(40)
    print(f"{(time.perf_counter() - start) * 1_000_000:.3f} microseconds")
    print("-" * 35)

    # 3. basic test for the recursive version
    list_fib = [fib_recursive(n) for n in range(9)]
    print(list_fib)
    assert list_fib == fibonacci(9)
    print("-" * 35)

    # 4. Checking the time it takes to generate the first 40 fib numbers using
    # the recursive version no caching or memoization.
    print("timing fib_recursive: it takes a while...")
    start = time.perf_counter()
    for n in range(40):
        fib_recursive(n)
    print(f"{(time.perf_counter() - start):.3f} s")
    print("-" * 35)

    # 5. Checking the time it takes to generate the first 40 fib numbers using
    # the recursive version applying @cache to the function for memoization.
    # clearing the cache to start from an empty cache for proper measurements
    fib_recursive_cached.cache_clear()
    start = time.perf_counter()
    for n in range(40):
        fib_recursive_cached(n)
    print(f"{(time.perf_counter() - start) * 1_000_000:.3f} microseconds")
    print(f"{fib_recursive_cached.cache_info() = }")
    print("-" * 35)


if __name__ == "__main__":
    main()
