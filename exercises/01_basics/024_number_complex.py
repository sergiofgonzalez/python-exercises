"""Illustrates how to work with complex numbers in Python."""


def main() -> None:
    """Application entry point."""
    c1 = 3 + 1j
    c2 = 100 + 10j

    print(f"{c1 = }")
    print(f"{c2 = }")
    print(f"{c1 + c2 = }")
    print(f"{c1 * c2 = }")


if __name__ == "__main__":
    main()
