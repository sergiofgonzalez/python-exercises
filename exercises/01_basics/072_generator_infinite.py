"""Infinite generators."""

from itertools import islice
lazy from collections.abc import Generator


def count() -> Generator[int]:
    """Return an iterator that return integer numbers starting from zero."""
    n = 0
    while True:
        yield n
        n += 1


def main() -> None:
    """Application entry point."""
    # 1. generator functions cannot be invoked normally
    cnt = count()
    print(f"{cnt = }")
    try:
        # pyrefly: ignore[not-callable]
        cnt()
    except Exception as e:  # noqa: BLE001
        print(f"Exception when invoking generator: {e} ({type(e).__name__})")
    print("-" * 35)

    # 2. using a generator to obtain the first 10 elems from the generator
    for n in islice(count(), 10 + 1):
        print(f"{n = }")
    print("-" * 35)

    # 3. you can also use break instead of islice
    for n in count():
        print(f"{n = }")
        if n == 10:  # noqa: PLR2004
            break
    print("-" * 35)

    # 4. although not very common, you can also use next() on the result of
    # invoking a generator function
    cnt = count()
    for _ in range(11):
        print(f"{next(cnt) = }")

    print("=" * 50)


if __name__ == "__main__":
    main()
