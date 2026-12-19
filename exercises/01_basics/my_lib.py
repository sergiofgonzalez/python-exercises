"""Module: Helper functions imported by exercise 116."""


def greet_me(name: str | None = None) -> None:
    """Print a greeting message.

    Args:
        name: Who to greet. If missing or empty, greets "stranger".
    """
    name = name or "stranger"
    print(f"Hello, {name}!")


def square(num: int) -> int:
    """Return the square of the given number."""
    return num**2
