"""Illustrate how to document function arguments."""


def quotient(
    dividend: float,
    divisor: float,
    *,
    taking_int: bool = False,
) -> float:
    """Divide dividend by divisor.

    Args:
        dividend: The dividend in the division.
        divisor: The divisor in the division.
        taking_int: If True, use floor division (//) instead of true division.

    Returns:
        dividend / divisor, or dividend // divisor if taking_int is True.

    Raises:
        ZeroDivisionError: If divisor is zero.
    """
    return dividend // divisor if taking_int else dividend / divisor


def main() -> None:
    """Application entry point."""
    assert quotient(4, 2) == 2  # noqa: PLR2004
    assert quotient(5, 0.5) == 10.0  # noqa: PLR2004
    assert quotient(7, 2, taking_int=True) == 3  # noqa: PLR2004
    assert quotient(-7, 2, taking_int=True) == -4  # noqa: PLR2004
    try:
        quotient(1, 0)
    except ZeroDivisionError as e:
        print(f"Expected exception caught: {e}")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
