"""Illustrate the use of raw strings for regex patterns."""

import re

TEXT = r"some text that contains \task in it"


def main() -> None:
    """Application entry point."""
    print(f"{TEXT = }")
    print(TEXT)

    # using r"\\task" finds "\task" in TEXT
    pattern = r"\\task"
    if match := re.search(pattern, TEXT):
        print(f"Match found: {match = }")
    else:
        print(f"No match found for {pattern!r}")
    print("-" * 35)

    # but using r"\task" doesn't, because a single "\" is passed to the regex
    # module to try and find things such as '\d' for digit, or in this
    # particular case, '\t' for a tab.
    pattern = r"\task"
    if match := re.search(pattern, TEXT):
        print(f"Match found: {match = }")
    else:
        print(f"No match found for {pattern!r}")
    print("=" * 50)


if __name__ == "__main__":
    main()
