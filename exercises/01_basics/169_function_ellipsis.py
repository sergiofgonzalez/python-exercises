"""Illustrate the use of ellipsis in functions."""

lazy from collections.abc import Callable


# 1. giving an empty implementation
def fn_stub() -> None: ...  # To be implemented later  # noqa: D103


# 2. function that take a tuple with an indeterminate number of ints
def compute_sum(nums: tuple[int, ...]) -> int:
    """Return the sum of nums."""
    return sum(nums)


# 3. function that does not specify the args, only the return type
def fn(a: int, b: int, foo: Callable[..., int]) -> None:
    """Prints a marker, the arg values and invokes the function.

    The function uses Callable[..., int] as the type for its 3rd argument to
    declare that it doesn't care about the args.
    """
    print(f">>> fn: {a = }, {b = }, {foo((a, b)) = }")


def main() -> None:
    """Application entry point."""
    print(f"{compute_sum(()) = }")
    print(f"{compute_sum((1,)) = }")
    print(f"{compute_sum((1, 2)) = }")

    # This is flagged, as the argument is declared as tuple[int, ...]
    # print({compute_sum(("uno", "dos"))})  # noqa: ERA001

    print("-" * 35)

    fn(3, 5, compute_sum)
    print("=" * 8)


if __name__ == "__main__":
    main()
