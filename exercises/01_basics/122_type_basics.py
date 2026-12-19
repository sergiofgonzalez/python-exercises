"""Simple example using type hints."""

from typing import ClassVar


class Greeter:
    """Helper class to greet users."""

    _default_message: ClassVar[str] = "Hello, world!"

    def say_hello(self, name: str | None = None) -> str:
        """Returns a greeting."""
        return f"Hello, {name}" if name else self._default_message


def main() -> None:
    """Application entry point."""
    g = Greeter()
    assert g.say_hello() == "Hello, world!"
    assert g.say_hello("Inma") == "Hello, Inma"
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
