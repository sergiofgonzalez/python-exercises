"""Function overloading with @singledispatch."""

from functools import singledispatch


@singledispatch
def process(data: object) -> None:
    """Print the type of argument received."""
    print(f"type = {type(data).__name__}")


@process.register
def _(data: str | int | list) -> None:
    """Print the argument received."""
    print(f"{data = }")


def main() -> None:
    """Application entry point."""
    process("hello")
    process("55")
    process(["hello", 55])
    process({"foo": "bar"})
    # True is a subclass of int, so it goes to the overloaded implementation
    process(True)  # noqa: FBT003
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
