"""Illustrates the basics of docstring conventions."""


def greet_me() -> None:
    """Print a message announcing that this function has been called.

    Use it to check that a call actually happens, for example when trying
    out imports or the __main__ guard.
    """
    print("greet_me() has been called")


def main() -> None:
    """Call greet_me() and show its docstring."""
    greet_me()
    help(greet_me)


if __name__ == "__main__":
    main()
