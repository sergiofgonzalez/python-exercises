"""Illustrate how to create a decorator that accepts arguments."""

lazy from collections.abc import Callable

# Simplifying the types with a type alias
type Decorator[**P, R] = Callable[[Callable[P, R]], Callable[P, R]]


def monitor[**P, R](
    label: str | None = None,
) -> Decorator[P, R]:
    """Print a marker before and after invoking the function.

    Args:
        label: The custom label to be used in the marker.
    """
    msg_pfx = f">>> {label}:" if label is not None else ">>>"

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        """Return a wrapper that prints the markers around each call to fn."""

        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Print a marker before and after invoking the function."""
            print(f"{msg_pfx} About to call {fn.__name__}()")
            try:
                return fn(*args, **kwargs)
            finally:
                print(f"{msg_pfx} {fn.__name__}() call completed")

        return wrapper

    return decorator


@monitor()
def say_hello() -> None:
    """Print a canned message."""
    print("Hello, world!")


@monitor(label="dbg")
def greet_me(name: str) -> None:
    """Print a message for name."""
    print(f"Hello, {name}!")


def main() -> None:
    """Application entry point."""
    # 1. Decorator with no label
    say_hello()

    # 2. Decorator with label
    greet_me("Inma")


if __name__ == "__main__":
    main()
