"""Illustrates how to use f-strings."""


def fave_vector(v: tuple[float, float]) -> str:
    """Returns a string formatted with format()."""
    return f"My favorite vector is {v}"


def greeting(name: str, age: int) -> str:
    """Returns a greeting using the format() function."""
    return f"Hello to {name} who turns {age} tomorrow!"


def main() -> None:
    """Application entry point."""
    print(f"{fave_vector((2, 5)) = }")
    print("-" * 35)

    print(f"{greeting('inma', 57) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
