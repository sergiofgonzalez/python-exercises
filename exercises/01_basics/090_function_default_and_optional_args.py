"""Illustrates the basics of default and optional args."""


def birthday_greet(name: str = "stranger", age: int | None = None) -> str:
    """Return a birthday greeting.

    name has a default value, age is optional.
    """
    age_str = f" who turns {age} today" if age else "."
    return f"Hello {name}{age_str}"


def main() -> None:
    """Application entry point."""
    assert birthday_greet("Inma") == "Hello Inma."
    assert birthday_greet() == "Hello stranger."
    assert birthday_greet("Inma", 57) == "Hello Inma who turns 57 today"
    assert birthday_greet(age=18) == "Hello stranger who turns 18 today"
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
