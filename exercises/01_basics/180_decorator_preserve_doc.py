"""Illustrate how to preserve decorated function metadata in decorators."""

import functools
lazy from collections.abc import Callable


def monitor[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Print marker before and after calling the function it is applied to."""

    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Print marker, call function, print marker."""
        print(f">> About to call {fn.__name__}")
        try:
            return fn(*args, **kwargs)
        finally:
            print(f">> {fn.__name__} has been called")

    return wrapper


def monitor_v2[**P, R](fn: Callable[P, R]) -> Callable[P, R]:
    """Print marker before and after calling the function it is applied to.

    This version preserves fn's metadata by way of using @functools.wraps.
    """

    @functools.wraps(fn)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        """Print marker, call function, print marker."""
        print(f">> About to call {fn.__name__}")
        try:
            return fn(*args, **kwargs)
        finally:
            print(f">> {fn.__name__} has been called")

    return wrapper


@monitor
def say_hi() -> None:
    """Print a canned Hi! message."""
    print("Hi!")


@monitor_v2
def say_hello() -> None:
    """Print a canned Hello! message."""
    print("Hello!")


def main() -> None:
    """Application entry point."""
    # 1. decorator without functools.wraps
    print(f"{say_hi.__doc__ = }")
    print(f"{say_hi.__name__ = }")
    print("-" * 35)

    # 2. decorator with functools.wraps
    print(f"{say_hello.__doc__ = }")
    print(f"{say_hello.__name__ = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
