"""Illustrate isnumeric() to check if a string contains only numbers."""

from datetime import datetime


def main() -> None:
    """Application entry point."""
    # 1. Exercise implementation: ask the user for their age and validate it
    # using isnumeric()
    age_str = input("Enter your age: ")
    # This is a flaky check, but what the exercise is asking for.
    # Generally, I'd use try - except ValueError when using int() to convert
    # a str to a potential int.
    if age_str.isnumeric():
        current_year = datetime.now().astimezone().year
        print(f"You were born in {current_year - int(age_str)}.")
    else:
        print("You must enter a valid number")

    # 2. Bonus: isnumeric() vs. isdecimal()
    # a.) positive ints: same behavior -> True
    num = "123"
    assert num.isnumeric()
    assert num.isdecimal()

    # b.) negative ints: same behavior -> False
    num = "-123"
    assert not num.isnumeric()
    assert not num.isdecimal()

    # c.) floating point: same behavior -> False
    num = "1.23"
    assert not num.isnumeric()
    assert not num.isdecimal()

    # d.) scientific notation / exp: same behavior -> False
    num = "1e3"
    assert not num.isnumeric()
    assert not num.isdecimal()

    # e.) empty string: same behavior -> False
    num = ""
    assert not num.isnumeric()
    assert not num.isdecimal()

    # f.) special cases: different behavior
    num = "½"
    assert num.isnumeric()
    assert not num.isdecimal()


if __name__ == "__main__":
    main()
