"""Illustrate how to create custom exceptions."""


class MyCustomError(Exception):
    """Signal a custom error (for illustration purposes)."""


def main() -> None:
    """Application entry point."""
    msg = "Raised for illustration purposes"
    try:
        raise MyCustomError(msg)  # noqa: TRY301
    except Exception as e:  # noqa: BLE001
        print(f"Expected: {e!r}")
    print("=" * 50)


if __name__ == "__main__":
    main()
