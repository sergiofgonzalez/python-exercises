"""Introduce logical operators for regular expressions."""

import re


def check(pattern: str, test_str: str, expected_matches: list[str]) -> None:
    """Assert that findall() result matches expectations and print results."""
    assert re.findall(pattern, test_str) == expected_matches
    print(
        f"re.findall({pattern!r}, {test_str!r}) = "
        f"{re.findall(pattern, test_str)}"
    )


def main() -> None:
    """Application entry point."""
    # 1. "a|b" => "a" or "b" characters
    test_str = "a c d d b ab"
    pattern = "a|b"
    check(pattern, test_str, ["a", "b", "a", "b"])
    print("-" * 35)

    # 2. "a|b" => "a" or "b" characters
    test_str = "c d d b"
    pattern = "a|b"
    check(pattern, test_str, ["b"])
    print("-" * 35)

    # 3. "(abc)" => "abc" string, captured as a group
    test_str = "ab bc abc ac"
    pattern = "(abc)"
    check(pattern, test_str, ["abc"])
    print("-" * 35)

    # 4. "[^a]" => any character other than a
    test_str = "abcde"
    pattern = "[^a]"
    check(pattern, test_str, ["b", "c", "d", "e"])
    print("=" * 50)


if __name__ == "__main__":
    main()
