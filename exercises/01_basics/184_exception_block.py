"""Illustrate the shape of a try-except block."""


def divide(dividend: float, divisor: float) -> float | None:
    """Return the result of dividing dividend by divisor.

    Returns:
        The quotient, or None if the division failed because an exception was
        raised.
    """
    try:
        result = dividend / divisor
    except ZeroDivisionError as e:
        print(f"Attempted to divide by zero: {e} ({type(e).__name__})")
        return None
    except TypeError as e:
        print(f"Wrong argument type: {e} ({type(e).__name__})")
        return None
    else:
        print(" >> Arguments and their values checked out: returning <<")
        return result
    finally:
        print(" >> divide() completed its execution <<")


def main() -> None:
    """Application entry point."""
    # 1. Happy path
    print(f"{divide(5, 2) = }")
    print("-" * 35)

    # 2. Attempt to divide by zero
    print(f"{divide(1, 0) = }")
    print("-" * 35)

    # 3. Sending wrong argument types
    # pyrefly: ignore[bad-argument-type]
    print(f"{divide("a", 1) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
