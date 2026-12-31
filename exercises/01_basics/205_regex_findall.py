"""Illustrate the use of re.findall() to find all matches within a string."""

import re


def main() -> None:
    """Application entry point."""
    # 1. "h" followed by "i" or "e" followed by any word char
    matches = re.findall(r"h[ie]\w", "hi hey hello")
    assert matches == ["hey", "hel"]
    print(f"{matches = }")
    print("-" * 35)

    # 2. "h or H" as a group, followed by i or e as a second group
    matches = re.findall(r"(h|H)(i|e)", "Hey hello")
    assert matches == [("H", "e"), ("h", "e")]
    print(f"{matches = }")
    print("-" * 35)

    # 3. "h" or "H" as a group
    matches = re.findall(r"(h|H)", "hi Hey hello")
    assert matches == ["h", "H", "h"]
    print(f"{matches = }")
    print("=" * 50)


if __name__ == "__main__":
    main()
