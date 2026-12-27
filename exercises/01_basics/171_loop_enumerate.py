"""Illustrate how to use enumerate in loops."""


def main() -> None:
    """Application entry point."""
    for i, num in enumerate(range(50, 55)):
        print(f"{i}: {num}")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
