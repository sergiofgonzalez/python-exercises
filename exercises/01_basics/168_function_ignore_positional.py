"""Using *_ in a function signature to ignore positional arguments.

`*_` is useful for functions that need to conform to a certain signature, but
you know for sure you're not going to use those parameters within your
function.
"""

lazy from collections.abc import Callable


def foo(*_: object) -> None:
    """Print a marker, ignoring positional arguments."""
    print(">>> foo()")


def bar(*_args: object, **_kwargs: object) -> None:
    """Print a marker, ignoring both positional and keyword arguments."""
    print(">>> bar()")


def foobar(handler_id: int, evt: str, rebuild: bool = False) -> None:  # noqa: FBT001, FBT002
    """Print a marker, and the values of the args.

    The function signature conforms to the callback shape and uses the args and
    kwargs.
    """
    print(f">>> foobar(): {handler_id} {evt} {rebuild}")


def handle(evt: str, cb: Callable[[int, str, bool], None]) -> None:
    """Print a marker and invoke the callback."""
    print(f"{evt = }")
    cb(0, evt, True)  # noqa: FBT003


def main() -> None:
    """Application entry point."""
    # 1. Function that ignores positional arguments
    foo()
    foo(1)
    foo(1, "hello")
    try:
        # pyrefly: ignore[unexpected-keyword]
        foo(rebuild=True)
    except TypeError as e:
        print(f"As expected: {e}")
    print("-" * 35)

    # 2. Function that ignores both positional and keyword arguments
    bar()
    bar(1)
    bar(1, "hello")
    bar(1, "hello", rebuild=True)
    print("-" * 35)

    # 3. Illustrating where *_args and **_kwargs are useful
    # these first two ignore the args in the implementation
    handle("termination", bar)
    handle("termination", bar)

    # this one conforms to the expectations and uses them
    handle("instantiation", foobar)
    print("=" * 50)


if __name__ == "__main__":
    main()
