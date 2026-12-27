"""Introduce decorators."""

lazy from collections.abc import Callable


def announce(fn: Callable[[], None]) -> Callable[[], None]:
    """Print the decorated function's name before each call."""

    def wrapper() -> None:
        """Print the function marker and then invoke the function."""
        print(f">>> {fn.__name__}() has been called")
        fn()

    return wrapper


@announce
def say_hello() -> None:
    """Print a canned greeting."""
    print("Hello, world!")


# pyrefly: ignore[bad-argument-type]
@announce
def greet(name: str) -> None:
    """Print a personalized message to the user."""
    print(f"Hello to {name}")


def main() -> None:
    """Application entry point."""
    say_hello()
    try:
        # pyrefly: ignore[bad-argument-count]
        greet("Inma")  # fails
    except TypeError as e:
        print(f"Expected: {e}")
    print("=" * 50)


if __name__ == "__main__":
    main()
