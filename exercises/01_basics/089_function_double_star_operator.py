"""Using the `**` (dict unpacking / double-star) operator."""


def birthday(name: str, age: int) -> str:
    """Return a birthday greeting."""
    return f"Hello to {name} who turns {age} today!"


def print_birthday_greeting(**kwargs: str | int) -> None:
    """Print a birthday greeting."""
    print(f">>> {kwargs['name'] = !r}")
    print(f">>> {kwargs['age'] = !r}")
    # pyrefly: ignore[bad-argument-type]
    print(birthday(**kwargs))


def main() -> None:
    """Application entry point."""
    print_birthday_greeting(**{"name": "Inma", "age": 57})  # noqa: PIE804


if __name__ == "__main__":
    main()
