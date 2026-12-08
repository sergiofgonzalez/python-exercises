"""Illustrates how to invoke a function with named params."""


def birthday(name: str, age: int) -> str:
    """Return a birthday greeting."""
    return f"Hello to {name} who turns {age} today!"


def main() -> None:
    """Application entry point."""
    # 1. invoking the function using named parameters in an order different
    # from one given in the signature
    print(f"{birthday(age=57, name='Inma') = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
