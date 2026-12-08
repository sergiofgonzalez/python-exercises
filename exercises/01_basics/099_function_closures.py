"""Illustrates the basics of closures."""

import typing
lazy from collections.abc import Callable


def make_power_fn(power: int) -> Callable[[int], int]:
    """Return a function that can use to calculate the power of a base."""

    def fn(base: int) -> int:
        """Return the result of base ** power."""
        return base**power

    return fn


def increment_maker(num: int) -> typing.Callable[[int], int]:
    """Return a function that increments its argument by num."""

    def fn(n: int) -> int:
        """Increment the given argument by num."""
        return n + num

    return fn


def main() -> None:
    """Application entry point."""
    fn = make_power_fn(32)
    assert fn(2) == 2**32
    print("-" * 35)

    inc_by_5 = increment_maker(5)
    assert inc_by_5(2) == 2 + 5
    print("=" * 50)


if __name__ == "__main__":
    main()
