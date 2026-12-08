"""List comprehensions and generators."""

from itertools import islice
lazy from collections.abc import Generator


def main() -> None:
    """Application entry point."""
    # 1. building a list, then computing the sum
    squares = [x**2 for x in range(1_000_000)]
    print(f"size: {squares.__sizeof__()}")
    total = sum(squares)
    print("-" * 35)

    # 2. using a for loop is much more efficient
    total = sum(n * n for n in range(1_000_000))
    print(f"{total = :,} (size: {total.__sizeof__()})")

    # 2. using a generator
    def gen_squares(n: int) -> Generator[int]:
        for i in range(n + 1):
            yield i**2

    squares = list(gen_squares(1_000_000))
    print(f"total = {sum(squares):,} (size: {total.__sizeof__()})")

    # 3. using an infinite generator
    def gen_squares() -> Generator[int]:
        n = 1
        while True:
            yield n**2
            n += 1

    gen = gen_squares()
    squares = [next(gen) for _ in range(1_000_000)]
    print(f"total = {sum(squares):,} (size: {total.__sizeof__()})")

    # 4. a more idiomatic approach
    squares = list(islice(gen_squares(), 1_000_000))
    print(f"total = {sum(squares):,} (size: {total.__sizeof__()})")

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
