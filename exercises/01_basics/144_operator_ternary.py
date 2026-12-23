"""Illustrates the ternary operator."""

ADULT_AGE = 18

def is_adult(age: int) -> bool:
    """Return True if the given age is greater or equal to 18.

    Although the ternary operator is not needed here, it's included as it's the
    purpose of the exercise.
    """
    return True if age >= ADULT_AGE else False  # noqa: SIM210


def is_adult2(age: int) -> bool:
    """Return True if the given age is greater or equal to 18."""
    return age >= ADULT_AGE


def main() -> None:
    """Application entry point."""
    assert is_adult(18)
    assert not is_adult(17)
    print("-" * 35)

    assert is_adult2(18)
    assert not is_adult2(17)
    print("=" * 50)


if __name__ == "__main__":
    main()
