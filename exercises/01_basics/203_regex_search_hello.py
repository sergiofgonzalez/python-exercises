"""Introduce the basics of re.search() to find a match anywhere in a string."""

import re


def print_match_contents(pattern: str, test_str: str) -> None:
    """Print a report showing the match groups and spans after searching.

    Prints the following information to understand Match contents (see Match
    API for more details):
    - match.groups(): a tuple with all the matched groups.
    - match.group(): the entire matched text (same as match.group(0))
    - match.group(0): the entire matched text (same as match.group())
    - match.group(n): the nth group of the match object; n=1, 2, ...
    - match.span(): span for the entire matched text (same as match.span(0))
    - match.span(0): span for the entire matched text (same as match.span())
    - match.span(n): span for the nth group of the match
    - match.start(n): start index for the nth group of the match (n=0, 1, ...)
    - match.end(n): end index for the nth group of the match (n=0, 1, ...)
    """
    if match := re.search(pattern, test_str):
        print(f"{' Matches found ':=^35}")
        print(f"{len(match.groups()) = }")
        print(f"{match.groups() = }")
        print(f"{match.group() = }")
        print(f"{match.span() = }")
        for i in range(len(match.groups()) + 1):
            print(
                f"match.group({i}) = {match.group(i)!r}; "
                f"match.span({i}) = {match.span(i)}; "
                f"match.start({i}) = {match.start(i)}; "
                f"match.end({i}) = {match.end(i)}"
            )
    else:
        print("No matches found")


def main() -> None:
    """Application entry point."""
    # 1. One or more consecutive digits with digits in the string, search()
    # search() returns only the first match ("12") and skips 34 and 4
    print_match_contents(r"\d+", "ab12xy34st4ou")
    print("-" * 35)

    # 2. One or more consecutive digits with no digits in the string, search()
    # search() will find nothing
    print_match_contents(r"\d+", "abxy")
    print("=" * 50)


if __name__ == "__main__":
    main()
