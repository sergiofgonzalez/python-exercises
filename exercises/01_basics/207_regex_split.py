"""Introduce re.split to split a string using a regular expression."""

import re


def main() -> None:
    """Application entry point."""
    test_str = "a1b2c3d4e"
    pattern = r"\d+"
    result_parts = re.split(pattern, test_str)
    assert result_parts == ["a", "b", "c", "d", "e"]
    print(f"{result_parts = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
