"""Illustrates how to exit a program by raising a SystemExit exception."""

from random import randint


def main() -> None:
    """Application entry point.

    Simulates the rolling of a die counting the number of consecutive throws in
    which the result was an even number.
    """
    num_consecutive_even_rolls = 0
    while True:
        roll = randint(1, 6)  # noqa: S311
        if roll % 2 == 0:
            num_consecutive_even_rolls += 1
        else:
            print(f"{num_consecutive_even_rolls = }")
            raise SystemExit


if __name__ == "__main__":
    main()
