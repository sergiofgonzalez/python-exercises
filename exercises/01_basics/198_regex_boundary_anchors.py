"""Illustrate the use of boundary anchors ^ and $ in regular expressions."""

import re


def main() -> None:
    """Application entry point."""
    # 1. Search for "^hi" in "hi, Python" (that is, start of the string)
    if match := re.search("^hi", "hi, Python"):
        print(f"Match found: {match = }")
    else:
        print("No match found!")
    print("-" * 35)

    # 2. Search for "task$" in "do the task" (that is, end of the string)
    if match := re.search("task$", "do the task"):
        print(f"Match found: {match = }")
    else:
        print("No match found!")
    print("-" * 35)

    # 3. Search for "^hi task$" in "hi task"
    if match := re.search("^hi task$", "hi task"):
        print(f"Match found: {match = }")
    else:
        print("No match found!")
    print("-" * 35)

    # 4. Search for "^hi task$" in "hi Python task"
    if match := re.search("^hi task$", "hi Python task"):
        print(f"Match found: {match = }")
    else:
        print("No match found!")
    print("=" * 50)


if __name__ == "__main__":
    main()
