"""Illustrates how to get the bytes out of a string."""


def main() -> None:
    """Application entry point."""
    s = b"Hello ABC abc 123"
    print(f"{s = }")
    print("=" * 50)

    for c in s:
        print(f"{chr(c)!r} = {c:#x}")
    print("=" * 50)


if __name__ == "__main__":
    main()
