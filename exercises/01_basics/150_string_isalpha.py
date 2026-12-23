"""Illustrate isalpha() behavior."""


def main() -> None:
    """Application entry point."""
    all_letters = "Homework"
    assert all_letters.isalpha()

    letters_and_nums = "CS101"
    assert not letters_and_nums.isalpha()

    empty_str = ""
    assert not empty_str.isalpha()

    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
