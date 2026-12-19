"""Creating a user defined module (single .py file you import)."""

from my_lib import greet_me, square


def main() -> None:
    """Application entry point."""
    print(f"{square(5) = }")
    greet_me()
    greet_me("inma")
    print("=" * 50)


if __name__ == "__main__":
    main()
