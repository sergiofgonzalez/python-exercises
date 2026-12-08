"""Illustrates the old-school string formatting with %."""


def greeting(name: str, age: int) -> str:
    """Returns a string using the legacy way of formatting strings with %."""
    return "Hello to %s whoe turns %d tomorrow!" % (name, age)  # noqa: UP031


def main() -> None:
    """Application entry point."""
    print(f"{greeting('inma', 57) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
