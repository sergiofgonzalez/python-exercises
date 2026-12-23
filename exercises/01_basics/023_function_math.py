"""Illustrates how to use functions from math."""

from math import e, pi, sin


def main() -> None:
    """Application entry point."""
    print(f"π = {pi:.8f}")
    print(f"π = {e:.8f}")
    print(f"sin(2π) = {sin(2 * pi):.2f}")
    print(f"{' done! ':=^50}")


if __name__ == "__main__":
    main()
