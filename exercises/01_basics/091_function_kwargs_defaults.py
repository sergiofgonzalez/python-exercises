"""Illustrates how to use default arguments and **kwargs."""


def birthday_greet(**kwargs: str | int) -> str:
    """Return a birthday greeting."""
    name = kwargs.get("name", "stranger")
    age = kwargs.get("age")
    age_str = f" who turns {age} today!" if age is not None else "."
    return f"Hello, {name}{age_str}"


def main() -> None:
    """Application entry point."""
    assert birthday_greet(name="Inma") == "Hello, Inma."
    assert birthday_greet() == "Hello, stranger."
    assert (
        birthday_greet(name="Inma", age=57)
        == "Hello, Inma who turns 57 today!"
    )
    assert birthday_greet(age=18) == "Hello, stranger who turns 18 today!"
    assert birthday_greet(age=0) == "Hello, stranger who turns 0 today!"
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
