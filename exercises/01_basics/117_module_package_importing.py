"""Illustrates how to create and import modules from a package."""

from my_lib import square
from utils.my_lib import cube


def main() -> None:
    """Application entry point."""
    print(f"{cube(3) = }")
    print(f"{square(3) = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
