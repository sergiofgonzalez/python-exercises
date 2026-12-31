"""Illustrate the basics of raise for exceptions."""


def main() -> None:
    """Application entry point."""
    # 1. Raise a generic exception with a reason
    msg = "A general exception has been raised"
    try:
        raise Exception(msg)  # noqa: TRY002, TRY301
    except Exception as e:  # noqa: BLE001
        print(f"1. Exception caught: {e}")

    # 2. Raise a TypeError with a custom message
    msg = "It was the wrong type"
    try:
        raise TypeError(msg)  # noqa: TRY301
    except Exception as e:  # noqa: BLE001
        print(f"2. Exception caught: {e} ({type(e).__name__})")
        # You can also type both the Type and the message using repr():
        print(f"2. Exception caught: {repr(e) = }")

    print("=" * 50)


if __name__ == "__main__":
    main()
