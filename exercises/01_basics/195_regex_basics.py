"""Introduce the re module capabilities."""

import re


def main() -> None:
    """Application entry point."""
    # 1. OOP flavor
    # a) Get a Pattern object using re.compile()
    pattern = re.compile("do")

    # b) Print the pattern and its type
    print(f"{pattern = } ({type(pattern).__name__})")

    # c) use search() to find first match
    match = pattern.search("do homework")
    print(f"{match = } ({type(match).__name__})")

    # search() may return None, so the usual way to check is:
    if match := pattern.search("nothing to see"):
        print(f"Found: {match = } ({type(match).__name__})")
    else:
        print("No matches found")

    # d) use findall() to find all matches
    matches = pattern.findall("don't do that")
    print(f"{matches = } ({type(matches).__name__})")
    print("-" * 35)

    # 2. Functional flavor
    # a) use search() to find first match
    match = re.search("do", "do homework")
    print(f"{match = } ({type(match).__name__})")

    # search() may return None, so the usual way to check is:
    if match := re.search("do", "nothing to see"):
        print(f"Found: {match = } ({type(match).__name__})")
    else:
        print("No matches found")

    # b) use findall() to find all matches
    matches = re.findall("do", "don't do that")
    print(f"{matches = } ({type(matches).__name__})")
    print("=" * 50)


if __name__ == "__main__":
    main()
