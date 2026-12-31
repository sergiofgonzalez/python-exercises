"""Introduce re.finditer() to return an iterator that yields Match objects."""

import re


def print_match_contents(match: re.Match[str]) -> None:
    """Print a report showing the match groups and spans of the argument.

    Prints the following information to understand Match contents:
    match.groups(): a tuple with all the matched groups.
    match.group(): the entire matched text (same as match.group(0))
    match.group(0): the entire matched text (same as match.group())
    match.group(n): the nth group of the match object; n=1, 2, ...
    match.span(): span for the entire matched text (same as match.span(0))
    match.span(0): span for the entire matched text (same as match.span())
    match.span(n): span for the nth group of the match
    match.start(n): start index for the nth group of the match (n=0, 1, ...)
    match.end(n): end index for the nth group of the match (n=0, 1, ...)
    """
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


def main() -> None:
    """Application entry point."""
    # "h" or "H" as a group followed by "i" or "e" as a second group.
    pattern = r"([hH])([ie])"
    test_str = "hi Hey Hello"

    # 1. using next to go over each match
    match_iter = re.finditer(pattern, test_str)
    while True:
        try:
            next_match = next(match_iter)
        except StopIteration as e:
            print("-- no further matches ------")
            print(f"Exception found: {e!r}")
            break
        else:
            print("-- new iteration -----------")
            print_match_contents(next_match)
    print("-" * 35)

    # 2. using list to materialize all the matches in one shot
    matches = list(re.finditer(pattern, test_str))
    for i, match in enumerate(matches):
        print(f"-- iteration {i} --------------")
        print_match_contents(match)

    print("-" * 35)

    # 3. using for to iterate over each match without materializing it
    for i, match in enumerate(re.finditer(pattern, test_str)):
        print(f"-- iteration {i} --------------")
        print_match_contents(match)

    print("=" * 50)


if __name__ == "__main__":
    main()
