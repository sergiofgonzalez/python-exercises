"""Illustrate re.sub() to do string substitution using regular expressions."""

import re


def main() -> None:
    """Application entry point."""
    test_str = "123,456_789"
    pattern = r"\D"
    result = re.sub(pattern, "-", test_str)
    assert result == "123-456-789"
    print(f"{result = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
