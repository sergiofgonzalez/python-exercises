"""Illustrates how to create a dict with literals."""


def main() -> None:
    """Application entry point."""
    dog = {
        "name": "lagun",
        "age": 4,
    }
    print(f"Hello {dog['name']} who is {dog['age']} yrs old")
    print("=" * 50)


if __name__ == "__main__":
    main()
