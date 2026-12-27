"""Illustrate how to use partial for setting a default value in a function."""

import functools


def main() -> None:
    """Application entry point."""
    # 1. partial to send default arguments to the underlying pow()
    square = functools.partial(pow, exp=2)
    print(f"{square(5) = }")

    # 2. keyword arguments fixed by partial can be overridden when calling, so
    # they work like defaults. As a side effect, square return cubes :D
    print(f"{square(base=5, exp=3) = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
