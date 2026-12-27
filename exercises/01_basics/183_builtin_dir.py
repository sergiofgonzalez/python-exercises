"""Illustrate dir() to list the attributes and methods of an object."""

from pprint import pprint


def main() -> None:
    """Application entry point."""
    s = "foo"
    pprint(dir(s))
    print("=" * 50)


if __name__ == "__main__":
    main()
