"""Illustrates the basics on ranges: creating, iterating, etc."""


def main() -> None:
    """Application entry point."""
    r = range(9)
    print(f"{r = }")

    for n in r:
        if n % 2 == 0:
            print(f"{n = }")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
