"""Illustrate the type() built-in to get the type of an object."""

from dataclasses import dataclass


@dataclass
class Person:
    """A person with a name and an age."""

    name: str
    age: int


def main() -> None:
    """Application entry point."""
    # 1. Exercise asks
    n = 5
    s = "Hello!"
    t = (1, "one")
    p = Person("Alice", 52)

    print(f"{type(n) = }")
    print(f"{type(s) = }")
    print(f"{type(t) = }")
    print(f"{type(p) = }")
    print("-" * 35)

    # 2. Going a bit beyond
    # a) type can be applied to classes too:
    print(f"{type(Person) = }")

    # b) applying type to boolean values
    print(f"{type(True) = }")  # noqa: FBT003, UP003
    print(f"{isinstance(True, bool) = }")  # noqa: FBT003
    print(f"{type(True) is int = }")  # noqa: FBT003, UP003
    # bool is a subclass of int
    print(f"but: {isinstance(True, int) = }")  # noqa: FBT003

    print("=" * 50)


if __name__ == "__main__":
    main()
