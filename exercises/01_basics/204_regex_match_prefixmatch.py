"""Introduce re.prefixmatch() to find a match at the beginning of a string."""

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
    if match := re.prefixmatch(pattern, test_str):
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
    # 1. One or more consecutive digits at the beginning of the string
    # re.prefixmatch() will find no matches
    print_match_contents(r"\d+", "ab12xy")
    print("-" * 35)

    # 2. One or more consecutive digits at the beginning of the string
    # re.prefixmatch() will find ("12") and stop there as it only considers
    # the beginning of the string
    print_match_contents(r"\d+", "12ab24xy36")
    print("=" * 50)


if __name__ == "__main__":
    main()
