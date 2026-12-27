"""Illustrate how to preserve function metadata in a decorator with args."""

import functools
from collections.abc import Callable

type Decorator[**P, R] = Callable[[Callable[P, R]], Callable[P, R]]


def monitor[**P, R](msg: str) -> Decorator[P, R]:
    """Print a custom marker before and after invoking the function.

    Args:
        msg: The custom message to be used in the marker.
    """

    def decorator(fn: Callable[P, R]) -> Callable[P, R]:
        """Return a wrapper that prints the markers around each call to fn."""

        @functools.wraps(fn)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
            """Print message marker before and after calling the function."""
            print(f">>> {msg}: {fn.__name__}(): before")
            try:
                return fn(*args, **kwargs)
            finally:
                print(f">>> {msg}: {fn.__name__}(): after")

        return wrapper

    return decorator


@monitor("dbg")
def say_hi() -> None:
    """Print a canned 'Hi!' message."""
    print("Hi!")


def main() -> None:
    """Application entry point."""
    say_hi()
    print(f"{say_hi.__name__ = }")
    print(f"{say_hi.__doc__ = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
