"""Illustrate how to convert strings to numbers."""


def parse_num_str(text: str) -> int | float:
    """Convert text to an int if it's a whole number, or else to a float.

    Raises:
        ValueError: if the text cannot be converted into an int or a float.
    """
    try:
        return int(text)
    except ValueError:
        return float(text)


def main() -> None:
    """Application entry point."""
    text = input("Type a number of your choice: ")
    try:
        num = parse_num_str(text)
    except ValueError as e:
        print(f"ERROR: {e}")
    else:
        print(f"{num = } ({type(num).__name__})")


if __name__ == "__main__":
    main()
