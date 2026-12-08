"""Illustrates how to format a string with format()."""


def fave_vector(v: tuple[float, float]) -> str:
    """Returns a string formatted with format()."""
    return "My favorite vector is {vector}".format(vector=v)  # noqa: UP032


def greeting(name: str, age: int) -> str:
    """Returns a greeting using the format() function."""
    return "Hello to {0} who turns {1} tomorrow!".format(name, age)  # noqa: UP030, UP032


def main() -> None:
    """Application entry point."""
    print(f"{fave_vector((2, 5)) = }")
    print("-" * 35)

    print(f"{greeting('inma', 57) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
